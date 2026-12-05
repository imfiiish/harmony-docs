---
title: "页面布局场景"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout
fileName: bpta-multi-device-page-layout
lang: cn
section: "最佳实践 > 多设备开发 > 一次开发，多端部署 > 多设备界面开发 > 界面布局响应式变化"
updated: "2026-11-30 07:59:38"
---
# 页面布局场景

HarmonyOS基于“一次开发，多端部署”的理念设计了响应式布局，旨在帮助开发者高效构建适应不同设备的应用界面。系统通过统一的UI框架、响应式布局能力——[断点](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301)和[栅格](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1061332817545)，让应用页面能够根据代码的差异化实现自动适应从手机、折叠屏、平板到电脑等各种终端形态。

响应式布局方式包含四种：[重复布局](#section381193213517)、[分栏布局](#section11897247142110)、[挪移布局](#section454920411796)和[缩进布局](#section74801750591)。

本文将从页面布局场景的角度，通过典型布局场景的示例，展示不同横向断点下界面的展示效果，并详细说明在多设备上的实现方案。本文主要覆盖手机、折叠屏、平板和电脑设备，旨在帮助开发者高效实现跨端布局开发。

| 响应式布局方式 | 布局示例 | 典型布局场景 | 实现方案 |
| --- | --- | --- | --- |
| [重复布局](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-responsive-layout-method-0000001795698449#section198611812185) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/CXt-6BtTSDmWiPUmUCUXSA/zh-cn_image_0000002477212786.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=443005037DE0EB2071E7718795424E99BED430CF551FA6D04495BDE94CDEFC2C) | 列表布局 | List组件+断点 |
| 瀑布流布局 | WaterFlow组件+断点 |  |  |
| 轮播布局 | Swiper组件+断点 |  |  |
| 网格布局 | Grid组件+断点 |  |  |
| [分栏布局](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-responsive-layout-method-0000001795698449#section20649152191817) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/-XOph9VcSgmjPT2FS5AKeg/zh-cn_image_0000002669706430.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B99EA35D231656A0CBF0963499168D36DC95C91186098019573BB7ECBD0B625) | 侧边栏 | SideBarContainer组件+断点 |
| 单/双栏 | Navigation组件+断点 |  |  |
| 三分栏 | SideBarContainer组件+Navigation组件+断点 |  |  |
| [挪移布局](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-responsive-layout-method-0000001795698449#section114691379188) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/QgholIRgTRu8_OyVUUp9eQ/zh-cn_image_0000002669546576.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C1F709114F5085AB52264FE6A908EB26649FC9AD678CE18194BEB2990A1A457) | 插图和文字组合布局 | GridRow/GridCol组件+断点+栅格 |
| 底部/侧边导航 | Tabs组件+断点 |  |  |
| [缩进布局](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-responsive-layout-method-0000001795698449#section19655124713115) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/Joz65xtIR2-Kwt8uPwFHNg/zh-cn_image_0000002509292751.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D95618D3C4293836938CCC686B41AD1C84C6B67BD4613CB62B89D5350D145D1F) | 单列列表布局 | GridRow/GridCol组件+断点+栅格 |

#### 重复布局

重复布局是指在空间充足时，重复使用相同或相似的结构、组件或排列方式，用以展示更多内容、保持视觉一致性并提高用户体验。常用的重复布局包括列表布局、瀑布流布局、轮播布局和网格布局。

#### 列表布局

列表布局基于横向断点，动态调整列数以实现重复布局。

**布局效果**

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 属性 | 单列列表 行间距8vp | 双列列表 列间距12vp 行间距12vp | 三列列表 列间距12vp 行间距16vp |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/0uFnO2StRsuWmKLaCX_Xlw/zh-cn_image_0000002509087129.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=284E78265E01F7325395293CDE23494B4371F744DA4D994B55EF9E31679AD327) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/VERDiBvkR3i-693_vdZSCA/zh-cn_image_0000002509087131.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDF57F0A4B6AE7004B11AAE6973A46F7837E37EF12C67E053863D075237F6F75) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/4Wt0L0lBSsa6CeRDnGLbvA/zh-cn_image_0000002477007158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB8AE29CB4F5FC6F325D64B010A3029D56252BD018FB78BC60AA5AFBD34F5259) |

**实现方案**

设置不同横向断点下，[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件的lanes、space属性实现目标效果。

**示例代码**

```
List({
  space: new WidthBreakpointType(8, 12, 16, 16).getValue(this.mainWindowInfo.widthBp),
  scroller: this.listScroller
}) {
  // ...
}
.scrollBar(BarState.Off)
.lanes(new WidthBreakpointType(1, 2, 3, 3).getValue(this.mainWindowInfo.widthBp), 12)
```

#### 瀑布流布局

瀑布流布局基于横向断点，动态控制列数以实现重复布局。

**布局效果**

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 属性 | 双列布局 | 三列布局 | 四列布局 |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/i-H5-t05TEmt_fclqU3w0A/zh-cn_image_0000002477167134.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A6D17A60FE63E5CBA199B1CBE13BB8D1682096F1EB3C0591AE34685137E2E00) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/uGmsh0muSTGbb2LiZ3mEMg/zh-cn_image_0000002509247103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A73A0794F790A37023A540D61EF28D4FEF3C19E9A04FE031762D11190979EBB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/t4PzK098SFW9FjMzS3C8Fg/zh-cn_image_0000002477167142.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=68F47ECB00C2C294CE072F6938C85D30E3B98DD5327F6151FD612A9BEDEDD3DD) |

**实现方案**

设置不同横向断点下，[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)组件的columnsTemplate属性实现目标效果。

**示例代码**

```
WaterFlow() {
  LazyForEach(this.dataSource, (item: number, index: number) => {
    FlowItem() {
      Row() {}
      .width('100%')
      .height('100%')
      .borderRadius(16)
      .backgroundColor($r('app.color.common_background'))
    }
    .width('100%')
    .height(this.itemHeightArray[index])
  }, (item: number, index: number) => JSON.stringify(item) + index)
}
.columnsTemplate(`repeat(${new WidthBreakpointType(2, 3, 4, 4).getValue(this.mainWindowInfo.widthBp)}, 1fr)`)
.columnsGap(12)
.rowsGap(12)
.width('100%')
```

#### 轮播布局

轮播布局基于横向断点，动态控制视窗内显示元素的个数以实现重复布局。

**布局效果**

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 属性 | 展示一个元素 无前后边距 显示圆点指示器 | 展示两个元素 前后边距12vp 不显示圆点指示器 | 展示三个元素 前后边距64vp 不显示圆点指示器 |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/tpbOBXzzTn6s0vYXExnMdw/zh-cn_image_0000002509247113.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=69D85596703B0B43AC20488B7CE97ECA4FAC457774284E5885068FA218A23EAB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/OUkoD6BgSuyHtCL47xVp8g/zh-cn_image_0000002509087149.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=46F74681E58065D247BF98F14C75FAC0E8EE1D0C472367D14FAEB743EFA07137) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/3sEvPTYVTbqC6dEIBEn71w/zh-cn_image_0000002477007180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A5EAE185B3F190AFBD9F2ED5B840448FD8D3A27F0434D1DEE43CBE681A1D192) |

**实现方案**

设置不同横向断点下，[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)组件的displayCount、prevMargin、nextMargin和indicator属性实现目标效果。

**示例代码**

```
Swiper() {
  // ...
}
.displayCount(new WidthBreakpointType(1, 2, 3, 3).getValue(this.mainWindowInfo.widthBp))
// Setting the navigation point Style of the swiper.
.indicator(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_SM ? Indicator.dot()
  .itemWidth(6)
  .itemHeight(6)
  .selectedItemWidth(12)
  .selectedItemHeight(6)
  .color($r('app.color.indicator_color'))
  .selectedColor(Color.White) : false
)
// The sizes of the front and rear banners on the MD and LG devices are different.
.prevMargin(new WidthBreakpointType(0, 12, 64, 64).getValue(this.mainWindowInfo.widthBp))
.nextMargin(new WidthBreakpointType(0, 12, 64, 64).getValue(this.mainWindowInfo.widthBp))
```

#### 网格布局

网格布局基于横向断点，动态控制列数/行数以实现重复布局。

**布局效果**

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 属性 | 网格2行2列 | 网格2行3列 | 网格2行4列 |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/G0E9VLDuSgOVfAm3AAx8Rg/zh-cn_image_0000002509087163.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF517C1DB9DBEE61B8ABC625C926DBF103147C191FB1AC3F288CBEB4618A36EB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/K6t7RVuKT2m5NlvxppVfkQ/zh-cn_image_0000002477007190.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A685CD4458B71137332173879B958357369DFE67C8D7DF27646C9333BDCCAC97) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/4XMC-82NQc64FWMP3MeOAw/zh-cn_image_0000002509247141.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=C404CCB354573F576420848FDCF84B03467DC642394637BDBBE675B695871C28) |

网格布局将容器按行和列划分为规则的网格，每个子组件严格对齐，实现均分和占比能力，详情请参考[创建网格 (Grid/GridItem)](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-create-grid)；瀑布流布局子组件高度支持自定义，无需对齐，适合展示高度不一的内容，详情请参考[创建瀑布流（WaterFlow）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-create-waterflow)。

**实现方案**

设置不同横向断点下，[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件的columnsTemplate属性实现目标效果。在不设置Grid组件行数的情况下，行数 = 展示元素数量 / 列数。Grid组件其他布局模式，请参考[rowsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#rowstemplate)。

**示例代码**

```
@Component
export struct GridView {
  @ObjectLink mainWindowInfo: WindowInfo;
  // ...

  build() {
    Scroll() {
      Column() {
        // ...
        Grid() {
          // ...
        }
        .width('100%')
        .columnsTemplate(`repeat(${new WidthBreakpointType(2, 3, 4, 4).getValue(this.mainWindowInfo.widthBp)}, 1fr)`)
        .columnsGap(12)
        .rowsGap(12)
      }
      // ...
    }
    // ...
  }
}
```

#### 分栏布局

分栏布局是指在空间充足时，将窗口划分为两栏或三栏，用于展示多类内容。常见的分栏布局包括侧边栏、单/双栏和三分栏。

#### 侧边栏

侧边栏基于横向断点，动态控制侧边栏是否显示，实现二分栏布局。

**布局效果**

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 属性 | 默认不显示侧边栏 侧边栏浮在内容区上 侧边栏宽度80% | 默认显示侧边栏 侧边栏和内容区并列展示 侧边栏宽度50% | 默认显示侧边栏 侧边栏和内容区并列展示 侧边栏宽度40% |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/y_Fep8B9RPiNMsT99RYbmw/zh-cn_image_0000002509087121.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DA6AF79A17900AF468835915171668A6296B2FE51EEBEB629AFE790629F6DF3)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/FRZ-AdOFTTmTpSrFwaW9DA/zh-cn_image_0000002477007150.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=691C994096321A6240FF1347F9E1BA395DD6BAD9EE69DDE14E72C9BD2C738CDA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/CS_MRessQe-G6qVLjp4jkw/zh-cn_image_0000002477167128.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=3184463D32C5FB5E010A391F4CA53F93503ADFC986879CFC6D518767C14791A6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/4CO2OnrRS7OM-qtRh5Edug/zh-cn_image_0000002509247093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B37D3C65C4B0EEB97793EF2A692BD4B3212B1BB5EA13DE16F02EB4AABA393F6) |

**实现方案**

在不同横向断点下，动态控制[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)组件的showSideBar和sideBarWidth属性实现目标效果。

**示例代码**

```
SideBarContainer(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_SM ? SideBarContainerType.Overlay :
  SideBarContainerType.Embed) {
  Column() {
    // ...
  }
  .backgroundColor($r('app.color.common_background'))

  Column() {
    // ...
  }
  .backgroundColor('#FDBFFC')
  .padding({
    top: this.getUIContext().px2vp(this.mainWindowInfo.avoidSystem?.topRect.height) + 12,
    bottom: this.getUIContext().px2vp(this.mainWindowInfo.avoidNavigationIndicator?.bottomRect.height),
    left: 16,
    right: 16
  })
}
.showSideBar(this.isShowingSidebar)
.sideBarWidth(new WidthBreakpointType('80%', '50%', '40%', '40%').getValue(this.mainWindowInfo.widthBp))
.controlButton({ top: this.getUIContext().px2vp(this.mainWindowInfo.avoidSystem?.topRect.height) + 12 })
```

#### 单栏与双栏

单/双栏基于横向断点，动态控制导航栏的显示模式，实现二分栏布局。

**布局效果**

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 属性 | 导航栏和内容区单栏显示 | 当设备宽度≥600vp，高宽比<1.2时，导航栏和内容区分栏显示 导航栏与内容区推荐比例1:1 | 当设备宽度≥600vp，高宽比<1.2时，导航栏和内容区分栏显示 导航栏与内容区推荐比例1:2 |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/lNBSPbc8Rhqa9Hx0MFcKog/zh-cn_image_0000002477167182.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D37AB396EB89FAF16DC11536B84C764A578001E371BE2000607E8F114FFDDD30)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/DLa_mNfxQ3WfVNpxj53JrA/zh-cn_image_0000002477007204.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8E1392589CAC6308F021E02CEC993FA3CF4F30683993E09CA774848A33C7A67) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/WTIpcGAzTayINBGjkEbapA/zh-cn_image_0000002477167186.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA884655069F8C6F8E1C037E64ADE88F314BF33BD8767B1B69CF16F015370E88) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/MxPEdg45QxCmh9-31P01OA/zh-cn_image_0000002699306215.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB65E657E437EEBCD98FCA8C7965E225335B7B14E66C31FCFEEDDBED580231AF) |

**实现方案**

设置不同横向断点下，[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)组件的mode属性实现目标效果。

**示例代码**

1. 根据判断条件“设备宽度≥600vp，高宽比<1.2”，计算是否需要分栏展示，当需要分栏展示时，计算导航栏与内容区占位比例。
  ```
  public onWindowSizeChange: (windowSize: window.Size) => void = (windowSize: window.Size) => {
    this.mainWindowInfo.windowSize = windowSize;
    this.mainWindowInfo.widthBp = this.uiContext?.getWindowWidthBreakpoint() ?? WidthBreakpoint.WIDTH_XS;
    this.mainWindowInfo.heightBp = this.uiContext?.getWindowHeightBreakpoint() ?? HeightBreakpoint.HEIGHT_SM;
    let screenRatio: number = 0;
    try {
      let windowProperties = this.mainWindow.getWindowProperties();
      this.mainWindowInfo.widthVp = this.uiContext?.px2vp(windowProperties.windowRect.width) ?? 0;
      screenRatio = windowProperties.windowRect.height / windowProperties.windowRect.width;
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'WindowUtil', `Failed to get windowProperties. Code: ${err.code}, message: ${err.message}`);
    }
  
    this.mainWindowInfo.isSplitMode = screenRatio < DoubleColumnConstants.HEIGHT_TO_WIDTH_RATIO_120_PERCENT &&
      this.mainWindowInfo.widthVp >= DoubleColumnConstants.WIDTH_VP_600VP;
    // ...
  
    if (this.mainWindowInfo.isSplitMode) {
      if (this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_MD) {
        this.mainWindowInfo.navBarWidth = DoubleColumnConstants.NAVBAR_SPLIT_MD_WIDTH;
      } else {
        this.mainWindowInfo.navBarWidth = DoubleColumnConstants.NAVBAR_SPLIT_LG_XL_WIDTH;
      }
    }
  };
  ```
2. 动态设置Navigation模式与Navigation组件导航栏与内容区占位比例。
  ```
  Navigation(this.pathStack) {
    // ...
  }
  .mode(this.mainWindowInfo.isSplitMode ? NavigationMode.Split : NavigationMode.Stack)
  .navBarWidth(this.mainWindowInfo.navBarWidth)
  ```

单/双栏与侧边栏的主要区别是单/双栏的导航栏能够控制内容区的路由跳转，例如商品列表与商品详情；侧边栏通常不控制内容区展示的内容，例如图文详情与评论区。

#### 二分栏典型场景——聊天

某些应用在双栏布局下支持通过右侧内容区链接跳转至其扩展页面并单栏展示。以社交应用为例，在横向断点为md、lg和xl时，左侧导航栏为聊天列表，右侧内容区显示聊天框，包括文字信息和商品链接；当用户在右侧单击商品链接时，可进入单栏模式，全屏展示对应的商品扩展区页面，同时隐藏原聊天页，实现沉浸式浏览体验。

**布局效果**

| 横向断点 | sm | md | lg/xl |
| --- | --- | --- | --- |
| 属性 | 导航栏和内容区单栏显示 | 当设备宽度≥600vp，高宽比<1.2时，导航栏和内容区分栏显示，内容扩展区单独展示 导航栏与内容区推荐比例1:1 | 当设备宽度≥600vp，高宽比<1.2时，导航栏和内容区分栏显示，内容扩展区单独展示 导航栏与内容区推荐比例1:2 |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/XoD7IqKTRpCpf2Gvr-PT-A/zh-cn_image_0000002477212788.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE40D328795C5EB44D60C1D97F0DB0557293EF3866F438B9982DAFCBD121F38B) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/8qXPJw0zSMmQ0GNcEmqt6Q/zh-cn_image_0000002477052808.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C30CC7D2FE5E512BE4FEDE03CE590109D3A6BDE2CA8F5B86FA021C9272E3906) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/XFIcN6o3R-KzFnRWOJkYXg/zh-cn_image_0000002509132783.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=43CC1C2EE6251ED2C50B0176AD3823CEC354882C661717C5BBB457BBCBF4F593) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/zEo4w1GNQk2q1KgCkljcJQ/zh-cn_image_0000002509292753.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6D91A7CB42F50B92FD3B076B34B4340DDBD9319CF1E6D3758F1D6DEA5E1605F) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/vdZE79QBTxaQuCG9hJY7dg/zh-cn_image_0000002513807549.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8484DDC52C4D8A694DC46C6BBEE90159178B0A64BF7D7A3C82B50BA21F1D70E3) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/ipvZ6gjJS_CLrv2QSz0TOQ/zh-cn_image_0000002699426305.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA5F9FEBC108B13D609A48FACAC0ECDE1BA47E92665944F3AB7DFB17CE07AFC8) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/kzHXrc_TRwCdMEWjhZ3wbA/zh-cn_image_0000002669706436.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B20B11A1358C23D479328DA54D38EA7B7A28FD95E012C00AAFAF99BC870C12E) |

**实现方案**

使用[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)组件，动态控制其[NavigationMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#mode9)，在路由时切换单双栏显示。聊天列表作为Navigation导航栏，通过单击不同列表条目实现右侧Navigation内容区的路由控制，这种分栏路由模式为NavigationMode.Split。单击商品链接时，设置全屏变量isNavFullScreen为true，切换Navigation为单栏展示，此时路由模式为NavigationMode.Stack。路由返回时，isNavFullScreen变量改为false，路由重新切换为NavigationMode.Split。

对于聊天页面的双栏路由模式切换，开发者可以抽象为：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/rm5zC5mTTjmV8N7uTAbFUg/zh-cn_image_0000002509292755.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=CED80F785F64DD0F303A83E8AC77D9D1E64011E1FD400C463E7F308649D4FAA0)

**示例代码**

```
@Builder
PageMap(name: string) {
  if (name === 'conversationDetail') {
    ConversationDetail({
      // ...
    })
  } else if (name === 'conversationDetailNone') {
    ConversationDetailNone();
  } else if (name === 'productPage') {
    ProductPage({
      // ...
    })
  }
}

build() {
  Navigation(this.pathStack) {
    ConversationNavBarView({
      mainWindowInfo: this.mainWindowInfo,
      pageInfos: this.pageInfos,
      pathStack: this.pathStack,
    })
  }
  .mode((this.mainWindowInfo.isSplitMode && !this.isNavFullScreen) ? NavigationMode.Split : NavigationMode.Stack)
  // ...
  .navBarWidth(this.mainWindowInfo.navBarWidth)
  .navDestination(this.PageMap)
}
```

#### 二分栏典型场景——边看边评

部分视频应用在双栏布局中，支持用户同时观看视频和阅读评论。当设备宽度≥840vp，高宽比≥0.5且＜1.2时，使用双栏显示，左侧区域为视频界面，右侧内容区显示评论区；用户单击评论区按钮时，进入单栏模式，全屏显示视频，实现沉浸式观影体验，再次单击可打开评论区。当设备宽度<840vp或高宽比<0.5或≥1.2时，使用单栏显示，界面上方为视频区域，界面下方为评论区。

**布局效果**

| 横向断点 | sm | md | lg/xl |
| --- | --- | --- | --- |
| 属性 | 导航栏和内容区单栏显示 | 导航栏和内容区单栏显示 | 当设备宽度≥840vp，高宽比≥0.5且＜1.2时，导航栏和内容区分栏显示 导航栏与内容区比例按需设置，此案例右侧评论区宽度固定320vp |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/fceliA7mQUO6_wShPwej-w/zh-cn_image_0000002669546584.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=2340901581ED81C2336D3953430F6CE10E62493029465B20F0C5E7B7FE280066) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/8d84a0MkQRuQOci-ujFpew/zh-cn_image_0000002699306219.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF6132273D1D375103AB0F11D3BB1B1B88671295ED8EE153A67242338937833C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/fyMuMoIGTr6m1H3LyVEJjw/zh-cn_image_0000002699426311.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F97405F8C9D038E0A098DFA25A9DFF7B1D1299BC1B53EC6491B9F551DB66944) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/20UD-nLuRla1c66Wlw_bmQ/zh-cn_image_0000002669706438.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=880CF82B19470CC2293F667FB1E464D2CE3B6061E5A569D17DCFA35948739423) |

**实现方案**

使用[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)组件动态控制[NavigationMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#mode9)，根据设备宽度变化切换单栏或双栏展示。当设备宽度≥840vp、高宽比≥0.5且<1.2、isShowComment为true时，采用双栏展示，左侧为视频界面，右侧为评论区内容，路由模式为NavigationMode.Split。单击关闭评论区按钮时，设置isShowComment为false并返回上一路由，路由模式切换为NavigationMode.Stack，全屏显示视频。再次单击评论区按钮，设置isShowComment为true并加载评论区路由，路由模式变为NavigationMode.Split。当设备宽度或高宽比不满足边看边评显示条件时，路由模式切换为NavigationMode.Stack，导航栏上方为视频区，下方为评论区，此时评论区无法打开或关闭。

对于边看边评的多分栏模式变化，开发者可参考下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/BVZ2e3uRTIuxk42DgGhdVQ/zh-cn_image_0000002669546586.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=76130E1D183344E07A4237EF6AAE43E784CA5A5F7E787FC8E8F86000D1CA716D)

**示例代码**

1. 根据判断条件“设备宽度≥840vp，高宽比≥0.5且<1.2”，计算是否需要分栏展示。
  ```
  public onWindowSizeChange: (windowSize: window.Size) => void = (windowSize: window.Size) => {
    // ...
    this.mainWindowInfo.isVideoCommentScene =
      this.mainWindowInfo.widthVp >= DoubleColumnConstants.WIDTH_VP_840VP &&
      (screenRatio >= DoubleColumnConstants.HEIGHT_TO_WIDTH_RATIO_50_PERCENT &&
        screenRatio < DoubleColumnConstants.HEIGHT_TO_WIDTH_RATIO_120_PERCENT);
    // ...
  };
  ```
2. 动态设置Navigation模式，并设置Navigation组件内容区固定宽度为320vp。
  ```
  Navigation(this.pathStack) {
    // ...
  }
  .mode((this.mainWindowInfo.isVideoCommentScene && this.isShowComment) ? NavigationMode.Split : NavigationMode.Stack)
  .navBarWidth(this.mainWindowInfo.widthVp - DoubleColumnConstants.NAV_CONTENT_320VP_WIDTH)
  ```

#### 三分栏

三分栏基于横向断点，动态控制导航栏的显示模式和侧边栏是否显示，实现三分栏布局。

**布局效果**

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 属性 | 默认不显示侧边栏 侧边栏覆盖导航栏 侧边栏宽度80% 导航栏和内容区单栏显示 | 默认不显示侧边栏 侧边栏覆盖导航栏 侧边栏宽度50% 当设备宽度≥600vp，高宽比<1.2时，导航栏和内容区分栏显示 导航栏与内容区比例按需设置 | 默认显示侧边栏 侧边栏嵌入导航栏 侧边栏宽度20% 当设备宽度≥600vp，高宽比<1.2时，导航栏和内容区分栏显示 导航栏与内容区比例按需设置 |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/j7zb2fliRfu6BYsbj2AmTA/zh-cn_image_0000002509087183.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=77D7202F0CBCC99FDFF17B5B234D73696F4412E0957E63D76E5480734B96ED64)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/z83AdsPRRwqMMHzxuhnRJg/zh-cn_image_0000002477007214.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3D305A8C2304ADC9EACF234D838EC1AF844666D4981CCBB2603952714D06EEE)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/BdQpbWtjSmix1_3s9M21Gg/zh-cn_image_0000002509087191.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BF78D3EF0EAAFAC54798CBD80FE58F2115C326161FB03238AA10B6EF1DE1E5F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/TCwfyLplRMiegWzMg1LQYA/zh-cn_image_0000002477167208.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=83A1E3C9FDFD4A324466338B8FAFD59479344DC508A61A3191B99B1C836B95CB)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/xht8nikQSkqcqwnKJOIIIw/zh-cn_image_0000002509247169.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D7A011F3D14DF5099BEA930271BCA87E7F397569FD1017CBB950619409BF50E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/9lM0PPe0TCKYBymHFS9G_A/zh-cn_image_0000002509087209.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0A04541F5BA403BBB962D8F8C0D16971ED849521AE62DD9A35D10DD98E99E0D) |

**实现方案**

在不同横向断点下，动态控制[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)组件的showSideBar、sideBarWidth属性，和[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)组件的mode、navBarWidth属性实现目标效果。

**示例代码**

```
SideBarContainer(new WidthBreakpointType(SideBarContainerType.Overlay, SideBarContainerType.Overlay,
  SideBarContainerType.Embed, SideBarContainerType.Embed).getValue(this.mainWindowInfo.widthBp)) {
  Column() {
    // ...
  }
  // ...

  Column() {
    Navigation(this.pathStack) {
      NavigationBarView({
        mainWindowInfo: this.mainWindowInfo,
        pageInfos: this.pageInfos,
        pathStack: this.pathStack,
        isShowingSidebar: this.isShowingSidebar,
        isTriView: true
      })
    }
    .width('100%')
    .height('100%')
    .mode(!this.mainWindowInfo.isSplitMode ? NavigationMode.Stack : NavigationMode.Split)
    .navBarWidth(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_MD ? '50%' : '40%')
    .navDestination(this.PageMap)
    .backgroundColor('#B8EEB2')
  }
  // ...
}
.showSideBar(this.isShowingSidebar)
.sideBarWidth(new WidthBreakpointType('80%', '50%', '20%', '20%').getValue(this.mainWindowInfo.widthBp))
```

#### 三分栏典型场景——邮箱

在邮箱场景中，单栏状态下，默认展示收件箱页，当选择邮件对象后，展示邮件详情页。双栏和三栏状态下，右侧默认不展示邮件详情页，当选择邮件对象后，右侧展示邮件详情页。

**布局效果**

| 横向断点 | sm | md | lg/xl |
| --- | --- | --- | --- |
| 效果图（默认） | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/s61QJbDWRIWNwJQ1RaFw7Q/zh-cn_image_0000002477212794.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=926A1E636965AC62BA9F5B4091532F4C7F34E51EDF0EC7F13FBA2DFE4717F238) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/WqbrCPj_RAaVRKCKGMO2EQ/zh-cn_image_0000002477052812.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5340F140E75DB7BB64F349813EB1289E224589BC6E81BDF0A7E32F5C023E190) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/9eQb9-8TSIKMwmv7_jHzng/zh-cn_image_0000002509132787.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=850DE43A3BD363B4C4926D6F6018134F895E739670E19E5B96BE99BF6B42542D) |
| 效果图（内容） | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/FygedPUTR9eRF6HOsZhB1w/zh-cn_image_0000002509292757.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD77F36A1B50D5831FB2C2E33635E05DD4B0D17542989B242B9D55BFA2BC3F27) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/his_OjS2QpG7yXByrCptGQ/zh-cn_image_0000002477212796.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1E84AD59E766CB74A00B8F29BEA38998960B3BE036CABCF2F551661D3EDACA4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/en4Zmb4RR-KKmWopJgwHHw/zh-cn_image_0000002477052814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E08D2B38E1AB79BD59ED315E27F7D8188F5476F086E0913C026C13B343D4608A) |

邮箱分为三个层级目录：第一层为账户信息，第二层为收件箱（一个账户信息对应多条邮件信息），第三层为邮件详情。根据内容的重要性，开发者在单栏模式下显示收件箱，单击具体邮件后，显示邮件详情，在双栏模式下显示收件箱和邮件详情，在三栏模式下显示账户信息、收件箱和邮件详情。

对于邮箱页面的一多分栏变化，开发者可以抽象为：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/TMKCj_BMS3esAWLAuM1iRQ/zh-cn_image_0000002509132789.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB2ED01D26DA17935C7C8EC712C519CF4BFE5055E7389C04449B90D9DC6520CC)

**示例代码**

- 对SideBarContainer组件的showSideBar属性进行赋值，如果横向断点为lg或xl，则默认显示侧边栏，反之，则默认不显示。
  ```
  build() {
    GridRow() {
      GridCol({ span: { sm: 12, md: 12, lg: 12, xl: 12 } }) {
        SideBarContainer(new WidthBreakpointType(SideBarContainerType.Overlay, SideBarContainerType.Overlay,
          SideBarContainerType.Embed, SideBarContainerType.Embed).getValue(this.mainWindowInfo.widthBp)) {
          // Area A
          Column() {
            MailSideBar()
          }
          .width('100%')
          .height('100%')
          .backgroundColor($r('sys.color.gray_01'))
  
          // Area B+C
          Column() {
            Stack() {
              MailNavigation({
                mainWindowInfo: this.mainWindowInfo,
                pageInfos: this.pageInfos,
                pathStack: this.pathStack,
              })
                .margin({ top: 18 })
                .padding({ left: this.getUIContext().px2vp(this.mainWindowInfo.avoidSystem?.topRect.left) })
              // ...
            }
          }
          .width('100%')
          .height('100%')
        }
        .showSideBar(this.isShowingSidebar)
        // ...
      }
    }
    .width('100%')
    .height('100%')
  }
  ```

- 在SideBarContainer组件内容区中使用Navigation组件，对Navigation组件的mode属性进行赋值，如果断点为sm或xs，则为单栏，反之则为双栏。
  ```
  build() {
    Navigation(this.pathStack) {
      // ...
    }
    .mode(!this.mainWindowInfo.isSplitMode ? NavigationMode.Stack : this.notesNavMode)
    .navDestination(this.myRouter)
    // ...
  }
  ```

#### 三分栏典型场景——日历

在三分栏的单栏布局中，通常展示的重点是Navigation的内容区。但在某些场景下，内容区的优先级低于导航区，例如日历日程功能。在这种情况下，单栏布局会优先展示日历（即Navigation的导航区）。效果如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/QKWZae8hQPGHzgNcZtjTHg/zh-cn_image_0000002509292759.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FB1C366452F66DB5A3A0CAC96A8BBD2DB0C0F3592ADB31194818B23794070AB)

日历日程分为三个层级，账户信息->日历->日程，开发者通常在单栏显示日历，双栏显示日历、日程，三栏显示账户信息、日历、日程。日历日程页面与邮箱页面的主要区别在于，日历日程页面的单栏页面重点显示Navigation导航栏，邮箱页面的单栏重点显示Navigation内容区。

**布局效果**

| 横向断点 | sm | md | lg/xl |
| --- | --- | --- | --- |
| 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/jc0t02H2QwiMJvxT-jzu8g/zh-cn_image_0000002477212798.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B74F4FCCFE5628CA05E42265E9C616AF73789826591BE8A099E8248A945E362) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/Naur3EEXR_CIW8j3f9Q6gQ/zh-cn_image_0000002477052816.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=850C51BA1EADFE309F965941CC446C0FC3E96116FB0035095E97252E3A6FC1A1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/GYdF2vRURBCWDmWWErPwOg/zh-cn_image_0000002509132791.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5062E6783935C83899D27DE92165C699CD1F514A695F146DA9D7EAE9802C478) |

**示例代码**

在Navigation的onNavigationModeChange属性中进行判断，当Navigation首次显示或单双栏状态发生变化时。

- 如果是单栏，则清空PathInfo路由，Navigation的内容区不显示，即可实现单栏显示Navigation导航栏的目的。
- 如果为双栏，则重新向PathInfo路由中push内容区参数，即可实现Navigation内容区显示具体日程的目的。
  ```
  Row() {
    // ...
  
    if (this.mainWindowInfo.widthBp !== WidthBreakpoint.WIDTH_SM) {
      Column() {
        // ...
      }
      // ...
      .onClick(() => {
        if (this.navMode === NavigationMode.Split) {
          this.navMode = NavigationMode.Stack;
        } else if (this.navMode === NavigationMode.Stack && this.selectedItem.isTrip) {
          this.navMode = NavigationMode.Split;
        }
      })
    }
    // ...
  }
  // ...
  Navigation(this.pathStack) {
    CalendarView({
      mainWindowInfo: this.mainWindowInfo,
      pathStack: this.pathStack,
    })
  }
  .navDestination(this.pageMap)
  .mode(!this.mainWindowInfo.isSplitMode ? NavigationMode.Stack : this.navMode)
  // ...
  .onNavigationModeChange((mode: NavigationMode) => {
    if (this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_SM || mode === NavigationMode.Stack) {
      this.pathStack.clear();
    } else if (mode === NavigationMode.Split) {
      this.pathStack.pushPath({ name: this.selectedItem.date, param: this.selectedItem }, false);
    }
  })
  ```

#### 挪移布局

挪移布局是指在空间充足时，通过调整组件的位置与展示方式，在左右布局与上下布局之间切换，用以展示更多内容或提高用户体验。常用的挪移布局包括插图和文字组合布局、底部/侧边导航。

#### 插图和文字组合布局

插图和文字组合布局基于横向断点，设置组件所占不同的栅格数，实现左右布局与上下布局的切换。

**布局效果**

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 属性 | 整个窗口划分为4栅格，歌单封面区（蓝）占4栅格，歌曲列表区（粉）占4栅格 | 整个窗口划分为8栅格，歌单封面区（蓝）占4栅格，歌曲列表区（粉）占4栅格 | 整个窗口划分为12栅格，歌单封面区（蓝）占4栅格，歌曲列表区（粉）占8栅格 |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/JgMpVL9cSyCBVd1-Tc5ARQ/zh-cn_image_0000002477007240.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0C394F1151BB3161F9E0698B5EEFAAC7CB162767485FD450CDF83A0F6F31AD6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/IRlM_fMMQeSCLboF8AKZCA/zh-cn_image_0000002477167220.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=71D5C65D3F08EA79EE0912D1B07991FF3DDD2462C6949F78DC88D587C3B02911) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/OVDLu_RXTd-jJCRP88MF_A/zh-cn_image_0000002509247189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A11E18E426715AD102FFC55E563CED33FA074E873D720325E535DBFA04BF29F8) |

**实现方案**

设置不同横向断点下，[GridRow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow)组件的columns、breakpoints属性，和[GridCol](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol)组件的span属性实现目标效果。

**示例代码**

```
GridRow({
  columns: { xs: 4, sm: 4, md: 8, lg: 12, xl: 12 },
  gutter: 0,
  breakpoints: { value: ['320vp', '600vp', '840vp', '1440vp']},
  direction: GridRowDirection.Row
}) {
  GridCol({
    span: { xs: 4, sm: 4, md: 4, lg: 4, xl: 4 },
    offset: 0
  }) {
    // ...
  }
  .height(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_SM ? this.getGridColHeight() : '100%')
  .padding({ top: this.getUIContext().px2vp(this.mainWindowInfo.avoidSystem?.topRect.height) + 12})
  .backgroundColor('#AAD3F1')

  GridCol({
    span: { xs: 4, sm: 4, md: 4, lg: 8, xl: 8 },
    offset: 0
  }) {
    // ...
  }
  .backgroundColor(Color.Pink)
  .layoutWeight(1)
  .padding({ top: this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_SM ? 0 :
    this.getUIContext().px2vp(this.mainWindowInfo.avoidSystem?.topRect.height) })
}
```

**其他说明**

此布局场景也常用于页面顶部页签与搜索框，具体可参考如下布局效果。

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/OcVwub_PTXaACE92yXsWUA/zh-cn_image_0000002489851162.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=6843F091CD9E8C9AC59E615528CE5FB1092F1865BAAD99DA2F28FCEB25A64717) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/D7qNqdrISwCgqmuuugKwow/zh-cn_image_0000002522090947.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6AB4C31901C706E6BBEFB9E6D41CD591C20E8BEE1D0B7F273D383F1DD72378A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/9WsZJPtcSwWpa_v0XizfoA/zh-cn_image_0000002522210939.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E3EE78CE8D6F83A2F297863486738E70F0084E8F6C3797D0BE45767D3BABD43) |

#### 底部与侧边导航

底部/侧边导航基于横向断点，设置导航栏的位置与方向，实现上下布局与左右布局的切换。

电脑设备上的商务办公、实用工具垂类应用开发中，常使用侧边分级导航展示多级目录。而在一多开发时，侧边分级导航并不一定适用于手机、平板等设备，若需要实现导航栏内的分级效果，比较复杂。

当前系统支持手机、折叠屏、平板和电脑四种产品形态，分别对应sm、md、lg和xl四个断点，下文将实现不同断点下的分级导航栏。

**布局效果**

| 横向断点 | sm | md | lg | xl |
| --- | --- | --- | --- | --- |
| 属性 | 分级导航由底部一级导航栏和顶部二级页签组成 | 分级导航由底部一级导航栏和顶部二级页签组成 | 分级导航由侧边一级导航栏和顶部二级页签组成 | 通过侧边栏显示一级和二级导航 |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/XABi9C7sQReYKo_9IBtHLw/zh-cn_image_0000002509292761.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1A2DDD698F540D1832021FD85392A727B1C4C15C8D8E7B7CFA10B3C1B0324B7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/KEJlyPloQp2M0_AOWy6q6g/zh-cn_image_0000002477212802.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=53487FF74D568F22A42733E791877A1D3AC67B80C427C1F0148AD4DC9B95F15A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/x6iGh7q8RyaYNO6SPdEk2w/zh-cn_image_0000002477052820.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=C091F0931E5F9561881050F61570FC26816CC070EB2FD3EDF96CE35F2B3D9313) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/xbDwrXg4T2O8WYJVJ8ueiA/zh-cn_image_0000002509132793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=B957CBDFA58973CB8ABC20D1715F792FB452974D39FD192DA3433677BE75806B) |

当断点为sm或md时，显示底部导航和顶部页签；当断点为lg时，显示左侧导航；当断点为xl或设备为电脑时，侧边显示一级和二级导航。

**实现方案**

开发一多分级导航栏时，需要实现4种断点下的一多效果：

- 订阅窗口尺寸变化，更新断点，触发页面布局更新。
- 在sm和md断点下，分级导航由底部一级导航栏和顶部二级页签组成。
- 在lg断点下，分级导航由侧边一级导航栏和顶部二级页签组成。
- 使用电脑设备或xl断点下，通过侧边栏显示一级和二级导航。

设置不同横向断点下，[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)组件的barPosition、vertical、barHeight、barWidth和barMode属性实现目标效果。

**示例代码**

在sm、md和lg断点下，在首页调用Tabs组件，渲染一级导航目录信息到页签，并在内容区域调用已实现的页面视图，实现页面效果

```
// entry/src/main/ets/view/TabsView/TabsView.ets
Tabs({
  barPosition: this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG ? BarPosition.Start : BarPosition.End
}) {
  TabContent() {
    TopTabView({
      pageInfos: this.pageInfos,
      mainWindowInfo: this.mainWindowInfo,
      firstLevelIndex: this.firstLevelIndex,
      tabData: this.tabData
    })
  }
  .tabBar(this.tabBuilder(this.firstTabList[0], 0))

  TabContent()
    .tabBar(this.tabBuilder(this.firstTabList[1], 1))

  TabContent()
    .tabBar(this.tabBuilder(this.firstTabList[2], 2))

  TabContent()
    .tabBar(this.tabBuilder(this.firstTabList[3], 3))
}
.barBackgroundColor('#CCF1F3F5')
.barWidth(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG ? 96 : '100%')
.barHeight(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG ? '100%' : 56 + this.getUIContext().px2vp(this.mainWindowInfo.avoidNavigationIndicator?.bottomRect.height))
.barMode(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG ? BarMode.Scrollable : BarMode.Fixed,
  { nonScrollableLayoutStyle: LayoutStyle.ALWAYS_CENTER })
.barBackgroundBlurStyle(BlurStyle.COMPONENT_THICK)
.vertical(this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG)
.onChange((index: number) => {
  this.firstLevelIndex = index;
})
```

在xl断点下或使用电脑设备，首页调用SideBarContainer组件，传入侧边栏区域组件和内容区域组件。此时可以结合[@State装饰器：组件内状态](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-state)和[@Link装饰器：父子双向同步](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-link)，同步所需要的参数信息，如当前选中的一级目录索引和二级目录索引，可以用于呈现与页签强相关的页面内容。

```
// entry/src/main/ets/view/TabsView/TabsView.ets
if ((this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_LG ||
  this.mainWindowInfo.widthBp === WidthBreakpoint.WIDTH_XL) && deviceInfo.deviceType === '2in1') {
  // Use SideBarContainer at XL breakpoint.
  SideBarContainer(SideBarContainerType.Embed) {
    TabSideBarView({
      firstLevelIndex: this.firstLevelIndex,
      secondLevelIndex: this.secondLevelIndex,
      tabData: this.tabData,
      firstTabList: this.firstTabList
    })
    Column() {
      Row() {
        // ...
        Text(this.tabViewModel.getTabNameOfSecondLevel(this.tabViewModel.getTabNameOfFirstLevel(this.firstLevelIndex),
          this.secondLevelIndex))
          .fontSize('20fp')
          .fontWeight(700)
          .margin({
            left: 16,
          })
      }
      .padding({
        top: 60,
        bottom: 14,
      })

      VideoInfoView({
        mainWindowInfo: this.mainWindowInfo,
        firstLevelIndex: this.firstLevelIndex,
        secondLevelIndex: this.secondLevelIndex
      })
    }
    .alignItems(HorizontalAlign.Start)
  }
  .autoHide(false)
  .divider({ strokeWidth: 0.3 })
  .showControlButton(false)
  .sideBarWidth(240)
  .minSideBarWidth(240)
  .maxSideBarWidth(240)
} else {
  // ...
}
```

#### 缩进布局

缩进布局是指在空间充足时，组件居中展示并在两侧留白，通过调整内容的缩进来建立视觉层次结构，提高可读性和美观性。常用的缩进布局包括单列列表布局。

#### 单列列表布局

单列列表布局基于横向断点，设置栅格子组件所占的栅格列数和偏移列数，实现缩进布局。

**布局效果**

| 横向断点 | sm | md | lg |
| --- | --- | --- | --- |
| 属性 | 整个窗口划分为4栅格，单列列表占4列，偏移0列 | 整个窗口划分为8栅格，单列列表占6列， 两侧各偏移1列 | 整个窗口划分为12栅格，单列列表占8列，两侧各偏移2列 |
| 展示布局 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/BVtJrl4eSvyWVJ_HXavmyA/zh-cn_image_0000002477007254.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFD5A16582DA500A2868B3E3095AF7FEF78A03A2D2E3EDC122FE657FBBB008BD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/S4Q9xI4DRm6jTa_TlRKn3Q/zh-cn_image_0000002477007258.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E15043E11C3DF47813D55129DD8A5BDDB95E4747E181740BA61CF6AC00FAB11A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/1s4UZa64SZS6giPE0tgM4Q/zh-cn_image_0000002509087231.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=B89BDB9C4CBD9A5EFD9277882C748F6C8EF1D343F1DCA2998ED1AF9D7CD34C1D) |

**实现方案**

设置不同横向断点下，[GridRow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow)组件的columns、breakpoints属性和[GridCol](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol)组件的span、offset属性实现目标效果。

**示例代码**

```
GridRow({
  columns: { xs: 4, sm: 4, md: 8, lg: 12, xl: 12 },
  gutter: 0,
  breakpoints: { value: ['320vp', '600vp', '840vp', '1440vp']},
  direction: GridRowDirection.Row
}) {
  GridCol({
    span: { xs: 4, sm: 4, md: 6, lg: 8, xl: 8 },
    offset: { xs: 0, sm: 0, md: 1, lg: 2, xl: 2 }
  }) {
    // ...
  }
  .width('100%')
  .height('100%')
}
```

#### 示例代码

- 基于一多能力实现响应式布局
