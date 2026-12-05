---
title: "智慧多窗简介"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/multi-window-intro
fileName: multi-window-intro
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > 窗口管理 > 窗口模式 > 智慧多窗应用开发指导"
updated: "2026-11-30 07:12:08"
---
# 智慧多窗简介

智慧多窗是一种多任务处理解决方案，它允许用户在同一时间、同一屏幕上以悬浮窗、分屏或全景多窗的方式同时运行多个应用窗口。在智慧多窗的显示模式下，用户可以根据自己的需求，合理安排应用窗口的位置和大小。

#### 悬浮窗

悬浮窗是一种在设备屏幕上悬浮的非全屏应用窗口。一般用于在已有全屏任务运行的基础上，临时处理另一个任务，或短时间多任务并行使用。如浏览网页的同时回复消息。

针对手机，一个屏幕内最多支持显示一个悬浮窗；在折叠屏手机展开态、平板类设备上，一个屏幕内最多支持显示两个悬浮窗。在超出悬浮窗显示最大个数限制时，打开新的悬浮窗会替换未操作时长最久的悬浮窗。

#### 悬浮窗的类型

**悬浮窗的常见类型主要分为如下两种：**

- 竖向悬浮窗：一般用于新闻资讯、社交以及购物类应用等场景。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/apxYdu4ETXGovsw0K5Z-kw/zh-cn_image_0000002826631671.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FA9C15E3EA5FD349BE4C21180DC422D35098747AB6DCB8141E120D56F991762)
- 横向悬浮窗：主要用于横向游戏和视频全屏播放的场景。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/5SztLavAQaK5F5oYorPbHg/zh-cn_image_0000002826511731.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C9AFF8A3E3D103875BCD452EFEC157CA97308C4440D843D85BEA9EFE30F776E)

#### 悬浮窗的触发及恢复方式

**悬浮窗的触发方式有以下几种：**

- 手势触发：应用全屏时从屏幕底部向上滑至右上方热区，松手后可开启悬浮窗模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/Hq8d_5eESL2F60k32745Jw/zh-cn_image_0000002798151732.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDD07CB40EE9F586C672BCF0E5DB357BD0F3385585A5B8B8496E3DD456B6BFFF)
- 通知消息下拉触发：在系统接收到通知消息未收起时，可直接下拉此通知消息开启悬浮窗模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/6icOIg5_T-uVMBbPUtps-Q/zh-cn_image_0000002797991802.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=636CDAB64E4BB0C61A63ED50306960D8DCEA2E2548ABB91937538DED6F0F2AA9)
- 侧边Dock触发：侧滑调出侧边Dock栏，点击Dock上的应用，支持悬浮窗的应用以悬浮窗模式开启。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/NLFwA6gRQM60BFkiu7a4EA/zh-cn_image_0000002826631673.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=001E5DA392031EBD75A3B88B408B9555DD3B152712E369C49DD33FE0D9913FDC)
- 分屏切换悬浮窗，支持以下两种方式：
  - 分屏时，按住分屏应用顶部横条，拖拽到相应的热区，应用从分屏切换到悬浮窗模式。
  - 分屏时，点击顶部横条显示菜单，点击切换悬浮窗。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/GATsE3kDQ82qKHRc5dtwQA/zh-cn_image_0000002826511733.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD6A2930271402274E4D864778E55229F55585A4BDCD058CEB548A7B517F9415)

**悬浮窗的恢复方式主要有以下两种：**

- 多任务中心中恢复：对于已开启悬浮窗模式的应用，在进入多任务中心时，悬浮窗应用同全屏应用一起显示在多任务中心，用户选择点击悬浮窗应用卡片时可恢复悬浮窗模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/hplQ5IgDQvWUxfrARE_tAw/zh-cn_image_0000002798151734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=F03A4B1FB580A87655AC110605AD5E4337194568EC27370BA3A4A81AE44B093B)
- 侧边条恢复：对于已开启悬浮窗模式的应用，其最小化后会暂存在屏幕上的侧边条中，点击或者长按侧边条可展开任务选择界面，选择点击侧边条中悬浮窗应用卡片时可恢复悬浮窗模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/UUEEJ8X_QvifT3ez_67viw/zh-cn_image_0000002797991804.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A9753DE189B6B12518C40F044B0A832AE98316651F6D8FDBCE18003D4EA7E19)

#### 适配注意事项

- 针对在Tablet设备上运行的PC应用，不支持悬浮窗。
  当应用[module.json5配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)中的设备类型[deviceTypes标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#devicetypes标签)包含"2in1"且不包含"phone"时，系统判定其为PC应用。
- 在智慧多窗的显示模式下，窗口尺寸由系统决定，不受[WindowLimits](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-i#windowlimits11)约束。

#### 分屏

分屏一般用于两个应用长时间并行使用的场景。例如：边看购物攻略边浏览商品；边看视频边玩游戏；看学习类视频的同时做笔记等。

#### 分屏的触发方式

- 分屏通过手势触发：应用全屏时，从屏幕底部向上滑至左上方热区，进入待分屏状态，点击桌面另一个支持分屏的应用图标或卡片，可形成分屏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/lklr8-SEQyec_0rseQgLKQ/zh-cn_image_0000002826631675.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBB50ED4E855571CC1D8E8BD92E29E61BC5331EB6BFBFC852463E8482DD738CA)
- 应用自主启动分屏：除了通过手势触发分屏之外，应用可以自主选择启动分屏，具体步骤可见[应用内分屏](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/multi-window-support#应用内分屏)。
- 侧边Dock栏触发：长按Dock栏中的应用图标并拖出，和前台支持分屏的全屏应用形成分屏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/TftWQxu_RTqyTXWZ2k5Fzg/zh-cn_image_0000002826511735.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4E4190E6BD2316C18A1CA815CE15D34E6E23CC2D72D3A47AAEFF5CF4235E54E)
- 悬浮窗切分屏：按住悬浮窗顶部横条，拖到相应热区，悬浮窗和前台全屏应用形成分屏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/oJUEiLi7Rcawdt0dkP5UcQ/zh-cn_image_0000002798151736.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=32752DD433C72F777169D234843611D0E462C8451BBE5478EC161A49BE0021A6)

#### 适配注意事项

- 在智慧多窗的显示模式下，窗口尺寸由系统决定，不受WindowLimits约束。

#### 全景多窗

从HarmonyOS 5.0.1开始，折叠机、部分Tablet设备支持全景多窗。

全景多窗旨在帮助用户在折叠机设备展开态时高效处理多个任务。通过全景多窗，用户可以突破物理屏幕的围墙，实现在同一屏幕上同时运行多个应用，并在这些应用之间快速切换。

全景多窗在折叠机设备上最多可支持三个窗口同时运行（部分Tablet设备最多可支持四个窗口）。

#### 全景多窗的样式

目前全景多窗在双折叠设备上支持小窗口与大窗口两个档位显示，在三折叠与Tablet设备上支持小窗口、中窗口、大窗口三个档位显示，且窗口的档位与位置支持调节。

- 双折叠设备全景多窗窗口档位及窗口宽高比：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/fWPNFGi8QzajIBZ_6vG7uw/zh-cn_image_0000002797991806.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC627209634C2AFC3F844C7DBA0EC42C7F237551E38217FFD90DE3512255FE10)
- 三折叠与Tablet设备全景多窗窗口档位及窗口宽高比：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/CxmCbYpMQfGdm58KG4lR-g/zh-cn_image_0000002826631677.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E8BA7D3776BCE0D440528619F1E76193FD061824E2734AF49DF14B725EB3DFA)
- 窗口状态分为平铺和侧身两种状态：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/6K-yahRfRryYhbQ1XmGewA/zh-cn_image_0000002826511737.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F921867652501A9FC6F8C86BB49A87FCE682E5822DDF6EB16998AA9667E1610)

#### 全景多窗的进入方式

- 全景多窗通过手势触发：
  应用全屏时，从屏幕底部向上滑至上方中间热区，点击桌面另一个支持全景多窗的应用图标或卡片，可形成全景多窗。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/hhhNiBymRRaFlqPE5oKoOw/zh-cn_image_0000002798151738.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB316B9D4A5C64F838E1E3AAB50C72464E8211EA28B3660B265190EF7D2DA178)
  应用分屏时，从屏幕底部向上滑至上方中间热区，点击桌面另一个支持全景多窗的应用图标或卡片，可形成全景多窗。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/RII-YgtyQh2UVj8HyvZsbw/zh-cn_image_0000002797991808.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=F44491C4B59590F5D9FF2A195D25EC8DCC22EBDAB891D4C1B958AFB0B6561C46)
  应用分屏时，从屏幕底部向上滑至左上方热区，点击桌面另一个支持全景多窗的应用图标或卡片，可形成三小窗全景多窗。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/ChzWwvhHSq2VBxjABc1pNA/zh-cn_image_0000002826631679.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=4384CF4315C97C97B52845A4EE5727EE1E9453989B48A5FB75B765D94D2B6974)
- 全景多窗通过顶部横条触发：
  应用全屏时，点击全屏应用顶部横条，选择“全景多窗”，点击桌面另一个支持全景多窗的应用图标或卡片，可形成全景多窗。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/3_19JMMoRYGJOdOYW1OlVg/zh-cn_image_0000002826511739.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=87E2ACBC44CF561607F3605DC04FED6B053D16D51BC40A9501A15C97424A1716)
  应用分屏时，点击分屏应用顶部横条，选择“增加窗口”，点击桌面另一个支持全景多窗的应用图标或卡片，可形成全景多窗。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/8rgWGJ5dSIqrDYG3ZaaviA/zh-cn_image_0000002798151740.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=D19708D0452EA330F1D0062A9C234F02EC5BB7C139E89F0054F95957BE5157BD)
- 全景多窗通过分屏拖拽触发：应用分屏时，调节分屏比例到相应热区，进入全景多窗。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/lMcRHtGwSLuTo71bGub5Rg/zh-cn_image_0000002797991810.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=736E0BD4D09BA5D5AB878A8D5A5EAC866A456BCDF7C6CBAFB5D84E0DCB793FD6)

#### 适配注意事项

- 全景多窗侧身窗口为不可见窗口，可以通过监听on('windowVisibilityChange')感知应用是否处于侧身。
- 在智慧多窗的显示模式下，窗口尺寸由系统决定，不受WindowLimits约束。
- 在Tablet设备上，全景多窗不支持模拟器。
