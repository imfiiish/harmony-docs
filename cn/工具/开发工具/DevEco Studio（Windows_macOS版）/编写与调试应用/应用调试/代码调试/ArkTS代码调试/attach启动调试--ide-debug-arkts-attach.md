---
title: "attach启动调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-attach
fileName: ide-debug-arkts-attach
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > ArkTS代码调试"
updated: "2026-11-28 01:34:15"
---
# attach启动调试

开发者也可以通过将调试程序attach到已运行的应用进行调试。

Attach Debugger和Debug的区别在于，Attach Debugger to Process可以先运行应用/元服务，然后再启动调试，或者直接启动设备上已安装的应用/元服务进行调试；而Debug是直接运行应用/元服务后立即启动调试。

#### 前提条件

当前设备上被attach的应用代码和本地代码一致，且已提前构建生成必要的sourceMap文件。

#### 使用约束

attach不支持的场景：

- 本地无源码。
- bundleName不匹配，将出现提示“The selected process does not match the bundlename of the current project!”，但不阻塞调试过程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/iJHuFJLlRn2d_IJOrUnsOw/zh-cn_image_0000002821823431.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C9DB1E0B863E738111ABA86391108C706523E3C1B7CACB43366E1FE118742FE)

#### 操作步骤

1. 在工具栏中，选择调试的设备，并单击**Attach Debugger to Process**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/zHTghaUEQCyPIsKSAytrhg/zh-cn_image_0000002793023490.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F698D1E6AAE7496F92446199E72EA1D9039C2B9ADC9E5C7F88144C139B41D51)启动调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/MA_13LpGR8qDX1H8WfwI1A/zh-cn_image_0000002792863520.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=089AFB4F36C90C272421C4FE16DB56DCB0F62EA854A0176D72A9A4F2018C6643)
2. 选择要调试的应用进程，若应用bundleName与当前工程不一致，则需勾选Show all processes。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/D0nbCXuzShiDo4K-iN8nKQ/zh-cn_image_0000002821823437.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=921D690E327B7A07EFB8EFB211FCF5412623F6BF8BF322DFC538C6B53769C8C4)
  正常情况下，attach调试仅支持debug签名的应用，从DevEco Studio 6.0.2 Beta1版本开始，PC/2in1上的应用，如果使用了release签名并且配置了ohos.permission.kernel.ALLOW_DEBUG权限，也支持被attach调试。
3. 选择需要使用的调试配置，或者使用默认配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/75-zPYhnQ5a-to8lRUwTBg/zh-cn_image_0000002821743419.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=14B8D7964A287AF80235329A39AD86DA5ECC2FC68047F0FCAFC4ED2208520267)
4. 选择需要调试的Debug type，若选择已创建的Run/Debug configuration进行attach调试，此时Debug type不可改变，只可在Run/Debug configuration界面修改。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/8wZcBg6DTUCO_EzgMDH3xQ/zh-cn_image_0000002793023476.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=19CF798AF4EC7C4F806934AEEBADD38BC16A8AA6713860996AA17A3F63C49BFD)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/Aw4pFx8iRrys7_5Q2zz99g/zh-cn_image_0000002821743421.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3853A7F267BC317F1A3DFCBACC82C0BA4B77E60F0572F82F40722DD2A7C8D3B5)
5. 点击**OK**开始attach调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/IpZl-_NgQCy4UPrQ_10AmA/zh-cn_image_0000002821823429.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C020FF9151F20A23BAE32E682793EF619ABD688FF057DA49454FE1184D89CFF)
