---
title: "出行导航类"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/travel-and-navigation-0000001957391017
fileName: travel-and-navigation-0000001957391017
lang: cn
section: "设计 > 应用设计 > 应用设计最佳实践"
updated: "2026-06-22 09:09:56"
---
# 出行导航类

|  |
| --- |
| 出行导航类场景通常包含查询地点信息，路线建议，导航，打车等核心功能，用户可以通过悬浮面板体验到面板与底层地图间的交互，围绕此核心场景，此类应用有如下特点： 手机使用底部半模态面板，其他设备上使用侧边半模态面板面板支持多档位高度滑动调节面板默认高度，需要依据屏幕尺寸的不同而有所区分，充分发挥屏幕尺寸优势折叠屏&平板上侧边的半模态面板支持用户自行拖拽至左侧或右侧位置建议折叠屏和平板等宽屏设备上，Tab 放置在半模态面板内 |
|  |

#### 首页

1. 直板机上使用底板的半模态面板。在折叠屏、平板等宽屏设备上，使用侧边的半模态面板而非全屏拉伸的底板面板，减少面板对地图的遮挡。
2. 面板默认高度，依据屏幕尺寸的不同而有所区分：手机和折叠屏设备使用「中」高度的面板高度，减少对地图的遮挡。宽屏端设备因为屏幕空间足够，面板默认以最高高度展示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/za-nOdYPSrCQNSdllEWU6w/zh-cn_image_0000002364803197.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4AD74D084E12BC5B8A3E2CACABDDA84C0B6D28ADA177DAD1ABE21C34B6F0D54)

半模态面板的开发指南，请参阅 [API 参考 (bindsheet)。](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition)

#### 面板支持多档位高度滑动调节

面板默认以「中」高度展示，露出快捷功能和常用地点，方便用户快捷操作；面板下拉可收起，仅保留露出搜索，释放更多的屏幕空间给地图；面板上滑可以进入最大高度档位，可为展示更多内容信息；点击地图可以完全隐藏/显示面板。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/8rthbSViTMmpjukqEtYZJg/zh-cn_image_0000002330924722.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=28F7DE1B4785B29940E032E747089BA60F3EFD40551A2AD19FA73F16DA8BE2EF)

**面板高度：低**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/J872hH4eRc25l_xGNLFKBw/zh-cn_image_0000002364843109.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=648F667E9381EA0E0B8030E417FC91F03DA436F6A24DB60D759884A65FE0C2DD)

**面板高度：中**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/0avj7go0Q6WetmitbXp7jg/zh-cn_image_0000002330924766.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=5687874DD6760FF3E434EC0649E4DF73D147B390277744EBD48A2A7B2874B671)

**面板高度：高**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/kRecnssWRBCgb-GwKlZC8w/zh-cn_image_0000002330924818.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8DACF855F9F93F0572A0F70112401FDE9A305A1DA61998020FE21A72A32CC74)

**面板隐藏**

面板隐藏时，可以达到沉浸式浏览地图的体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/XJMlQeKXQbe1fGyuFXDImA/zh-cn_image_0000002330764910.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=00943AF22A10CFF42A870C73ADA6436EE9DAF638D174E9A61B3A7982AC2F825B)

**多档位高度滑动调节面板高度**

点击地图空白处可以隐藏面板，再次点击可以显示面板。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/qwYo-GlATECC2nw2CNOn5g/zh-cn_image_0000002330764982.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4F5D1DA55DE04FE58DDBACE493E62C5A0B1010BCE529F0397D2A8BE03E5563D)

#### 创新布局

考虑到用户体验，以及左利手/右利手不同的操作习惯，面板在折叠屏和平板设备上可以拖动至屏幕右侧。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/AxLbI06hSCiTusCHg6S8qw/zh-cn_image_0000002364803249.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=193D220D25CDF7FCD7615FFECDD7207DA3C6C46639FE348DDCC9B12164635103)

**侧边面板可拖动**

在折叠屏和平板设备上，半模态面板默认固定在屏幕左侧，可通过面板上方 bar 来拖动至屏幕右侧。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/p4tos8d5TBmKqXsib-7-TA/zh-cn_image_0000002330924782.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=12D6B6B92B4E497330A9155BF3184EB618B2B03E202780F642F2DA275C5A0E43)

#### 地点详情信息

**范式一**

地图选点后，多端设备地点详情在原有面板上覆盖展示 (以确保足够的运营类商业露出)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/kn8LCeHOTKGpgOaRZiCUQw/zh-cn_image_0000002330924798.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE21B1991DA2D63F8F4E18240A121F5A806D78DFF4C4FEBFAC760B7FD049B15A)

**范式二**

地图选点后，手机和折叠屏设备上无变化，平板和电脑设备上地点详情在位置点附近以 Popover 形式展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/p2SiLsCSSx-LGHoHorOE-A/zh-cn_image_0000002330764954.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=54B6D00F8E35228F0F16EEAB4F4457696F3162A0D1FB5CF8E5571557D177F45A)

**上滑查看更多地点信息**

在手机和折叠屏上滑面板可查看更多地点详情信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/WUMCpdIuTkq8u_biqpycvw/zh-cn_image_0000002330764918.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE9C3630507870A56DDAEFAB386EC854B479BC0B811C0895CF2366A572A5E04A)

在平板上 Popover 区域内上滑查看更多内容，在电脑上 Popover 区域内使用鼠标滚轮滑动查看更多内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/qWTgWNfyS5SniHIlrP7a2g/zh-cn_image_0000002330764898.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=020BD8158250BF000CD5793DDD3068511D7B6F98E4ED13696E87E18E5EF6EB2F)

#### 搜索

搜索场景是地图类应用核心功能之一，点击搜索可以拉起面板，以面板最大高度显示，搜索结果以列表结构显示。建议在手机和折叠屏上，搜索框限制在面板内。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/5WqZFEfwRt28AyNkhEDZ_w/zh-cn_image_0000002330764886.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4A2F43040CF53A13BF36370EF38A63FBBE5894D0BEA94156FB3B2ADF8A59CE8)

#### 下滑面板地图与面板范式一

在手机和折叠屏设备上，下滑面板可以直接以卡片形式展示结果选点详情；在平板和电脑设备上，搜索列表和 Popover 同时展示，充分利用屏幕尺寸优势，方便查看地点信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/yG6HrI2oRAmppaD8YuR0Jw/zh-cn_image_0000002330764914.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=E66B4CFFCEA18BDDA1BC8CA5BAD8F2974046D4A0413E7AF9617A38DA09502A58)

#### 范式二

在手机和折叠屏设备上，搜索结果面板下滑，仍显示结果列表与地图多点定位；在平板和电脑设备上，搜索列表和 Popover 同时展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/mWxoIFVbQhyQ1MdNyBAcGQ/zh-cn_image_0000002330764902.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=614EEE42719F1D30C687C7736057BF41EADE9D8A25EFCF24594644557E838CBB)

#### 路线

在多设备上，点击面板内的起点/终点输入框可以拉起面板，以面板最大高度显示，搜索结果以列表结构显示。建议在手机和折叠屏上，输入框限制在面板内。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/LfATs40wSBa4c6AJ4rKqTw/zh-cn_image_0000002330764974.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BDD41D45B68858E59C7E5CBCCBD65FBAACF51F6068A451523F4736E85EB7480)

#### 路线建议

在手机、折叠屏和平板设备上，路线搜索结果默认以面板中高度显示，同时展示面板内的路线建议和地图中的路线展示，可以达到更好的使用体验；在电脑设备上，路线结果使用列表结构。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/qdcE58lRQZmIjW7JTM2ltg/zh-cn_image_0000002330924770.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=4694B85A594F61D6F15E360A881834691172361FCB522C2DA54EFE50A41FBC64)

**自适应布局**

在折叠屏和平板设备上，面板内的路线结果使用小卡片样式显示，在上滑至最大高度后，路线推荐方案布局自适应变化，可以提升在大屏设备上的使用体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/9QGDw8XYTZ2eGiFcmU_WoQ/zh-cn_image_0000002330764906.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=A838DEA930242E783E504B3C30A7BCAEA53D16DE3B4DBD177FC54E08655D233A)

#### 导航

导航功能作为出行导航的核心场景之一，建议多端设备上统一设计方案。在手机设备上，顶部背景面板与底部半模态面板使用沉浸式的设计，与设备边框不留间距；在折叠屏和平板设备上，沿用悬浮面板的设计，部分内容在大屏上通过自适应布局带来更好使用体验；在电脑设备上，无导航功能，可以通过点击路线结果，展示具体的出行方案。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/skTFPZXQQaeNuuOEXv_ooA/zh-cn_image_0000002330764938.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=11FEA75E469E4D00B34AB8FB3221BDCA2C75CF53F9D0A4A76245ED2720AE687F)

#### 打车

打车功能在出行导航场景中经常用到，因此在面板首页有固定的打车入口。进入打车页面时，多端设备上面板高度默认中档位高度显示，展示打车目的地搜索框和常用功能区域，地图上显示打车起点定位。在手机上，同时展示半模态面板和地图选点；在大屏设备上，露出更多地图，提升使用体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/QqHTlUUPTTuLmcqZgFydsQ/zh-cn_image_0000002364803233.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=01CB60E320B7D56482F1029C611842160266B96E2A39340F97CAE03AA8BF11D4)

**选择车型**

选择起点和终点后，进入车型选择列表，在多端设备上，车型列表在半模态面板上展示，打车路线在地图上展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/rOw03ZB0SyqCq4J4Ru2hGg/zh-cn_image_0000002364843097.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=882841B5068F78809304EBF9A6846ED7A1E90B9FD04FF57C50880A145CEC0324)

**便捷打车**

另一种打车方式通常是在搜索地点结果后，在推荐路线页面，侧边面板上横向选择出行方式为打车，可直接打车。在多设备上，侧边面板的内容一致，在大屏设备上有更大的地图体验效果更好。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/_d4pYxgxRYiicPiMoLJAfg/zh-cn_image_0000002364843029.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=C12023F3065B15F493085714677DF8987B258FA419C6A369DA37634362380B48)

#### 实况窗

实况通知是一种帮助用户聚焦进行中任务、方便快速查看和即时处理的消息提醒，包含胶囊态、卡片态。在地图导航场景中，导航和打车时都可在实况通知中展示重要信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/qAXVaphfRjmGVuKDXWeLDQ/zh-cn_image_0000002330924802.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=783D1E948B5278D62C077801C1B179DBE2CBE4A9AF65DF68C48B0FB1FD9CF81E)

#### 多种状态

1. 同一个事件活动在不同场景下仅出现一个形态，如当前事件所承载的落地页在前台，则当前无胶囊；如当前为通知中心/锁屏，则不显示胶囊。
2. 通知中心的实况通知卡片会默认显示在顶部，避免滥用对用户造成打扰。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/MhiyVPVWSuiXJh6RFklc9w/zh-cn_image_0000002330764894.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=C63175FA2927C273E95FC2BF634419B56463D5C20285AE1530D9B39325DE136E)

实况窗的开发指南，请参阅 [Live View Kit。](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/live-view-kit-guide)

#### 服务卡片

1. 在地图导航场景中，将此类应用的重要信息或操作指令以卡片的形式展示在桌面，通过点击可以直达对应的功能界面，从而直达服务，减少体验层级。
2. 用户在桌面服务长按卡片即可发现编辑选项，点击后进入编辑界面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/su0dRSM8SG-9XbjmRPrD2A/zh-cn_image_0000002364803161.png?HW-CC-KV=V1&HW-CC-Date=20261205T121137Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D030E7848A66B60915D515D5A7F54C8C9AD85103F5EC5635DEEA8FE2D226268)
