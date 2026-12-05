---
title: "Component Layout"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-component-layout
fileName: bpta-multi-device-component-layout
lang: en
section: "Best practices > Multi-device development > One-Time Development for Multi-Device Deployment > Cross-Device UI Development > Responsive UI Layout"
updated: "2026-11-23 13:50:47"
---
# Component Layout

#### Overview

The ArkUI framework of HarmonyOS provides a system of responsive components based on the declarative UI paradigm. This system binds breakpoints to component attributes so that you can predefine different layout parameters (such as columns and spans) and styles (such as font size and margin) for different window sizes. When the window size crosses a breakpoint, the framework recalculates layout and swaps style for the component instance. In this way, the layout can be adapted in real time in scenarios such as portrait-to-landscape switching on a mobile phone, folded-to-unfolded switching on a foldable device, and screen splitting, achieving one-time development for multi-device deployment.

The following table lists the mappings between common responsive components of the ArkUI framework and the implementable layout scenarios.

| Responsive Component | Layout Scenario | Responsive Layout Mode |
| --- | --- | --- |
| List | List repetition | Repetition layout |
| WaterFlow | Waterfall repetition |  |
| Swiper | Carousel repetition |  |
| Grid | Grid repetition |  |
| SideBarContainer | Sidebar | Split-view layout |
| Navigation | Single-column or two-column |  |
| Navigation+SideBarContainer | Three-column |  |
| Tabs | Bottom/Side navigation | Orientation layout |
| GridRow/GridCol | Images and text |  |
| Single-column list | Indentation layout |  |

The following describes how responsive components dynamically adjust attributes to adapt to different layouts for multi-device deployment. Only common attributes of responsive components are described in this topic.

#### List

| Attribute | Description |
| --- | --- |
| [lanes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#lanes9) | Sets the number of columns or rows and the gap between columns of the **List** component. |

The following figures show the list repetition layouts. For details about the implementation solution and sample code, see [List Layout](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section122004555383).

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Demo | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/zyGbbEvPTPe9BgUrfKbBCQ/en-us_image_0000002823964257.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDC9415B93661746024D3B78C4A3D9A42A130AFEB5189BFE256B0802CD76B371) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/hzluk-6DRee1l7HVW1Wa_A/en-us_image_0000002823964245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=77C8B9DB30D24C444D37D7C2556E3986F104ABB17D1219FB6919CD234F62F900) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/7ibxYyF3SueBCTJ5_MJPPw/en-us_image_0000002795404250.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9EF9598EF7D14EAD0C581C8D6D61CD4C3EFED487592BB05E34260F19648BBC8) |

#### WaterFlow

| Attribute | Description |
| --- | --- |
| [WaterFlowLayoutMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#waterflowlayoutmode12) | If the layout information in the window needs to be prioritized or the number of columns needs to be dynamically switched, the **SLIDING_WINDOW** mode is recommended. For details, see [Dynamically Adjusting the Column Count](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-waterflow#dynamically-adjusting-the-column-count). |
| [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#columnstemplate) | Sets the number of columns in the waterfall layout. |
| [columnsGap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#columnsgap) | Sets the gap between columns. |
| [itemConstraintSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#itemconstraintsize) | Sets the size constraints of the child components of the **WaterFlow** component. |

The following figures show the waterfall repetition layouts. For details about the implementation solution and sample code, see [Waterfall Layout](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section4502451713).

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Demo | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/gRng9GVCQIiBXQu4jXkKHg/en-us_image_0000002795404286.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BB42A858F096EE1203EFF1C7EB2142A688A8D4B435CA3942AD74FC5F0D63277) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/XFdmTTefQW6RB9Pmcs6Qdg/en-us_image_0000002823964265.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A391CF358D319BD1875AA9C0E8EE0745A4BB35E30D520C03F34AFAB65843063A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/d15hmmzUTm-3PLrMXwHVNg/en-us_image_0000002795564220.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=63802ED2EA0FA2B3A5FDBC5BE838E01047A00DD341E22E486EDE1869132CB36E) |

#### Swiper

| Attribute | Description |
| --- | --- |
| [index](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#index) | Sets the index of the child component to be displayed by default. |
| [indicator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#indicator) | Sets whether to display the navigation indicator and its style. |
| [displayCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#displaycount8) | Sets the number of elements displayed in the **Swiper** component's viewable area. |
| [nextMargin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#nextmargin10) | Sets the trailing margin to reveal a portion of the next item. |
| [prevMargin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#prevmargin10) | Sets the leading margin to reveal a portion of the previous item. |
| [onChange()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#onchange) | Sets the index based on breakpoints. For example, if **displayCount** is set to **3**, meaning three images are displayed at the lg horizontal breakpoint, the image group whose index includes **index**, **index+1**, and **index+2** is displayed. In this case, the index (**index+2**) of the rightmost image is returned. |

The following figures show the carousel layouts. For details about the implementation solution and sample code, see [Carousel Layout](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section17659141914012).

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Demo | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/OhvPhG46Skuz-US-y1Zq4w/en-us_image_0000002795404264.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBED658EDB46722507303B8AC799FBB0F31C97D585A2615C954FE4D4F02DCF96) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/C41XsmwSRPitbE7iLJUBFQ/en-us_image_0000002823964261.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E69D310CD5D7B04E4FC5C7FBDF75E0FAD89CF4C831C86DEB980A3DA8D8A5FDC9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/l7DX-BUgS86Zl5kKgT01cA/en-us_image_0000002823964247.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB8B852ED309D604A71707267225BC8F9C10F7944C5687B5F91578CB71164BD3) |

#### Grid

| Attribute | Description |
| --- | --- |
| [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnstemplate) | Sets the number of columns of the grid layout. |
| [rowsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#rowstemplate) | Sets the number of rows in the grid layout. |
| [columnsGap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnsgap) | Sets the gap between columns. |
| [rowsGap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#rowsgap) | Sets the gap between rows. |

The following figures show the grid layouts. For details about the implementation solution and sample code, see [Grid Layout](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section1373617413916).

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Demo | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/QwRSURCkTRmMpJtSJAj7Sg/en-us_image_0000002795404278.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=881B5BAF26939801346B762C4877230EE94C8865213EE15E8B7D97F2B6444147) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/iH-RvU0uTrW1VIApod403Q/en-us_image_0000002823964253.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8810A1739C81EA6895B83955F4D6D292F24A82770461FDEB0817D3BB1F7332CB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/PakV0MFDSBKfIqZbS8_Dqg/en-us_image_0000002824004227.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F49F36C228DCE25B13627A616AE26CEED5C39FDFF3EBF4BF8D90420E0E77A872) |

#### SideBarContainer

| Attribute | Description |
| --- | --- |
| [showSideBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) | Sets whether to display the sidebar by default. |
| [SideBarContainerType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarcontainertype) | Sets the type of the sidebar inside the container. |
| [sideBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarwidth) | Sets the width of the sidebar. |
| [minSideBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#minsidebarwidth) | Sets the minimum width of the sidebar. |
| [maxSideBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#maxsidebarwidth) | Sets the maximum width of the sidebar. |

The following figure shows the sidebar layouts. For details about the implementation solution and sample code, see [Sidebar Layout](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section10393142415418).

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Demo | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/YKfhsk25Qj26Se8KFpprkA/en-us_image_0000002795564226.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7FD200D0008F00DF69D23C184D082CDE4FDBEC37F33CB76D7F53A01F9113039)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/lD6pF4e1SLCZs_l8fUj-gQ/en-us_image_0000002795564196.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAAEA5016E626F6D6C52DCE2957B9CF08074D106A1EC9CC9860AE8913710024D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/MeY5En1PTwe5P3j9UQjgnQ/en-us_image_0000002795564206.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC40C98DF3D007ACE812377D2F0456E3DC5393793798AD4276C7C781CC9D303E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/PaQ8acb1SumcrswUCEtZ0g/en-us_image_0000002795404290.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=91FF4D5BC67D48EDCD619D723CB22D8D3BF5D924E65A511E5C3AB8F0832870F5) |

#### Navigation

| Attribute | Description |
| --- | --- |
| [mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#mode9) | Sets the display mode of the navigation bar to a single column or two columns. |
| [navBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9) | Sets the width of the navigation bar. |

The following figure shows the single/dual-column layouts. For details about the implementation solution and sample code, see [Page Layouts](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section631723412132).

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Attribute | Navigation bar and content area displayed in a single column | Navigation bar and content area displayed in two separate columns Width of the navigation bar: 50% | Navigation bar and content area displayed in two separate columns Width of the navigation bar: 50% |
| Demo | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/QDDC929URImJ-_3mNBP5Pw/en-us_image_0000002824004235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E31B113E1E43374A0335FAE9DDA2AC2CB2E0E714F466F376358527B8B9BA3EA1)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/QBhQLwlxSQCV0JkeJf6Fmg/en-us_image_0000002795404266.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=234FEA9B7D0D61EA39E367F0F182F4BD3084C78D85D0DAC886364EACF5730510) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/MJIWuEqiR6OpZEcfqbpc-A/en-us_image_0000002795404268.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E61D98F6E2BCE27A7BEFD4A693F9205C79B93E88D8563A7181CFEE9E7DBCCEE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/-t3d3s3GTk29Z5gCPx3bMw/en-us_image_0000002795564202.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=93F9607E78243C5009E849261FA0D6BEE1AE3FD235EA1F215F2043801708901E) |

#### SideBarContainer+Navigation

| SideBarContainer Attribute | Description |
| --- | --- |
| [showSideBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar) | Sets whether to display the sidebar by default. |
| [sideBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarwidth) | Sets the width of the sidebar. |
| [minSideBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#minsidebarwidth) | Sets the minimum width of the sidebar. |
| [maxSideBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#maxsidebarwidth) | Sets the maximum width of the sidebar. |

| Navigation Attribute | Description |
| --- | --- |
| [mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#mode9) | Sets the display mode of the navigation bar to a single column or two columns. |
| [navBarWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9) | Sets the width of the navigation bar. |

The following figure shows the triple-column layouts. For details about the implementation solution and sample code, see [Page Layouts](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section5436540101314).

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Demo | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/2sRNqnzKQfyx18gSeu-knw/en-us_image_0000002824004233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B4C5EA032466465CE9EE9170B9F15535B231DB1348E80A413188F4908FB1ECB)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/xfMdgYmwT06cfvsaeP84Ew/en-us_image_0000002795404270.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2ABE983BD6DF06582E8B8358EDB38B9C7148089365605D44F203A96CD08AEBA)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/SBgDDUCCS9mEkKvvyBSpPw/en-us_image_0000002795404280.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2D3BC736A0AF1F312639DA3EF67FF9504B846C842615BE75F81CFCB97C52E66) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/tVBWIEzmRbam-gLLJeJBZA/en-us_image_0000002795404284.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=18216739DC00E4B7D05C6038226A8BDC4A8E54B3928E8338B749FBBB549627F7)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/tar0-AQeT96WA0E09zAP9w/en-us_image_0000002795404258.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D102F55E7E47B8C15CA1B3075AD5608A2BA20A6D2DC33467E2227BFE02A891D7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/K5neFuzNQ_iTqecwnXrDEg/en-us_image_0000002823964269.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8952BA5018BE87445C26F067EF84E20523B9830F90AACD6023E130E0FAEAD837) |

#### Tabs

| Attribute | Description |
| --- | --- |
| [vertical](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#vertical) | Sets whether to use vertical tabs or horizontal tabs. |
| [barPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabsoptions15) | Sets the tab position. |
| [barMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barmode) | Sets the tab bar layout mode and the tab bar layout style in scrollable mode. |
| [barWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barwidth) | Sets the width of the tab bar. |
| [barHeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barheight) | Sets the height of the tab bar. |

The following figure shows the bottom/side navigation layouts. For details about the implementation solution and sample code, see [Page Layouts](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section498443175014).

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Demo | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/m364ANguTLCOKijdXOT3Gg/en-us_image_0000002795564204.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=46DE7F1848137CA7788634AEB200357D7A3D02EB67ED297B4B2A66761877CE3E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/NlC-MVsISreNNKSnWl9TEg/en-us_image_0000002795564212.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E26C5A92FB8D046303532761110CC1EAAC418CFE8EA5166EBDE0D613079F6490) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/qkdep3uvQdmf0GYnANq3BA/en-us_image_0000002795404282.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E19E7F95A958D31C07E884631B088845B3A2A338FABC1FA2F0EF699D389090A) |

#### GridRow/GridCol

The grid layout consists of the **GridRow** container and the child component **GridCol**. You can adjust different attributes to implement the orientation layout and indentation layout.

| GridRow Property | Description |
| --- | --- |
| [columns](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions) | Sets the number of columns in the grid container. |
| [breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions) | Sets the breakpoint value to be the same as the horizontal breakpoint value. |

| GridCol Property | Description |
| --- | --- |
| [span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions) | Sets the number of columns occupied by the grid child component. |
| [offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions) | Sets the number of offset columns relative to the original position of the grid child component. |
| [order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions) | Set the sequence number of the grid child component. |

**Orientation Layout**

The following figure shows the image-text combined layouts. For details about the implementation solution and sample code, see [Page Layouts](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section12847170175118).

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Demo | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/N-YBBfHdTLSHSjN4xW6exw/en-us_image_0000002795404274.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0638E085C5920DF63A97E2627DA01D9A0B398862F4093A12036850545A121DF4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/ySFtbVZoRYmnNkuzZY1hGQ/en-us_image_0000002795564194.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6611A78AD030A5BAD78278C34142A754725F50CC89A7EDA71D4A5D11F16DC78A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/PZifei30Tt-ZJRBBgNohFg/en-us_image_0000002824004261.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1F474330E3E0F6C574B089E968984CF686E4099900E9B7BADC0EA57F441EE2E) |

**Indentation Layout**

The following figures show the single-column list layouts. For details about the implementation solution and sample code, see [Page Layouts](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-page-layout#section74801750591).

| Horizontal Breakpoint | sm | md | lg |
| --- | --- | --- | --- |
| Demo | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/IEqP1soPS3Op4mPp8P2woA/en-us_image_0000002823964271.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA6B1025A5943ABE37629C539D1C33DB2EA20E8674283818166E7A5C9AC43C32) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/_sB0Qgu3TjSMwVOFijGy2Q/en-us_image_0000002823964267.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4116D113E1248A92903D81177B42DDA0A04D6B789A30176469088CFB2A242FF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/1OjBnSMfTWaRuUIqXbVBdw/en-us_image_0000002823964255.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=615D98D49ED7526A45F31111D07A5DB581E2BA6C2F2AE9280D9AE68F3320D092) |

#### Sample Code

- Responsive Layout Based on One-Time Development for Multi-Device Deployment
