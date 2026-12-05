---
title: "应用适老化解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/dynamiccareversion-0000002727666920
fileName: dynamiccareversion-0000002727666920
lang: cn
section: "行业解决方案 > 行业分类 > 金融理财类行业解决方案 > 关键场景示例"
updated: "2026-10-29 02:08:15"
---
# 应用适老化解决方案

#### 场景介绍

在证券理财场景中，适老化不是简单调大字体：中老年及低视力用户在特大字号下查看行情、资产与持仓时，常遇到布局错乱、文字截断、金额溢出、图标和按钮点不中的问题；同时，适老化也是监管对金融应用明确要求的改造重点。围绕三类高频场景，本示例提供“大字不乱、一键关怀”的适老化改造方案：

- 跟随系统字号：用户将系统字体调至大字号后进入应用，框架统一缩放文本并在系统字号变化时自动同步；Grid动态降列、Flex流式换行、List多列调节、Row↔Column方向切换、动态间距与44vp热区六大布局策略，保证证券首页、个股行情等核心页面在大字号下布局不错乱、内容不截断。
- 应用内独立调节：用户在应用内“适老设置”页直接选择倍率档位（标准1.0/大1.15/超大1.3/特大1.5/极大1.8），阻断框架缩放后手动放大，倍率可超出系统档位限制，满足不同视力程度的细调需求。
- 关怀版一键切换：一键切换到“大字体+宽松布局+信息精简”的关怀形态——字号直达最大档、常用功能变2×2大卡、次要功能与热点资讯自动裁剪；常规版与关怀版共用同一套子组件，仅替换DynamicLayout布局算法，无需维护两套UX代码。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/VBosvPk-TaGmmWcgoNn9pQ/zh-cn_image_0000002802261653.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CA72EE22F802A3385CB0F5A1B668D5F01A0645ADFC6711627E5ABB5089B6310)

#### 实现思路

1. 全局适老化状态中枢。
  通过AppStorageV2的connect方法创建全局共享的FontScaleState对象，所有V2组件通过同一key绑定，实现跨页面状态同步；@ObservedV2与@Trace装饰器确保属性级深度观测和UI自动刷新。effectiveScale作为布局适配的唯一依据：regular模式下等于当前模式字号倍率，care模式下固定为max(系统字号，1.8)（直接给到最大档，系统字号更大时跟随系统），关怀模式采用预设配置，设置页隐藏模式选择与倍率选项，如需细调切回常规版。
  ```
  @ObservedV2
  export class FontScaleState {
    /** Layout form: regular / care. */
    @Trace careMode: CareMode = 'regular';
    /** Font mode. */
    @Trace mode: FontMode = 'system';
    /** System font scale. */
    @Trace systemScale: number = 1.0;
    /** In-app independent scale. */
    @Trace customScale: number = 1.0;
    /** Currently effective scale (the only basis for layout adaptation). */
    @Trace effectiveScale: number = 1.0;
  }
  ```
2. 两种字体缩放模式实现。
  - 跟随系统模式：在configuration.json中配置fontSizeScale: "followSystem"开启系统字体跟随，并通过fontSizeMaxScale: "3.2"设置全局最大缩放倍数；在UIAbility的onConfigurationUpdate回调中监听系统字号变化，实时同步到AppStorageV2驱动UI刷新。
  - 应用内独立调节模式：通过maxFontScale(1)阻断框架的系统缩放，再以fontSize(base*scale)手动放大，倍率可超出系统限制。用户在适老设置页选择倍率档位（标准1.0/大1.15/超大1.3/特大1.5/极大1.8），通过FontScaleManager.setCustomScale()写入AppStorageV2，所有ScaledText组件即时响应。
    ```
    {
      "configuration": {
        "fontSizeScale": "followSystem",
        "fontSizeMaxScale": "3.2"
      }
    }
    ```
    ```
    /** Manual scaling is required in independent mode and care mode (floor not from system font). */
    private needsManualScale(): boolean {
      return this.fontState.mode === 'independent' || this.fontState.careMode === 'care';
    }
    
    private fontSizeValue(): number {
      if (this.needsManualScale()) {
        return this.base * this.cappedScale();
      }
      return this.base;
    }
    
    private maxScaleValue(): number {
      if (this.needsManualScale()) {
        return 1;
      }
      return this.capScale > 0 ? this.capScale : 3.2;
    }
    ```
3. 用算法实例本身作为状态，消除额外布尔变量。
  传统方案需要@State isCareMode: boolean驱动所有if-else判断。本方案首页用@Local mainLayout: LayoutAlgorithm直接作为状态，算法实例本身即标识当前模式：常规版使用GridLayoutAlgorithm（单列紧凑间距），关怀版使用ColumnLayoutAlgorithm（宽松间距），instanceof判断即可区分两种形态。
  ```
  // Regular: GridLayoutAlgorithm single column (compact); care: ColumnLayoutAlgorithm (spacious).
  @Local mainLayout: LayoutAlgorithm = new GridLayoutAlgorithm({
    columnsTemplate: '1fr',
    rowsGap: LengthMetrics.vp(10)
  });
  ```
4. 用DynamicLayout包裹现有组件树，切换算法即切换布局。
  将页面内容区包裹在DynamicLayout中，算法代表布局方式。共享组件（资产总览卡、常用功能）两种模式都渲染，常用功能区在常规版渲染为多列宫格、在关怀版内部切换为2×2大卡；常规版专属区块（证券业务宫格、热点资讯）与关怀版专属区块（常用工具列表）用instanceof条件裁剪（代码中封装为isCare()），两版互斥但共享数据与组件结构。
  ```
  // Main content: DynamicLayout wraps the same child tree; children
  // survive algorithm switches.
  DynamicLayout(this.mainLayout) {
    this.SharedAssetCard();
    this.SharedMainFunctions();
  
    // Content trimming: regular-mode only sections (marketing, secondary funcs, hot news).
    if (!this.isCare()) {
      this.RegularSecondaryGrid();
    }
    if (!this.isCare()) {
      this.RegularHotSection();
    }
  
    // Care-mode only: common tools.
    if (this.isCare()) {
      this.CareToolList();
    }
  }
  ```
5. 共享组件内部用instanceof自适应字号和尺寸。
  两种模式共享的组件，字号统一通过ScaledText随effectiveScale缩放，间距与图标尺寸通过Adapt工具集（space/icon）按倍率动态计算；形态差异（如常用功能区在关怀版渲染为2×2大卡）通过isCare()（内部即instanceof判断）切换渲染分支，无需为关怀版创建独立的组件副本。
6. 用animateTo包裹算法切换，实现平滑过渡。
  算法替换通过animateTo触发，结合springMotion弹性曲线，布局变化自然流畅、不会出现突兀的跳变；DynamicLayout切换算法时子组件不销毁、状态保持。
  ```
  private toggleMode(): void {
    this.getUIContext().animateTo({ duration: 380, curve: curves.springMotion() }, () => {
      this.suppressCareMonitor = true;
      // Update the hub: the x1.8 font floor and the layout algorithm swap
      // take effect in the same frame.
      FontScaleManager.setCareMode(this.fontState.careMode !== 'care');
      this.applyLayoutByCareMode();
      this.suppressCareMonitor = false;
    });
  }
  ```
7. NavDestination重建校正与双入口同步。
  证券首页为NavDestination子页，被pop后销毁、再次进入重建；关怀形态持久存在于全局中枢，重建时在aboutToAppear中按careMode校正初始布局算法，避免出现“字号是关怀版、布局却是常规版”的错乱。首页顶栏CareModeSwitch与适老设置页共用全局状态，通过@Monitor('fontState.careMode')双向同步（suppressCareMonitor防重入）。
  ```
  // NavDestination is destroyed on pop and rebuilt on re-entry. Care mode lives in
  // the global hub (AppStorageV2), so on rebuild the initial layout algorithm must
  // be corrected per careMode — otherwise font would be care-mode while layout
  // stays regular-mode.
  aboutToAppear(): void {
    this.applyLayoutByCareMode();
  }
  ```
8. 六大布局适配策略。
  - 弹性布局：禁止固定宽高，全部使用Column、Row等弹性容器配合layoutWeight(1)让内容自适应。
  - 文本控制：通过ScaledText统一设置maxLines()和textOverflow()防止文本溢出。
  - 动态间距：padding、margin不写固定值，通过Adapt.space(base, effScale)按字体系数动态计算，封顶1.6倍避免间距过大。
  - 热区适配：可交互元素通过Adapt.touch(base)保证点击区域不低于44vp×44vp无障碍标准。
  - 布局切换：Grid列数随字号4→3→2动态降级、Flex流式换行自动折行、List多列.lanes(n)动态修改、Row与Column方向切换使用DynamicLayout算法替换。
  - 组件限制：不希望无限放大的组件（如金额大数字）通过capScale单独限制最大缩放倍数，两种模式均生效。
    ```
    @Local algorithm: LayoutAlgorithm = new RowLayoutAlgorithm();
    
    @Monitor('effScale')
    onScaleChange(): void {
      this.updateAlgorithm();
    }
    
    aboutToAppear(): void {
      this.updateAlgorithm();
    }
    
    private updateAlgorithm(): void {
      if (Adapt.isLarge(this.effScale)) {
        this.algorithm = new ColumnLayoutAlgorithm({
          alignItems: HorizontalAlign.Start,
          space: LengthMetrics.vp(Adapt.space(4, this.effScale))
        });
      } else {
        this.algorithm = new RowLayoutAlgorithm({
          alignItems: VerticalAlign.Center
        });
      }
    }
    ```

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 工程目录

```
├── AppScope                                         // 应用级配置
│   ├── app.json5                                    // 引用configuration配置（bundleName: com.example.securitiescare）
│   └── resources/base/profile/
│       └── configuration.json                       // fontSizeScale+fontSizeMaxScale
├── entry/src/main/
│   ├── ets/
│   │   ├── common/
│   │   │   ├── FontScaleManager.ets                 // 适老化状态中枢（AppStorageV2全局状态、careMode/字号模式切换、倍率管理）
│   │   │   ├── AvoidAreaState.ets                   // 沉浸式避让管理（状态栏/导航条高度）
│   │   │   └── Theme.ets                            // Font字号常量+Adapt适配工具集（space/touch/gridCols）
│   │   ├── components/
│   │   │   ├── ScaledText.ets                       // 统一文本组件（maxLines防溢出+capScale封顶+maxFontScale阻断）
│   │   │   ├── CareModeSwitch.ets                   // 关怀模式切换按钮（字号/热区随倍率缩放，关怀版≥44vp）
│   │   │   ├── DynamicInfoRow.ets                   // DynamicLayout信息行（Row↔Column算法切换，子组件不销毁）
│   │   │   └── CustomLayouts.ets                    // 通用布局组件
│   │   ├── pages/
│   │   │   ├── Index.ets                            // Navigation根容器（入口列表+适老状态总览卡+pageMap路由表）
│   │   │   ├── SecuritiesHomePage.ets               // 证券首页双形态核心页（DynamicLayout算法替换+内容裁剪+CareModeSwitch）
│   │   │   ├── QuoteAndTradePage.ets                // 个股行情交易页（Canvas分时走势+涨跌统计网格+买卖底部栏）
│   │   │   ├── FontSettingsPage.ets                 // 适老设置页（常规/关怀切换+字号模式+倍率选项；关怀版下自动简化为零决策）
│   │   │   └── LayoutShowcasePage.ets               // 常用布局示例（Grid列数·Flex换行·Row↔Column等）
│   │   └── entryability/
│   │       └── EntryAbility.ets                     // 应用入口（FontScaleManager初始化+onConfigurationUpdate监听+沉浸式窗口配置与系统栏着色）
│   └── resources/
│       └── base/media/                              // SVG矢量图标资源
└── build-profile.json5                              // 构建配置
```

#### 参考文档

[DynamicLayout](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-dynamiclayout)

[显式动画 animateTo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-explicit-animation)

[状态管理（V2）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-state-management-v2)

[AppStorageV2：应用全局 UI 状态存储](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-appstoragev2)

[@Local装饰器：组件内部状态](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-local)

[@Param：组件外部输入](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-param)

[@ObservedV2装饰器和@Trace装饰器：类属性变化观测](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-observedv2-and-trace)

[自定义字体设置](https://developer.huawei.com/consumer/cn/doc/doccenter-scenario/bpta-custom-font-settings)

#### 示例代码

- 应用适老化解决方案示例代码
