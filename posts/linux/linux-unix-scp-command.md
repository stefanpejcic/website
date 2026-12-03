---
title: "Linux scp command: secure copy over SSH with examples"
description: "Copy files securely between computers with scp over SSH: the full syntax and options like -P, -r and -C, with examples for copying to and from a server."
date: "2020-12-24T18:45:00+00:00"
updated: "2021-03-06T07:48:37+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux.jpg"
tags: ["SSH"]
---

scp – secure copy (remote file copy program)

Syntax

```
scp [-1246BCpqrv] [-c cipher] [-F ssh_config] [-i identity_file] [-l limit] [-o ssh_option] [-P port]  -S program] [[user@]host1:]file1 [...] [[user@]host2:]file2
```

<table><tbody><tr><td>-1</td><td>Forces scp to use protocol 1.</td></tr><tr><td>-2</td><td>Forces scp to use protocol 2.</td></tr><tr><td>-4</td><td>Forces scp to use IPv4 addresses only.</td></tr><tr><td>-6</td><td>Forces scp to use IPv6 addresses only.</td></tr><tr><td>-B</td><td>Selects batch mode (prevents asking for passwords or passphrases).</td></tr><tr><td>-C</td><td>Compression enable. Passes the -C flag to ssh(1) to enable compression.</td></tr><tr><td>-c cipher</td><td>Selects the cipher to use for encrypting the data transfer. This option is directly passed to ssh.</td></tr><tr><td>-F ssh_config</td><td>Specifies an alternative per-user configuration file for ssh. This option is directly passed to ssh.</td></tr><tr><td>-i identity_file</td><td>Selects the file from which the identity (private key) for RSA authentication is read. This option is directly passed to ssh.</td></tr><tr><td>-l limit</td><td>Limits the used bandwidth, specified in Kbit/s.</td></tr><tr><td>-o ssh_option</td><td>Can be used to pass options to ssh in the format used in ssh_config. This is useful for specifying options for which there is no separate scp command-line flag. For full details of the options listed below, and their possible values, see ssh_config.AddressFamily<br/>BatchMode<br/>BindAddress<br/>ChallengeResponseAuthentication<br/>CheckHostIP<br/>Cipher<br/>Ciphers<br/>Compression<br/>CompressionLevel<br/>ConnectionAttempts<br/>ConnectionTimeout<br/>GlobalKnownHostsFile<br/>GSSAPIAuthentication<br/>GSSAPIDelegateCredentials<br/>Host<br/>HostbasedAuthentication<br/>HostKeyAlgorithms<br/>HostKeyAlias<br/>HostName<br/>IdentityFile<br/>IdentitiesOnly<br/>LogLevel<br/>MACs<br/>NoHostAuthenticationForLocalhost<br/>NumberOfPasswordPrompts<br/>PasswordAuthentication<br/>Port<br/>PreferredAuthentications<br/>Protocol<br/>ProxyCommand<br/>PubkeyAuthentication<br/>RhostsRSAAuthentication<br/>RSAAuthentication<br/>ServerAliveInterval<br/>ServerAliveCountMax<br/>SmartcardDevice<br/>StrictHostKeyChecking<br/>TCPKeepAlive<br/>UsePrivilegedPort<br/>User<br/>UserKnownHostsFile<br/>VerifyHostKeyDNS</td></tr><tr><td>-P port</td><td>Specifies the port to connect to on the remote host. Note that this option is written with a capital ‘P’, because -p is already reserved for preserving the times and modes of the file in rcp.</td></tr><tr><td>-p</td><td>Preserves modification times, access times, and modes from the original file.</td></tr><tr><td>-q</td><td>Disables the progress meter.</td></tr><tr><td>-r</td><td>Recursively copy entire directories.</td></tr><tr><td>-S program</td><td>Name of program to use for the encrypted connection. The program must understand ssh options.</td></tr><tr><td>-v</td><td>Verbose mode. Causes scp and ssh(1) to print debugging messages about their progress. This is helpful in debugging connection, authentication, and configuration problems.</td></tr></tbody></table>

Examples

```
scp myfile.txt hope@computerhope: myfile.txt
```

The above example would copy the file myfile.txt to the computerhope server under the name hope.

```
scp remote:/home/hope/*.
```

Copy files in the remote machine in the /home/hope directory to your local computer.
