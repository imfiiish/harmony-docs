---
title: "开发者关怀"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/developer-care
fileName: developer-care
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 开发者模式"
updated: "2026-11-28 01:33:42"
---
# 开发者关怀

从HarmonyOS 6.1开始，支持开发者关怀功能。开发者关怀致力于为您提供安全友好的开发体验，解决您在设备调试过程中因系统安全保护机制而遇到的不便。例如：当您的设备多次出现系统异常重启后，出于安全考虑，系统将关闭并锁定开发者选项。若您的设备出现开发者选项开启失败的情况，可借助“开发者关怀”功能解决您的问题。

#### 运行机制

考虑到您的设备可能处于不同的网络环境，我们提供了在线解锁与离线解锁2种方法，二者最大的区别在于您的设备是否能联网，以及解锁过程中是否需要您的协助。联网情况下，设备将自动上传解锁请求给AGC（AppGallery Connect，华为应用市场），并根据AGC下发的解锁凭据自动解锁设备的开发者选项；未联网情况下，上传解锁请求和下载解锁凭据将需要您的协助，具体如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/2Lu20287StGV9WqPHG0TQg/zh-cn_image_0000002821742593.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5009DD8159599E079C3DD1461C2B24A73AC305F37F99F317B48E2A0FE080BE5D)

#### 使用流程

本章节介绍解除开发者选项锁定的2种方法及其具体操作流程。

**开发者选项在线解锁**

- 使用在线解锁功能，您可以在出现“开发者模式打开失败”弹窗情况时，点击“取消”，打开WiFi或数据流量，设备联网后再次尝试打开开发者选项将触发设备进入自动解锁流程，5分钟内设备可自动解锁，届时再尝试打开开发者选项即可成功。

**开发者选项离线解锁**

- 使用离线解锁功能，您可以在出现“开发者模式打开失败”弹窗情况时，点击“离线解锁设备”，设备将生成离线解锁申请文件 。您将解锁申请文件导出到电脑，并访问AGC网站申请解锁，会拿到AGC网站生成的解锁凭据。最后，您把解锁凭据导入到设备中（与离线解锁申请文件同路径），再次进入“导出成功”弹窗界面，点击“解锁”按钮，即可打开开发者选项。

**图1**解锁操作流程示意图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/opNeZz2oSR2oOZjWzFE9zQ/zh-cn_image_0000002793022646.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6AA30D836B0F1E68ED7C294C49E46CAAA5B69E5FC908FD8C501A0FFA58306ED8)

#### 在线解锁

开启开发者选项失败，且您的设备具备联网条件。

您尝试打开开发者选项，设备弹窗提示“开发者模式打开失败”。

1. 设备联网。
  点击“取消”按钮，打开设备WiFi或数据流量，确保设备可联网。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/gpmME-VCRF2_S305Bsc1JA/zh-cn_image_0000002821822585.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5390BD7D9FA2546BFBA44C2AE80608C9F7607861C7B313D6A0EED9F974B4551)
2. 触发在线解锁。
  您再次尝试打开开发者选项，触发在线自动解锁，在“开发者模式打开失败”弹窗界面点“取消”退出。
3. 解锁成功。
  由于网络和AGC云处理等原因，在线解锁可能存在一些延迟，您可每分钟尝试打开开发者选项，一般设备在触发在线解锁后5分钟内，可自动解锁。

#### 离线解锁

开启开发者选项失败，且您的设备不具备联网条件。

您尝试打开开发者选项，设备弹窗提示“开发者模式打开失败”。

1. 触发离线解锁，导出解锁申请文件到电脑。
  点击“离线解锁设备”按钮，触发离线解锁，在弹窗“导出成功”后，设备会在Download/SecurityGuardAssistant路径生成解锁申请文件panic.json，导出此文件到电脑。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/JSICiXDbTjWps8Yz9JINNA/zh-cn_image_0000002792862678.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4C9FB582D97DE84317A0E7B0D0814F6C076A0E60FE9A967490C12AAD0924913)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/LEHBNKcNS9W-gDz35jj7-Q/zh-cn_image_0000002792862682.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CAC3E1F53029C2C7484CF9252C0ADC641F81DFEC09D56B5D649ED319FECB3DE)
2. 访问AGC网站，申请解锁凭据。
  在电脑端访问AGC网站【开发与服务】->【质量】->【开发者关怀】页面，上传解锁申请文件panic.json，获取解锁凭据文件。
  - AGC网址：AppGallery Connect，登录您的华为开发者账户，进入后选择或者创建一个项目。
    - 登录AGC网站后，选择【开发与服务】页面，如果您之前没有创建过项目，请点击【添加项目】，输入项目名称后点击【完成】。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/-6iOjCTmTRSRH6Blc22tWQ/zh-cn_image_0000002793022644.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=10A849D25AF9BF13AF7A478AE98D1D829AAFB66EE3BF6B6DA171989280BF1D9B)
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/BMVSp4SsSqa0m-6krx8SUg/zh-cn_image_0000002821822593.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=61DC6C9A87E3E940F90F1CB664DC8FB1E069B7E75A198DB2007A4BFC9ADFE09F)
    - 登录AGC网站后，选择【开发与服务】页面，如果您之前创建过项目，选择已存在的项目即可。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/T-d2sD_JRWWnpk1sO4ZFKg/zh-cn_image_0000002821822581.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=752B4BC1BF7E61C8087AAA80DFA49A0FECDD2B66DE1A3D1706971FDAA78C12DB)
    - 在【开发与服务-项目】页面，【质量】栏目下即可看到【开发者关怀】菜单，具体如下图所示。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/dgHRSqtXTcOqIS-7iMUARw/zh-cn_image_0000002821742595.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF62C09020A928CBF61A4F45ED370FDEA7C6A78317B08DEB96185705F0B14584)
  - 进入开发者关怀界面，上传解锁申请文件后，页面会生成1个解锁凭据文件panic.unlock，请下载该文件到电脑，具体如下图所示。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/ZxNS5PfaSIa8auQ5i6QDUg/zh-cn_image_0000002793022650.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCDD8AE7D9CED4EF8AE94324A4F22ED110B5683458B50DD6140F64C29BA4D9D0)
3. 导入解锁凭据到设备并尝试开启开发者选项。
  把解锁凭据导入到设备中（与离线解锁申请文件同路径Download/SecurityGuardAssistant），再次尝试打开开发者选项。
4. 解锁成功。
  您点击“解锁”按钮后，弹出“解锁成功”提示，即可打开开发者选项。

#### 常见问题

#### 在线解锁如果一直失败，如何处理

在线解锁依赖设备的网络环境和AGC云的处理响应，可能存在失败的情况，如果多次尝试在线解锁失败，建议您稍后重试或者使用离线解锁的方式进行处理。
