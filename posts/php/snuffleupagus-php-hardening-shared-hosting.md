---
title: "Snuffleupagus on shared hosting: PHP rules that stop web shells without breaking (or slowing) WordPress"
description: "What I learned adding the Snuffleupagus PHP extension to a hosting panel: which rules are safe for WordPress, which upstream examples break sites, and the function_r() trap that doubled response time."
date: "2026-12-15T20:50:00+01:00"
updated: "2026-12-16T15:00:00+01:00"
categories: ["php", "openpanel"]
tags: ["PHP", "Security", "WordPress", "Malware"]
image: "/blog/media/2026/12/snuffleupagus-function-r-benchmark.png"
seo_title: "Snuffleupagus PHP hardening on shared hosting: safe rules, traps and benchmarks"
---

[Snuffleupagus](https://snuffleupagus.readthedocs.io) is a PHP extension that blocks dangerous function calls inside PHP itself, so a web shell dropped into `wp-content/uploads` can't run `system()` even when the plugin that let it in is still unpatched. I just added it to [OpenPanel](https://openpanel.com/docs/panel/php/snuffleupagus/) as a per PHP version option, and this post is what I found on the way: which rules are safe on shared hosting, which of the official examples break real sites, and one rule style that made WordPress twice as slow.

Everything below was tested with Snuffleupagus 0.15.0 on PHP 8.0 to 8.6 (the `openpanel/php-fpm` images, Debian based) and a WordPress 7.2 site behind Apache and PHP-FPM.

## Why Snuffleupagus

Snuffleupagus was started by NBS System in 2017 and is maintained by Julien Voisin. The idea from the first talks still describes it well: kill whole bug classes in PHP, and virtual-patch the rest. It hooks PHP functions and lets you write rules like "drop `system()` when it's called from a file in an upload folder", without touching the application.

It's not a niche project. The [papers and talks page](https://snuffleupagus.readthedocs.io/papers.html) lists talks from Hack.lu, BlackAlps, Pass the Salt and GreHack, an OWASP cheat sheet section, and users like cPanel, DirectAdmin, Control Web Panel, InMotion Hosting and Mailu. On a hosting server it fills a real gap: the WAF sees requests, the malware scanner sees files, but nothing stops a new obfuscated shell between the moment it lands and the moment a signature exists.

## Building it per PHP version

There are no distro packages for the PHP builds in Docker images, so I build the `.so` inside each `php-fpm` image, which guarantees the same PHP API and the same libc:

```bash
curl -sL https://github.com/jvoisin/snuffleupagus/archive/refs/tags/v0.15.0.tar.gz | tar xz
mkdir -p out
docker run --rm -v "$PWD/snuffleupagus-0.15.0:/tmp/sp" -v "$PWD/out:/out" openpanel/php-fpm:8.5 sh -c '
  apt-get update -qq && apt-get install -y -qq --no-install-recommends gcc make autoconf libc6-dev binutils >/dev/null
  cd /tmp/sp/src && phpize >/dev/null && ./configure --enable-snuffleupagus >/dev/null && make -s
  strip --strip-unneeded modules/snuffleupagus.so && cp modules/snuffleupagus.so /out/snuffleupagus_lin_8.5.so'
```

The same build works on 8.0 to 8.6. In OpenPanel a [GitHub workflow](https://github.com/stefanpejcic/openpanel-configuration/blob/main/.github/workflows/update_snuffleupagus.yml) does this every month for every version, then runs a test suite against each build (blocked, logged, allowed, broken and missing rules) before it commits anything.

## The php.ini part

```ini
extension=/usr/local/lib/php/extensions/snuffleupagus.so
sp.allow_broken_configuration=1
sp.configuration_file=/etc/snuffleupagus/rules.d/*.rules,/etc/snuffleupagus/user.rules,/etc/snuffleupagus/enforce.rules
```

Three things I learned here:

- **`sp.allow_broken_configuration=1` is a must on shared hosting.** Without it, one typo in a rules file means `PHP Fatal error: Could not startup` and every site on that PHP version is down. With it, Snuffleupagus logs `Invalid configuration; all Snuffleupagus protections are disabled` and PHP keeps serving. So validate rules before you save them (below), and watch for that line.
- **A missing file in `sp.configuration_file` counts as a broken configuration**, so does a glob that matches nothing. Ship at least one file (even a comment) in every folder you glob.
- **Order matters: the first matching rule wins.** Put the files that should be able to `.allow()` something before the files that `.drop()` it. In OpenPanel the admin's server rules come first, then the user's own rules, then ours.

To validate rules before they go live, load them in a throwaway PHP process without `allow_broken_configuration`:

```bash
php -n -d extension=/usr/local/lib/php/extensions/snuffleupagus.so \
  -d sp.configuration_file=/tmp/draft.rules -r 'echo "RULES_OK\n";'
```

A mistake prints the exact line, for example `[snuffleupagus][0.0.0.0][config][log] Unexpected keyword 'oops' in /tmp/draft.rules:1`.

## Rules that are safe for WordPress

These are the rules OpenPanel ships. Each one was tested against normal WordPress calls as well as the attack:

```
sp.log_media("php");

# shell commands from upload folders, one rule per function (see the performance section)
sp.disable_function.function("system").filename_r("/(wp-content/uploads|uploads?|sites/[^/]+/files|images|media)/").drop().alias("Shell command from a file in an upload folder");
# ...the same line for exec, shell_exec, passthru, popen, proc_open and pcntl_exec

# shell commands inside eval(), how most obfuscated shells run
sp.eval_blacklist.list("system,exec,shell_exec,passthru,popen,proc_open,pcntl_exec");

# disable_functions bypasses
sp.disable_function.function("putenv").param("assignment").value_r("^(LD_|GCONV_)").drop();
sp.disable_function.function("curl_setopt").param("option").value("10089").drop();

# open_basedir escape
sp.disable_function.function("ini_set").param("option").value("open_basedir").drop();

# SSRF to local file read
sp.disable_function.function("curl_init").param("url").value_r("^(?i)file://").drop();
sp.disable_function.function("curl_setopt").param("value").value_r("^(?i)file://").drop();

# upload handlers that let the attacker pick a .php name
sp.disable_function.function("move_uploaded_file").param("to").value_r("(?i)(\\.(php\\d*|phtml|pht|phar|phps)|/\\.ht[^/]*)$").drop();
```

Notes from testing:

- `sp.eval_blacklist` takes no `.drop()` and no `.alias()`, it blocks on its own. Adding either makes the whole configuration invalid. It also has no per-file exception: `eval_whitelist` is not one, it blocks every function it doesn't list.
- The `file://` rule on `curl_setopt` also matches an array of POST fields when one value starts with `file://`. I accepted that, a normal form doesn't send it. `curl_setopt_array()` isn't covered.
- The official `move_uploaded_file` example uses `\\.ph`, which also blocks `my.photo.jpg`. The anchored version above passes `my.photo.jpg` and `x.php.jpg` and still blocks `shell.PhP5` and `.htaccess`.
- From PHP 8.5, a fatal error prints a stack trace with the call's arguments. If your tests grep the output for a marker the blocked code would have printed, match whole lines, or a blocked `system('echo SHELL_RAN')` looks like it ran.
- Simulation mode (`.simulation()`) logs a PHP Warning, drop logs a PHP Fatal error. Both include the alias, which is what OpenPanel shows to the user.

## Upstream examples that break shared hosting

The [example configuration](https://snuffleupagus.readthedocs.io/config.html#miscellaneous-examples) is meant for a server where you know the code. On a server with thousands of plugins I left these out:

| Example | What breaks |
|---|---|
| `ini_set()` of `memory_limit`, `display_errors`, `error_log` dropped | WordPress sets them itself, `WP_DEBUG` and memory raises become fatal errors |
| `mail()` additional parameters matching `-` | PHPMailer passes `-f sender@example.com`, contact forms stop sending |
| turning off `CURLOPT_SSL_VERIFYPEER`/`VERIFYHOST` dropped | WordPress loopback requests and WP-Cron use `sslverify => false` |
| `function_exists('exec')` dropped | backup and image plugins check it before they run |
| `sp.readonly_exec` | on shared hosting the user owns every PHP file, every site stops |
| `sp.unserialize_hmac`, `sp.unserialize_noclass` | WordPress options and object caches |
| `sp.global_strict`, `sp.sloppy_comparison` | change the behaviour of most PHP code |
| SameSite on `PHPSESSID` | payment gateways that POST back to the shop lose the session |
| `function("system>base64_decode")` | never fires: `a>b` matches *b called from inside a*, a call stack, not "a called with the result of b" |

## Performance: the function_r() trap

My first version of the upload folder rule was one line:

```
sp.disable_function.function_r("^(system|exec|shell_exec|passthru|popen|proc_open|pcntl_exec)$").filename_r("...").drop();
```

It worked, and it made WordPress twice as slow. A regular expression on the function name means Snuffleupagus can't hook only those functions, it has to check every function call PHP makes. I measured each rule on its own with a loop of 5 million function calls on PHP 8.5:

| Rules loaded | 5M calls |
|---|---|
| no extension | 226 ms |
| one `function_r("^(system\|exec)$")` rule | 1,739 ms |
| one `function("system").filename_r(...)` rule | 344 ms |
| every other rule above, one at a time | 242–335 ms |
| all rules, first version (`function_r`) | 1,840 ms |
| all rules, one `function()` per function | 261 ms |

And the WordPress 7.2 homepage (Twenty Twenty-Five, 21 posts), 3 rounds of 200 requests per mode:

| | Off | Log only | Block |
|---|---|---|---|
| Median, `function_r` rules | 115 ms | 240 ms | 242 ms |
| Median, one rule per function | 110 ms | 115 ms | 115 ms |
| 95th percentile, one rule per function | 158 ms | 164 ms | 166 ms |

![Bar chart of the WordPress homepage median response time: 110 ms off, 115 ms in log and block mode with one function() rule per function, and 240 to 242 ms with one function_r() regex rule](/blog/media/2026/12/snuffleupagus-function-r-benchmark.png)

So: never use `function_r()` on a busy server. Write one `function("name")` rule per function, it blocks exactly the same calls.

### Other rules that cost the same as function_r()

`function_r()` isn't the only way to get there. Snuffleupagus hooks a rule's function directly only when it is a built-in PHP function it can find by its exact name. Anything else ends up in the same "check every call" path. I measured each case on PHP 8.5, adding one extra rule to the OpenPanel rules, with a loop that calls a function, a method, `strlen()` and `count()` 3 million times (best of 5 runs):

| Rules | Loop time |
|---|---|
| no extension | 255–277 ms |
| OpenPanel rules (Block or Log only) | 296–316 ms |
| OpenPanel rules + `disable_functions=exec,system,...` in php.ini | ~306 ms |
| + `function("PDO::query")`, a class method | 891 ms |
| + `function("wp_mail")`, a function from the site's own code | 835 ms |
| + `function("no_such_function")`, a function this PHP build doesn't have | 825–933 ms |

The same goes for a name with capital letters (`System` instead of `system`). The lookup is case-sensitive, so the hook fails silently. Rules on methods and on the site's own functions are exactly what virtual patching a vulnerable plugin needs, so they're fine for a few days until the plugin is updated. Just don't leave them in place for good.

`disable_functions` costs nothing extra. Snuffleupagus hooks the functions at startup, before PHP removes them.

### Where the last 5 ms go

With every rule hooked directly, the rules themselves don't show up in any benchmark. The 5 ms that are left on the WordPress page (10–40% on the bare call loop, depending on the run) are there even with an empty rules file. Snuffleupagus always replaces two engine hooks:

- `zend_execute_internal`, for calls to built-in functions. It has to stay. I tried a build without it, and PHP 8.4+ then compiles calls like `strpos()` as "frameless" calls that skip the replaced handler. A `function("strpos").param("needle").value("evil").drop()` rule stopped blocking anything.
- `zend_execute_ex`, for calls to functions written in PHP. With it replaced, PHP runs every one of those calls through a C function instead of inside its VM loop. It's only needed for `eval_blacklist`/`eval_whitelist`, `readonly_exec`, `max_execution_depth` and the "check every call" rules above.

A build that installs `zend_execute_ex` only when the config needs it passes all 327 upstream tests. It brings a config without eval rules back to about the speed of not loading the extension at all (same loop, three rounds):

| | No extension | 0.15.0 | Patched |
|---|---|---|---|
| Empty config | 181–225 ms | 257–278 ms | 194–205 ms |
| Rules without `eval_blacklist` | 181–225 ms | 247–278 ms | 196–214 ms |
| Rules with `eval_blacklist` | 181–225 ms | 252–281 ms | 253–280 ms |

The OpenPanel rules use `eval_blacklist`, because shell commands inside `eval()` are how most obfuscated web shells run, so they keep the 5 ms either way. I suggested the change upstream in [snuffleupagus#582](https://github.com/jvoisin/snuffleupagus/issues/582).

## Running it on a shared server

A few operational details that took me longer than the rules:

- **Use folder bind mounts for rules, not single-file mounts.** A single-file bind mount points to the inode. When an editor or `sed -i` writes a new file, the container keeps reading the old one, and a php-fpm reload changes nothing. Mount the folder and `kill -USR2` the php-fpm master to apply new rules.
- **Replace the `.so` with a new file, never overwrite it in place.** Truncating a shared library that running php-fpm workers have mapped can crash them with SIGBUS. Write `snuffleupagus.so.new` and `rename()` it over the old one. The same goes for the ionCube loader.
- **Hits come from the PHP error log**, so with PHP-FPM in containers they're in `podman logs` (or `docker logs`). Recreating the container loses them, so save them first if you show them to users.
- **Check the rules the way php-fpm loads them.** On PHP 8.5, a `.ret()` rule makes php-fpm segfault on start when the ionCube loader is loaded too. `php -n -d extension=snuffleupagus.so` loads neither ionCube nor the other extensions, so a check like that passes and php-fpm then refuses to start. Check with the same conf.d, the same extensions and every PHP version you run. `opencli php-snuffleupagus --check` does that in a throwaway container per version, and it also warns about the "check every call" rules above.
- **The IP in the log line is whatever PHP sees.** Behind a reverse proxy it's the proxy, not the visitor.
- **A blocked call returns HTTP 500.** If you report 5xx errors per site, don't count the ones Snuffleupagus caused twice.

## Test it

Turn it on in log mode, then put a harmless shell call in an upload folder:

```bash
echo "<?php echo shell_exec('echo it ran');" > /var/www/html/example.com/wp-content/uploads/sp-test.php
curl -s https://example.com/wp-content/uploads/sp-test.php
```

In simulation mode it prints `it ran` and the PHP log gets a warning:

```
PHP Warning:  [snuffleupagus][203.0.113.10][disabled_function][simulation] Aborted execution on call of the function 'shell_exec', because of the the rule 'Shell command from a file in an upload folder' in /var/www/html/example.com/wp-content/uploads/sp-test.php on line 1
```

Switch to drop mode, request it again, and you get a 500 with `PHP Fatal error: [snuffleupagus]...[drop]` in the log. Delete the file afterwards (a real-time malware scanner may quarantine it first).

In OpenPanel all of this is a button per PHP version, with the caught calls, "Allow this file" and the user's own rules on the same page: see the [Snuffleupagus docs](https://openpanel.com/docs/panel/php/snuffleupagus/) and the [virtual patching post on the OpenPanel blog](https://openpanel.com/blog/php-virtual-patching-with-snuffleupagus).

![OpenPanel Snuffleupagus page listing six blocked calls on a test WordPress site: curl_init with a file:// URL, shell_exec from uploads, system inside eval, putenv LD_PRELOAD, move_uploaded_file to a .php name and ini_set of open_basedir](/blog/media/2026/12/snuffleupagus-caught-calls-openpanel.png)
