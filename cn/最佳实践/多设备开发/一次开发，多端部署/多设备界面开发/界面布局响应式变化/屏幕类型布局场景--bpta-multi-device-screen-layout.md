---
title: "屏幕类型布局场景"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-screen-layout
fileName: bpta-multi-device-screen-layout
lang: cn
section: "最佳实践 > 多设备开发 > 一次开发，多端部署 > 多设备界面开发 > 界面布局响应式变化"
updated: "2026-11-30 07:59:59"
---
# 屏幕类型布局场景

#### 概述

本文旨在从不同屏幕类型维度详细介绍开发多设备界面时常用的响应式布局方法，以帮助开发者更好地理解和应对跨设备界面设计的挑战。随着智能设备种类的日益丰富，市场上出现了各种尺寸和形状的屏幕，常见的设备如下：

- 直板机：屏幕比例多样，存在横向和纵向两种使用场景，通常采用纵向模式。
- 平板（Pad）：提供更大的显示面积，存在横向和纵向两种使用场景。横向使用时，特别适合阅读和轻办公任务，能够支持更加复杂的用户界面。
- 双折叠：如华为Mate X系列等，展开态可视为大方形屏，具有1:1的屏幕比例，且横向分辨率大于600vp。这类设备提供了极大的灵活性，既可以用作普通直板机屏幕，也能扩展为小型平板使用。
- 三折叠：通过多个屏幕拼接实现超宽显示区域，尤其适用于需要展示大量信息的应用场景，如专业软件开发、视频编辑等。
- 阔折叠/阔直板：如华为Pura X系列，拥有更宽阔的屏幕视野，屏幕显示面积更大，可充分展示应用内容。
- 电脑：提供更大的显示面积，一般为横向使用，为用户提供优质的视觉体验。
- 智能手表：屏幕呈现出经典的圆形外观，由于屏幕较小且形状特殊，内容布局需特别考虑信息的优先级和展示方式，以防止信息丢失，尤其是在边缘区域。

了解这些设备的特点及其屏幕尺寸差异后，可以根据不同的屏幕形态来设计适应性强、用户体验优良的响应式布局。需要考虑如何优化内容排版、图片缩放以及交互元素的放置，确保无论在哪种设备上，用户都能获得最佳的使用体验。

通过分析不同设备之间的差异，每一种屏幕形态都有其独特的应用场景和设计考量。本文从屏幕形态的角度深入探讨并围绕以下几种类别进行详细介绍：

- 超大屏横屏
- 大屏横屏
- 大屏竖屏
- 大方形屏
- 阔形屏
- 直板机竖屏
- 直板机横屏
- 小方形屏
- 圆形屏

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/tDeKhndGTXCo85hxRLz5mw/zh-cn_image_0000002743971815.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0FE5C616CFE45512D398848763DAC6F877F467BAD0656E730578575464A84D4)

上图清晰地展示了各个设备在不同屏幕形态下的断点，这为本文后续的深入探讨提供了坚实的基础。

- 根据屏幕形态区分不同场景下的布局，均基于断点结合响应式布局与自适应布局实现，详情可参考断点。
- 同一设备由于横竖屏旋转的场景，会产生横向和纵向两种屏幕形态，旋转适配案例可参考窗口方向。

#### 超大屏横屏

超大屏横屏设备横向分辨率通常超过1440vp，具备更强的多任务处理能力，可同时展示多个应用或复杂布局，提升工作效率。典型设备应用开发参考[电脑应用开发](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-pc-guide)等。适用于文档处理、数据分析、编程开发、内容创作等生产力场景。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/2DSUhXNYTMCM-9DFBCeMHQ/zh-cn_image_0000002321148150.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=072F9B7FDED471DEA1AFAEBC034CFFEE65FAC7B2736776C9271A9FCE21F33346)

#### 断点判断

| 横纵断点 | 设备 |
| --- | --- |
| 横向断点xl，纵向断点sm | 电脑 |

#### 布局设计与实现

超大屏横屏设备独具大尺寸屏幕的优势，开发应用时建议采用响应式布局，以实时适应窗口尺寸变化，确保内容展示的最佳布局。在布局设计中，建议设置导航栏以提升可用性，并结合重复布局和多栏布局，充分利用屏幕空间，提升信息密度与用户的操作效率。

本章节提供针对超大屏横屏设备典型布局场景的开发指导。更多UX设计标准与规范，请参考[电脑应用UX体验标准](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-2in1-0000001777895636)、[电脑](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/2in1-0000001777531700)。

- 导航栏
  布局建议：当应用窗口宽度达到或超过1440vp，即横向断点为xl时，建议采用挪移布局，将底部导航栏变更为侧边分级导航栏。
  实现原理：使用[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)组件实现侧边栏效果，该组件需要传入两个子组件，分别表示侧边栏区域和内容区域。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/WFvv9ZXTTr2M4LCCt9jL5g/zh-cn_image_0000002714532878.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E12796CD3E265AD151D3990BC247194768C59D14DF40FBF68264540D3658A4DC)
- 网格
  布局建议：当页面中需要展示较多元素内容时，建议采用重复布局，结合网格实现结构化与多样化的排布方式。
  实现原理：网格布局通过[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件实现。在不同断点下，设置不同的列数（[columnsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#columnstemplate)）和行数（[rowsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#rowstemplate)），即可呈现网格的多端效果。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/3DY-psMERhWdJ05E2nvTYw/zh-cn_image_0000002321307946.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D927F908F1DC40F2AAA50BCCDE3AD7B26D133D0BD66E5CAA1B3157F2390D1129)
- 列表
  布局建议：为了提高屏幕利用率，在大屏上展示更多的内容信息，可以根据断点展示更多列数实现重复布局。
  实现原理：[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件提供[lanes](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list#lanes9)属性，支持设置布局列数或行数。在xl断点下，需要通过该属性设置更多列数。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/uwKMBqz6QKyLXm4i1LESZg/zh-cn_image_0000002355146809.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F5EB96617E27F76B73025A86113436340AD9F31ACD51B56CEDBD7A225619F58)
- 三分栏
  布局建议：在超大屏横屏设备上，面对具有多级属性的内容，建议采用分栏布局，以清晰展现层级结构，同时提升信息展示密度和用户操作效率。
  实现原理：组合使用[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)组件和[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)组件即可实现。在xl断点下，设置SideBarContainer组件的[showSideBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar)为true，显示侧边栏；设置Navigation的mode为Auto。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/DXjeHmT_QTamH48CdNpIiQ/zh-cn_image_0000002321148158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4EDA40D8465E402EE63B339907CA9F1343013F1726BD7F21645366C155D46A2)

#### 大屏横屏

大屏横屏的特点主要表现为横向分辨率超过840vp，提供更宽广的显示视野和更强的信息承载能力，支持同时展示多个应用界面或复杂内容布局，显著提升多任务处理效率。典型设备有平板、三折叠三屏态等，应用开发指导详情请参考[平板应用开发](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-pad-guide)、[三折叠应用开发](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-matext-guide)。

这类屏幕拥有高分辨率，还具备出色的显示细腻度和广阔的可视区域，适合展示更加丰富和多层次的内容。在学习、娱乐或办公等多种应用场景中，这些屏幕能为用户提供更清晰的文字、更完整的界面布局以及更流畅的视觉体验，从而有效提升信息获取效率和使用舒适度，增强工作与学习的专注力及完成效率。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/jr8VPMeRTpGgxZH1thHO3Q/zh-cn_image_0000002577262247.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D8030DC96A8C478361B64FAA375A418E22A563221F9A448A58D4FB72B81E4D4)

#### 断点判断

| 横纵断点 | 设备 |
| --- | --- |
| 横向断点lg，纵向断点sm | 平板（横向） |
| 三折叠三屏态（横向） |  |
| 折叠电脑（半折叠态） |  |
| Pura 70 Ultra/Pro 系列、Pocket 2（横向） |  |
| 智慧屏（横向） |  |
| Pura X Max（展开态横向） |  |

#### 布局设计与实现

大屏横屏设备独具大尺寸屏幕的优势，开发应用时建议采用响应式布局，以实时适应窗口尺寸变化，确保内容展示的最佳布局。

在大屏横屏布局设计中，为了简化操作流程并支持多层次信息架构，通常会设置导航栏以提高应用的可用性。充分利用大屏优势展示更多信息时，常采用重复元素布局来增加内容展示量。对于插图和文字结合的场景，小屏上采用上下排列的内容，在大屏上则多使用左右布局，使页面更加美观。此外，利用大屏的优势，可以通过侧边栏显示更多资讯。鉴于大屏横向空间充裕，在进行页面分栏布局时，为了提升视觉效果和丰富内容，应考虑使用多栏布局方案。

本章节提供针对大屏横屏设备典型布局场景的开发指导。更多UX设计标准与规范，请参考

大屏应用UX体验标准

、

平板

。

- 导航栏
  布局建议：当应用窗口宽度达到或超过840vp，横向断点为lg时，建议采用挪移布局，将底部导航栏变更为侧边导航栏。
  实现原理：导航页签使用[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)组件实现，窗口为lg断点时，页签位于页面左侧，此时vertical=true，barPosition=Start。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/kneQk-IdRXGRufWz3fYhFA/zh-cn_image_0000002744131779.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BB8CA391CDAFC9198A6845DCE2765BFC4E3DE8CD771CA946E1FB04F066AA815)

- 瀑布流
  布局建议：在宽屏设备上，为提升信息展示效率，建议采用响应式布局策略。将小尺寸屏幕上的全屏内容，在宽屏设备上自动切换为瀑布流布局，通过重复布局，实现更多内容的可视化呈现，从而提升用户浏览效率与信息获取体验。
  实现原理：[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)组件提供columnsTemplate属性，支持设置当前瀑布流组件布局的列数。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/iwPgsZA7RR2EfSFYcSuTmA/zh-cn_image_0000002355146833.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D0088FAD961A5C5695F5B838D3547FF8A831FA8F1F27F596622C119A289C72F)
- 轮播图
  布局建议：多张图片展示的场景下，建议使用轮播图展示图片，采用重复布局的方式，展示重复的元素。
  实现原理：[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)组件提供子组件滑动轮播显示的能力，可以用来实现轮播图片。通过Swiper组件的displayCount属性，可以设置视窗内图片显示的个数。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/Rmcx7c4PRK6xpBn_SDiL9Q/zh-cn_image_0000002714372914.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEA5FDA2E2A3D71F581078F215C4516851C5A7693073A9071F3AC89E78DA5882)
- 网格
  布局建议：页面中重复内容（如卡片、商品项、文章列表等）的展示方式应根据可用空间进行动态调整。建议采用重复布局，根据不同设备的显示特性自动调整列数、间距与排列方向。
  实现原理：网格布局通过[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件实现。在不同断点下，设置不同的列数（columnsTemplate）和行数（rowsTemplate），即可呈现网格的多端效果。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/fmTffEX4SKeSEMnENwylHw/zh-cn_image_0000002743971817.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FE1F8E773BDF022803681679EFAF63324254587B254BA1F55B6183DF803ADAC)
- 列表
  布局建议：当面临大量重复内容（如商品列表、文章卡片、用户评论等）需要有序展示时，建议采用重复布局，通过统一的样式模板对内容进行结构化排列。
  实现原理：[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件提供lanes属性，支持设置布局列数或行数。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/877_x95vSKWrLqw0k2iI5g/zh-cn_image_0000002714532880.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D4EBFC7D0BAC8EFE6A039BEDFC362E287FA933AF5FEF5297C50DC5A82600835)
- 侧边栏
  布局建议：为充分发挥大屏设备在空间展示上的优势，提升信息密度与用户操作效率，建议采用分栏布局，合理划分主内容区与侧边栏区域。
  实现原理：使用[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)组件展示侧边栏，在lg断点下设置[showSideBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar)为true，显示侧边栏。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/lMUTGA2ZSU-QHV3rdynmNQ/zh-cn_image_0000002355146849.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=F10FD8C1EAB9BCB209D373E89AFA4A253877F5C0AA62A4BCA02705C4C6520827)

- 三分栏
  布局建议：当应用页面包含层级关系，如一级目录、二级目录和内容区，为了利用大屏优势达到内容清晰直观展示的目的，建议使用分栏布局，实现三分栏的效果。
  实现原理：组合使用[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)与[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)组件，在lg断点下设置SideBarContainer组件的showSideBar为true，显示侧边栏；设置Navigation组件的mode为Auto。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/T7WrEARbSEmQG0ejo5jVrA/zh-cn_image_0000002744131781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=14181EAD874A6DBF20892D7ECFB640D90914E693E3F6DE88F591ED74551E092E)
- 插图和文字组合布局
  布局建议：在需要图文并茂展示的场景下，推荐采用挪移布局，将图片与文字设置为左右分布的形式，使信息传递更加高效直观。
  实现原理：借助栅格组件[GridRow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow)和[GridCol](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol)，可以设置在不同断点下栅格子元素所占据的列数。当一行中的列数超过了该断点下栅格组件的总列数时，栅格子元素会自动换行，从而实现灵活的布局效果。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/K2w4-WQjRDqGGXvSL7AI1A/zh-cn_image_0000002355266693.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=992D7EABB4EAF55B1615F29B931FCDDA19428FC48E1CEFC024FE3D2C96E7094C)

#### 大屏竖屏

大屏竖屏是指原本设计为横屏使用的大屏幕设备在垂直方向上的展示形态，即这些设备从默认的横向模式旋转90度后的状态。大屏竖屏为大屏设备的竖向态，典型设备有Pad（竖屏）、三折叠三屏态（竖屏）。

竖屏模式便于用户聚焦内容流并进行滚动、点击等基础操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/babpAj21TGO9dyT-1byM8Q/zh-cn_image_0000002546822098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1958DE7DDCF1CAFF7FED1FA6E8F1364952A92E26B1987D3D21313FE35A341555)

#### 断点判断

| 横纵断点 | 设备 |
| --- | --- |
| 横向断点md，纵向断点lg | 平板（竖屏） |
| 三折叠三屏态（竖屏） |  |
| Pura X Max（展开态竖向） |  |

#### 布局设计与实现

在大屏竖屏布局设计中，由于屏幕高度显著增加，用户在浏览内容时，对操作效率和视觉节奏的要求也相应提高。因此，在导航栏与重复布局设计上，需结合竖屏的展示特性进行有针对性的优化。在大屏竖屏设备中，导航栏通常位于顶部或底部，便于用户快速识别和操作。大屏竖屏提供了充足的高度空间，可以利用重复布局来展示结构相似但内容不同的信息模块。大屏竖屏的布局设计可参考[大屏应用 UX 体验标准](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-large-screen-0000001807707561)。

- 导航栏
  布局建议：大屏竖屏设备推荐将页签栏布局在底部，提升核心功能的可访问性与操作效率。
  实现原理：结合响应式布局能力，设置[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)组件的barPosition为End、vertical为false属性实现目标效果。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/wp_--esJSq2PYX4-AdB6tg/zh-cn_image_0000002714533084.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B10B04867755C674B8081CADB203678C1D7FD94B0ABC630F9ACDB972658F303)
- 轮播图
  布局建议：在大屏竖屏场景下，由于屏幕宽度较大，推荐采用重复布局，多张图片轮播，提升内容密度与用户的浏览效率。
  实现原理：[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)组件支持图片的滑动轮播展示能力，可通过设置displayCount属性，实现多个轮播项的同时展示。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/77zNj0CCQ4eP2jdtWlaavQ/zh-cn_image_0000002744131967.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=640BCFE1F1C129EFA8B12D8825479729A8AE9F950C1E36290E3672DCCB3DA3CD)
- 列表
  布局建议：大屏竖屏相较于直板机竖屏具有更大的展示内容区，建议采用重复布局，设置为一行多列或一列多行展示。
  实现原理：[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件提供lanes属性，支持设置布局列数或行数。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/bG8Mp45aQByXiPeXCJtFbQ/zh-cn_image_0000002714373112.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=4305C5C577E8CB9139C7024FD5E3F8A748BFACE513864B79B252500CEEA02AAB)
- 网格
  布局建议：大屏竖屏相较于直板机竖屏具有更大的展示内容区，支持设置布局为多行多列展示。
  实现原理：通过[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件实现。在不同断点下，设置不同的列数（columnsTemplate）和行数（rowsTemplate），即可呈现网格的多端效果。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/103jXK7CRviS7VfBrjSolA/zh-cn_image_0000002743972013.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=38997219FC5352276C88C8F81698009D3CFDE58FF4564827F3FA58FE78D06260)

#### 大方形屏

大方形屏幕的特点包括：屏幕比例为 1:1，呈现出对称且均衡的视觉效果，横向分辨率超过600vp，具备较高的信息承载能力和良好的阅读舒适度。典型设备如华为Mate X系列在展开状态下的屏幕形态，可为用户提供更宽广的操作空间和更丰富的界面布局可能性。

此类屏幕非常适合多任务处理、内容分屏展示以及创作类应用，能够显著提升用户的操作效率与交互体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/3pAEBPhiRxCfgcKMskOwFQ/zh-cn_image_0000002355146881.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAD818D60240F4334B380BFDD6289F88ECA369C2E1A14DB1B0A971103A8A9C2B)

#### 断点判断

| 横纵断点 | 设备 |
| --- | --- |
| 横向断点md，纵向断点md | 双折叠：Mate X系列（展开态） |
| 三折叠：Mate XT系列（双屏M态） |  |

#### 布局设计与实现

大方形屏幕提供了广阔的显示区域，使得导航栏能够包含更多功能入口而不会显得拥挤。大方形屏幕也适合采用重复布局，展示结构相似但内容不同的信息单元。对于小屏幕上下排列的内容，大方形屏幕多采用左右布局，以使页面更加美观。鉴于大方形屏幕宽广的横向和纵向空间，分栏布局是一种非常有效的信息组织方法。

- 导航栏
  布局建议：对于md断点的大方形屏幕，推荐页签栏位于底部，图标与文字水平排列，页签宽度平均分配，页签高度固定为56vp。
  实现原理：结合响应式布局能力，设置[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)组件的barPosition为End、vertical为false，实现目标效果。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/sD-9gUdZQMOF2YUEMTFZ8Q/zh-cn_image_0000002321148206.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=68CC80F377BF2E0F4783404E17AF97188EAC208B1C2E189F2F27A58B98B2A91E)
- 瀑布流
  布局建议：小尺寸屏幕上的单列瀑布流，在大方形屏上采用重复布局，变为多列瀑布流布局，可以提升宽屏设备上的阅读体验。
  实现原理：[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)组件提供columnsTemplate属性，支持设置当前瀑布流组件布局的列的数量。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/kIofikFMRzOG3IF7-GrmIA/zh-cn_image_0000002355266729.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=148B9C3B2530AE3C2FB04A6990F5FEED3D12914EAD008107C78942E3AD32E335)
- 网格
  布局建议：大方形屏推荐使用重复布局，以多行多列的形式展示重复性信息元素，充分发挥大屏空间优势，提升信息密度与展示效率。
  实现原理：使用[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件实现多行多列布局效果，定义行列结构和单元格分布，灵活展示信息内容。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/WJ3krNZSS_ChZIfWxdoaoQ/zh-cn_image_0000002321308006.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4D3BB8BA60F0FED526B6A748FA22C5ADFDC16295B57F0D6287E5B2D063F92A5)
- 列表
  布局建议：在大方形屏上，建议使用重复布局，通过“一行多列”或“一列多行”的排布方式展示更多内容，提升信息密度和界面利用率。
  实现原理：[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件提供lanes属性，支持设置布局列数或行数。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/-t4f-BHpTViHSaqz_-rSTQ/zh-cn_image_0000002355146889.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=C28F9F12015D905739172AA795D33C76FAFC9BF1711A19063728AE1D2ED15857)
- 双栏
  布局建议：大方形屏建议采用分栏布局，利用横向空间优势，清晰展示具有层级关系的内容，提升界面组织性和用户操作效率。
  实现原理：将[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)组件的mode属性设置为Auto，可以自动实现单/双栏的切换。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/fl5DfqBOTtilBfAYLhPsug/zh-cn_image_0000002744293955.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E8A2D0D7726597119221C1DF78BC97C61B61B0F5E6B12C622DF4F8ABD1A729A)
- 侧边栏
  布局建议：由于大方形屏横向空间充裕，在需要展示更多信息时，建议采用分栏布局，添加侧边栏，以提升界面组织性与信息展示效率。
  实现原理：在需要展示侧边栏的事件触发时，使用[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)组件，动态设置[showSideBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar)为true，显示侧边栏。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/R_W1c-fITEWqr1wlG8K0ew/zh-cn_image_0000002355266749.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AA14848ECFA6E2E312E7B19A859612C65FA0AD636A48D34CD0FBC7EE5D8C4AC)
- 插图和文字组合布局
  布局建议：在部分小屏上下显示的场景，大方形屏时推荐采用挪移布局，左右分布。
  实现原理：通过响应式布局能力结合[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件实现，栅格子元素占据的列数会随着开发者的配置发生改变。当一行中的列数超过栅格组件在该断点的总列数时，可以自动换行。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/CZJzNRDiQGW9qqBOyUIv_w/zh-cn_image_0000002321308038.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=284AD202F7E755140750E406451E0A63698BBA8D55842991E2A257129F0D78A3)

#### 阔形屏

阔形屏的特点包括：屏幕形态进行横向加宽，宽高比大于常规直板机，具备较强的横向信息承载能力和横向浏览舒适度。典型设备如Pura X系列的阔屏形态，可为用户提供宽阔的横向操作空间与多元化的界面布局可能性。

此类屏幕在影音娱乐、新闻阅读、办公创作等多种应用场景中，能够为用户提供更完整的横向界面布局以及更流畅的宽屏视觉体验，从而有效提升信息获取效率和使用舒适度，提高浏览与操作效率。

#### 断点判断

| 横纵断点 | 设备 |
| --- | --- |
| 横向断点sm，纵向断点lg | 阔直板（竖向）、Pura X（展开态竖向）、Pura X Max（折叠态竖向） |

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/cieXb9M2TfOeDUWbuRg9Xg/zh-cn_image_0000002714376816.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CC6526B78063AC5F8A824888438599474C00A75CF0DC9B479604314B8819E1E)

#### 布局设计与实现

阔形屏上建议采用网格/瀑布流等重复布局多列展示，相较于常规直板机可以在满足UX规范的前提下适当增加展示的列数，提高用户浏览效率。开发详情请参考[重复布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section381193213517)。

- 网格
  布局建议：阔形屏上横向显示空间充足，窗口440<=宽度<600vp时，建议网格布局3列展示，充分利用更宽的横向宽度。
  实现原理：通过[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件实现。设置列数（columnsTemplate）属性为3，即可呈现网格的多列效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/Bj8H1RJLTIypNI1PNLY0AA/zh-cn_image_0000002714535860.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=95CB8A349B4BDF371844E336A0A742E952E8D0FC17FF2BC39227245A724B4092)
- 瀑布流
  布局建议：阔形屏上横向显示空间充足，建议瀑布流布局2列或3列展示，充分利用更宽的横向宽度。
  实现原理：通过[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)组件实现。修改列数（columnsTemplate）属性为2，即可呈现瀑布流的多列效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/f3JzOkoyRD2zrMYf1rJCqg/zh-cn_image_0000002744294759.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E78085B1F4A7033B6350A4A341412804CBFB776E605A2B621E29EAAED723A9B)
- 轮播图
  布局建议：阔形屏上横向显示空间充足，建议横向显示更多banner（广告图）。
  实现原理：通过[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)组件实现。设置nextMargin后边距和prevMargin前边距，露出前后banner的一部分。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/N4-iX1feQdyjzrQZwkoJ9w/zh-cn_image_0000002714375906.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA16CD0BF88E1DBD29A4732D88CDF2131DA0A4F684918798BF269D25133BCDD0)
- 沉浸式浏览（滑动隐藏）
  布局建议：上滑时隐藏不必要的标题栏、页签栏等界面元素，实现全屏内容浏览。下滑时，标题栏和页签栏将通过动画逐渐恢复显示。详情可参考小方形屏-[布局设计与实现](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-screen-layout#section13926555601)。
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/q0MzbCvZRb-8G-dRmFiJuQ/zh-cn_image_0000002744134791.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=6089CD591DC6C77588AC5BD23C50B66EF5EBD0C0DD2E56A0CCD99782EF056FF2)

阔形屏上其他的推荐布局可参考直板机竖屏-[布局设计与实现](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-screen-layout#section104661835195816)。

#### 直板机竖屏

直板机竖屏是直板机的主流屏幕类型，展示区域适中，适合单手操作和日常信息浏览。典型设备有华为全系列的直板机（如Mate 60）、小折叠（展开态）、双折叠（折叠态）。

这种屏幕形态特别适合社交应用、新闻阅读、即时通讯、短视频播放等高频交互场景。由于高度适应移动设备的使用习惯，开发者在设计界面时能够更容易地实现内容的垂直排列和层次展示。此外，直板机竖屏在响应式布局中表现出良好的兼容性，能够灵活适应不同分辨率和设备尺寸，在多设备协同开发中发挥着承上启下的重要作用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/emOlTnu0Szi7olNc6ZpiNw/zh-cn_image_0000002714535862.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D71607DB29BB1181B9A2E6E5FC53F9D20F1493292C24BE26F05EE56BBDA8DFD)

#### 断点判断

| 横纵断点 | 设备 |
| --- | --- |
| 横向断点sm，纵向断点lg | 直板机 |
| 小折叠（展开态） |  |
| 双折叠（折叠态） |  |
| 三折叠（折叠态） |  |

#### 布局设计与实现

直板机竖屏由于屏幕宽度有限而高度相对充裕，设计布局时应以简洁直观、操作高效为核心目标。在竖屏界面中，导航栏通常置于屏幕顶部或底部，作为用户进行功能切换和页面跳转的主要入口。竖屏设计时，建议合理运用挪移布局，以减轻空间受限导致的视觉拥挤。鉴于直板机竖屏横向宽度较短，推荐采用单栏布局。

- 导航栏
  布局建议：在直板机竖屏设备上，建议使用底部页签栏布局，方便用户快速切换功能模块，提升操作便捷性与界面友好度。
  实现原理：结合响应式布局能力，设置[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)组件的barPosition为End、vertical为false属性实现目标效果。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/tGBoSbHTSOyZsq10HRv6HA/zh-cn_image_0000002321148234.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A288A49061118CFFF458B7734684ABEBDAF59887E2A003B3DEA540B0221EE861)
- 瀑布流
  布局建议：直板机竖屏设备推荐使用重复布局，提升内容展示密度与滚动浏览体验，适用于图集、商品列表、动态卡片等内容密集型场景。
  实现原理：[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)组件提供columnsTemplate属性，支持设置当前瀑布流组件布局的列的数量。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/Aoa5dcUeTgOhJjZ2-tU8ow/zh-cn_image_0000002355266757.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=91FD1E39E96B98458F27C2A5D917A624A2FCB8CBA8A0ABE3E3950F59D9D2C168)
- 插图和文字组合布局
  布局建议：插图和文字组合场景在直板机竖屏设备上推荐使用上下布局，按内容优先级从上至下排列，适配小屏显示需求，提升可读性与操作便利性。
  实现原理：主要是借助栅格组件[GridRow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow)和[GridCol](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol)，配置在不同断点下栅格子元素占据的列数实现。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/uVw1gvvXQ3uNGmvAoLpJTg/zh-cn_image_0000002321308050.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A46FE629F3F943974141EE7EC8F2E30CA69FB3E750DBBB7829EBB6FA8BE0ABE8)
- 单栏
  布局建议：直板机竖屏设备推荐使用单栏布局，按内容顺序垂直排列，提升界面简洁性与用户操作效率。
  实现原理：通过设置[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)组件的mode属性为Stack实现。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/uXW1DPiGTHyV37pgwtw5EA/zh-cn_image_0000002355146929.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1CDEAB5F825B9FE7C47BAD3886E10333AE724EB14CDED8319A62FA843A8F045)

#### 直板机横屏

直板机横屏的主要使用场景通常是竖屏设备旋转至横屏后的情况。当需要更宽广的横向显示区域来增强视觉体验或提升特定任务的操作效率时，这种屏幕展示方式特别适合观看视频、浏览网页、编辑文档及游戏等需要较大横向空间的应用。典型设备有华为全系列的直板机（如Mate 60）、小折叠（展开态）、双折叠（折叠态）等。

在这些设备上，当用户从竖屏切换到横屏模式时，界面布局会自动调整以适应新的屏幕方向，提供更加沉浸的观看体验或更适合阅读和编辑的工作环境。例如，观看电影或电视剧时，横屏模式可以最大化屏幕宽度的使用，减少黑边，增加画面比例；而在编辑文档或电子表格时，横向布局允许同时查看更多的列数据或文本内容，从而提高工作效率。通过这种方式，直板机横屏不仅增加了设备的实用性，也为用户提供了更加灵活多样的使用体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/ZYPor_R7QRulaOs6LOMM3Q/zh-cn_image_0000002744294917.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=970E2B831D5F6C9F2F68D3C75862A8D55B730FFE0B53EC5C6593168125783736)

#### 断点判断

| 横纵断点 | 设备 |
| --- | --- |
| 横向断点md，纵向断点sm | 直板机（横屏） |
| 小折叠（展开态横屏） |  |
| 阔直板（横屏） |  |
| Pura X（展开态横屏） |  |
| 双折叠（折叠态横屏） |  |
| 三折叠（折叠态横屏） |  |
| Pura X Max（折叠态横屏） |  |

部分直板机、小折叠屏机型横屏/反向横屏时横向断点会落入lg，如Pura70 Pro/Ultra、Pocket 2 系列、nova Flip/Filp S和Mate 70 Air等机型。横向断点根据设备实际窗口宽度（vp）进行取值，开发者可在应用全屏时通过window模块的[getWindowProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#getwindowproperties9)()接口获取窗口的宽高属性及横向断点定义进行验证。

#### 布局设计与实现

直板机横屏由于屏幕宽度的增加，使用户拥有更广阔的视野和更大的操作空间，因此界面布局可以充分利用横向空间，采用重复布局，提升信息密度和交互效率。对于横向内容的展示，可以采用左右结构来呈现信息。考虑到直板机横屏的横向长度较长，建议使用分栏布局，提升用户操作效率。

- 网格
  布局建议：直板机横屏设备推荐使用重复布局，利用较宽的显示区域横向展示更多内容，提升信息密度与用户浏览效率。
  实现原理：使用[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件实现多行多列布局效果，定义行列结构和单元格分布，灵活展示信息内容，特别适合卡片式内容、商品列表等场景。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/h5mW9GujQRqjFjGtO_OUQA/zh-cn_image_0000002355266777.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BF70DA401E1A3C5666B42A9046823ECD2D6718C5CBB665D359AD78B5245F43D)
- 插图与文字组合布局
  布局建议：直板机横屏推荐采用挪移布局，将图片与文字左右排列，合理利用横向空间，提升信息展示效率与界面美观性。
  实现原理：使用[GridRow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow)/[GridCol](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol)实现，栅格子元素占据的列数会随着开发者的配置发生改变。当一行中的列数超过栅格组件在该断点的总列数时，可以自动换行。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/4Bjl3ooCTD6C2At0Y775Lg/zh-cn_image_0000002321308074.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FD8A251DDA6C9ED066EF1075E01C8DAA5F45B2EBAB44DEF534E9AC0FD896F9D)
- 双栏
  布局建议：直板机横屏设备推荐使用分栏布局，将界面划分为左右两部分，充分利用横向空间展示更多信息，提升用户操作效率。
  实现原理：使用[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)组件，设置mode为Auto；或者使用[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)组件，设置showSideBar为true，显示侧边栏。两种方式均能实现目标效果。
  参考设计图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/c4dj9lfMRNCg1iY2z6-lOA/zh-cn_image_0000002355146953.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C6C335DBC135E5D495C52A5BF436B84033D1B223EFE4392C1008B8C43A68346)

直板机横屏的页面设计实现可参考[多设备长视频界面](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-video-app)。

#### 小方形屏

小方形屏的特点包括：屏幕比例为1:1，横向分辨率低于600vp，典型设备如华为推出的Pura X系列产品的外屏。

此类屏幕主要应用于即时信息处理、便捷出行导航、快速移动支付、沉浸影音播放、轻量游戏畅玩等场景，能够充分发挥小方屏高效便捷的优势，无需使用内屏操作。

由于1:1的屏幕比例和小尺寸屏幕，带来了一定的基础功能适配工作。在实际适配时，主要考虑如何充分利用屏幕空间，提供最佳的用户体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/djE2zTWcTseKtKao6LxClA/zh-cn_image_0000002552883100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AB82F4156897601F7222284CC23F5845E79E7B62E1F0DFF0865FCF9D650FEA2)

#### 断点判断

| 横纵断点 | 设备 |
| --- | --- |
| 横向断点sm，纵向断点md | Pura X（折叠态） |

#### 布局设计与实现

本章节以Pura X系列产品外屏为例，提供小方形屏上的设计方案，确保布局完整显示，避免内容截断、挤压或堆叠，充分利用屏幕空间，以提供最佳用户体验。

- 页面支持滑动、完整显示
  布局建议：小方形屏展示内容建议要考虑完整性展示，推荐使用[Scroll](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll)组件实现页面支持滑动。
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/oD32P_vQSja2BrlDlvKWLg/zh-cn_image_0000002355266801.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5FAFBA8D5C039F549B3E8992EE15C3E6635BECE77002F0AB66E95D1E014EE73)
- 短视频播放页面完整显示，侧边控件支持滑动显示，侧边控件支持滑动
  布局建议：小方形屏展示短视频播放页面，背景图片（视频）需等比例缩放并上下沉浸，上方沉浸至顶部标题栏，下方沉浸至底部页签栏。侧边控件支持滑动，确保页面内容完整显示。
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/7VmtrkKyQ9CsRtHZOPbraA/zh-cn_image_0000002445121925.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9A6DBCF6B96304494E0E09C66FD5AA0F68F86EE5A0A8E237E84892B3916C754)
  实现原理：使用Stack组件控制页面内容显示层级，背景图片上下沉浸，且互相不影响交互事件。[Z序控制](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-stack-layout#z序控制)从下到上分别是背景图片（视频）区、底部页签区、短视频描述区、侧边控件区、顶部页签区。顶部和底部页签设置内边距padding为topAvoidHeight或bottomAvoidHeight，避让系统规避区。侧边控件区使用Scroll组件自动控制滑动，使用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件和[displayPriority](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#displaypriority)属性控制侧边控件区上下两侧的留白，容器高度足够时上下留白，容器高度不足时自动隐藏。
  ```
  Stack({ alignContent: Alignment.BottomEnd }) {
    // Background image.
    Row() {
      Image($r('app.media.background_image'))
        .height('100%')
        .objectFit(ImageFit.Cover)
        .aspectRatio(0.6)
    }
    .height('100%')
    .width('100%')
    .justifyContent(FlexAlign.Center)
  
    // Bottom tabs.
    List() {
      // ...
    }
    .backgroundColor($r('sys.color.mask_secondary'))
    .listDirection(Axis.Horizontal)
    .height(this.bottomBarHeight)
    .padding({ bottom: this.bottomAvoidHeight })
    // ...
  
    // Video description.
    Column() {
      // ...
    }
    .alignItems(HorizontalAlign.Start)
    .padding({
      left: $r('app.float.margin_md'),
      right: $r('app.float.margin_md')
    })
    // ...
  
    // Sidebar buttons.
    Scroll() {
      Column() {
        Blank()
          .layoutWeight(3)
          .displayPriority(1)
        // ...
        Blank()
          .layoutWeight(1)
          .displayPriority(1)
      }
      // ...
    }
    .scrollBar(BarState.Off)
    .layoutWeight(1)
    .width('56vp')
    .edgeEffect(EdgeEffect.None)
    .align(Alignment.Bottom)
    .margin({
      top: this.topAvoidHeight + 24,
      bottom: this.bottomBarHeight,
      right: '8vp'
    })
  
    // Top tabs.
    Row() {
      // ...
  }
  .height('100%')
  .width('100%')
  .backgroundColor(Color.Black)
  ```
- 自定义弹窗适配小方形屏
  布局建议：在小方形屏上，当窗口高度无法完整显示自定义弹窗时，可能出现弹窗内容截断，需要进行自定义弹窗适配小方形屏。
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/5cE8yoq4SXSV9SHbvxC5cw/zh-cn_image_0000002321308094.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=28FF8B2F2B61EA06C140A117CF52FDDDE9B5D69BCE8F5F49FB70C87251A03A68)
  实现原理：弹框内容区使用scroll组件包裹，且使用[constraintSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-size#constraintsize)约束其高度最大不超过父组件的90%，避免弹框内容截断。
  ```
  Scroll() {
    Column() {
      // ...
    }
  }
  .scrollBar(BarState.Off)
  .constraintSize({
    minHeight: 0,
    maxHeight: '90%'
  })
  ```
- 沉浸式浏览（滑动隐藏）
  布局建议：在小方形屏通用场景中，考虑到屏幕空间有限，为了提供更佳的内容体验，建议使用上滑隐藏、下滑恢复显示的功能。上滑可以临时隐藏标题栏、页签栏等界面元素，实现全屏内容浏览。下滑时，标题栏和页签栏将通过动画逐渐恢复显示。
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/UdXgKcsvT0KlTQV4ACQv1A/zh-cn_image_0000002445161793.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EC99FF1B00CFBE255161ABF422F68F56F7668B10502E5A685A4FE852C612AE0)
  实现原理：监听滚动行为，滚动时动态调整页面组件的高度和透明度，达到视觉上逐渐显示和隐藏的效果。具体为以下步骤：
  1. 使用状态变量控制顶部标题栏和底部页签栏的高度及透明度。标题栏高度为topBarHeight，页签栏高度为bottomBarHeight，标题栏和页签栏的透明度为barOpacity。
    ```
    @StorageLink('topBarHeight') topBarHeight: number = CommonConstants.UTIL_HEIGHTS[1] + this.topAvoidHeight;
    @State bottomBarHeight: number = CommonConstants.UTIL_HEIGHTS[0] + this.bottomAvoidHeight;
    @State barOpacity: number = 1;
    ```
  2. 在沉浸式布局下，标题栏高度为78vp加顶部系统规避区高度topAvoidHeight；页签栏高度为56vp加底部系统规避区高度bottomAvoidHeight，页签栏底部内边距为bottomAvoidHeight，以避让底部系统导航条。
    ```
    @StorageLink('topAvoidHeight') @Watch('topBarHeightChange') topAvoidHeight: number = 0;
    @StorageLink('bottomAvoidHeight') @Watch('bottomBarHeightChange') bottomAvoidHeight: number = 0;
    // ...
    topBarHeightChange(): void {
      if (this.currentWidthBreakpoint === WidthBreakpoint.WIDTH_SM &&
        (this.currentHeightBreakpoint === HeightBreakpoint.HEIGHT_MD ||
          this.currentHeightBreakpoint === HeightBreakpoint.HEIGHT_SM)) {
        this.topBarHeight = 78 + this.topAvoidHeight;
      }
      // ...
    };
    
    bottomBarHeightChange(): void {
      this.bottomBarHeight = 56 + this.bottomAvoidHeight;
    };
    ```
  3. 顶部和底部系统避让区高度会随应用窗口变化而变化。窗口生命周期创建时，调用window.getWindowAvoidArea()获取初始的系统避让区高度，并使用window.on('avoidAreaChange')监听系统避让区的变化。常见触发系统避让区回调的场景可参考on('avoidAreaChange')。
    ```
    export default class EntryAbility extends UIAbility {
      private uiContext ?: UIContext;
      private windowUtil?: WindowUtil = WindowUtil.getInstance();
      private windowObj?: window.Window;
      private onAvoidAreaChange: (avoidArea: window.AvoidAreaOptions) => void = (avoidArea: window.AvoidAreaOptions) => {
        if (avoidArea.type === window.AvoidAreaType.TYPE_SYSTEM) {
          AppStorage.setOrCreate('topAvoidHeight', this.windowObj!.getUIContext().px2vp(avoidArea.area.topRect.height));
        } else if (avoidArea.type === window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR) {
          AppStorage.setOrCreate('bottomAvoidHeight', this.windowObj!.getUIContext().px2vp(avoidArea.area.bottomRect.height));
        }
      };
      // ...
      onWindowStageCreate(windowStage: window.WindowStage): void {
        // Main window is created, set main page for this ability
        hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
        this.windowUtil?.setWindowStage(windowStage);
    
        windowStage.loadContent('pages/Index', (err) => {
          if (err.code) {
            hilog.error(0x0000, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err) ?? '');
            return;
          }
          windowStage.getMainWindow((err: BusinessError, data: window.Window) => {
            if (err.code) {
              hilog.error(0x0000, 'testTag', 'Failed to get the main window. Cause: %{public}s', JSON.stringify(err) ?? '');
              return;
            }
            this.windowObj = data;
            this.uiContext = data.getUIContext();
            this.windowUtil!.setFullScreen();
            // ...
            let topAvoidHeight: window.AvoidArea = data.getWindowAvoidArea(window.AvoidAreaType.TYPE_SYSTEM);
            AppStorage.setOrCreate('topAvoidHeight', this.uiContext.px2vp(topAvoidHeight.topRect.height));
            let bottomAvoidHeight: window.AvoidArea =
              data.getWindowAvoidArea(window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR);
            AppStorage.setOrCreate('bottomAvoidHeight', this.uiContext.px2vp(bottomAvoidHeight.bottomRect.height));
            data.on('avoidAreaChange', this.onAvoidAreaChange);
            if (AppStorage.get('currentWidthBreakpoint') === WidthBreakpoint.WIDTH_SM &&
              (AppStorage.get('currentHeightBreakpoint') === HeightBreakpoint.HEIGHT_MD ||
                AppStorage.get('currentHeightBreakpoint') === HeightBreakpoint.HEIGHT_SM)) {
              // Set top bar height when the application is in small screen.
              AppStorage.setOrCreate('topBarHeight',
                CommonConstants.UTIL_HEIGHTS[1] + this.uiContext!.px2vp(topAvoidHeight.topRect.height));
            } else {
              // Set top bar height when the application is in full screen.
              AppStorage.setOrCreate('topBarHeight',
                CommonConstants.UTIL_HEIGHTS[2] + this.uiContext!.px2vp(topAvoidHeight.topRect.height));
            }
          })
          // ...
      }
      // ...
    }
    ```
  4. 设置顶部标题栏的高度为topBarHeight，透明度为barOpacity；底部页签栏的高度为bottomBarHeight，透明度为barOpacity，确保滑动时标题栏和页签栏能够逐渐显隐。在Stack组件内，将列表内容的顶部外边距设置为topBarHeight，确保滑动时列表占满剩余高度。
    ```
    Tabs() {
      TabContent() {
        Stack({ alignContent: Alignment.Top }) {
          Row() {
            Text($r('app.string.app_title'))
              .fontSize($r('app.float.font_size_xl'))
              .fontWeight(CommonConstants.FONT_WEIGHTS[1])
              .height(this.topBarHeight)
              .align(Alignment.Bottom)
              .padding({ bottom: 12 })
          }
          .height(this.topBarHeight)
          .opacity(this.barOpacity)
          // ...
          List({
            space: CommonConstants.LIST_SPACE[0],
            scroller: this.listScroller,
          }) {
            // ...
          }
          .onScrollIndex((start: number) => {
            this.currentIndex = start;
          })
          .margin({ top: this.topBarHeight })
          // ...
        }
        .height('100%')
        .width('100%')
      }
      .tabBar(this.bottomTabBuilder(0))
    
      // ...
    }
    // ...
    .barHeight(this.bottomBarHeight)
    // ...
    ```
  5. 当横向断点为sm，纵向断点为sm或md，应用窗口属于小方形屏（例如Pura X外屏和直板机上下分屏）时，在滑动过程中，如果当前Y轴滑动的偏移量>0（上滑时）且固定区（顶部标题栏和底部页签栏）未完全隐藏，逐渐减少固定区的高度和透明度，实现滑动过程隐藏的效果；当 Y 轴滑动偏移量＜ 0（下滑时），且未处于恢复动画状态、固定区域已隐藏的情况下，通过动画逐步恢复固定区域的高度与透明度。
    ```
    .onScrollFrameBegin((offset: number) => {
      if (this.currentWidthBreakpoint !== WidthBreakpoint.WIDTH_SM ||
        (this.currentHeightBreakpoint !== HeightBreakpoint.HEIGHT_MD &&
          this.currentHeightBreakpoint !== HeightBreakpoint.HEIGHT_SM)) {
        return { offsetRemain: offset };
      }
      if (offset > 0) {
        this.currentYOffset += offset;
      }
      if (offset < 0) {
        this.currentYOffset -= offset;
      }
      this.getUIContext().animateTo({
        duration: 300
      }, () => {
        this.topBarHeight = 0;
        this.bottomBarHeight = 0;
        this.barOpacity = 0;
      });
      return { offsetRemain: offset };
    })
    .onScrollStop(() => {
      setTimeout(() => {
        this.getUIContext().animateTo({
          duration: 300
        }, () => {
          this.bottomBarHeight = 56 + this.bottomAvoidHeight;
          this.topBarHeight = 78 + this.topAvoidHeight;
          this.barOpacity = 1;
          this.currentYOffset = 0;
          this.isHiding = false;
        });
      }, 500);
    });
    ```

#### 圆形屏

典型配备圆形屏幕的设备包括手表等可穿戴装置，其主要特点为即时通知和轻量级交互。

即时通知：几乎不受时间和空间限制，便于及时提醒用户相关消息。同时，需注意在特定场景中减少重复或无关通知对用户的干扰，依据用户实际使用情况调整通知策略。

轻量级交互：在同一应用程序中，智能穿戴设备应利用其便携性，作为大型屏幕设备的补充和扩展，而不是替代。具体设计时，应考虑智能手表的屏幕尺寸和使用环境，进行简洁界面的定制，确保使用过程顺畅和操作便捷。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/1lwmtgybR8G3gcWy0Au-UQ/zh-cn_image_0000002321148278.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=69C2509D16CD1715CBC623A01E2206DD03ED611A3091F8ADA17DA2A18CDB33E9)

#### 断点判断

| 横纵断点 | 设备 |
| --- | --- |
| 横向断点xs，纵向断点sm | 智能手表（圆形屏） |

由于手表等圆形屏幕设备在屏幕形态和使用场景上的独特性，其交互方式和界面设计与普通设备有显著区别。为了确保用户体验的连贯性和功能的全面适配，建议在开发过程中专门为圆形屏幕设备进行界面和逻辑设计，并独立创建一个 HAP（HarmonyOS Ability Package）包进行发布和安装。

在开发穿戴应用时，需要将工程中module.json5的deviceTypes改为wearable，以确保应用能够在穿戴设备上正确部署和运行。可参考[穿戴服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wear-engine-kit-guide)了解能力介绍。

#### 布局设计与实现

本节以手表的布局设计为例，提供了一份圆形屏的设计方案，确保内容布局完整、可实现简单交互，拓展并补充其他大型设备的功能。针对手表常见的开发场景，我们提出了推荐的设计方案和开发指导。

当显示的内容量超过单屏范围时，为确保用户能够方便、完整地查看所有信息，建议采用横向切屏和垂直切屏的布局策略。通过横向切屏，内容可沿水平方向分布，用户可通过左右滑动浏览额外信息，特别适用于内容宽度较大的情况。此外，垂直切屏允许信息在垂直方向扩展，用户可通过上下滚动访问更多信息，非常适合展示长列表或详细说明。综合应用这两种切屏方法，不仅可有效避免因内容拥挤而引起的视觉混乱，还可提升界面的美观度和用户交互体验，确保每部分内容都能清晰、有序地展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/-p13fS_oRQme3KyWHT1b9g/zh-cn_image_0000002355266833.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=3885A3A0038E8E1F884402FA21145839D66548E67832D72A394F0D00B4613C63)

横向切屏，把更多内容切换至下一屏进行独立布置，以防止内容平铺导致的圆形屏幕边缘的信息丢失。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/rhwJS-UlR3iRg4weOOIsew/zh-cn_image_0000002321308130.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9918680D2BF1369111890CBE0BBB354A83A8D56444D9C6CBC9F52D705E13B77A)

垂直切屏，拓展了手表上下信息承载的空间，增强了信息展示的连贯性。

ArkUI为圆形屏幕提供了部分弧形组件，建议开发者优先使用这些适配组件进行智能手表界面的开发。关于智能手表设备的开发指南，可以参考[智能穿戴应用开发](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-smartwatch)。

| 组件名 | 备注 |
| --- | --- |
| [ArcList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-arclist) | 弧形列表组件包含一系列列表项。适合连续、多行呈现同类数据，例如图片和文本。 |
| [ArcButton](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-arcbutton) | 弧形按钮组件用于圆形屏幕使用。为手表用户提供强调、普通、警告等样式按钮。 |
| [ArcSlider](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-arkui-advanced-arcslider) | 弧形滑动组件，通常用于在圆形屏幕中快速调节设置值，如音量调节、亮度调节等应用场景。 |
| [ArcScrollBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-arcscrollbar) | 弧形滚动条组件，用于配合可滚动组件使用，如[ArcList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-arclist)、[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)、[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)、[Scroll](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll)、[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)。 |
| [ArcAlphabetIndexer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-arc-alphabet-indexer) | 弧形索引条是一种弧形的、可按字母顺序排序进行快速定位的组件，可以与容器组件联动，按逻辑结构快速定位至容器显示区域。 |
| [ArcSwiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-arcswiper) | 弧形滑块视图容器，提供子组件滑动轮播显示的能力。 |
| [ArcListItem](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-arclistitem) | 用来展示列表具体子组件，必须配合[ArcList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-arclist)来使用。 |

弧形组件从API version 18开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。

智能手表特殊的圆形表盘，需要在设计手表页面时进行考虑。圆形表盘的设计决定了需要给表页面最外层容器添加borderRadius属性，并为其设置一个50%大小的圆角。

```
build() {
  Navigation(this.pathStack) {
    // ...
  }
  .backgroundColor(Color.Black)
  .hideTitleBar(true)
  .hideToolBar(true)
  .height('100%')
  .width('100%')
  .borderRadius('50%')
}
```

内容通常需要居中，保证在圆表屏幕下能够正常显示，示意图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/JqiNrC4_RQGBEtIMLw6CuQ/zh-cn_image_0000002494502253.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=98E9BF35610BAECBAD2CDC00316C77FC9BC767874EB5BCC81A9011A65AB8DDC7)

智能手表页面设计通常包含上下滑动或左右滑动实现页面切换的场景，建议使用手表特有组件ArcSwiper组件，实现手表上页面滑动切换的效果，效果示意图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/7BvCh5SWS7qSTPlePRrYKg/zh-cn_image_0000002461462726.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=905ACE56C09C655310B077154E51572A48CB467676DCECF8A193A12853B5A710)

```
ArcSwiper() {
  CarInformationView()
  CarControlView({ pathStack: this.pathStack })
}
```
