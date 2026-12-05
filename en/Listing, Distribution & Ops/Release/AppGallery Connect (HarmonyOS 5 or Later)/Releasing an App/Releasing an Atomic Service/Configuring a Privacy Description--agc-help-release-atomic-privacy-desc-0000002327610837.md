---
title: "Configuring a Privacy Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-privacy-desc-0000002327610837
fileName: agc-help-release-atomic-privacy-desc-0000002327610837
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing an Atomic Service"
updated: "2026-06-01 04:04:36"
---
# Configuring a Privacy Description

If your atomic service is found to obtain sensitive privacy permissions or use restricted permissions, you need to configure a privacy description.

If your atomic service package declares restricted permissions, ensure that the release profile you created requests the permissions. Otherwise, your atomic service will be rejected. If the permissions requested by the release profile are inconsistent with those declared in the package, [request a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) again, sign the package, and [upload it](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-upload-pkg-0000002293811142) again.

1. Sign in to AppGallery Connect and click the One-stop platform for atomic services card below Getting started.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/LzXFL6naRO2iwVkMjwPxrA/en-us_image_0000002532346259.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=288C46D7FE9D4AEEFA5F7BF0CCD9A2B4CEF4360DE83A49E4CC82A6591AEB2B4E)
2. Select the atomic service to be released from the drop-down list in the upper left corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/04AJvSzcRxmMRuC_df9maQ/en-us_image_0000002567485884.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=088016BC18FE49FE6F5633B3022F83F7B80171259FE548183ED6B06069B72157)
3. In the navigation pane on the left, choose **Atomic service release** > **Version information** and select the version to be released.
4. In the Privacy description area, enter information according to the check result.
  - If your package needs to obtain sensitive privacy permissions from users, you must describe the reason for each permission. There is no need to upload a usage scenario video.
    Fill in the **Permission usage reason** column according to the [specifications for the reason field](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#specifications-for-reason), as defined in the **module.json5** file of the package. Skip this step if the value of **Permission usage reason** is automatically retrieved from the content of the **reason** field.
  - If your package needs to obtain restricted permissions, you must describe the reason for each permission. In addition, upload a usage scenario video for each permission.
    - Upload a video in .mov, .mp4, .MOV, or .MP4 format (H.264 encoding), with a maximum size of 500 MB.
    - Fill in the Permission usage reason column according to the specifications for the reason field, as defined in the module.json5 file of the package. Skip this step if the value of Permission usage reason is automatically retrieved from the content of the reason field. The reason for using a permission cannot exceed 500 characters.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/werNrMmhRbCY8kzyHiUcEg/en-us_image_0000002356276346.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=33A7CD0E131CD6A13B90FDFF815F4AEF4A5F662C43C11DDD063D584CA37F9844)
