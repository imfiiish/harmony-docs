---
title: "组件布局场景"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-component-layout
fileName: bpta-multi-device-component-layout
lang: cn
section: "最佳实践 > 多设备开发 > 一次开发，多端部署 > 多设备界面开发 > 界面布局响应式变化"
updated: "2026-11-30 07:59:49"
---
# 组件布局场景

#### 概述

HarmonyOS的ArkUI框架基于声明式UI范式，提供了一套响应式组件体系。该体系通过断点机制与组件的属性绑定对应关系，使开发者能够为不同窗口尺寸区间预定义差异化的布局参数（如columns/span）和样式表现（如字体大小/边距）。当检测到窗口尺寸跨越断点时，触发组件实例的布局重计算和样式切换，实现从手机竖屏到横屏、折叠屏折叠状态切换以及窗口分屏等场景布局转换的实时适配，实现“一次开发，多端部署”的全景体验。

ArkUI框架常用的响应式组件及能够实现的布局场景的对应关系如下表：

| 响应式组件 | 布局场景 | 响应式布局方式 |
| --- | --- | --- |
| List | 重复列表 | 重复布局 |
| WaterFlow | 重复瀑布流 |  |
| Swiper | 重复轮播视图 |  |
| Grid | 重复网格 |  |
| SideBarContainer | 侧边栏 | 分栏布局 |
| Navigation | 单/双栏 |  |
| Navigation+SideBarContainer | 三分栏 |  |
| Tabs | 底部/侧边导航 | 挪移布局 |
| GridRow/GridCol | 插图和文字组合 |  |
| 单列列表 | 缩进布局 |  |

下文将介绍响应式组件如何在一多适配体系中动态调整属性，以适应不同的显示需求。本文仅介绍响应式组件中常用的属性。

#### List

| 属性 | 说明 |
| --- | --- |
| [lanes](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list#lanes9) | 设置不同断点对应List组件布局的列数或行数，及列间距。 |

重复列表布局效果如下图，实现方案和示例代码请参考[列表布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section122004555383)。

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 布局效果 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/vYEeypwbTbaw_D8W3T6ccA/zh-cn_image_0000002321147982.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B5D12F4815E80EE5443F985E6F14E3B4098751F2B12572EC139A1C5CE281182) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/Jj0HLtV0TQi4McMJjUuOvA/zh-cn_image_0000002355266521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A380E739570CD31247BFF533334DDBC51C60786CB45513970AD82198127B7918) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/z_hFTVjYTtSOAzUtSwVRHA/zh-cn_image_0000002321307802.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=6964A706C44AC4F8620F4177D6B25B5D6220347FBAF1BCAE7ED082DEFD72C1C5) |

#### WaterFlow

| 属性 | 说明 |
| --- | --- |
| [WaterFlowLayoutMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#waterflowlayoutmode12枚举说明) | 优先考虑视窗内布局信息或涉及动态切换列数时，建议使用SLIDING_WINDOW模式，详情请参考[动态切换列数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-create-waterflow#动态切换列数)。 |
| [columnsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#columnstemplate) | 设置不同断点下瀑布流布局的列数。 |
| [columnsGap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#columnsgap) | 设置不同断点下列间距。 |
| [itemConstraintSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#itemconstraintsize) | 设置不同断点下WaterFlow所有子组件的约束尺寸。 |

重复瀑布流布局效果如下图，实现方案和示例代码请参考[瀑布流布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section4502451713)。

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/uscAkr2-QJGRqjKM_wz6PA/zh-cn_image_0000002355146665.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=06DEDB413CD0666960E194981A2C2FE2E981AF56FB8A94B921E3F2DC6361FB43) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/7-xYb0EKSFO20Z3ciK4XxA/zh-cn_image_0000002321147986.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B9C12AF05E964749C93961EA7DD4BE4FADD24667B79218CD1BF3B908A184CD2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/ct6DwqrAQKqsK0skc1g7ag/zh-cn_image_0000002355266525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=C22AF18C7BA12BA0171E14E2D879BC7E2D8FAA8E8ACDB64A13C3D594529532F6) |

#### Swiper

| 属性 | 说明 |
| --- | --- |
| [index](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#index) | 设置不同断点下默认展示的子组件索引值。 |
| [indicator](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#indicator) | 设置不同断点下是否显示导航点指示器和不同样式。 |
| [displayCount](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#displaycount8) | 设置不同断点下Swiper视窗内元素显示的个数。 |
| [nextMargin](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#nextmargin10) | 设置不同断点下的后边距，用于露出后一项的一小部分。 |
| [prevMargin](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#prevmargin10) | 设置不同断点下的前边距，用于露出前一项的一小部分。 |
| [onChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#onchange) | 根据不同断点，设置索引值。例如lg横向断点下展示3张图片，即当displayCount=3时，当前显示索引为index的图片组（包含index, index+1, index+2），此时返回最右侧索引应为index+2。 |

重复轮播布局效果如下图，实现方案和示例代码请参考[轮播布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section17659141914012)。

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/L_KUZbjaQgq0LFAIcMNIbA/zh-cn_image_0000002321307814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D1C4F83EBF6EC9F3DE0D7429C911DBC3AA623D67595136C39F4C0AEFE128FA3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/ZHNI7T83Qcuiu0Ov7T9B_w/zh-cn_image_0000002355146681.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE7ACF7834C27D17209D1E7C559480628D72A76B828E88B5B36E4C3DBDAC19E6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/OvpbXG6rS3uodu6RKnut6Q/zh-cn_image_0000002321147998.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=7320C2A9B3703B9E53A8112C4C5DB1C4736E7ECB2C0F7BE44966888AD30CA7D3) |

#### Grid

| 属性 | 说明 |
| --- | --- |
| [columnsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#columnstemplate) | 设置不同断点下网格布局列的数量。 |
| [rowsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#rowstemplate) | 设置不同断点下网格布局行的数量。 |
| [columnsGap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#columnsgap) | 设置不同断点下的列间距。 |
| [rowsGap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#rowsgap) | 设置不同断点下的行间距。 |

重复网格布局效果如下图，实现方案和示例代码请参考[网格布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section1373617413916)。

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/kzkMlFoOTy-IUIL2r_9HzA/zh-cn_image_0000002355266549.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA670C3FB891C5F75B3A4185AAFA16FFC5F96F2C47A6E50077A4F5933CA2BF7B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/t9b9imaQR9mC4ORd_rKm9g/zh-cn_image_0000002321307858.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=010A1FF7E36E71C8E4B424D65E430ADA90680676674E5A58702BB42EFD549E8E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/fXFry8HBRuSQBd-9GzwE0g/zh-cn_image_0000002355146725.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9A80167830098D3EACDCFF9F4935226F0DE3327E61DB6D0A590AC7121974B93) |

#### SideBarContainer

| 属性 | 说明 |
| --- | --- |
| [showSideBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) | 设置不同断点下侧边栏是否默认显示。 |
| [SideBarContainerType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarcontainertype枚举说明) | 设置不同断点下容器内侧边栏样式。 |
| [sideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarwidth) | 设置不同断点下侧边栏的宽度。 |
| [minSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#minsidebarwidth) | 设置不同断点下侧边栏最小宽度。 |
| [maxSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#maxsidebarwidth) | 设置不同断点下侧边栏最大宽度。 |

侧边栏布局效果如下图，实现方案和示例代码请参考[侧边栏](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section10393142415418)。

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/OYQ_-9AMS_2cTgvhszdqxA/zh-cn_image_0000002321148054.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=255B0C27595145C7E36B08F4A57AB15D6663AFBA46455CD9AD58E31BEE10A46D)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/AN7CJltbTzCU75OcnDIsTg/zh-cn_image_0000002355266589.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCEB80C5E99B438C07910EFED0BDF89047321D5764834B12BF66C2F4EB8D9A50) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/f3o1ooPxTs6QEaCZtmeJUA/zh-cn_image_0000002321307870.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E30E7DE28DBE33F3EBFFD1B0F432839CCC5F20313AC28E28E53A06EB430062B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/aHaiQ25qR42j8zCjQ54fqg/zh-cn_image_0000002355146741.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB5D1DF72C79CAFB09E1A3AD2A4AFF9F8B9D7E57A772A2CFECE367F4FD713C0A) |

#### Navigation

| 属性 | 说明 |
| --- | --- |
| [mode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#mode9) | 设置不同断点下导航栏的显示模式：单栏或双栏。 |
| [navBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9) | 设置不同断点下导航栏的宽度。 |

单/双栏布局效果如下图，实现方案和示例代码请参考[单/双栏](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section631723412132)。

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 布局说明 | 导航栏和内容区单栏显示 | 导航栏和内容区分栏显示 导航栏宽度50% | 导航栏和内容区分栏显示 导航栏宽度50% |
| 布局效果 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/RellCSAgTv-ky-TXr_rfmQ/zh-cn_image_0000002321148066.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D11CE3731B047AEB66F63CABC401E8CBFDE2480B2C2F907C826890D2F4BA5A38)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/mbtDOeKcQ7KPhU8R5WFj9g/zh-cn_image_0000002355266597.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=65A0DA10E126668985F13E9A43BC399059CBFE51C34268115EF63F8EED36A43D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/vWUsAfN8SpqMGHAbpPjoqg/zh-cn_image_0000002321307874.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AAEC6E7CC7B1A26F33F1A01B8885D530D1749C8DBF9DB38AC28B45FE1F7D893) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/PPHnZIgLTBaS6PmftJwQMw/zh-cn_image_0000002355146753.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEFFE5E79FAD8A07B3639227130FCE3C4EEAB80CDA6E6F4D6F990C1B2A5319D2) |

#### SideBarContainer+Navigation

| SideBarContainer属性 | 说明 |
| --- | --- |
| [showSideBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) | 设置不同断点下侧边栏是否默认显示。 |
| [sideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarwidth) | 设置不同断点下侧边栏的宽度。 |
| [minSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#minsidebarwidth) | 设置不同断点下侧边栏最小宽度。 |
| [maxSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#maxsidebarwidth) | 设置不同断点下侧边栏最大宽度。 |

| Navigation属性 | 说明 |
| --- | --- |
| [mode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#mode9) | 设置不同断点下导航栏的显示模式：单栏或双栏。 |
| [navBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9) | 设置不同断点下导航栏的宽度。 |

三分栏布局效果如下图，实现方案和示例代码请参考[三分栏](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section5436540101314)。

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 布局效果 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/mVctGkEeSMCEYsNBxTa-SA/zh-cn_image_0000002321148086.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6F10ACC88B55E650A7A9C8C33AC6B3687881185413812417C5EFF38A87C38D6)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/6kOW0YMBRLSgrto1dB-LfA/zh-cn_image_0000002355266609.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3952ACF05BF98387BA36151EC7F65F9C2AF739733F08AEDE4674B40734A1D8C)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/NMcz8z6jRQ2ed3SsWon47g/zh-cn_image_0000002321307890.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB80E81B9007E07ED04BD2E426B8228EF671CB301B681994645790132C74A7B0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/BYpL8nZpQ5O7ySc8pFDfDQ/zh-cn_image_0000002355146765.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2BFE4A693DEE93C1600B3ED2F73255B218F705BBD8EDED06FABE1C6FA5BE503)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/NjuMHfGeSiCMNV0GIcQnLQ/zh-cn_image_0000002321148106.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=B752F5B831BEE1A9641C2CD586EFFE10D1C28387A643E4505DB66BCFD0607ED2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/WnE9ZzKsS5yzFOoshTi4fg/zh-cn_image_0000002355266625.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=7731C9A3593D57B78A8A11D383A53BC3FE703FF6AB93C8C7A96718B2A76FC94A) |

#### Tabs

| 属性 | 说明 |
| --- | --- |
| [vertical](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#vertical) | 设置不同断点下Tabs为横向或纵向。 |
| [barPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#tabsoptions15) | 设置不同断点下Tabs的页签位置。 |
| [barMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#barmode) | 设置不同断点下TabBar的布局模式，以及Scrollable模式下TabBar的布局样式。 |
| [barWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#barwidth) | 设置不同断点下TabBar的宽度。 |
| [barHeight](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#barheight) | 设置不同断点下TabBar的高度。 |

底部/侧边导航布局效果如下图，实现方案和示例代码请参考[底部/侧边导航](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section498443175014)。

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 布局效果 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/TYJexAaEQgSyFBpay3vZSA/zh-cn_image_0000002321307914.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB1F73B4ECD5A39A2CBB31AE8F315A57DD273999FB324260C21D6CEDAF60B7BC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/Zvj0R-RUTdCchrPJ9l5YRw/zh-cn_image_0000002355146781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDC2836CA4879B9C0E81D6593AAD46917A6E81D87F4F4A5C26DA4865E0C0222E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/N-qgyggkQoivusdUVTsgFA/zh-cn_image_0000002321148118.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9263C3020AECAC5CA4EFC9DB71CD25DBB7F27389C265BCDA07ED3E5EAE56B28) |

#### GridRow/GridCol

栅格系统由容器组件GridRow和子组件GridCol组成，通过调整不同的属性可以实现挪移布局和缩进布局。

| GridRow属性 | 说明 |
| --- | --- |
| [columns](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions对象说明) | 设置不同断点下栅格容器划分的布局列数。 |
| [breakpoints](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions对象说明) | 设置断点的划分阈值与横向断点一致。 |

| GridCol属性 | 说明 |
| --- | --- |
| [span](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions对象说明) | 设置不同断点下栅格子组件的占用列数。 |
| [offset](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions对象说明) | 设置不同断点下栅格子组件的偏移列数。 |
| [order](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions对象说明) | 设置不同断点下栅格子组件的序号。 |

**挪移布局**

插图和文字组合布局效果如下图，实现方案和示例代码请参考[插图和文字组合布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section12847170175118)。

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 布局效果 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/iiXVGdf8Sq2sMu43S0Kb1w/zh-cn_image_0000002355266629.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCA7F80469EA84C1F28ADA4E7F60966BC0C4B1B5382B4F8486D742B1F26175FB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/7RQXfJSyT1mHSls3pl1DLw/zh-cn_image_0000002321307922.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5F58C61F77BAF777B437A7B5FE5EB097B0DF5FD7A768D2D21EA97B33CF10C7C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/Rnjpl1WCRqmDu4oiSrcGzg/zh-cn_image_0000002355146789.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2052FB7008BF5B1A00E040BD1612FDB01B513F8B06455B738F7DA09153AE667) |

**缩进布局**

单列列表布局效果如下图，实现方案和示例代码请参考[缩进布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section74801750591)。

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 布局效果 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/0YTrz6I2SVKeKG64D5nMkA/zh-cn_image_0000002321148130.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=556800F68A147D39B3AB6B2019BB2BD953F665B98891D88848494649EBB34498) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/KlWWZWxqQzev4DEymUUceQ/zh-cn_image_0000002355266649.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=45D5F3E79D3FB4A7A873B38BEB11BE45112CBC839F07E7AF676C54AEFB1A40CB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/8AXTG8-dSxOsCRGpG5c-uw/zh-cn_image_0000002321307930.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=34A621BFC901FCFB8BA09B7FFAB35F7BE795F62A7F88DDAA7E644ED72D60DC2B) |

#### 示例代码

- 基于一多能力实现响应式布局
