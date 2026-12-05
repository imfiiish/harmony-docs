---
title: "多设备便捷生活界面"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-convenient-life
fileName: multi-convenient-life
lang: cn
section: "最佳实践 > 多设备开发 > 一次开发，多端部署 > 多设备界面开发 > 多设备界面开发案例"
updated: "2026-11-30 08:00:31"
---
# 多设备便捷生活界面

#### 概述

本文从目前流行的垂类市场中，选择便捷生活类应用作为典型案例详细介绍“一多”在实际开发中的应用。一多便捷生活应用包含首页展示、商品展示、图文详情、视频浏览等功能。本文选择美食列表页、店铺页、商品详情页、图文详情页、视频页等作为典型页面进行开发，遵循多设备的差异性、一致性、灵活性和兼容性，帮助开发者掌握“一多”能力。

便捷生活类应用对垂类内的核心功能进行了独特设计，以展示更多商品选择：

- 店铺页，多端适配不同形态的弹窗用以进行商品规格的选择，贴合用户交互习惯。

- 商品详情页，使用滑动伸缩方式展示商品图，突出商品样式，解决多端大图展示问题。
- 图文详情页，以多种形式实现“一多”布局并加入图片放大和沉浸式浏览的交互设计，让用户有更好的浏览体验。
- 视频详情页，模糊显示直播背景，统一页面主题，实现沉浸式观看。

当前系统的产品形态包括手机、折叠屏、平板。下文将围绕这些产品形态，从UX设计、架构设计、页面开发三个角度，给出符合“一多”应用的参考样例，介绍“一多”便捷生活应用的最佳实践。

- UX设计章节介绍便捷生活应用的交互逻辑和设计要点，开发者可直接应用。
- 架构设计章节建议“一多”应用采用结构清晰的三层目录。
- 页面开发章节将页面划分为不同区域，按开发顺序介绍如何使用自适应布局和响应式布局实现不同的UI效果。

阅读本文前，开发者需熟悉[ArkUI（方舟UI框架）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkui)和页面开发的“一多”能力（参考[一次开发，多端部署概览](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-overview)）。下文将详细介绍它们在“一多”开发实践中如何使用。

#### UX设计

便捷生活类的多设备响应式设计指南，参见文章[便捷生活类](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/convenient-life-0000001957252465)。

#### 架构设计

HarmonyOS的分层架构包括产品定制层、基础特性层和公共能力层，构建清晰、高效、可扩展的设计架构。更多详情信息请参考[分层架构设计](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-layered-architecture-design)的逻辑设计。

#### 页面开发

本章介绍便捷生活应用中如何使用“一多”的布局能力，完成页面层级的一套代码、多端适配。下文将从不同页面展开，介绍每个页面区域使用到具体的布局能力，帮助开发者从0到1进行便捷生活应用的开发。

#### 布局能力

本节介绍不同页面的具体布局能力，帮助开发者进行便捷生活应用的开发。

**首页**

首页包含入口图标和商品卡片等页面跳转入口及商品推荐信息，帮助用户浏览和挑选商品。观察首页在不同设备上的UX设计图，可以进行以下设计：

- 将首页划分为5个区域，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 首页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/qaxPkmtsTviV68pDv7c36A/zh-cn_image_0000002193851384.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FADDC66C5E5CC7C265D4DD5A0EE79A5BCC2E4B4373B78699E4497C5C3E424B1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/X-EZbCmuTFqBVvRFFJBB4A/zh-cn_image_0000002193851504.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2D11026E99C2CAB492821A5AB4FE0730A77ABA78F5E9C3968468525303F2EF8) |  |
  首页的5个基础区域介绍及实现方案如下表所示：
  | 编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部功能区 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，在lg断点采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。 |
  | 2 | 菜单列表 | 使用[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件，借助栅格组件能力监听断点变化改变列数，设置aspectRatio属性实现缩放能力。 |
  | 3 | 秒杀列表 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力。 |
  | 4 | 商品列表 | 使用[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)容器，实现一列到多列的切换。在sm断点下依赖断点控制设置WaterFlow的columnsTemplate属性为2，在md断点下设置columnsTemplate为3，在lg断点下设置columnsTemplate为4。 |
  | 5 | 菜单导航栏 | 借助[栅格](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545)监听断点变化改变位置。 |

**美食列表**

美食列表页显示推荐美食。在大屏设备上，通过增加列数来优化布局，从而提升用户获取信息的效率。观察美食列表页在不同设备上的UX设计图，可以采取以下设计策略：

- 将美食列表页划分为3个区域，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 美食列表页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/yX9dzA0_TJORbQEGhosZuw/zh-cn_image_0000002194011128.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5264B8EF9AA44D035FA8E0F33EB7342B3AC1E2CFF76BE34D6FD1FCB523B74919) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/iH9YmQsPQiSvo5MUdNgyuQ/zh-cn_image_0000002229451305.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=E00DDDB9F17C4A5494BFD8349C2A8F6DE6C045C827619E32A635A19E190922F9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/5KmKsMj9Sa--yARET6ND2g/zh-cn_image_0000002193851516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B629E66946AA4DBC18699213C409F5C1513317A2765F443D66BBA48AC7564337) |
  美食列表页的3个基础区域介绍及实现方案如下表所示：
  | 编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部功能区 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，在lg断点采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)填充中间空白区域。 |
  | 2 | 菜单列表 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力。 |
  | 3 | 美食列表 | 响应式布局的[栅格](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545)布局，设置aspectRatio属性实现缩放能力。 |

**店铺页**

店铺页展示店铺信息和所有商品，侧边栏支持快速切换。用户可以选择商品规格，弹窗以不同形态显示，贴合操作习惯。观察店铺页在不同设备上的UX设计图，可以进行如下设计：

- 将店铺页划分为4个区域，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 店铺页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/cZRFc-vGRmKKO79w0iGajg/zh-cn_image_0000002193851508.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=468FC342EFB4A1E279ACEECA9A06A97195A0804AFB4679211973E172D293150E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/F3MPfku3TRuRELilr0eGLQ/zh-cn_image_0000002193851440.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=6AB86F232526F30A83C19949B3B6742D3FF98417DABAC27A44B84C4DC5C628A5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/Is2IHhxcRuOuBAii1U4DnQ/zh-cn_image_0000002194011060.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=04EA4C14EC10C4E6AFC35FF62A00FA4D2664A9B29FDFCBA93D7D85268120E5AA) |
  | 店铺页-侧边栏 |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/n7L2lzm5TjycKpnCjDwz7w/zh-cn_image_0000002229336785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=96FE5BCC5F98D34C460FB213B8AA10A7D514F7D50F6F41E5B4CCF1861BB543D0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/zblfOR1ESrOz3ivY2PL8XQ/zh-cn_image_0000002193851544.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E7A61161D2CA8FC77A1490DA371217C9E4FD8D2ECB2D8277F2D6104A0BDF49E) |
  | 店铺页-选规格 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/TbMWoxirT1CFixXj6Xl0sg/zh-cn_image_0000002229336777.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=32BB740FA133BE3FB8998AFBC7E8A604D151ADB39760910C65A1492F8014DA5B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/RO2RyaqtTyq48X3_AtXU8Q/zh-cn_image_0000002193851400.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E3FE91874BCF64E32BA2FE4D8F7297CDE6E2C2122C120437F092743040C576A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/PCGmJ7IBTgu8ynhTpI8P2g/zh-cn_image_0000002229336937.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DFF62A42DDD0152E901B255E673DE410091753E59BD354C3C4E898E4972F25E) |
  店铺页的4个基础区域介绍及实现方案如下表所示：
  | 编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 店铺信息展示区 | 在父元素上使用[Flex](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-flex)组件实现挪移布局和visibility属性实现样式切换。 |
  | 2 | 菜单列表 | 使用[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)组件嵌套[Scroll](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll)组件实现顶部页签嵌套列表。 |
  | 3 | 购物车 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，在lg断点采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。 |
  | 4 | 选规格弹窗 | 使用[bindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet)属性和[PopUp](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-popup)属性实现不同设备上的弹窗显示。 |
- 店铺信息展示区
  使用Flex属性的direction属性根据断点切换上下或左右布局。使用visibility属性根据断点切换显隐。
  ```
  Flex({
    direction: this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
    FlexDirection.Row : FlexDirection.Column,
    justifyContent: FlexAlign.Start
  }) {
    ShopHeader()
      .visibility(this.currentBreakpoint !== BreakpointConstants.BREAKPOINT_LG || this.ifShowSides ?
      Visibility.Visible : Visibility.None)
    ShopSideBar()
      .width(CommonConstants.THIRTY_SEVEN_PERCENT)
      .flexShrink(0)
      .visibility(this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
      Visibility.Visible : Visibility.None)
    ShopOrderList()
      .height(CommonConstants.FULL_PERCENT)
    // ...
  }
  ```
- 菜单列表
  使用Tabs嵌套Scroll组件实现菜单页签切换。
  ```
  Tabs({ controller: this.topTabsController }) {
    ForEach(this.tabsList, () => {
      TabContent() {
        ShopMenu().width(CommonConstants.FULL_PERCENT)
      }
    })
  }
  ```
  ```
  Row() {
    Column() {
      // ...
    }
    // ...
    Scroll(this.scroller) {
      Column() {
        // ...
      }
    }
    // ...
    .nestedScroll({ scrollForward: NestedScrollMode.PARENT_FIRST, scrollBackward: NestedScrollMode.SELF_FIRST })
  }
  ```
- 选规格弹窗
  在sm和md时使用bindSheet（半模态转场）组件实现。在lg规格屏幕使用PopUp实现跟手弹窗。
  ```
  Text($r('app.string.select_specification'))
  // ...
    .onClick(() => {
      if (this.currentBreakpoint !== BreakpointConstants.BREAKPOINT_LG) {
        this.showPop = true;
      } else {
        this.showPopUp = true;
        this.showPopUpChange = true;
      }
    })
    .bindSheet($$this.showPop, this.popBuilder(), {
      height: SheetSize.FIT_CONTENT,
      backgroundColor: Color.White,
      title: {
        title: $r('app.string.select_specification')
      },
      maskColor: $r('app.color.forty_black')
    })
    .bindPopup(this.showPopUp, {
      builder: this.popBuilder,
      placement: Placement.Left,
      width: $r('app.float.popup_width'),
      mask: { color: $r('app.color.forty_black') },
      onStateChange: (e) => {
        if (!e.isVisible) {
          this.showPopUp = false;
        }
      }
    })
  ```

**商品详情**

商品详情页展示商品信息，加入上下滑动查看完整商品缩略图的交互设计，使商品全貌展现更直观。侧边栏可查看商品，交互更便捷。观察商品详情页在不同设备上的UX设计图，可以进行以下设计：

- 将商品详情页划分为3个区域，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 商品详情页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/xi4g7IryRw6TvsLUVW4pAQ/zh-cn_image_0000002193851500.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=EED2A634EE4F0AAE35BB11701D94496FA232EC49053E020A605A4318FB03E48D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/RndhoY48SO2sJrlKZd1SvQ/zh-cn_image_0000002229451365.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5398E086A0C1734C8E79CFCE3A393720482CD59DD6F8D473A8398241318A55B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/O6yaJEoGRsimwcjUIwn6nA/zh-cn_image_0000002194010996.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7585186E27E7644B114FF24597FC1F3B749DA23CE909117B2A23ED9BF54378A5) |
  | 商品详情页-侧边栏 |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/zYuCkSsQQT6VEgXmrkmYhA/zh-cn_image_0000002194010948.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B05DC504CB0CE28D01FF407FAC6D7290DE45BD0686E55F514B638CADAF821CC6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/nw-O5bP2TneF0W_zoSbWmA/zh-cn_image_0000002229336941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C107F4918CD6882D2F69ACFD356C39F29C93D55595261F43B67C6CB7C0F6A48B) |
  商品详情页包含3个基础区域，具体介绍及实现方案如下表所示：
  | 编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 商品信息展示区 | 绑定onScrollFrameBegin()监听滑动，改变图片高度，实现上下滑动查看缩略图的交互效果。 |
  | 2 | 商品信息区 | [Column](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-column)组件实现，内部使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。 |
  | 3 | 购物车 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。 |
- 效果图-交互动画（上下滑动查看完整缩略图）
  绑定onScrollFrameBegin()监听滑动，以改变图片高度：
  ```
  @State ifPictureExpansion: Boolean = false;
  @State imageHeightExtension: number = 0;
  @State imageHeightFold: number = 0;
  @State imageHeight: number = 0;
  // ...
  build() {
    NavDestination() {
      Scroll(this.informationScroller) {
        GridRow({
          columns: this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
          BreakpointConstants.GRID_ROW_COLUMNS[2] : 1
        }) {
          GridCol({
            span: this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG && !this.ifShowSides ?
            BreakpointConstants.GRID_COLUMN_SPANS[7] : 1
          }) {
            if (this.currentBreakpoint !== BreakpointConstants.BREAKPOINT_LG || this.ifShowSides) {
              DishHead({
                ifPictureExpansion: this.ifPictureExpansion,
                imageHeightExtension: this.imageHeightExtension,
                imageHeightFold: this.imageHeightFold,
                imageHeight: this.imageHeight
              })
            } else {
              DishSideBar()
            }
          }
  
          // ...
        }
      }
      // ...
      .onScrollFrameBegin((offset: number, state: ScrollState) => {
        if (!this.ifPictureExpansion && offset < 0) {
          this.imageHeight = this.imageHeightExtension;
          this.ifPictureExpansion = true;
          return { offsetRemain: 0 };
        } else if (this.ifPictureExpansion && offset > 0) {
          this.imageHeight = this.imageHeightFold;
          this.ifPictureExpansion = false;
          return { offsetRemain: 0 };
        } else {
          return { offsetRemain: offset };
        }
      })
    }
    // ...
  }
  ```

**微详情页**

微详情页显示推荐商品信息，不同设备上列数不同，以增加信息量。观察折叠屏上的UX设计图，可进行以下设计：

- 效果图如下：

| 示意图 | sm | md | lg |
| --- | --- | --- | --- |
| 微详情页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/HzBy1CFORtqwczbtpD8OPQ/zh-cn_image_0000002193851452.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=387234D7CB2DDF44CF907FEA7A85289F16BA94AF57A4D9831F8799192994601D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/OvApZqPmR2WuDjNfB96niQ/zh-cn_image_0000002194011044.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9D10D772B3A736CC523089A8706523EA2C35D8B2081806B977C82C020659411) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/u13H8nImR5mb7OGzZTpPeg/zh-cn_image_0000002229451421.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=E40159BA20787C080D149195E4510EE4FEC1D6BE1FBCC047777D55376569FD1E) |

| 简介 | 实现方案 |
| --- | --- |
| 微详情页 | 使用[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)容器，实现一列到多列的切换。在sm断点下依赖断点控制设置WaterFlow的columnsTemplate属性为1，在md断点下设置columnsTemplate为2，在lg断点下设置columnsTemplate为3。 |

**电影列表页**

电影列表页展示推荐的电影信息，为LG规格的屏幕提供了三种设计范式，开发者可自行选择参考。观察电影列表页在不同设备上的UX设计图，可以进行如下设计：

- 将电影列表页划分为3个区域，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 电影列表页-范式1 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/ihKgaWATSyiLC7Ql9CxTEw/zh-cn_image_0000002229451325.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=39E80369FB9C740B13F0712BD36B3711357F0CF443E10DBEDECB4129A5AA777E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/FZA_CRA1Tm6-EPKFNBeiPg/zh-cn_image_0000002229336909.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AC55A158B213B225299AB94489203367D754DCE6B4DB60696B85E836174B9E0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/PU8vZzOLT7CJVtj0neu4Fg/zh-cn_image_0000002229451373.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F353CFDEFF176E091387E1BB6CC056E6A6A58D70BDE148D839CAC61A38DD2FB) |
  | 电影列表页-范式2 |  |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/i8cmWsN1QnebUJLJ2gUYtg/zh-cn_image_0000002194011024.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=98C41FA4DAC19D4A09A00CBC8139976779DD67EB8C2C21545384F84E79A950CF) |
  | 电影列表页-范式3 |  |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/vzAmLz91RPqO40Pjg7NWJQ/zh-cn_image_0000002193851488.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF78C9F254477158FA0814AA39A8A28924E1077382C86FB45CE589F98EEAA2A9) |
  电影列表页的3个基础区域介绍及实现方案如下表所示
  | 编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部功能区 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。 |
  | 2 | 即将上映 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力，通过listDirection调整方向。 |
  | 3 | 正在热映 | 使用[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)容器，实现一列到多列的切换。在sm断点下依赖断点控制设置WaterFlow的columnsTemplate属性为1，在md断点下设置columnsTemplate为2，在lg断点下设置columnsTemplate为3。 |

**电影简介页**

电影简介页展示电影的具体信息，在LG规格的屏幕上采用左右布局，充分利用空间。观察电影简介页在不同设备上的UX设计图，可进行如下设计：

- 将电影简介页划分为3个区域，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 电影简介页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/10dQTuh1RwOHZqsy26S2Dg/zh-cn_image_0000002193851460.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=30E8B81263BC8EA4FD6E47DCA4A3CC6CBCB265096A9C4999EC8148338C30DD1B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/wRPoQqzrRvusd53I1JwTuQ/zh-cn_image_0000002229336925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1CD6C6DFB3322E0A04E03245F8413E3FDB5191E81DCE8CB5E887F852A5FD77A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/tc2Wx7UsQRSXAjf4bzUmMQ/zh-cn_image_0000002194011032.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE262A0756FE360727B02AA66F4FBA3FEBE2DB6B3FC52620E2162DC20B238AC1) |
  电影简介页的3个基础区域介绍及实现方案如表所示：
  | 编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部功能区 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸。 |
  | 2 | 电影信息 | 利用响应式布局的栅格布局，使用[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件实现挪移布局，设置aspectRatio属性实现缩放能力。 |
  | 3 | 电影详情区 | 使用tabs嵌套column，不同模块标题使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。同多设备长视频界面搜索发现，内容使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力。 |

**选影院页**

选影院页展示影院列表供用户选择，并提供电影海报预览。观察选影院页在不同设备上的UX设计图，可以进行以下设计：

- 将选影院页划分为3个区域。效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 选影院页-范式1 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/x7o2vzIwQJ6MqpBRhe7zAQ/zh-cn_image_0000002229451277.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDA0D467AAB471A53648E33DB36CEE18DAAF1F7D8D051A11BE3BE1F5D50A3424) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/MQksVVPTS2WRYE7AoArMWg/zh-cn_image_0000002229336733.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=521986C3D42F4E90962A95E9950E257D062C18CC977BF5DD9CC675AA192D1CE9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/5GDNaznDRv63yXkr9_6k7g/zh-cn_image_0000002194011112.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB436285EDB92843FA562434F9CE1D687D920B93A04FC251501D3AFA33BC39E3) |
  选影院页面的3个基础区域介绍及实现方案见下表：
  | 编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部功能区 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸。 |
  | 2 | 电影海报 | [Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)组件，指定displayCount属性实现占比能力，设置aspectRatio属性实现缩放能力。 |
  | 3 | 电影列表 | 使用[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)组件+[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件，实现重复布局。 |

**首页-推荐页**

首页-推荐页展示推荐的图文简略信息，不同设备上以不同列数呈现，增加信息量。观察首页-推荐页在不同设备上的UX设计图，可以进行如下设计：

- 将首页-推荐页划分为3个区域，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 首页-推荐页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/Qh6APLC9SAOLd7wv8cXssw/zh-cn_image_0000002193851448.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=266750C45753BF7D89D3BB8BBA6FF9A44D9293547F01B42F5C5A4974F3D575FF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/y6hGLoZyQjCaGb6WK6n2rg/zh-cn_image_0000002194010952.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=341C78DDF9B8500CA776CF2C8721CFF3D92A14EF9376D35ECE1BC279A5971425) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/mVKfUhIoRRa35c6twJFfMA/zh-cn_image_0000002193851412.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3F7430789EE3959CB571211B5C2FB12134622A85D5C30D1576C7D9FA5753FC7) |
  推荐页的3个基础区域及其实现方案见下表：
  | 编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部功能区 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。 |
  | 2 | 推荐展示区 | 使用[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)容器，实现一列到多列的切换。在sm断点下依赖断点控制设置WaterFlow的columnsTemplate属性为2，在md断点下设置columnsTemplate为3，在lg断点下设置columnsTemplate为4。 |
  | 3 | 菜单导航栏 | 通过监听断点的变化来调整菜单导航栏的位置。 |
  **首页-关注页**
  首页-关注页展示用户的关注列表及其最新发布的图文信息。提供了三种范式，开发者可自行选择参考。观察首页-关注页在不同设备上的UX设计图，可以进行如下设计：
  - 将首页-关注页划分为4个区域，效果图如下：
    | 示意图 | sm | md | lg |
    | --- | --- | --- | --- |
    | 首页-关注页-范式1 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/NeVR1byRQGqvrW-jqZsVpQ/zh-cn_image_0000002229336821.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE24C07ED4AD7916BEC13168FA9C51722A68AE690E5C49FEFB269A6D231FB076) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/6zBJiwplS3-_MoJaS1uTvQ/zh-cn_image_0000002193851496.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F33D48D1AA3CEE55D376CD613FBB3007C2B1D59C73F97FBEF9CE6969DB3BFF9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/xOu6AcPaSwWMUVZzNBl02Q/zh-cn_image_0000002229336793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=30A2F2D9439520DBBC7BA043EC378E7446B90BB64AF2B6A5A49DF47C5B8CC1C6) |
    | 首页-关注页-范式2 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/T9eCs44hR3aGmjo9jBk3LQ/zh-cn_image_0000002193851444.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=3347F837BD4257B1D90E1CA3842E8E82B7AB62C0E583DFE7BE2F2A7A5DA6763D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/OrIGrDacRFGlwHpNqS8cyg/zh-cn_image_0000002193851372.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=54E0FF12FDEC52BB1C46B00C598D8266C19EFD775E4C294C1C0D83E2CE3BBA0D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/xG_bPGBxTwyja0zwR4HKFQ/zh-cn_image_0000002229336781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0EDF9D1DA96DAD4532A14BAC0FEFE92883384510E121662CFCD3E2AFE092028) |
    | 首页-关注页-范式3 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/NL4SzP3JQ_Ok9CZRQBeb6Q/zh-cn_image_0000002229451261.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EA55F72E7D1812A0D883DD9197A1C41F43B9AC6B8609E67ECC97CA19A6987C0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/ymTslMfSS4-Kpq6G0wgRlg/zh-cn_image_0000002229336765.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=53BA9ED521C4BFE553D2CD375DCD673C454EBC540D0A39F1D686CD39B716EDDB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/vMoKGB82S7u0oKW2mWf2wA/zh-cn_image_0000002194011088.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=776ADD8A50F76912F55F8A1FC3AD42CB8465F544A5F095EFFF00CD6859745E6F) |
    首页的4个基础区域介绍及实现方案见下表：
    | 编号 | 简介 | 实现方案 |
    | --- | --- | --- |
    | 1 | 顶部功能区 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。 |
    | 2 | 关注列表 | [List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现延伸能力。 |
    | 3 | 关注详情 | 使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现重复布局。 |
    | 4 | 菜单导航栏 | 通过监听断点的变化来调整菜单导航栏的位置。 |

**短视频详情页**

短视频详情页提供视频播放及相关功能按钮，支持边看视频边看评论的页面设计。观察短视频页在不同设备上的UX设计图，设计如下：

- 将短视频页划分为4个区域，具体效果如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 短视频详情页-范例1 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/50Mf-1dXQKS2_e-_et-ncQ/zh-cn_image_0000002229451357.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=37BB85CEE724948290AF84D0BD7630E0EC9063F34E5A28A1DCCB762E55C5BB91) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/shBrV8zOSnaWSC583FbvFg/zh-cn_image_0000002193851472.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F4AFA14F703563109130790624D6B551F74CA9006EE5CACC15DAD01CB667BCB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/-WDk6o5CS4SGe35qQR4qVA/zh-cn_image_0000002193851464.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=172AA37DC231F74F95672BD1792A4EFDD2C97A49DFA645BA0167858023BEDBD6) |
  | 短视频详情页-范例2 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/rEzTLuS0R225ac0EWPNFtw/zh-cn_image_0000002194011092.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2E584361D33980D84C947336815C8D829085753BBD7BCC2A3C40D8231F6EE3D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/NKKKr_NDRSGnpzMLfU8iJg/zh-cn_image_0000002229451273.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1618CCB1086705D962F553D375BF676A5418D22DA70B95BC10496C8D8A887A9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/GH1JT-15RbarXZRiR6Wh7A/zh-cn_image_0000002194011140.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB03602CBFFDF95C1C98793AAFB61E7B53E0C19B47A7AB1B9641F4CAB97F7AF3) |
  | 侧边栏-评论 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/NojoL6pvScGmY9azSkQhyA/zh-cn_image_0000002229451361.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A014075FD5D8D708D547B3BB2F08C5658030AA52D9201D410C96546B9E35989) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/kSbYOE-uQIK5Y77mlVpyCQ/zh-cn_image_0000002193851364.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEE211E35383F9C93714097D1737443C93C769A6C233FFFC5472E628867FCE6D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/okSRo9vZT9aephnYpqgwnw/zh-cn_image_0000002229451317.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F5FCB963BA6666DD03D44ADC8BE8A19CCFF05401A1CF14A77B9C83E0A7BAFFB) |
  | 短视频详情页-标签页信息栏 |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/PiTFNyxmSUu3HTqvvaTimg/zh-cn_image_0000002229336745.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BEABACF5A4AC1AA62FC331EEFEE57B039D48FEDACB1FF8E049A785DAC8E4C3F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/GJO7HN0VT0istCwZQCFcOQ/zh-cn_image_0000002229451297.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EC5B4FC5E91994FF9162F778943CFE6D8761E6FEF4868B2D866B85503085E90) |
  短视频详情页包含4个基础区域，具体介绍及实现方案如下表所示：
  | 编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 短视频展示区 | 使用[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-stack)组件实现Video组件和Text组件、Image组件的堆叠效果，其中Video组件使用.align(Alignment.Center)实现居中。 |
  | 2 | 菜单导航栏 | 通过监听断点的变化来调整菜单导航栏的位置。 |
  | 3 | 视频评论区 | 使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现重复布局，在sm规格使用bindSheet实现半模态，在md和lg规格下使用[Row](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-row)组件呈左右布局。 |
  | 4 | 标签页信息栏 | 使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现重复布局。 |

**直播页**

直播页播放直播并展示用户评论，背景使用模糊图片以增强观看体验。观察直播页在不同设备上的UX设计图，可以进行以下设计：

- 直播页划分为3个区域，具体效果如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 直播页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/pfvDWF-STBi8yzlZjfOyZQ/zh-cn_image_0000002229451309.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=8688ADD0BBCC11864320FA825B71C0BE912C2A7115E7DC5144D285A406358979) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/49kjvA6xTAWmwLrjH_lFXg/zh-cn_image_0000002193851468.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0FCC3383AB3BC2C54C8B803711A686BD539608B18636B80BFA34D45FACF41AC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/PkdTHzmCT4O6vKkbK2ME_g/zh-cn_image_0000002229336805.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE506D4BCDEF2272EF665C199F806ECFEFD9CFC8AC3C3749524F5E8F2D578455) |
  直播页的基础区域介绍及实现方案如下表所示：
  | 编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 直播区 | 使用[Stack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-stack)容器组件实现Video组件和Text组件、Image组件的堆叠效果，其中Video组件使用.align(Alignment.Center)实现居中，背景模糊效果参考下方代码。 |
  | 2 | 评论区 | 使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现重复布局。 |
  | 3 | 评论输入区域 | 使用[TextInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textinput)组件实现。 |

- 直播区-背景模糊效果
  ```
  SideBarContainer(SideBarContainerType.Embed) {
    LivingComments()
      .width(this.currentBreakpoint === BreakpointConstants.BREAKPOINT_LG ?
      CommonConstants.FORTY_PERCENT_STRING : CommonConstants.THIRTY_SEVEN_PERCENT)
    LivingHome()
  }
  .width(CommonConstants.FULL_PERCENT)
  .backgroundImage($r('app.media.fm2_img'))
  .backgroundBlurStyle(BlurStyle.BACKGROUND_THICK, {
    colorMode: ThemeColorMode.DARK,
    adaptiveColor: AdaptiveColor.DEFAULT
  })
  .backgroundImageSize({
    width: CommonConstants.FULL_PERCENT,
    height: CommonConstants.FULL_PERCENT
  })
  ```

**图文详情页**

图文详情页展示商品具体信息。观察不同设备上的UX设计图，可以进行如下设计：

- 将图文详情页划分为7个区域，效果图如下：
  | 示意图 | sm | md | lg |
  | --- | --- | --- | --- |
  | 图文详情页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/0JfraIhySXCD3zt6bZg9Vw/zh-cn_image_0000002194010956.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=0851C1878CFBA1294AD580BA56E911FADB607751A6EA5315CCCAF04BC7A78516) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/0EZrX3VeR9OPxoA34XvSiw/zh-cn_image_0000002193851528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FD9B464BDFDDA4090199B4B9B421631519FCE04F7FD1ED0F376483392604ED2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/pW5EpqrHRcascO3mJQumug/zh-cn_image_0000002229336737.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=229A151673616437A59F2D5090BE596D0341E5B42E038078FC6A6E2E0ED0B8E7) |
  | 图文详情页-上图下文 |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/4rUTo9apTWWvhFxh8pi40A/zh-cn_image_0000002229451289.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=06248284631A3F021F5E695BC387F77D3556DD4BB2C953C4AA9B3FDEE85CE184) |  |
  | 侧边栏-商品详情 |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/TyReV5MxS2yQkdpTL2Wf9g/zh-cn_image_0000002194011064.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=62F0C629436D890FB3591AD9EC89900D1E50F789263E918D8E9DD60DE75D5B17) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/bvPK0r3FTASk-WX4Kz9hZA/zh-cn_image_0000002194011040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9A4D0826F6DF952713F37A662A99599ADF9D845B191B656294F2B905B0EA688) |
  | 侧边栏-个人主页 |  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/l5s-2nEJTAisRm2r0KrmIA/zh-cn_image_0000002229451337.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FA4CE71FA570DF94D1B2C7D6B76A5E16B128440D4FC247F5AFDDD2D2B71B94E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/KpRfqqJ5RI-wJcPByAK9rg/zh-cn_image_0000002229451257.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9995C71CED68930CC4530C5AA2964C1863FBB8B3BD596FCA2FCAD839B6E54BA0) |
  图文详情页的7个基础区域及其实现方案如下表所示：
  | 编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 顶部功能区 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸，同时采用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充中间空白区域。 |
  | 2 | 图片展示区 | [Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)组件，设置aspectRatio属性实现缩放能力。 |
  | 3 | 文章详情 | 使用column组件展示文章详情。 |
  | 4 | 底部功能区 | 使用[拉伸能力](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-adaptive-layout#拉伸能力)结合断点控制元素尺寸。 |
  | 5 | 评论区 | 使用TextInput组件实现。 |
  | 6 | 商品详情 | 使用column组件，设置aspectRatio属性实现缩放能力。 |
  | 7 | 个人主页 | 使用[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件实现重复布局。 |
- 上图下文有三种范式，可以通过调节swiper展示
  | 范式一 | 范式二 | 范式三 |
  | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/btEzTsFkSwaBNiJyA99z7Q/zh-cn_image_0000002229451405.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=37B81E50D75F00670B81FBBEAC844199569AF74546E976D3106A96699DC7D754) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/rkb5x8XdTlKuQM9HXr0mIQ/zh-cn_image_0000002229451249.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=34CE8DAD47245BF802AC68DEDC75DA76483F4DECA3330A97F190F6B9DB0C7674) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/l_ZvxBZZSq-wmW_8-uqVOQ/zh-cn_image_0000002194011012.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE4B20618EF1689645ABC8FBF08DC5A65E482E385F6B4694A7B4178DFB1AA1B1) |
- 交互效果
  | 点击缩放 | 双指滑动缩放 | 上滑沉浸式浏览 |
  | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/MXoQaIlVT16zsIlLjg7dfw/zh-cn_image_0000002194011056.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=7286EC6FB32083C34E4624C043D92D76EC1913783FFF349B9F21A56F56A407E4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/-Ss3RY8xRwW1pURDI9WTSw/zh-cn_image_0000002229336921.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBFBFB47D8C5C3FD5317A6DCC14823787FEEE960477050E226BB2D19D9E53B8D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/0cbqv7A5SvSxmnYe3u9kIA/zh-cn_image_0000002193851512.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BE36CAA96DCED5E068B2728B651659F63708DF14F9E05613E49F5F575CE4148) |
  ```
  Image(item)
  // ...
    .onClick(() => {
      this.getUIContext().animateTo({
        duration: CommonConstants.ANIMATE_DURATION,
        curve: Curve.Friction
      }, () => {
        this.isFullScreen = true;
        this.fullImageIndex = index;
      });
    })
    .gesture(
      PinchGesture({ fingers: 2 })
        .onActionUpdate((event: GestureEvent) => {
          this.getUIContext().animateTo({
            duration: CommonConstants.ANIMATE_DURATION,
            curve: Curve.Friction
          }, () => {
            this.isFullScreen = true;
            this.fullImageIndex = index;
          });
        })
    )
  ```

#### 示例代码

- 多设备便捷生活界面
