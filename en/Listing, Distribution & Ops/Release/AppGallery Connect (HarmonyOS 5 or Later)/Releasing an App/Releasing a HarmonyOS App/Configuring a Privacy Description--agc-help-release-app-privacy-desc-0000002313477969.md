---
title: "Configuring a Privacy Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-privacy-desc-0000002313477969
fileName: agc-help-release-app-privacy-desc-0000002313477969
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing a HarmonyOS App"
updated: "2025-11-05 07:11:11"
---
# Configuring a Privacy Description

If your app is found to obtain sensitive privacy permissions or use restricted permissions, you need to configure a privacy description.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105151110.96945307310089802477160159628589:50001231000000:2800:D8FED07AC19B40DFC51D5914987853948A96AA73C38C57B54A7781A44C0CE0FA.png)

If your package declares restricted permissions, ensure that the release profile you created requests the permissions. Otherwise, your app will be rejected. If the permissions requested by the release profile are inconsistent with those declared in the package, [request a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) again, sign the package, and [upload it](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-upload-pkg-0000002277983368) again.

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Select the app to be released.
3. In the navigation pane on the left, choose Release app > Version information and select the version to be released.
4. In the Privacy description area, enter information according to the check result.
  - If your package needs to obtain sensitive privacy permissions from users, you must describe the reason for each permission. There is no need to upload a usage scenario video.
    Fill in the **Permission usage reason** column according to the [specifications for the reason field](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#specifications-for-reason) defined in the **module.json5** file of the package. Skip this step if the value of **Permission usage reason** is automatically retrieved from the content of the **reason** field.
  - If your package needs to obtain restricted permissions, you must describe the reason for each permission. In addition, upload a usage scenario video for each permission.
    - Upload a video in .mov, .mp4, .MOV, or .MP4 format (H.264 encoding), with a maximum size of 500 MB.
    - Fill in the Permission usage reason column according to the specifications for the reason field defined in the module.json5 file of the package. Skip this step if the value of Permission usage reason is automatically retrieved from the content of the reason field.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105151111.28381212259707330552745950172388:50001231000000:2800:F7040DD24A760FF363A6D6DAEBF9D7A4A3110E6330E1349A8523712A2AA5F073.png)
