---
title: "一多适配实战案例"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/multidevice_showcase-0000002819804563
fileName: multidevice_showcase-0000002819804563
lang: cn
section: "行业解决方案 > 行业分类 > 公共关键技术方案 > 关键场景示例"
updated: "2026-12-01 08:46:44"
---
# 一多适配实战案例

#### 概述

“一次开发，多端部署”（下称“一多”）是HarmonyOS的开发理念之一：一套工程代码，部署到手机、折叠屏、平板等多种形态的设备上。本文聚焦一多中的“页面自适应”——同一套ArkTS声明式UI代码，随屏幕尺寸、横竖方向、折叠状态等窗口变化自适应调整布局，为不同设备提供一致的交互体验。

全文围绕七个场景，以购物类应用的形式展开：

| 场景 | 说明 |
| --- | --- |
| **轮播图** | 分屏平铺 / 封面流 / 区域拉伸三种[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)方式：分屏平铺按[断点](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout)调每屏张数，封面流按断点算容器高，区域拉伸宽屏把高度钉在手机端、由预缩放lattice的拉伸带横向铺满 |
| **弹窗** | 底部弹窗与居中弹窗两种呈现按窗口形态自动选择，折叠态、横竖屏切换时关闭后按新形态接续 |
| **表单** | GridRow[栅格](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow)：窄屏上下堆叠、宽屏左右分栏；矮屏压缩品牌区保表单完整可见；协议说明弹窗 |
| **相机** | 悬停分栏 + 预览窗口旋转锁定 + 拍照/扫码双模式 + 智感握姿镜像 + 横竖屏按钮重排 |
| **启动引导页** | 启动后轮播引导：沉浸式视频（单解码器同帧双绘制：全屏模糊氛围层 + 原比例前景层）、图片区域拉伸 |
| **金刚区宫格** | 轮播图下方的功能入口宫格：Swiper分页、列数随断点增减、高度按当前页行数实时收缩 |
| **导航页签与列表页** | 主框架双层Navigation：竖屏底部页签 / 宽窗侧边页签栏 / 悬浮胶囊三种导航形态（双击页签按样式序列切换，胶囊带[沉浸光感](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-immersive-light-sense-overview)材质与自动反色、页签标题栏同步玻璃材质，列表内容从磨砂玻璃下穿过）；页签内容WaterFlow列表列数随断点2/3/4/5列自适应 |

#### 基础能力速览

| 能力 | 要点 |
| --- | --- |
| 响应式状态体系 | WindowUtil单例把windowSizeChange / avoidAreaChange汇聚为@Trace数据源，页面在@Computed / build()中订阅即自动刷新；折叠态由相机页直订display API（foldStatusChange / getFoldStatus） |
| 断点体系 | 宽度断点XS~XL驱动列数、分栏、弹窗形态；高度断点HEIGHT_SM判横扁形态，宽×高组合判定避免双折叠近方形误判；断点取值统一经WidthBreakpointType工具类 |
| 沉浸式与安全区 | 全局setWindowLayoutFullScreen(true)；固定UI叠加topAvoidVp等避让值，滚动容器用contentEndOffset避让尾部安全区，挖孔判定用纯cutout条带值 |
| 窗口尺寸监听 | on('windowSizeChange')150ms节流（出自[官方FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-app-framework-multi-device-1)），@Trace同值不刷新实现断点去重（[响应式布局最佳实践](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-responsive-layout)） |
| 深色主题 | resources/dark/双份颜色资源+语义色，COLOR_MODE_NOT_SET跟随系统深浅色开关 |

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/aM1iaNSORRmJPTHtNsBpzQ/zh-cn_image_0000002791298824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=103755C312F2FB87813500C14A6A54E00CF2B5224C3AB173E7FBE2A2E369D76A)

各场景的完整效果截图与实现见对应章节。

#### 轮播图

#### 场景描述

轮播图承载首页推广位的内容展示。本示例以购物类应用首页为例，基于[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)提供三种呈现——**分屏平铺**、**封面流**、**区域拉伸**，分别适合"素材充足并排展示"、"单卡聚焦、相邻露边"、"单图宽屏钉高铺满"的内容形态。

#### 分屏平铺（TiledBanner）

**场景描述**

适合素材充足、需并排展示的推广位（活动推广、新品推荐、内容入口），每屏并排完整展示多张同比例横幅，大屏信息密度随屏幕宽度提升。适用于横幅同比例的素材集。

**效果预览**

| 外屏竖窗（SM，每屏1张） | 内屏宽窗（LG，每屏3张） |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/LFRHE9RzTKasYLWDF6g_0Q/zh-cn_image_0000002820019787.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CC816B03B1A6B42E588C856181369A4CDFE47DD1A8EBF7CDA091D2355808A7A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/4NWngfnjTnqvZm7pDCSLwA/zh-cn_image_0000002820019795.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=8493988BFFA985E0ED842071E4B191D9E6FE38516A7799F12F58F5280A2C7DB0) |

**实现原理**

通过displayCount(n, swipeByGroup)让Swiper每屏同时展示n张图片，n由宽度断点决定——SM每屏1张、MD 2张、LG与XL 3张，大屏信息密度随屏幕宽度提升。容器高度=单卡宽度÷素材宽高比（单卡宽度为扣除(n−1)×itemSpace间距后的均分值），任意断点下图片比例一致。

每屏张数由AppTheme.bannerDisplayCount按宽度断点取值（1/2/3/3），直接绑定到displayCount(n, true)；swipeByGroup: true使每次滑动移动一组（n张），翻页节奏与并排展示一致。

**开发步骤**

Swiper根据AppTheme.bannerDisplayCount的取值设置每屏展示张数，实现并排平铺：

```
Swiper() {
  ForEach(this.images, (img: Resource, idx: number) => {
    Image(img)
      .id(`banner-item-${idx}`)
      .width('100%')
      .height('100%')
      .objectFit(ImageFit.Contain)
  }, (img: Resource, idx: number) => `banner-${idx}-${this.rawKey(img)}`)
}
.width('100%')
.height(this.boxHeight())
.displayCount(this.perScreenCount(), true)
.itemSpace(ITEM_SPACE_VP)
.onAreaChange((oldArea: Area, newArea: Area) => {
  const width = newArea.width as number;
  if (width > 0 && width !== this.measuredWidth) {
    this.measuredWidth = width;
  }
})
.loop(true)
.autoPlay(true)
.indicator(new DotIndicator().color('#CCCCCC').selectedColor('#007DFF'))
.borderRadius($r('app.float.card_corner_radius'))
```

#### 封面流（CoverFlowBanner）

**场景描述**

适合品牌专区、精选推荐等"单张偏大、两张偏小"的中等宽度内容位：单卡聚焦、相邻露边，兼顾单张素材的展示尺寸与多素材的浏览引导。

**效果预览**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/XTatdjuQR-SlOXVjRv7DMg/zh-cn_image_0000002791143726.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=43B26A57A4E657648B3921EFC2E6B1C87DEF1A2C369F7B31BDE18D9E762F2C9D)

**实现原理**

displayCount(1)单卡聚焦，prevMargin / nextMargin让左右相邻卡探出容器边缘、主卡居中。容器高度按断点计算：窄屏完整展示，宽屏下限高，卡片宽度由容器高度与素材比例计算得出，任意断点下图片比例一致；Math.max(0, ...)兜底——卡片宽≥容器宽时不露边，不产生负margin。

容器高、卡片宽、露边量三个参数计算方式：卡片宽=容器高×素材比例，露边量=（容器宽−卡片宽）÷2，负值取0。

**开发步骤**

参数计算实现为CoverFlowBanner.ets的私有方法：

```
private boxHeight(): number {
  if (this.measuredWidth <= 0) {
    return 0;
  }
  return this.measuredWidth * AppTheme.coverFlowHeightRatio;
}

private cardWidth(): number {
  return this.boxHeight() * BANNER_ASPECT_RATIO;
}

private sideMargin(): number {
  return Math.max(0, (this.measuredWidth - this.cardWidth()) / 2);
}
```

Swiper根据这三个参数设置布局属性，实现露边布局：容器高即卡片高，左右margin各让出半个露边量——主卡居中、相邻卡探出容器边缘。

```
Swiper() {
  // ...
}
.width('100%')
.height(this.boxHeight())
.displayCount(1)
.prevMargin(this.sideMargin())
.nextMargin(this.sideMargin())
// ...
```

#### 区域拉伸（StretchBanner）

**场景描述**

适合单张大图的推广位（活动主入口、品牌推广等）：宽屏下容器宽度铺满、高度钉在手机端高度不随屏宽变化，宽度增量全部由拉伸带吸收——素材内容等比缩放，文字与关键图形不变形。

**效果预览**

| 外屏竖窗 | 内屏宽窗 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/4lBt3GUuRECJEsm2I2xClw/zh-cn_image_0000002827085031.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F7C2C430187029F9684D784A847CBA6D6EB57ED72CC7452B20305AE2C1BCBCA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/Yk9WpYw1SQ2_l9MII37P9w/zh-cn_image_0000002826925265.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=44E3AD73BAF76F48E27E4AEB2F87FF3FE9D625FC389146B8A3A6E1EA89514E44) |

**实现原理**

**lattice固定格的语义是"源像素1:1"**：[官方Lattice文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-graphics-drawing-lattice)写明固定格按原始尺寸绘制、仅在目标放不下固定格时才整体缩小，没有任何等比缩放模式可配（objectFit也不参与lattice映射）。由此得到两个推论：

- 容器高度与素材源高成比例失调时，横向固定列保持1:1、纵向被整体压缩，内容会被竖向压扁——这是区域拉伸方案最容易踩的形变根源；
- 解法是预缩放对齐：把rawfile按"目标px÷源高"的系数s解码成一张钉高中间图（createPixelMap({desiredSize})），固定格落在中间图上正好等于容器尺度，内容等比缩放、纵向零压缩；拉伸带坐标同乘s后生成分割点。中间图按路径@高度缓存，折叠开合（密度变化）按新高度重解码一次，切换页签复用缓存。

组件契约保持"属性进、内部自治"：调用方只传images（拉伸带按**原图像素**坐标声明）与可选的bannerHeightVp。

```
// pinned phone banner height; omit bannerHeightVp to follow the source image height
StretchBanner({ images: this.stretchImages, bannerHeightVp: 120 })
```

不传高度时容器高=图片源像素高的vp等值（getImageInfo只读头信息、不解码像素），此时不需要中间图也不需要坐标换算——s=1时lattice语义天然对齐，固定格以原始大小直接落地。

分割点数量是硬约束：fXCount、fYCount取值范围均为[0,5]，超限会在createImageLattice创建时抛401，不会静默降级。拉伸带按素材声明为数据（StretchImage { image, xBands?, yBands? }，源像素），缺省yBands时纵向为"上下固定缘+中间整行拉伸"；照片类、图案复杂的素材，如果拉伸区域配置不当，会让关键内容变形。

**开发步骤**

Image按声明的拉伸带生成九宫格、在onComplete回传原图尺寸。

```
Image(this.entry ? this.entry.pm : this.item.image)
  // ...
  .objectFit(ImageFit.Fill)
  .autoResize(false)
  .resizable(makeLattice(
    this.imgWidth(),
    this.imgHeight(),
    scaleBands(this.item.xBands, this.bandScale()),
    scaleBands(this.item.yBands, this.bandScale())))
```

异步加载可能存在@Builder按值传参不响应状态更新的现象。中间图异步解码完成前，Builder已用undefined渲染了兜底图，之后父组件状态更新不会重刷Builder内容（官方文档明确按值传递不触发刷新）——加载完成后的切换必须由V2子组件的@Param更新驱动，本例的StretchLatticeImage子组件即为此而设。

#### 弹窗

#### 场景描述

弹窗是应用中信息展示的高频场景。本示例以购物类应用的商品参数弹窗为例，呈现方式按窗口形态判定：**直板机等竖向窗口用底部弹窗**（内容上下布局：产品图在上、参数列表在下）；**折叠屏展开态等横向/方形窗口用居中弹窗**（内容左右布局：左图右列表）。

点击任意轮播图触发弹窗，折叠态、横竖屏切换时按新窗口形态**会话接续**。

#### 效果预览

| 底部弹窗（外屏竖窗） | 居中弹窗（内屏宽窗） |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/Pe29Ts91RxOQIbVAW71jig/zh-cn_image_0000002819869857.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D84C5C8A9106654E7C280B2056178CCB80A8C8A4B645EF3A17D540381A3AA60) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/KVoNYaSBTDC4wpK2ExNUig/zh-cn_image_0000002819869863.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFE59635E8B3C4AE7998892BD8CA22EFA9CCC446B1481F63C7FE4520D5258A22) |

#### 实现原理

按窗口方向粗分、再按宽度断点细分——平板横屏矮窗下底部弹窗高度不足，居中弹窗能充分利用横向空间；手机横屏宽度落在WIDTH_SM档，仍走底部弹窗。

$$双向绑定让Sheet内下拉/遮罩等手势关闭时回写itemSheetVisible——单向绑定收不到关闭事件、动画不结束。内容滚动容器用contentEndOffset避让导航条安全区（滚动容器不直接padding）。

两种呈现互斥，同一时刻至多一个可见。打开与关闭都让dialogSession自增，作为"当前会话"的标记；打开时留存弹窗句柄itemDialogId，用户点遮罩/返回关闭时用打开时的dialogSession快照做守卫——只有dialogSession未被后续操作推进时才清理句柄，避免误清已被替换的新弹窗。

@Monitor('useCenterDialog')监听呈现方式随窗口形态变化（折叠态切换、横竖屏切换）：先关闭当前呈现，再按新形态延迟重开——Sheet有收起动画，延迟取300ms；居中弹窗取100ms。延迟回调里再比对一次会话id，期间用户已手动关闭则不再重开。

#### 开发步骤

1. 弹窗类型选择：实现位于components/dialog/ItemDialog.ets（两种呈现的内容组件）与components/list/CategoryPage.ets（打开/关闭/接续）。呈现方式可依据useCenterDialog确定。
  ```
  @Computed
  get useCenterDialog(): boolean {
    const win: WindowUtil = WindowUtil.getInstance();
    if (win.heightVp > win.widthVp) {
      return false;
    }
    return win.widthBp !== WidthBreakpoint.WIDTH_SM;
  }
  ```
2. 底部弹窗（竖向窗口）：bindSheet绑定底部弹出面板，内容上下布局：产品图在上、参数列表在下，上划时产品图随滚动同步收缩并左对齐、商品标题渐显；产品图收起后经showClose显示组件关闭按钮（居中弹窗组件无关闭按钮，需自绘）。
  ```
  Refresh({ refreshing: $$this.refreshing, refreshingContent: this.refreshIndicator }) {
    // ...
  }
  // ...
  .refreshOffset(this.refreshTriggerVp())
  // ...
  .bindSheet($$this.itemSheetVisible, this.ItemSheetBuilder(), {
    height: `${AppTheme.sheetHeightPercent}%`,
    showClose: this.sheetCollapsed
  })
  ```
3. 居中弹窗（横向/方形窗口）：openCustomDialog创建居中弹窗，内容为左图右列表的左右布局。
  ```
  this.getUIContext().getPromptAction().openCustomDialog({
    builder: (): void => {
      this.ItemCenterBuilder();
    },
    autoCancel: true,
    isModal: true,
    alignment: DialogAlignment.Center,
    width: '70%',
    height: '75%',
    // ...
  ```
4. 会话接续：完整实现见components/list/CategoryPage.ets。
  ```
  private closeItemDialog(): void {
    this.dialogSession += 1;
    if (this.itemSheetVisible) {
      this.itemSheetVisible = false;
      return;
    }
    if (this.itemDialogId >= 0) {
      this.getUIContext().getPromptAction().closeCustomDialog(this.itemDialogId);
      this.itemDialogId = -1;
    }
  }
  ```
  窗口形态变化时按新形态重新拉起弹窗，会话号与会话关闭检查保证旧弹窗的关闭回调不会误关新弹窗。
  ```
  @Monitor('useCenterDialog')
  onDialogPresentationChange(monitor: IMonitor): void {
    // ...
    const wasSheet: boolean = this.itemSheetVisible;
    const wasDialog: boolean = this.itemDialogId >= 0;
    if (!wasSheet && !wasDialog) {
      return;
    }
    this.closeItemDialog();
    const session: number = this.dialogSession;
    setTimeout((): void => {
      if (session === this.dialogSession && this.dialogItem !== undefined) {
        this.openItemDialog();
      }
    }, wasSheet ? 300 : 100);
  }
  ```

#### 表单

#### 场景描述

表单是信息交互的核心场景。本示例以购物类应用的登录页为例，交付能力：一套组件树随断点在"上下堆叠"与"左右分栏"间**自适应重排**（旋转时元素原地换位）、**矮屏紧凑模式**（压缩品牌区保表单完整可见）、**协议说明弹窗**。表单提交成功后状态经service/LoginService.ets（Preferences持久化）保存，应用重启后保留。

#### 效果预览

| 外屏竖窗（上下堆叠） | 内屏横窗（左右分栏） |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/eaSHZRruQFKh0br3gUQDgg/zh-cn_image_0000002791152042.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=E625C029C321CD1285847A74A0791DB3A403585B3B0543CCFA2411FC5C40FF60) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/RVsCuKpxRiinxvJJnuaB1w/zh-cn_image_0000002819872019.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=63A43096944A6482DBFDFC9900405431E7EF00ED499351C1619CA51133BCD892) |

#### 实现原理

[GridRow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow) 12列栅格，窄屏品牌区与表单区各占12列（上下堆叠），宽横屏各占6列（左右分栏）。分栏判组合宽度断点与高度断点（lg/xl × 横扁HEIGHT_SM才算宽横屏）。

矮屏判定与弹窗矮屏档同源——高度断点落HEIGHT_SM档、或XS宽度屏进入紧凑模式：品牌区高度220→120vp、图标尺寸与表单间距同步压缩，优先保障表单完整可见；宽横屏分栏布局不受紧凑模式影响。

协议行中《用户协议》《隐私声明》热点点击后弹出协议内容弹窗（居中、内容区可滚动、"我知道了"关闭），前缀文本点击为勾选切换。

#### 开发步骤

1. 栅格分栏与自适应重排：判定实现为components/login/LoginBrandArea.ets导出的isLoginSplitLayout()。
  ```
  export function isLoginSplitLayout(): boolean {
    const util: WindowUtil = WindowUtil.getInstance();
    const isWide: boolean = util.widthBp === WidthBreakpoint.WIDTH_LG ||
      util.widthBp === WidthBreakpoint.WIDTH_XL;
    return isWide && util.heightBp === HeightBreakpoint.HEIGHT_SM;
  }
  ```
  LoginPage根据该判定结果编排12列栅格——品牌区与表单区各占一个GridCol，span随分栏状态在6/12列间切换。
  ```
    GridRow({ columns: 12, gutter: { x: 12, y: 12 } }) {
    GridCol({ span: isLoginSplitLayout() ? 6 : 12 }) {
      Column() {
        LoginBrandArea()
      }
      // ...
    }
    .height(this.brandAreaHeight())
  
    GridCol({ span: isLoginSplitLayout() ? 6 : 12 }) {
      // ...
    }
    .height(isLoginSplitLayout() ? '100%' : undefined)
  }
  ```
2. 矮屏紧凑模式：表单区外层Scroll + constraintSize({ minHeight: '100%' })：无键盘时内容占满视口（保留分栏垂直居中），键盘压缩后自然高度超出、可滚动兜底。键盘避让取全局KeyboardAvoidMode.RESIZE（键盘弹起压缩窗口高度；默认OFFSET模式在小屏会把顶部内容推出屏外），配合上述Scroll实现"无键盘时布局不变、键盘压缩后可滚动"。
3. 协议说明弹窗：弹窗内容为独立子组件components/login/LoginAgreementDialog.ets，背景用语义色app.color.card_background，深浅色自动适配。密码框提供明文/密文切换（InputType.Normal / InputType.Password）。

#### 相机

#### 场景描述

相机是应用内"拍照上传、扫码识别"的入口。本示例以购物类应用的相机页为例，交付能力：**预览窗口旋转锁定**（窗口自由旋转时取景不跟着转、预览组件几何不变）、**悬停分栏**（取景与操作分区、分栏方向随折痕自适应、折痕避让）、**拍照/扫码双模式**、**智感握姿镜像**、**横竖屏按钮重排**。页面按层组织：相机生命周期与状态机留在pages/CapturePage.ets，控件UI拆分为components/capture/下的子组件（按钮集CaptureButtons、全屏操作栏CaptureActionButtons、关闭按钮CaptureCloseButton、扫码覆盖层CaptureScanOverlay、权限提示CapturePermissionHint）。

#### 效果预览

| 说明 | 预览 |
| --- | --- |
| 内屏横窗：预览画面与真实世界方向一致 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/-7U1izC9RxentONAIHDMtA/zh-cn_image_0000002820033891.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=72E5FD0A7EE39CB76F668A607C9080C2FA7FE1EED8C2D54A1F0BE360E2B4BDC5) |
| 内屏竖窗（转屏后）：预览画面方向不变、预览组件几何不变 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/3A8DQj6XQ2yQVp6ZgZI5vQ/zh-cn_image_0000002791154024.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D43A1DB21AFCA60DB894836BEB0B293B339836DBF1670DCF7D711F99E5479AA) |
| 悬停分栏（横窗口）：控制区与预览左右分栏，分栏方向随折痕矩形宽高比与窗口方向自适应 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/Gzb56qvNSVajhFIspfxJHQ/zh-cn_image_0000002820034037.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=E65E13FB2AEB861D7F020C3E99245A6B2D3EA85893EEB0A7108C5767C6D2AC7E) |

#### 实现原理

- 预览窗口旋转锁定与方向矫正
  窗口跟随系统自由旋转（不锁方向），预览内容通过"surface方向锁定 + 相机侧预览旋转角"实现预览窗口旋转锁定；固定正方形预览层让转屏时组件几何不变。预览组件尺寸固定为正方形（边长=窗口长边）：转屏时长边不变→预览组件几何不变，可见区由窗口裁剪；取景方形化但拍照输出不受影响。
- 模块与调用链（两步配合使用）：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/Mgyq8ri_RFSfVHFXQdTPHA/zh-cn_image_0000002791316336.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDFD540A82EADF229B219C55A3082FFA8CB42A654B05EDB3DEADDE244D8180D7)
  isDisplayLocked=true与①的lock: true成对出现：告诉相机服务"应用已锁定surface方向，旋转角由你按设备姿态补偿"。只有①时预览内容方向错误；只有②时窗口重排会带动surface抖动。
  拍照方向不自行标定：预览旋转角与屏幕显示旋转角相关、拍照旋转角与设备重力方向相关，两者通道独立。拍照前取PhotoOutput.getPhotoRotation()（API 23+无参重载）由系统计算，异常时回退"预览角 + 90°"经验映射。双指捏合变焦：PinchGesture挂页面根容器（不挂控件容器，避免拦截多指手势），目标倍率=起始倍率×手势系数，钳到getZoomRatioRange()范围内。
- 悬停分栏（不支持三折叠）
  监听display.on('foldStatusChange')，进入悬停态（FOLD_STATUS_HALF_FOLDED，Pura X等竖折机型）自动切换为分栏布局——预览固定在前置摄像头所在半屏、控制区放另一半，中间按官方UX标准留空避让折痕。三折叠的半折态不做悬停分栏：其半折是无稳定上下半屏结构的局部折叠（9种折叠状态组合之一），跟随系统相机行为按常规形态工作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/cKIJ6bbmSDmHH9JvYkaZgQ/zh-cn_image_0000002819876331.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A4C38A3792B9C13B56898D4CA59EF5D86A2FB6C71BF4EB16946FBDB968C1434)
  分栏方向读getCurrentFoldCreaseRegion().creaseRects[0]的宽高比（宽≥高=横向折线=上下分）；折痕矩形是物理坐标系（不随窗口旋转），横窗口时方向取反。预览所在半区按纯cutout条带判定（cutoutLeftVp / cutoutRightVp / cutoutTopVp / cutoutBottomVp）——挖孔贴哪缘、预览在哪半（前置摄像头与挖孔同侧），无挖孔数据默认左/上半；不用合并系统条带的leftAvoidVp，横窗口状态栏会淹没挖孔信号。折痕避让参考官方[《折叠屏应用UX体验标准》4.1.4](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-foldable-screen-0000001807866557)（上半屏避让16vp(3毫米)、下半屏避让40vp(7毫米)），实现按角色分配：预览半区自折痕避让16vp、控制半区避让40vp，预览居上半屏时与官方取值一致。
  预览层常驻：XComponent不销毁、全生命周期保持会话，全屏↔悬停、悬停方向切换只改裁剪壳几何（previewClipRect状态驱动），surfaceId不变，避免布局切换时的预览黑帧。页面销毁时display.off('foldStatusChange')注销监听。
  折叠开合（展开↔折叠，非悬停）的相机处理分两层：**前摄交给系统自动切镜**——enableAutoDeviceSwitch(true)让系统在内外屏前摄间无缝切换（会话参数自动接续，无黑屏），切换完成后仅刷新变焦范围；**后摄与兜底走可用性检查**——相机层cameraManager.on('foldStatusChange')回调基于supportedCameras快照检查可用性，当前镜头仍在快照中则不重建（后摄折叠前后通常是同一颗），只有镜头真正消失且系统未接管时才整体重建会话。悬停态相机层不上报该事件，与display层的悬停分栏天然解耦。
- 拍照/扫码双模式
  页面内"拍照 / 扫码"两个文字按钮原地切换，默认拍照。Camera Kit与Scan Kit互斥使用同一Surface，切换时整体释放一方、再由另一方接管。模式切换需等HAL释放：拍照会话刚释放就让Scan Kit启动相机，customScan.start会抛1000500001——切换前延时300ms、失败重试一次；扫码结束回拍照延时250ms重建，避免CameraInput.open失败黑屏。
- 横竖屏按钮重排与智感握姿镜像
  按钮布局随窗口形态重排：
  | 形态 | 布局 |
  | --- | --- |
  | 竖窗口 | 两排靠底边：第一排相册/快门/镜头，第二排拍照/扫码 |
  | 横窗口 | 两列贴握姿侧短边垂直居中：握姿侧由外到内为扫码/拍照 + 镜头/快门/相册 |
  横屏时按钮组镜像到握持侧、关闭按钮镜像至对侧（右手握持居左上、左手握持居右上），握持侧由智感握姿识别：@kit.MultimodalAwarenessKit的motion.holdingHandChanged（API 20+）检测左手/右手，不可识别时默认右手。双通道提高命中率：holdingHandChanged（握持状态，部分设备不回调）+ operatingHandChanged（操作手状态，配getRecentOperatingHandStatus进页即应用初值）。悬停态设备平放、握姿无意义，控制区固定排列。
  按钮组最外沿到屏幕边缘统一BUTTONS_EDGE_MARGIN = 40vp（竖屏底距=横屏侧距），横屏侧距与关闭按钮的上距、侧距叠加对应侧安全区避让，竖屏底距为固定40vp；悬停控制区复用同一组按钮子组件、只改排布方向与贴边侧，全形态交互一致。

#### 实现约束

- 申请相机权限：ohos.permission.CAMERA。
- 申请手势检测权限：ohos.permission.DETECT_GESTURE，用于相机页智感握姿感知（动作感知 API 自 API 20 起支持，仅此权限可订阅握持手事件）。工程已启用motion.on('holdingHandChanged')握持手与motion.on('operatingHandChanged')操作手双通道订阅：握持手状态实时判定左右手持机，驱动关闭按钮等控件的左右镜像自适应。
- 硬件约束：需真机摄像头；悬停分栏依赖折叠屏悬停态（不支持三折叠）；智感握姿镜像依赖动作感知能力（API 20+）。
- 三方库依赖：无。

#### 开发步骤

1. 实现上以组合态枚举+折痕数量双信号区分机型：xxx_WITH_SECOND_xxx组合态（API 15起）仅双折轴设备上报，收到任一即标记isDualAxis并保持；对不经过任何组合态的路径（折叠态直达第一轴悬停、冷启动即悬停），以getCurrentFoldCreaseRegion().creaseRects.length >= 2（两条折痕=两个转轴，真机实测三折叠悬停态下稳定返回2）兜底判定。悬停判定收紧为FOLD_STATUS_HALF_FOLDED && !isDualAxis——三折叠"第一轴半折+第二轴折叠"上报的与双折叠悬停是同一个枚举值，必须靠上述信号排除。
  ```
  private markDualAxis(status: display.FoldStatus): void {
    if (this.isDualAxis) {
      return;
    }
    // ...
    const composite: boolean =
      status === display.FoldStatus.FOLD_STATUS_EXPANDED_WITH_SECOND_EXPANDED ||
      // ...
    if (composite) {
      this.isDualAxis = true;
      // ...
      return;
    }
    // ...
    try {
      if (display.getCurrentFoldCreaseRegion().creaseRects.length >= 2) {
        this.isDualAxis = true;
        // ...
      }
    } catch (error) {
      // ...
    }
  }
  
  private watchFold(): void {
    this.foldCallback = (status: display.FoldStatus): void => {
      this.markDualAxis(status);
      if (status === display.FoldStatus.FOLD_STATUS_HALF_FOLDED && !this.isDualAxis) {
        // ...
            this.isHalfFolded = true;
            this.refreshCreaseDirection();
            // ...
      } else {
        // ...
          this.isHalfFolded = false;
          // ...
      }
      this.kickAdaptDebounce();
    };
    try {
      display.on('foldStatusChange', this.foldCallback);
    } catch (error) {
      this.foldCallback = undefined;
      Logger.error(TAG, `watch fold status failed: ${JsonUtil.stringify(error)}`);
    }
    try {
      const status: display.FoldStatus = display.getFoldStatus();
      this.markDualAxis(status);
      if (status === display.FoldStatus.FOLD_STATUS_HALF_FOLDED && !this.isDualAxis) {
        this.isHalfFolded = true;
        this.refreshCreaseDirection();
      }
    } catch (error) {
      // ...
    }
  }
  ```
2. 切换实现为pages/CapturePage.ets的switchMode()：
  ```
  private async switchMode(mode: 'photo' | 'scan'): Promise<void> {
    if (this.mode === mode) {
      return;
    }
    this.mode = mode;
    if (mode === 'scan') {
      await this.startScan();
    } else {
      this.torchOn = false;
      await this.exitScan();
      await this.rebuildCameraLater();
    }
  }
  ```

#### 启动引导页

启动引导页承载应用抵达主页前的品牌展示与能力预告。本示例以购物类应用为例，在一个两页轮播里演示两种一多素材适配手段——**沉浸式视频**、**图片区域拉伸**。

#### 场景描述

启动后先进入引导页再进主页，是各类应用的常见形态。引导页素材需要在手机竖屏、折叠展开、平板宽窗等形态下都保持观感：画面既要贴合不同窗口比例，又不能因拉伸变形或裁切丢信息。两页引导分别对应两种处理，右上角提供跳过按钮，每次冷启动都会展示。

引导页注册为独立页面（pages/GuidePage），入口改为loadContent('pages/GuidePage')；跳过时router.replaceUrl进主页，不保留返回栈。

#### 沉浸式视频（AmbientVideo）

**场景描述**

适合需要动态品牌氛围的引导页：背景铺满全屏模糊画面、前景保持原比例清晰播放，形成"沉浸背景 + 正片"的层次。难点在两层内容的相位——若背景与前景各用一个播放器渲染，两个解码器时钟无法逐帧对齐，硬切镜头时背景会慢一拍，解码开销也翻倍。

**效果预览**

| 外屏窄窗 | 内屏宽窗 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/NQRvnja0RpyaO7El-xVSbw/zh-cn_image_0000002798697660.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C714E3428DCB16D27B54A6E792D36E6A143401404718F161A0C7FEC0E6E879B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/pTMpdSGeSpOrf05BP5AMZg/zh-cn_image_0000002798697696.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF5BDF7ECEA98C2E51FD8619D525D1DC2AA79068A4A69B4AFAD958FCB11C54E3) |

**实现原理**

**单解码器同帧双绘制**：只创建一个解码器，解码帧收进一张共享纹理；GL 渲染线程在**同一次帧提交**里把同一帧画两遍——先画全屏模糊氛围层，再画原比例居中的前景层。两层取自同一次纹理上传，相位差结构上恒为 0，解码开销也只有单路。

氛围层模糊用双 Kawase 金字塔：逐级降采样再逐级上采样，观感对标同参数.blur()且无明显摩尔纹、色带；前景层按视频宽高比居中等比缩放，任意窗口比例下不变形。

播放状态收敛为一个开关：翻页离屏、退后台都只切换active，暂停与恢复不重建播放器；surface 因折叠重建时原地重绑surfaceId继续播放。

**开发步骤**

渲染循环的核心——每帧只上传一次纹理，金字塔产出模糊底图后，两次绘制把氛围层与前景层画到同一个 surface。

```
// consume latest decoder frame into the OES texture
if (OH_NativeImage_UpdateSurfaceImage(image_) != 0) {
    return;  // no frame yet
}
float texMat[16];
bool hasTexMat = OH_NativeImage_GetTransformMatrix(image_, texMat) == 0;
if (!hasTexMat) {
    std::memcpy(texMat, IDENTITY_MAT, sizeof(texMat));
}
EnsureTargets(surfW_, surfH_);
if (fboA_ == 0 || fboMip_[0] == 0 || fboMip_[KAWASE_LEVELS - 1] == 0) {
    return;
}

// pass 1: OES -> texA. When the video is LARGER than the window this draw decimates,
// so a 4-tap box (uStep) prefilters it; upscale keeps uStep 0 and stays LINEAR
GLfloat oesStep[2] = {0.0f, 0.0f};
if (p.videoHeight > 0.0f && p.videoAspect > 0.0f) {
    GLfloat vw = p.videoHeight * p.videoAspect;
    if (vw > static_cast<GLfloat>(surfW_)) {
        oesStep[0] = 0.5f / static_cast<GLfloat>(surfW_);
    }
    if (p.videoHeight > static_cast<GLfloat>(surfH_)) {
        oesStep[1] = 0.5f / static_cast<GLfloat>(surfH_);
    }
}
glBindFramebuffer(GL_FRAMEBUFFER, fboA_);
glViewport(0, 0, surfW_, surfH_);
glUseProgram(progOes_);
glBindVertexArray(vao_);
glActiveTexture(GL_TEXTURE0);
glBindTexture(GL_TEXTURE_EXTERNAL_OES, oesTex_);
glUniformMatrix4fv(locOesTexMat_, 1, GL_FALSE, texMat);
glUniform1i(locOesTex_, 0);
glUniform2f(locOesStep_, oesStep[0], oesStep[1]);
glDrawArrays(GL_TRIANGLE_STRIP, 0, 4);

// pass 2: kawase down chain (full -> 1/16); 5-tap offsets sit on texel junctions,
// so every decimation is prefiltered and never aliases
GLfloat scale = p.blurRadius / KAWASE_SIGMA_BASE;
if (scale < KAWASE_SCALE_MIN) {
    scale = KAWASE_SCALE_MIN;
}
if (scale > KAWASE_SCALE_MAX) {
    scale = KAWASE_SCALE_MAX;
}
glBindVertexArray(vao_);
glUseProgram(progDown_);
glActiveTexture(GL_TEXTURE0);
glUniform1i(locDownTex_, 0);
for (int i = 0; i < KAWASE_LEVELS; i++) {
    glBindFramebuffer(GL_FRAMEBUFFER, fboMip_[i]);
    glViewport(0, 0, mipW_[i], mipH_[i]);
    glBindTexture(GL_TEXTURE_2D, i == 0 ? texA_ : texMip_[i - 1]);
    glUniform2f(locDownHalf_, 0.5f * scale / static_cast<GLfloat>(mipW_[i]),
                0.5f * scale / static_cast<GLfloat>(mipH_[i]));
    glDrawArrays(GL_TRIANGLE_STRIP, 0, 4);
}

// pass 3: kawase up chain (1/16 -> 1/2), overwriting each level in place, so no
// scratch target is needed
glUseProgram(progUp_);
glUniform1i(locUpTex_, 0);
for (int i = KAWASE_LEVELS - 1; i >= 1; i--) {
    glBindFramebuffer(GL_FRAMEBUFFER, fboMip_[i - 1]);
    glViewport(0, 0, mipW_[i - 1], mipH_[i - 1]);
    glBindTexture(GL_TEXTURE_2D, texMip_[i]);
    glUniform2f(locUpHalf_, 0.5f * scale / static_cast<GLfloat>(mipW_[i]),
                0.5f * scale / static_cast<GLfloat>(mipH_[i]));
    glDrawArrays(GL_TRIANGLE_STRIP, 0, 4);
}
```

#### 图片区域拉伸（StretchImage）

**场景描述**

适合白底居中、文字与图形集中在中央的引导素材：宽窗下容器铺满，高度钉在手机端高度，宽度增量全部由四边白边吸收——中央内容横竖两个轴都不变形。

**效果预览**

| 外屏窄窗 | 内屏宽窗 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/EHWSLyGXR3edeRKzvoPOrA/zh-cn_image_0000002798701256.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=99BC3D826A7372B245F74426EE65606C11170119E1507F6C20740E70BABC8DAF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/IsIdmpm5R9S-WKIrSq96BA/zh-cn_image_0000002827141177.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5CEE1C939C2277606363DF9659AD562A7BD99BB4963D3EF28AA462F2131813A) |

**实现原理**

与"区域拉伸轮播"同源——lattice分割点按原图像素声明，onComplete拿到原图尺寸后生成resizable。素材用白底居中的品牌图，拉伸带声明在四边纯白边区（左右各一条竖带、上下各一条横带）：窗口比例无论怎么变，形变量全部由白边吸收，中央内容横竖两个轴都不拉伸变形；素材仅放base/media一份，深色模式下同样显示白底画布。

**开发步骤**

按声明的拉伸带生成九宫格并铺满窗口的实现如下：

```
Image(GuideResources.stretchImage.image)
  .width('100%')
  .height('100%')
  .objectFit(ImageFit.Fill)
  .autoResize(false)
  .resizable(makeLattice(this.stretchSize[0], this.stretchSize[1],
    scaleBands(GuideResources.stretchImage.xBands, this.bandScale()),
    scaleBands(GuideResources.stretchImage.yBands, this.bandScale())))
  .onComplete((msg) => {
    this.captureStretchSize(msg?.width ?? 0, msg?.height ?? 0);
  })
```

#### 金刚区宫格

金刚区是首页轮播图下方的功能快捷入口宫格。本示例以购物类应用为例，实现**Swiper分页**、**列数随断点增减**、**高度按当前页行数实时收缩**三个效果。

#### 场景描述

金刚区聚合应用的核心功能入口，入口数量多、首屏空间有限，需要分页展示；手机、折叠展开、平板的宽度差异大，每行列数需跟随断点变化以保持入口尺寸稳定；翻到末页时入口常不满一页，若容器高度固定，末页会出现大片留白。

#### 效果预览

| 说明 |  |
| --- | --- |
| 外屏窄窗：4列×2行分页，末页不满一行时区域自动变矮不留白 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/rUng9_pJRZqaosv0U4smAw/zh-cn_image_0000002826983415.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A3EA743BCED82FE452DA66654F84480516E5DA1CEE231FC1C6FD9D5EF199C52) |
| 内屏竖窗：列数随断点增加，入口尺寸保持稳定 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/yeafGsP4Sfm6Yn_KBijwCA/zh-cn_image_0000002798543512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E61EB53746ED9399FCD72907A59793C29BB97617147EF2B28B4CEEC381575EA) |
| 内屏宽窗：列数继续增加，12个入口合并为单页 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/1zcnGsK8R7uDyTAnarj-mA/zh-cn_image_0000002798703466.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=E929D22EF6E00147BB2AAF0F0861F007172D6E5D80B1A07EB96E0E4A93AF40E7) |

#### 实现原理

金刚区作为WaterFlow的独立section插在轮播图与商品流之间，由CategoryPage的showKingKong参数控制是否启用（本示例仅手机页签开启）。布局由Swiper与Grid组合：Swiper按页承载，Grid按断点列数排布，页容量固定为两行；容器高度不写死，由外层裁剪窗口按当前页高度逐帧插值，翻页落定后钉在落点页高度；断点变化时经@Monitor把高度复位到首页高度。三项机制的具体实现见开发步骤。

#### 开发步骤

1. 分页与列数：Swiper每页渲染一个Grid（ForEach按pages分块渲染）；列数由AppTheme.kingKongColumns按断点取值（SM 4列 / MD、LG、XL 6列），页容量=列数×2行。同一份12个入口的数据，SM分为2页（末页仅1行），MD及以上合并为1页——分页与行数收缩在单屏手机上即可验证，无需大屏。
  ```
  @Computed
  get columnCount(): number {
    return AppTheme.kingKongColumns;
  }
  
  @Computed
  get pageSize(): number {
    return this.columnCount * KONG_ROWS;
  }
  
  @Computed
  get pages(): KingKongItem[][] {
    const result: KingKongItem[][] = [];
    for (let i: number = 0; i < this.items.length; i += this.pageSize) {
      result.push(this.items.slice(i, i + this.pageSize));
    }
    return result;
  }
  ```
2. 高度实时调整：Swiper 自身高度固定为"最高页高度+指示器条带"，任何时刻不自改——高度变化落在正在拖拽的手势目标上会取消拖拽（页面卡住、内容抖动）。建议把逐帧尺寸变化放在非手势目标上：外层容器作为裁剪窗口（clip(true)），高度按帧在"离场页高度"与"进场页高度"间线性插值，末页不满两行时区域自动变矮不留白。可视高度由swiperHeight统一产出——冷启动回落到首页高度，翻页中取逐帧插值，收尾取钉住的落点页高度。
  ```
  // Visible height: interpolated mid-gesture, settled page height otherwise
  @Computed
  get swiperHeight(): number {
    if (this.liveHeight >= 0) {
      return this.liveHeight;
    }
    return this.pageHeight(this.pages[0]);
  }
  ```
  翻页插值与收尾钉高：onContentDidScroll按|position|归一化进度（0→1，双向通吃），在两页高度间线性插值；onChange把高度钉在落点页精确值，消除插值的亚像素误差。内建圆点的bottom随裁剪量补偿（indicatorBottom），裁剪窗口收缩时圆点仍保持在可视带内。
  ```
  .onContentDidScroll((selectedIndex: number, index: number, position: number): void => {
    if (selectedIndex === index) {
      return;
    }
    const fromPage: KingKongItem[] | undefined = this.pages[selectedIndex];
    const toPage: KingKongItem[] | undefined = this.pages[index];
    if (!fromPage || !toPage) {
      return;
    }
    const fromH: number = this.pageHeight(fromPage);
    const toH: number = this.pageHeight(toPage);
    if (fromH === toH) {
      return;
    }
    // position is the SIGNED distance of the incoming page from its resting spot
    // (+1 -> 0 forward, -1 -> 0 back); |position| makes progress run 0 -> 1
    const progress: number = Math.min(1, Math.max(0, 1 - Math.abs(position)));
    this.liveHeight = fromH + (toH - fromH) * progress;
  })
  // pin the clip window to the settled page exactly (interpolation may end sub-pixel off)
  .onChange((idx: number) => {
    this.liveHeight = this.pageHeight(this.pages[idx] ?? this.pages[0]);
  })
  ```
3. 断点切换高度复位：列数变化时页容量变化、分块整体重排，已钉住的高度随之失效——@Monitor监听columnCount把插值高度复位为冷启动值（回落到首页高度）；页码不强制复位，Swiper在重排后自行把当前页钳制到有效范围（分页只减不增时无越界）。

#### 导航页签与列表页

导航页签与列表页构成应用的主框架：Navigation承载全局路由，Tabs承载三个品类页签（手机/手表/耳机），页签内容为商品瀑布流列表。本示例用一套代码交付三种导航形态——**竖屏底部页签**、**宽窗侧边页签栏**、**悬浮胶囊页签**（沉浸光感材质+自动反色），以及**列表列数随断点自适应**（2/3/4/5列）。

#### 场景描述

手机竖屏用底部页签；折叠展开、平板等宽窗形态把页签移到侧边栏，内容区获得完整宽度，列表多列排布提高信息密度；悬浮胶囊形态把页签收窄成一条悬浮于内容之上的胶囊，最大化沉浸浏览——API 26设备上胶囊带沉浸光感材质，页签前景颜色随滚动内容的明暗自动反色，任意背景下保持可读，页签标题栏同步开启玻璃材质，列表内容从磨砂玻璃下穿过。

#### 效果预览

| 说明 |  |
| --- | --- |
| 底部页签·外屏窄窗：竖屏页签贴底，列表2列 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/3LEXeLMhTzmNy2JEDVycHg/zh-cn_image_0000002827146747.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=744A79D191E9D1D0DD749188C5B5268EB264E1ACB166929544C0E13A0C81FFFE) |
| 悬浮胶囊·外屏窄窗：页签收窄为浮于内容之上的胶囊，列表全屏铺开 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/7HR7tGGbRIG7o6CTTpVVrw/zh-cn_image_0000002826986817.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=055128212356CE7975D2EF4EF7C6844EF8318FCB29076DC75D94EA56E42095E9) |
| 侧边页签栏·内屏宽窗：页签移至侧边，列表获得完整宽度、多列排布 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/dKq05tmuQXmNlTo9Ko7jXQ/zh-cn_image_0000002826986823.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=55FA139D04AEC88905CC94035A9A8AD12364C90C4FE2E1D85D152C12B59C84B1) |
| 悬浮胶囊·内屏宽窗：沉浸光感材质+自动反色，列表内容从玻璃下穿过 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/9S721YJQQjqHrGIw4JZmig/zh-cn_image_0000002798546914.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=36B0861304AD2E27B697FFD1DE046401C0434F30986F03026D387317E931916B) |

#### 实现原理

主框架为双层Navigation：外层HdsNavigation承载全局路由，每个页签内的空栈HdsNavigation只负责提供标题栏；页签容器常态为单实例HdsTabs，悬浮胶囊形态在API 26+切换为系统Tabs，以获取barFloatingStyle的沉浸光感材质与自动反色。导航形态、栏位与材质全部由状态驱动，同一实例换属性而不重建，页签内容状态天然保留。具体实现见开发步骤。

#### 开发步骤

1. 双层Navigation框架：外层HdsNavigation只管全局路由——登录页、相机页、商详页从标题栏入口push，覆盖整个窗口（含侧边页签栏区域）；页签容器常态为单实例HdsTabs三个TabContent，旋转、折叠开合、形态切换都不重建实例，页签内容状态（滚动位置等）天然保留；悬浮胶囊在API 26+设备改由系统Tabs承载（见第3点），两种实现共享同一套tabPane builder与页签状态，切换形态不换内容。每个TabContent内再套一个始终空栈的内层HdsNavigation，只为提供该页签的标题栏——横屏侧栏形态下侧栏独占一列，各页签标题仍留在内容区顶部。
  ```
  HdsNavigation(this.pathStack) {
    // Floating on API 26+ devices renders the native Tabs path; everything else — side rail,
    // default bar and pre-26 capsules — stays on HdsTabs
    if (this.isFloatingBar() && deviceInfo.sdkApiVersion >= 26) {
      this.nativeFloatingTabs();
    } else {
      HdsTabs({
        // Floating has no side-rail form: force the bottom-bar position while active
        barPosition: this.isLandscape() && !this.isFloatingBar()
          ? SIDE_TAB_POSITION : BarPosition.End,
        index: this.currentIndex
      }) {
        TabContent() {
          this.tabPane(ProductCategory.PHONE, BannerKind.TILED, HomeTabIndex.PHONE,
            $r('app.string.tab_phone'), this.phoneScroller, true);
        }
        .tabBar(this.buildTabBar(TabResources.phoneIcon, $r('app.string.tab_phone')))
  
        TabContent() {
          this.tabPane(ProductCategory.WATCH, BannerKind.COVER_FLOW, HomeTabIndex.WATCH,
            $r('app.string.tab_watch'), this.watchScroller, false);
        }
        .tabBar(this.buildTabBar(TabResources.watchIcon, $r('app.string.tab_watch')))
  
        TabContent() {
          this.tabPane(ProductCategory.EARPHONE, BannerKind.STRETCH, HomeTabIndex.EARPHONE,
            $r('app.string.tab_earphone'), this.earphoneScroller, false);
        }
        .tabBar(this.buildTabBar(TabResources.earphoneIcon, $r('app.string.tab_earphone')))
      }
      // Floating has no side-rail form: lay tabs out vertically (bottom bar) while active,
      // the landscape rail only applies to the occupying styles
      .vertical(this.isLandscape() && !this.isFloatingBar())
      .scrollable(true)
      // Floating style requires barOverlap(true) (doc constraint): the bar overlays content
      // instead of occupying its own layout slot
      .barOverlap(this.isFloatingBar())
      // Floating bar overlays content, so the bottom safe-area padding only applies to
      // the default occupying bar
      .padding({
        bottom: this.isLandscape() || this.isFloatingBar()
          ? 0 : WindowUtil.getInstance().bottomAvoidVp
      })
      .barFloatingStyle(this.currentBarFloatingStyle())
      .onChange((index: number) => {
        this.currentIndex = index;
      })
      .onTabBarClick((index: number) => {
        this.handleTabBarClick(index);
      })
    }
  }
  ```
2. 导航形态自适应：barPosition按窗口形态动态取值——横屏且非悬浮时Start（侧边页签栏），其余End（底部页签）。竖屏↔横屏旋转、折叠开合时同一Tabs实例换位，无重建。
3. 悬浮胶囊页签：双击"手机"页签按样式序列循环切换——样式定义在BAR_STYLE_SEQUENCE数组（当前含"默认栏"与"悬浮胶囊"两项，新增样式向数组追加即可），双击使索引在序列内递增循环并带250ms动画（300ms双击窗口；两次点击间隔小于80ms视为同一次点击的重投递、直接吞掉，循环切换后短窗内的补发点击也不再配对）。悬浮是用户持有偏好，与横竖屏无关，侧边栏形态下双击同样生效。悬浮态下页签收窄为320vp胶囊、悬浮于内容之上（barOverlap），底部渐变遮罩过渡，横屏跟随握持手换边。
  胶囊材质分设备档位：API 26+设备悬浮态切换为**系统Tabs**，经barFloatingStyle挂ULTRA_THIN沉浸光感材质并开启colorInvert自动反色——页签图标/文字颜色随胶囊下方滚动内容的明暗自动翻转，无需应用写任何深浅判断（HDS封装的HdsTabsFloatingStyle不透传colorInvert，故悬浮态改由系统Tabs承载，两种实现共享同一套tabPane）。API 26以下设备保持HdsTabs玻璃胶囊（systemMaterialEffect），无反色。
  胶囊激活时各页签标题栏同步开启玻璃，与胶囊同一光影语言。整栏玻璃走titleBar样式的静态GRADIENT_BLUR——systemMaterialEffect按官方语义只作用于标题栏**按钮**，不承载整栏背景。玻璃能透出列表内容，靠三处配合：标题栏enableComponentSafeArea: false（内容不再避让栏）、内层导航ignoreLayoutSafeArea（内容区全屏铺开）、滚动容器clipContent(ContentClipMode.SAFE_AREA)加cachedCount(_, true)（条目画进栏下且不消失）；静止时列表以contentStartOffset把首屏压到玻璃栏之下，滚动时内容从玻璃下穿过。双层嵌套下avoidLayoutSafeArea建议保持true——官方单层示例的false写法在嵌套内层会把标题行锚进状态栏、压住时间栏（真机验证）。
  ```
  // Immersive-light-sense: GRADIENT_BLUR + systemMaterialEffect + content-under layout
  private titleBarStyleOptions(): TitleBarStyleOptions | undefined {
    if (!this.isFloatingBar()) {
      return undefined;
    }
    return {
      scrollEffectOpts: {
        enableScrollEffect: false,
        scrollEffectType: ScrollEffectType.GRADIENT_BLUR
      },
      // ADAPTIVE/ADAPTIVE: system picks the material tier from device capability and
      // the user's immersive-light-sense system setting (recommended official path)
      systemMaterialEffect: {
        materialType: hdsMaterial.MaterialType.ADAPTIVE,
        materialLevel: hdsMaterial.MaterialLevel.ADAPTIVE
      }
    };
  }
  
  private tabTitleBar(title: ResourceStr): HdsNavigationTitleBarOptions {
    // Capsule mode keeps the immersive duo: the bar stops being a safe area for content, but
    // avoidLayoutSafeArea stays true or the nested nav mis-anchors the title into the status bar
    const immersive: boolean = this.isFloatingBar();
    return {
      avoidLayoutSafeArea: true,
      enableComponentSafeArea: !immersive,
      style: this.titleBarStyleOptions(),
      content: this.tabTitleContent(title)
    };
  }
  ```
  滚动容器一侧的三行配合在components/list/CategoryPage.ets，与上面的标题栏三件套一一对应。
  ```
  // clipContent+cachedCount lets items draw into the expanded safe area
  .cachedCount(CategoryPage.PRELOAD_AHEAD_COUNT, true)
  .clipContent(ContentClipMode.SAFE_AREA)
  ```
  静止时列表再用contentStartOffset把首屏压到玻璃栏之下。
  自动反色依赖两个条件：页签前景色用**可反色的系统资源**（硬编码颜色不参与反色）；胶囊材质经系统Tabs的barFloatingStyle挂载。实现位于pages/Index.ets。
  ```
  // Auto-invertible resources via sys.color tokens + SymbolGlyphModifier.fontColor
  private invertibleTabBar(icon: Resource, text: ResourceStr): BottomTabBarStyle {
    return new BottomTabBarStyle({
      normal: new SymbolGlyphModifier(icon).fontColor([$r('sys.color.font_primary')]),
      selected: new SymbolGlyphModifier(icon).fontColor([$r('sys.color.brand')])
    }, text)
      .labelStyle({
        unselectedColor: $r('sys.color.font_primary'),
        selectedColor: $r('sys.color.brand')
      });
  }
  ```
  胶囊形态下，页签容器经barFloatingStyle挂载沉浸光感材质并开启自动反色。
  ```
  // Native Tabs path for colorInvert (HdsTabsFloatingStyle lacks it)
  @Builder
  nativeFloatingTabs() {
    Tabs({ barPosition: BarPosition.End, index: this.currentIndex }) {
      TabContent() {
        this.tabPane(ProductCategory.PHONE, BannerKind.TILED, HomeTabIndex.PHONE,
          $r('app.string.tab_phone'), this.phoneScroller, true);
      }
      .tabBar(this.invertibleTabBar(TabResources.phoneIcon, $r('app.string.tab_phone')))
  
      TabContent() {
        this.tabPane(ProductCategory.WATCH, BannerKind.COVER_FLOW, HomeTabIndex.WATCH,
          $r('app.string.tab_watch'), this.watchScroller, false);
      }
      .tabBar(this.invertibleTabBar(TabResources.watchIcon, $r('app.string.tab_watch')))
  
      TabContent() {
        this.tabPane(ProductCategory.EARPHONE, BannerKind.STRETCH, HomeTabIndex.EARPHONE,
          $r('app.string.tab_earphone'), this.earphoneScroller, false);
      }
      .tabBar(this.invertibleTabBar(TabResources.earphoneIcon, $r('app.string.tab_earphone')))
    }
    .barFloatingStyle({
      barWidth: {
        smallBarWidth: FLOAT_BAR_WIDTH_VP,
        mediumBarWidth: FLOAT_BAR_WIDTH_VP,
        largeBarWidth: FLOAT_BAR_WIDTH_VP
      },
      barBottomMargin: FLOAT_BAR_MARGIN_VP + WindowUtil.getInstance().bottomAvoidVp,
      maskColor: '#66F1F3F5',
      maskHeight: 92,
      // Grip awareness follows the operating hand in landscape, portrait keeps centered
      adaptToHandedness: this.isLandscape(),
      systemMaterial: new uiMaterial.ImmersiveMaterial({
        // Doc: colorInvert only pairs with the ULTRA_THIN/THIN styles
        style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
        colorInvert: true
      })
    })
    .barOverlap(true)
    .scrollable(true)
    .onChange((index: number) => {
      this.currentIndex = index;
    })
    .onTabBarClick((index: number) => {
      this.handleTabBarClick(index);
    })
  }
  ```
4. 列表列数随断点自适应：每个页签内容为带分区的WaterFlow瀑布流——section 0轮播图、section 1金刚区（仅手机页签启用）、末段商品流，商品区列数随宽度断点取2/3/4/5（SM 2列、MD 3列、LG 4列、XL 5列），由分区crossCount与独立列宽@Computed共同控制；列宽按实时流宽、列数与区块边距、列间距纯函数派生，未激活页签在折叠开合时也能正确重算。
  ```
  private flowColumnCount(): number {
    return AppTheme.flowColumns;
  }
  
  // Column count follows the width breakpoint (@Trace widthBp), the waterfall is rebuilt on change via @Monitor
  @Computed
  get columnCount(): number {
    return this.flowColumnCount();
  }
  
  // ...
  ```
  商品流按页加载：每页固定20条、数据不足一页时来源循环填充；卡片onAppear临近尾部（剩6张）即提前追加下一页，onReachEnd兜底，cachedCount(6)配合预渲染；追加经逐条onDataAdd通知，避免整表刷新引发卡片图片重载闪烁——数据源与页面同文件定义，预加载检查沿onAppear→appendData→onDataAdd链路做单文件静态追踪，跨文件数据源不在追踪范围内。品类静态数据按语种缓存，aboutToAppear先同步预填充上次数据再异步刷新，消除页签重建、旋转、语言切换时的白屏闪烁。悬浮胶囊激活时列表以contentStartOffset/contentEndOffset分别避让顶部玻璃栏与底部胶囊，首屏与尾卡都不被遮挡。三个页签头部各用一种轮播形态（分屏平铺/封面流/区域拉伸，见轮播图章节），同一首页框架下演示不同内容形态。

#### 环境准备

- 本方案基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本方案基于API Version 24 Release版本进行开发与验证。
- 支持设备类型：直板机/平板/折叠屏。

#### 示例代码

[一多适配实战案例示例代码](https://gitcode.com/scenario_samples/MultiDeviceShowcase)
