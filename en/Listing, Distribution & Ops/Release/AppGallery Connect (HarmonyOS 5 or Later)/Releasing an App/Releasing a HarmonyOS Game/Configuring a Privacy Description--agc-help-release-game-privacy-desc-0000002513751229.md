---
title: "Configuring a Privacy Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-game-privacy-desc-0000002513751229
fileName: agc-help-release-game-privacy-desc-0000002513751229
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing a HarmonyOS Game"
updated: "2026-05-27 02:46:29"
---
# Configuring a Privacy Description

If your game is found to obtain sensitive privacy permissions or use restricted permissions, you need to configure a privacy description.

If your package declares restricted permissions, ensure that the release profile you created requests the permissions. Otherwise, your game will be rejected. If the permissions requested by the release profile are inconsistent with those declared in the package, [request a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) again, sign the package, and [upload it](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-upload-pkg-0000002277983368) again.

1. Sign in to AppGallery Connect, click Apps and atomic services, and select the game to be released.
2. In the navigation pane on the left, choose Release app > Version information and select the version to be released.
3. In the Privacy description area on the right, enter information according to the check result.
  - If your package needs to obtain sensitive privacy permissions from users, you must describe the reason for each permission. There is no need to upload a usage scenario video.
    Fill in the **Permission usage reason** column according to the [specifications for the reason field](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#specifications-for-reason), as defined in the **module.json5** file of the package. Skip this step if the value of **Permission usage reason** is automatically retrieved from the content of the **reason** field.
  - If your package needs to obtain restricted permissions, you must describe the reason for each permission. In addition, upload a usage scenario video for each permission.
    - Upload a video in .mov, .mp4, .MOV, or .MP4 format (H.264 encoding), with a maximum size of 500 MB.
    - Fill in the Permission usage reason column according to the specifications for the reason field, as defined in the module.json5 file of the package. Skip this step if the value of Permission usage reason is automatically retrieved from the content of the reason field. The reason for using a permission cannot exceed 500 characters.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/zUcztj-ZR4KElEX34Oylag/en-us_image_0000002513751635.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EBCACDC41B8268A1426DB59D97644C1696E79B024CA7C0E35B49B1B5DBEDCB1)
