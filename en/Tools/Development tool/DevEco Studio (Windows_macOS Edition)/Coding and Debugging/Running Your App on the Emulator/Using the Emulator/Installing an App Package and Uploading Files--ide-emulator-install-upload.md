---
title: "Installing an App Package and Uploading Files"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-install-upload
fileName: ide-emulator-install-upload
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Running Your App on the Emulator > Using the Emulator"
updated: "2026-12-03 06:51:27"
---
# Installing an App Package and Uploading Files

- Installing an app package
  You can install a local Harmony Ability Package (HAP) on the emulator by simply dragging it to the emulator screen. Multiple HAPs can be installed in one go by dragging them together. The emulator also supports the installation of apps that contain Harmony Shared Packages (HSPs). You only need to drag the HSP and HAP to the emulator screen.
  You can also go to **sdk\default\openharmony\toolchains** under the DevEco Studio installation directory in the CLI and run the **hdc install** command to install the package. After the installation is complete, you can view the installed app in the app list.
- Uploading files
  You can upload a local file to the emulator by simply dragging the file to the emulator screen. The emulator supports batch file upload. The uploaded files are stored in the **/storage/media/100/local/files/Docs/Download/** directory of the virtual device.
  You can also go to **sdk\default\openharmony\toolchains** under the DevEco Studio installation directory in the CLI and run the **hdc file send** command to upload files.
  Since DevEco Studio 6.1.0 Beta2, when you use an image with API version 21 or later, the uploaded image files will be saved in the gallery.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/GmNyASf3StqAsNZId8Wycw/en-us_image_0000002821821937.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=25E2A7FAE8013D564D2B81218608DA290EA600F4F60B51DAEE79AEF71F7A7A6A)
