---
title: "Configuring Supported Devices"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-devicetype-0000002271592112
fileName: agc-help-release-app-devicetype-0000002271592112
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing a HarmonyOS App"
updated: "2025-11-05 09:46:22"
---
# Configuring Supported Devices

When releasing your app, you can configure the types of devices to which your app will be distributed. By default, the app will be distributed to the types of devices selected during app creation. You can modify the setting as needed. You only need to submit your app for release just once, and users can access it across multiple types of devices.

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Select the app to be released.
3. In the navigation pane on the left, choose Release app > App information.
4. In the Basic information area, configure the supported devices.
  - When distributing your app to the Chinese mainland:
    - The options are Mobile phone, Tablet, PC/2in1, Vision, Smart watch, and Sports watch.
    - If the supported device types include mobile phones, the app can run compatibly on HarmonyOS NEXT tablets even if the package does not declare tablets. However, if you have declared tablets in your package, select Tablet in Devices supported.
    - After being tested, apps designed for mobile phones and tablets will be released to PCs/2-in-1 devices by default. To provide a better user experience, learn about the differences between PCs/2-in-1 devices and other devices. If you have any questions, please contact Huawei support or customer service.
    - For Vision devices, you can also select Remote control as the input device.
    - Before submitting an app for release, you can still change the supported device types, including adding and deleting device types. However, once the app is released, you can only add but cannot delete device types during the update of the app.
    - Ensure that the device types (enumerated values of deviceTypes in the module.json5 configuration file) declared in your package cover all the supported device types selected in AppGallery Connect.
  - When distributing your app to countries/regions outside the Chinese mainland:
    - Currently, only apps running on smart watches and sports watches can be distributed to countries/regions outside the Chinese mainland. Therefore, select Smart watch or Sports watch.
    - Before submitting an app for release, you can still change the supported device types, including adding and deleting device types. However, once the app is released, you can only add but cannot delete device types during the update of the app.
    - Ensure that the device types (enumerated values of deviceTypes in the module.json5 configuration file) declared in your package cover all the supported device types selected in AppGallery Connect.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174622.95440396199326167465634325402601:50001231000000:2800:63D31F6D9050162F0D6619AB8957D1F1516BE11751AA88E2FDE412F43B06F15D.png)
