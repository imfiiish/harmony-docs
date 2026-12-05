---
title: "Configuring Supported Devices"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-game-devicetype-0000002398650613
fileName: agc-help-release-game-devicetype-0000002398650613
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing a HarmonyOS Game"
updated: "2026-07-16 01:36:21"
---
# Configuring Supported Devices

When releasing your game, you can configure the types of devices to which your game will be distributed. By default, the game will be distributed to the types of devices selected during game creation. You can modify the setting as needed.

You only need to submit your game for release just once, and users can access it across multiple types of devices.

1. Sign in to AppGallery Connect, click Apps and atomic services, and select the game to be released.
2. In the navigation pane on the left, choose Release app > App information.
3. In the Basic information area on the right, configure the devices supported by the game.
  - When distributing your game to the Chinese mainland:
    - The options are Mobile phone, Tablet, PC/2in1, Vision, Smart watch, and Sports watch.
    - If the supported device types include mobile phones, the game can run compatibly on tablets even if the package does not declare tablets. However, if you have declared tablets in your package, select Tablet in Devices supported.
    - After being tested, games designed for mobile phones and tablets will also be released to PCs/2-in-1 devices by default. To provide a better user experience, learn about the differences between PCs/2-in-1 devices and other devices. If you have any questions, please contact Huawei support or customer service.
    - For Vision devices, you can also select Remote control as the input device.
    - Before submitting a game for release, you can still change the supported device types, including adding and deleting device types. However, once the game is released, you can only add but cannot delete device types during the update of the game.
    - Ensure that the device types (enumerated values of deviceTypes in the module.json5 configuration file) declared in your package cover all the supported device types selected in AppGallery Connect.
  - When distributing your game to countries/regions outside the Chinese mainland:
    - Currently, only games running on smart watches and sports watches can be distributed to countries/regions outside the Chinese mainland. Therefore, select Smart watch or Sports watch.
    - Before submitting a game for release, you can still change the supported device types, including adding and deleting device types. However, once the game is released, you can only add but cannot delete device types during the update of the game.
    - Ensure that the device types (enumerated values of deviceTypes in the module.json5 configuration file) declared in your package cover all the supported device types selected in AppGallery Connect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/YWDAynwiTu-0NHINkT9YVA/en-us_image_0000002481506722.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=3301925849A3A812EDF8CDBA68DD5686A0892F2A71BE8F3072F36F3F83F8C761)
