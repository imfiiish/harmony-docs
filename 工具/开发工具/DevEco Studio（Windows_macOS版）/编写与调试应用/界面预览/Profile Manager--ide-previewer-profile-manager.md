---
title: "Profile Manager"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-previewer-profile-manager
fileName: ide-previewer-profile-manager
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 界面预览"
updated: "2026-11-28 01:33:22"
---
# Profile Manager

由于真机设备型号众多，不同设备型号的屏幕分辨率可能各不相同。因此，在HarmonyOS应用/元服务开发过程中，为了适配多种设备型号，可能需要查看不同设备上的界面显示效果。对此，DevEco Studio的预览器提供了Profile Manager功能，支持开发者自定义预览设备Profile（包含分辨率和语言），从而可以查看HarmonyOS应用/元服务在不同设备上的预览显示效果。当前支持自定义设备分辨率及系统语言。

定义设备后，可以在Previewer右上角，单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/xYTtyi2BQsqnO9Hv62KcdA/zh-cn_image_0000002821742423.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F237D130B91E8076B3CB1BCDBFEF10AE46E6D3964422A6859B168E122C871E9)按钮，打开Profile Manager，切换预览设备。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/yiV4hRXpSueCIsV4ZmwMZA/zh-cn_image_0000002792862514.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=86815932CE14AB1005AAC5EFECB9A82030FB8FAC931EBCC26978DD074DDAD408)

同时，Profile Manager还支持多设备预览功能，具体请参考[查看多端设备预览效果](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-previewer-multi-profile)。

下面以自定义一款Phone设备为例，介绍设备Profile Manager的使用方法。

1. 在预览器界面，打开Profile Manager界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/vD_1NHdXSy2jAHliquJ7oQ/zh-cn_image_0000002792862508.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4DB28BD80B26014B0814DA7241CB238DA67660A28E6C1BAE893E0516C3DB5ED)
2. 在Profile Manager界面，单击**+ New Profile**按钮，添加设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/jtYhl1LZRH2-mH7eRSBmhQ/zh-cn_image_0000002821742419.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=B71B09AF23BEBF7A47EC203003CB0C6F865E20AE285AF0F2447AFC41F7655386)
3. 在**Create Profile**界面，填写新增设备的信息，如**Profile ID**（设备型号）、**Device type**（设备类型）、**Resolution**（分辨率）和**Language and region**（语言和区域）等。其中Device type只能选择module.json5中deviceTypes字段已定义的设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/1iHcbZR2TyW16MZPHKlesQ/zh-cn_image_0000002793022474.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=70AB7A5E2B0350F4D4B5D5B13AD6F00CF1998E8CB62B898A4BC138D894309C59)
4. 设备信息填写完成后，单击**OK**完成创建。
