---
title: "等待调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-attach-to-process
fileName: ide-debug-arkts-attach-to-process
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > ArkTS代码调试"
updated: "2026-11-28 01:34:18"
---
# 等待调试

开发者可以通过将某个应用设置为“等待调试模式”，需要调试时拉起应用，即可快速进入调试状态。

- 应用设置为“等待调试模式”后，此时如果启动debug调试，将会取消当前的等待调试模式。
- 设置“等待调试模式”前，需要将应用安装到设备上。

#### 操作步骤

1. 在设备选择框中选择调试的设备，并点击**Run > Attach to Process by Name**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/bDIZcuN1QDiEjgT43R7i2w/zh-cn_image_0000002821743883.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EF21D64353DDF31032E601E05D6FB6CEEBF9D2E4C437E80B89B22A49854B9ED)
2. 选择需要设置为“等待调试模式”的应用（默认为当前工程），选择调试类型，点击**Attach**，即可将该应用设置为“等待调试模式”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/pdWp03ASQka11igoqDImKw/zh-cn_image_0000002821823887.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0E279A191A0D35E7F5FAEF7111C50C69AD5E8153967211656F79FB40D8FEED5)
  此时DevEco Studio底部会显示一个等待进度条，在应用被拉起之前，一直处于等待状态。可通过进度条右侧的取消按钮进行取消。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/zf-zQ-ulSpK74YiA16nwxA/zh-cn_image_0000002792863980.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDDD536C35F7A2914E010BBE59EA33A23BA45A3D47F9A0D2E152689F180263D2)
3. 拉起设备端应用，此时将会进入调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/oq1ku8tfSRKTP5mQA4k5Eg/zh-cn_image_0000002793023942.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E44CBF3424694FE7C2EE403D48FC4DEF65B6346E7B2158B7F76B29BE9AFA1BCE)
