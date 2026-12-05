---
title: "自定义提示词库（Prompts）配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-prompts
fileName: ide-prompts
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐） > 自定义智能体配置"
updated: "2026-11-28 01:33:29"
---
# 自定义提示词库（Prompts）配置

#### 功能介绍

从DevEco Studio 6.1.0 Beta2开始，CodeGenie支持添加和管理提示词库。如果经常针对不同的文件或代码使用某个提示词向AI提问，可以将提示词添加到常用提示词库中，在需要时通过菜单栏快速触发，从而提高开发效率。

#### 操作步骤

1. 点击页面右侧菜单栏CodeGenie图标完成登录后，可以通过如下两种方式打开Prompts配置界面：
  - 点击界面右上方Settings![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/SA7cUx93QqG-1to1qlXmnQ/zh-cn_image_0000002821743207.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=431CE9069E43AB9EC4C70E3CECD260669B99C5987E6C2B2EFE47629B3743A171)按钮，选择Prompts。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/Ej-B5LRWQfGJoR5-ru8I6Q/zh-cn_image_0000002792863292.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=449E51CFEDFAD159B5AD4C5204F9E4F1B43849ACB9666382B3311FA2476CD559)
  - 在代码编辑区右键唤醒菜单栏，点击CodeGenie > Add New Prompts。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/vfidDmR4RRmBXrrT4GdA7g/zh-cn_image_0000002821823207.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FFB8F43D4763C1DF41D6E6DBC48CDE325E7C896971F7E5421FB514D2AC0A924)
2. 点击**Add Now**进入Prompts配置页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/6nvH_4BBRuSKPO3Jzh8sLQ/zh-cn_image_0000002793023262.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=98714630093905EB7E8179A119D7EC45BCD84A3A38BCB16E909FC3653C9AB377)
3. 填写提示词名称、提示词内容等，点击**Save**进行保存。
  - Title：提示词名称，长度不超过20个字符。
  - Prompt：提示词的具体内容，长度不超过5000个字符。
  - Auto-reference selected code for context：是否自动引用所选代码作为上下文，勾选该选项后，会将选中代码和提示词一并发送给CodeGenie。
  - Auto send prompts to AI：是否自动发送给CodeGenie，不勾选该选项时需手动点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/wGHerGkOS3KcQfXK-vsvgw/zh-cn_image_0000002821743203.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=896043CA4934973E750DBC1D50BEC6750A13C8A0DD818AF5DC982A7DD1871B17)发送。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/QphUzHfHSAKT5gYsf1UY9g/zh-cn_image_0000002821743201.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=182F54851F26C85580E185F8175615E32C311ACF0593E8BDE53077DCCFE903F1)
  将鼠标悬浮在自定义Prompts上，可出现编辑和删除按钮，方便开发者编辑或删除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/5fqsldSDSDmRFYkhjg2H9w/zh-cn_image_0000002792863294.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DE19E5D146D3A18CFF8E1C4874EEEB79572E55631EB4D8FDB4A0F9A6164A4B7)
4. 选中代码片或在编辑区空白位置右键，点击CodeGenie下的提示词（如安全检查），发送提示词后等待AI解析回复。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/-68gEmFKRv-TUd8-EW1DWg/zh-cn_image_0000002821743199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC6DC3BDAE83FF573C0EC125423A99679D31023A017365FCB2EDD86B5FE5CF25)
