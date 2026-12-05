---
title: "Configuring Supported Devices"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-devicetype-0000002293811138
fileName: agc-help-release-atomic-devicetype-0000002293811138
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing an Atomic Service"
updated: "2026-06-01 04:04:33"
---
# Configuring Supported Devices

When releasing your atomic service, you can configure the types of devices to which your atomic service will be distributed. By default, the atomic service will be distributed to the types of devices selected when you create the atomic service. You can modify the setting as needed. You only need to submit your atomic service for release just once, and users can access it across multiple types of devices.

1. Sign in to AppGallery Connect and click the One-stop platform for atomic services card below Getting started.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/UlmnsQICTLm9O45eIGjseg/en-us_image_0000002532346259.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=54AE5428F383629BDA9408257CE64CF967436CEB3B933BBF1ED6D2A4078F08D7)
2. Select the atomic service to be released from the drop-down list in the upper left corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/JEoXid09RpaHGM1wCWxuBA/en-us_image_0000002567485884.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E1FB1159E0423BD8A614754721A735945A10B5CBDFEA1EBE95DE1F0ADC42EFA)
3. In the navigation pane on the left, choose **Atomic service release** > **App information**.
4. In the Basic information area, select the supported device types based on the device types declared in your package (that is, the enumerated values of deviceTypes in the module.json5 configuration file). Ensure that the device types declared in your package cover all the supported device types selected here.
  - Before submitting an atomic service for release, you can still change the supported device types, including adding and deleting device types. However, once the atomic service is released, you can only add but cannot delete device types during the update of the atomic service.
  - If the supported device types include mobile phones, the atomic service can run compatibly on HarmonyOS NEXT tablets even if the package does not declare tablets. However, if you have declared tablets in your package, select Tablet in Devices supported.
  - After being tested, atomic services designed for mobile phones and tablets will also be released to PCs/2-in-1 devices by default. To provide a better user experience, learn about the differences between PCs/2-in-1 devices and other devices. If you have any questions, please contact Huawei support or customer service.
  - For Vision devices, you can also select Remote control as the input device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/YzNMZPnESeS141w5rm4lZw/en-us_image_0000002504364365.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E86C47406F083A1E57A8739B5B29E39E812FE08D8DA884F657EAE3409CCE054)
