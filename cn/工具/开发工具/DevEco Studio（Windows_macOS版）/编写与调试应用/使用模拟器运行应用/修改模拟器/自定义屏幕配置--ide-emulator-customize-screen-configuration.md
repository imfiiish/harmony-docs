---
title: "自定义屏幕配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-customize-screen-configuration
fileName: ide-emulator-customize-screen-configuration
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 使用模拟器运行应用 > 修改模拟器"
updated: "2026-11-28 01:33:35"
---
# 自定义屏幕配置

从DevEco Studio 6.0.0 Beta1版本开始，模拟器支持自定义屏幕配置，支持在创建新的模拟器时自定义，具体请参考[创建模拟器](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-create)，或者对已创建的模拟器进行修改，具体参考以下步骤。

#### 使用约束

- Phone类型的模拟器支持自定义屏幕配置。
- 从DevEco Studio 6.0.1 Beta1版本开始，新增Foldable、Tablet和2in1类型的模拟器支持自定义屏幕配置。
- 从26.0.0版本开始，新增Car类型的模拟器支持自定义屏幕配置。

#### 操作步骤

1. 在模拟器关闭状态下，点击模拟器的修改按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/Q2ixp24kTf-fe9jYLny7KA/zh-cn_image_0000002821821977.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=61E6E54C085B20EC3E131ADDBB30078A5467C1E9D20ACBBD9445F2971660D84E)，进入Virtual Device Configure界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/U6yH1KBNRp2lcSXnrt3ySA/zh-cn_image_0000002793022026.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A928CE142ED64E6A6AE2AA1B6CC15A82C690BD60581938AF76097347665E6B9E)
2. 点击Customize按钮，可以自定义设备的屏幕尺寸、分辨率和DPI配置，取值范围参考界面提示。
  - Screen size：屏幕的对角线长度，单位为inch。
  - Resolution：分辨率，宽度和高度，单位为px。
  - DPI：像素密度，DPI 越高，UI组件占用的像素点越多，从而提供更精细的显示效果。
  确认所有参数后，点击**Finish**完成修改，并保存为新的预置配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/JwqP33rGTJKRVAroSPKOyw/zh-cn_image_0000002821741983.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7980D8AE09B9F5DE655A000C5A070E4E9B289DFA06C87A479772A0127E82318)
