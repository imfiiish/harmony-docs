---
title: "布局分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-arkui-inspector
fileName: ide-hmos-arkui-inspector
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试"
updated: "2026-11-28 01:35:53"
---
# 布局分析

开发者可以使用ArkUI 界面检查器，在鸿蒙电脑DevEco Studio上查看应用在真机上的UI显示效果，并通过查看多次操作后的界面状态，快速分析定位UI界面存在的问题。

ArkUI 检查器支持的功能包括：

- 查看设备上应用的UI显示效果。
- 在组件树上选择组件，UI界面自动框选对应组件，属性列表显示当前组件的属性信息。
- 在UI界面点击选择组件，组件树对应组件变化为选中状态，属性列表显示当前组件的属性信息。
- UI组件源码跳转，选中UI组件后点击源码跳转按钮即可跳转至源码位置。
- 查看当前页面上所有组件显示区域。
- 在组件树上选择自定义组件，属性列表显示当前组件配置的状态变量信息以及影响组件。

#### 使用场景

针对界面较复杂的应用：

- 通过组件树查看组件的父子关系，检查是否存在冗余组件。
- 针对应用在真机上运行出现UI界面显示异常，尤其经过多次界面复杂操作后产生的界面错误以及后台逻辑错误，进行问题分析定位。

#### 使用约束

- 已连接设备并运行应用或启动调试。
- 仅支持查看运行在前台的应用。
- 仅支持全屏应用。
- 不支持应用市场上架的发布签名应用。

#### 操作步骤

1. 在DevEco Studio右侧边栏点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/_q0V7YHSR-qQgXYB6XniXg/zh-cn_image_0000002792001126.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=05AB2D2150D3B16DF44D67603CDB5269E1E4E56EDFB0EA59E00C18A98D5190AE)图标展开ArkUI 界面检查器。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/UoFsUtpJQSyVpil3BWyOMg/zh-cn_image_0000002820681085.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=5190C8AF1EE9EAB3ED86C0594AA272DA58A75227CBBD849A4F0D236A4DBC2F38)
2. 在设备应用列表选择要查看的设备和设备上的进程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/B0y12nFiRsK7Bzl9p-ws4g/zh-cn_image_0000002820721089.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=76DE6D8FFC9779C038013973A7E29BFBA7927FE25AF4680803E43AF7935A9265)
3. ArkUI 界面检查器上方区域显示当前设备的UI界面，左下方区域为当前的组件树结构，右下方区域为选中组件的属性信息。
  可以在左下方区域组件树上或在上方UI界面点击选择组件。当设备上UI发生变化时，可点击右上角![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/WXab5J4AQT2YKRXr1X5mvQ/zh-cn_image_0000002792001122.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=62D1AD50D55BFCB2507BF6FE4903670B329036BED82763F14919D8C8ABE85F1D)按钮同步设备上的UI效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/J5WOBjCxQrOlrYY9sXB8SQ/zh-cn_image_0000002792001120.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EEB9852FC198537F439EA78C59DDC1DCF1A4C229E063E0A71495491E965197C)
4. 点击右上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/JH9C0mqFQWyhYBzxMkPSgw/zh-cn_image_0000002791841150.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=9142D75FB12A7BBF53A6C17EB9263916FB691F4B673A65B8C5E799500D7915FB)按钮，可断开与设备的连接。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/Iv_zmrXKQ0iHPgl8aUox8w/zh-cn_image_0000002820721091.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=08132A51D9CD0B27C6F5210DABA9AAC4216C7FC60294FDF9174102770766650D)

#### 显示组件信息

- 点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/ALs8vsmxRYyqsf7uyCpRgg/zh-cn_image_0000002820721087.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=95DAEDCC5178DF564612E8314966AC0294B5015B6A61D99041F97FEC573D7D71)，勾选显示统计数据，可显示组件树组件信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/zmIhCw1uRty5wk6HZ4ZnFA/zh-cn_image_0000002820681079.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=01D847B1A6CE1F183BF5940E24ED81CA2D44EA25693F2A330988D313BC8873C4)
- 点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/0U-ml5lYQ329qeKBV_GQFA/zh-cn_image_0000002820721093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=73B34475FB7AAD290FC3C203D6116CCD197357E472B3F48D7DB17CF49BCAB106)，勾选显示隐藏组件，可显示隐藏的组件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/LQ_3vQzxRdeEbsPiiwss9w/zh-cn_image_0000002791841146.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F57F5FA1B5B1CFCB2039647CD91C02B4C6E88B9EBC0CE6B94084231E3BD07E06)

#### UI组件源码跳转

1. 点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/2hDG5rEHSa-b21x1m_gSGQ/zh-cn_image_0000002791841148.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=791DC9ED149295560F971C06B3E22E6A3219D5E7294EB4FBDD22F1A1A9C445E4)按钮，在菜单中点击Application并选择相应模块，点击右侧编辑![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/TrsPvCfOTr2qS6uWutmeEg/zh-cn_image_0000002792001124.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=15D9145A67FB30E142D18216196C44A19F0FE91E3F9B282E4C18AA65F7692E2E)按钮打开配置界面。在通用中，勾选启用源码行跳转，重新运行工程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/xBSM2l8OQKOSLv9hWUO8Fw/zh-cn_image_0000002820681083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAEA5D58521EFF8A4F2B79D685488288E343D21C30F9127969589286A93E73F0)
2. 在ArkUI 检查器中，选中要进行源码跳转的UI组件。点击右下方的源码跳转，即可跳转到UI组件源码位置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/95TnAbbXQSK-mQw3mZChiQ/zh-cn_image_0000002820721085.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAFA98733425BBB6144011B549C3B04D3D29D9382BA2206AB78A0AC89051DBD6)

#### 显示布局边框

点击组件树上方的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/T4fyvpAzQl-Kebj5fjkAJw/zh-cn_image_0000002820681081.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0BE7270F4CB4E3DCFBE849B392C9C91EFD38A2C96568D2AC9924CC7FA633E3F)按钮，可显示当前页面组件的布局信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/7dfmX79iRj-FZSyvnQmBwQ/zh-cn_image_0000002791841152.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=7327B56252F02CFC6815C00B76A2BDBEE59B1D69A5AA2E238866B9E2EB2F7948)

#### 查看UI组件的状态变量

点击组件，可以查看组件的状态变量，以及状态变量影响的下一层组件

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/LNB5BnpIT1OlaKkWpePtsQ/zh-cn_image_0000002820681087.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1FCC8627B452E90A429125CAF59B32F4244F98F6D653308E5D07E184AD91206)
