---
title: "Allow WebP uploads and thumbnails in WordPress"
description: "Enable WebP image uploads in older WordPress versions with a functions.php snippet that adds the MIME type and shows WebP thumbnails in the media library."
date: "2021-01-01T21:00:00+00:00"
updated: "2021-03-13T16:33:21+00:00"
categories: ["wp"]
tags: ["PHP"]
image: "/blog/media/2021/01/webp.png"
---

To enable webp file extension add the following code to your active theme’s functions.php file:

```
//** *Enable upload of webp files.*/
function webp_upload_mimes($existing_mimes) {
    $existing_mimes['webp'] = 'image/webp';
    return $existing_mimes;
}
add_filter('mime_types', 'webp_upload_mimes');
```

and to enable preview thumbnails in media library also add the following:

```
//** * Enable thumbnail for webp files.*/
function webp_is_displayable($result, $path) {
    if ($result === false) {
        $displayable_image_types = array( IMAGETYPE_WEBP );
        $info = @getimagesize( $path );

        if (empty($info)) {
            $result = false;
        } elseif (!in_array($info[2], $displayable_image_types)) {
            $result = false;
        } else {
            $result = true;
        }
    }

    return $result;
}
add_filter('file_is_displayable_image', 'webp_is_displayable', 10, 2);
```
