---
title: "使用真机运行元服务"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/run-atomic-service
fileName: run-atomic-service
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 开发第一个元服务"
updated: "2026-11-27 07:14:39"
---
# 使用真机运行元服务

1. 将真机与电脑连接。具体指导及要求，请参见[运行应用/服务](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-run-device)。
2. 选择**File** > **Project Structure...** > **Project** > **SigningConfigs**界面，勾选“**Support HarmonyOS**”和“**Automatically generate signature**”，单击界面提示的“**Sign In**”，使用华为账号登录。等待自动签名完成后，单击“**OK**”即可。
  在自动签名的过程中，会校验APP ID和包名的合法性。如出现报错，请及时修改。访客模式无法使用自动签名功能。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/yBJnlmShQUW4JmsaeRwhSQ/zh-cn_image_0000002714524592.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0C4A9FA4D02BCEEA3A6F5759F86A27DC5D21B0EAD1570FBFAD992ADAB526E6A)
3. 在编辑窗口右上角的工具栏，单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/PH0LgTLxSHW0pjI6rK588A/zh-cn_image_0000002743963531.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=10C6842B185DE48988A0EFBB043D61ADF830E012A167591FDEA755F53434AE5D)按钮运行。效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/FBtj06yMSY6mSQe8eF3NnA/zh-cn_image_0000002714364632.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=317CC0F603242CB635E986B69126BBDB7F94E1AA498A96844DCEB1A3182D8650)
4. 将元服务的卡片添加到桌面，以便访问元服务。
  - 在桌面上双指捏合，进入桌面的编辑模式。
  - 点击底部的“服务卡片”。
  - 在卡片添加页面，选择要添加到桌面的卡片，点击“添加到桌面”，完成卡片添加。
  完成卡片添加后，可以在真机上测试元服务卡片的动效，也可点击卡片空白区域测试拉起元服务页面的功能。
5. 拉起元服务页面进行测试。
  可以使用[Ability助手](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/aa-tool)拉起元服务页面。
  ```
  hdc shell aa start -a EntryAbility -b 元服务包名
  ```

恭喜您已经完成了第一个HarmonyOS元服务，快来探索更多的HarmonyOS功能吧。
