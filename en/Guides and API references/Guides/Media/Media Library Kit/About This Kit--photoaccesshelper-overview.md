---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-overview
fileName: photoaccesshelper-overview
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit"
updated: "2026-12-02 11:47:25"
---
# About This Kit

Media Library Kit provides the capabilities of managing albums and media files, including images and videos, to enable your application to quickly display images and play back videos.

#### Available Capabilities

With Media Library Kit, you can manage albums and media files, including creating and accessing albums and modifying media assets in albums.

The following capabilities are opened to all applications:

- Selecting or saving media assets
  - Selecting Media Assets Using Picker
  - Saving Media Assets
- Managing moving photos
  - Accessing and Managing Moving Photos
  - Playing Moving Photos with MovingPhotoView
- Using Picker Components
  - Accessing Images/Videos Using PhotoPickerComponent
  - Accessing Albums Using AlbumPickerComponent
  - Obtaining the Latest Image/Video Using RecentPhotoComponent
  - Using PickerController to Replace Original Images with Edited Images

The following capabilities are restrictedly opened to third-party applications:

The restrictedly opened capabilities require [requesting permissions related to album management module features](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-preparation#requesting-permissions).These permissions are restricted permissions, typically not granted to third-party applications. However, if you require these permissions in specific scenarios, submit relevant application materials and apply for permission certificates through AppGallery Connect (AGC).

- Managing media assets
  - Obtaining media assets
  - Obtaining image and video thumbnails
  - Renaming a media asset
- Managing user albums
  - Obtaining a user album
  - Renaming a user album
  - Adding images and videos to a user album.
  - Obtaining images and videos from a user album
  - Removing images and videos from a user album
- Managing system albums
  - Favorites
  - Video album
- Monitoring media asset changes
  - Registering a listener for the specified URI
  - Unregistering a listener for the specified URI

#### Features

- Simple and efficient development thanks to object-based API design.
- Integrated device-cloud access management.
- Secure, precise, and tightly controlled, with automatic authorization for picker and save components.
- Intelligent format conversion completed at the framework layer in a unified manner.

#### Working Principles

The media library receives requests for obtaining or changing media assets from users, verifies the request validity and permissions, interacts with the database if the verification is successful, and returns the result.
