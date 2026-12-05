---
title: "股票行情折叠屏适配解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/foldablestocktickerdisplay-0000002782310470
fileName: foldablestocktickerdisplay-0000002782310470
lang: cn
section: "行业解决方案 > 行业分类 > 金融理财类行业解决方案 > 关键场景示例"
updated: "2026-11-06 05:08:16"
---
# 股票行情折叠屏适配解决方案

#### 场景介绍

折叠屏、平板等宽屏设备展开后，屏幕宽度远大于手机竖屏，股票行情应用若仍按单栏布局呈现，会出现信息密度不足、K线可读区域过大而详情信息远离视线、多只股票对比需要来回切换等问题。本方案面向宽屏设备的股票行情展示，提供以下能力：

- 侧边栏选股浏览：自选股列表以侧边栏承载，宽窗下推挤让位（Embed），窄窗（如系统分屏下的主窗）自动切换为浮层叠加（Overlay），收起后K线铺满整个内容区。
- 平行视界双股分栏对比：基于平行视界购物模式（navigationSplit），在右栏个股页的详情栏内发起横向对比，两栏分别渲染两只股票的完整个股页；点击侧边栏列表按“左点右出”切换右栏股票，逐层返回至铺满浏览态。
- 独立窗口：AI分析以独立UIAbility（multiton多实例）拉起，通过StartOptions指定分屏比例进入右半屏，与主窗互不挤压；重复拉起先广播关闭存量实例再创建新实例。

本文提供的是宽屏金融行情展示的框架，不是一款完整的行情产品。示例中的股票数据、AI应答均为本地模拟，仅用于演示交互，不涉及真实行情接口、账号体系或交易链路。

框架里的每个位置都可以替换成开发者自己的业务：侧边栏可以放自选、持仓或条件单列表；右栏对比页可以换成基金、债券或其他可对比标的内容；独立窗口也不限定为AI助手，如果应用里没有AI功能，这个窗口可以承载资讯、下单确认、客服会话等其他需要与主窗并行查看的内容。开发者按自己的业务场景配置数据源与页面内容即可。

#### 效果预览

单屏效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/zVChty5_R1WeZDzRuHDZzA/zh-cn_image_0000002782310934.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBA11A5CF633DD2FA78A27F314E4A6EA5E88F624AA7B7B093BB35BAF550C4297)

折叠屏效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/_xS_apDEQz61ThMHhsRygg/zh-cn_image_0000002782471118.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5958640AC8C08A5A824936D07D26EEE154C7BAF91394A974B7162EDDEE32ED8)

三折叠效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/vDBDFneMSxmcfAy47VWQMg/zh-cn_image_0000002811750675.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1B8BE7D08F96174D2ABBCD2AC32C62BD86E386500ED1B53EE443B9E8B634192)

#### 实现思路

1. 平行视界购物模式。
  在module.json5的easyGo字段声明easy_go配置文件（$profile:easy_go，文件位于resources/base/profile），宽窗与方窗都使用navigationSplit购物模式（mode: 0）：栈顶页面渲染在右栏，次栈顶渲染在左栏，右栏内容变化推动左栏让位，形成连续的对比体验。enableInSplitScreen保证AI窗口以系统分屏拉起后平行视界仍然生效。
  ```
  {
    "common": {
      "displayModeOptions": {
        "wideWindowMode": "navigationSplit",
        "squareWindowMode": "navigationSplit",
        "navigationSplitOptions": {
          "homePage": "navBar",
          "mode": 0,
          "wideSplit": { "isDraggable": true },
          "squareSplit": { "isDraggable": true },
          "enableInSplitScreen": true,
          "disablePlaceholder": true,
          "splitDividerColor": {
            "light": "#14000000",
            "dark": "#14000000"
          }
        }
      }
    }
  }
  ```
2. 条件挂载Navigation。
  navigationSplit下Navigation一旦挂载，宽窗中必然分栏（空栈也会分出一个占位右栏），所以分栏开关不能依赖配置，而由业务状态控制组件挂载：没有对比股票时直接渲染个股页铺满内容区；进入对比后挂载Navigation，navBar渲染浏览股作为左栏，栈顶对比页渲染在右栏。
  ```
  Stack() {
    // Browse mode: no Navigation mounted, stock page fills the content area
    if (appStore.compareStockId === '') {
      StockContentView({
        stockId: appStore.navStockId,
        showBack: false,
        onCompare: (id: string): void => {
          this.compareFromNav(id);
        }
      })
    }
    // Compare mode: Navigation mounted, parallel view splits into two columns
    if (appStore.compareStockId !== '') {
      Navigation(this.pathStack) {
        // navBar: browse stock mirrors as left column, compare entry stays in right column
        // backPlaceholder aligns with the right column's back row to avoid title misalignment between the two
        // columns
        StockContentView({
          stockId: appStore.navStockId,
          showBack: false,
          showCompare: false,
          backPlaceholder: true
        })
      }
      .hideTitleBar(true)
      .navDestination(pageMap)
      // Layout mode is centralized in compareNavMode (AI-docked narrow window goes Stack single column);
      // drag range clamped to [120, 560] to avoid degenerate navBar widths
      .mode(this.compareNavMode)
      .navBarWidth(this.overlaySidebar ? '50%' : 240)
      .navBarWidthRange([120, 560])
      .layoutWeight(1)
      .backgroundColor(Theme.BG_PAGE)
    }
  }
  .layoutWeight(1)
  // Narrow-window overlay mode: drag-collapse is fully disabled (autoHide off), so the content area takes over
  // tap-collapse explicitly — tapping the K-line/detail area collapses the overlay (the top bar sits outside
  // the Stack, no bubbling, unaffected)
  .onClick(() => {
    if (this.overlaySidebar && appStore.sidebarShow) {
      appStore.sidebarShow = false;
    }
  })
  // Swipe left on the content area also dismisses the drawer, so the gesture works wherever the finger lands
  .gesture(PanGesture({ fingers: 1, direction: PanDirection.Horizontal, distance: 1 })
    .onActionEnd((event: GestureEvent): void => {
      if (this.overlaySidebar && appStore.sidebarShow && event.offsetX < -40) {
        appStore.sidebarShow = false;
      }
    }))
  ```
  左右栏各自显示哪只股票不需要额外的业务状态，按栈结构推导即可：
  - 栈空：浏览态，个股页铺满内容区；
  - 栈深为1：浏览股镜像在左栏，栈顶在右栏；
  - 栈深大于等于2：次栈顶在左栏，栈顶在右栏。
  每次push、replace、pop以及系统返回手势后统一刷新一次这个推导结果。列表在浏览态只切浏览股（不产生路由跳转），在对比态用replacePathByName替换右栏股票，表现为“左点右出”。返回键只在右栏栈顶页显示，避免左栏出现一个实际会弹掉右栏的返回键。
3. 侧边栏宽窄窗自适应。
  侧边栏用SideBarContainer承载。宽窗用Embed推挤让位，不遮挡K线；窗口窄于700vp（AI分屏后的半屏主窗、折叠屏半展开等形态）切换为Overlay浮层叠加，K线不因侧边栏展开而被压缩。浮层模式下侧边栏需要不透明底色，避免K线从侧边栏下方透出：
  ```
  SideBarContainer(this.overlaySidebar ? SideBarContainerType.Overlay : SideBarContainerType.Embed) {
    // Sidebar: watchlist panel
    Column() {
      StockListPanel({
        onPickStock: (id: string): void => {
          this.tapOpenStock(id);
        }
      })
    }
    .width('100%')
    .height('100%')
    // Overlay float needs opaque background to stay readable above the chart
    .backgroundColor(Theme.BG_PAGE)
  ```
  侧边栏显隐统一收敛到appStore.sidebarShow，窄窗启动与AI拉起前都能直接收起。内置控制按钮与autoHide关闭后，收起由内容区的点击和左滑显式接管：
  ```
  .sideBarWidth(Breakpoint.SIDEBAR_WIDTH)
  .showSideBar(appStore.sidebarShow)
  .minContentWidth(320)
  // No built-in divider drag (autoHide off): Embed opens/closes only via the top-bar toggle;
  // the overlay drawer also dismisses via tap-outside (content onClick) and swipe-left (panel pan)
  .autoHide(false)
  // Hide built-in control button, sidebar toggles only from top bar
  .showControlButton(false)
  ```
  窗口宽度由根容器onAreaChange实时跟踪，作为Overlay/Embed的判定依据：
  ```
  .onAreaChange((_oldArea: Area, newArea: Area) => {
    this.winW = newArea.width as number;
  })
  ```
  顶栏放在点击区之外，点它不会误收起；浮层里选中股票后主动收起，让K线立即可见。
4. 独立窗口分屏。
  应用中部分业务可以通过独立UIAbility承载，launchType配置为multiton，module.json5开启removeMissionAfterTerminate，窗口终止后自动移除任务栈。拉起时先广播事件让存量实例自关闭（multiton不会复用已有实例），再用StartOptions声明WINDOW_MODE_SPLIT_SECONDARY与等分比例进入右半屏；占去半屏后主窗放不下侧边栏，拉起前先收起侧边栏。
  本示例以AI分析窗口进行举例，AI对话回复基于关键词路由生成，用于演示交互链路。
  ```
  /** Launch a standalone AI instance (multiton), preferably presented as the right half of a split screen. */
  public static async startAiPanel(): Promise<boolean> {
    const now: number = Date.now();
    if (now - AiAbilityLauncher.lastStartMs < THROTTLE_MS) {
      return false;
    }
    AiAbilityLauncher.lastStartMs = now;
    const ctx: common.UIAbilityContext | undefined = AppStorage.get<common.UIAbilityContext>('mainUiContext');
    if (ctx === undefined) {
      hilog.error(DOMAIN, TAG, 'mainUiContext not found');
      return false;
    }
    // Close existing AI instance first, multiton never reuses
    emitAppEvent(AppEventId.AI_FORCE_CLOSE, { reason: 'relaunch' });
    const want: Want = {
      bundleName: 'com.example.foldablestocktickerdisplay',
      abilityName: 'AiAbility',
      parameters: { 'windowStyle': 'split' }
    };
    // Specify the split ratio on launch: the new instance enters system split screen, 1:1 with the main window.
    // Half-width AI window leaves no room for the sidebar, collapse it in advance
    // (shared appStore state); keep the sidebar if a narrower window (e.g. THIRD ratio) is provided later.
    const splitOptions: StartOptions = {
      windowMode: AbilityConstant.WindowMode.WINDOW_MODE_SPLIT_SECONDARY,
      splitRatio: window.SplitRatioPreference.EQUAL
    };
    appStore.sidebarShow = false;
    try {
      await ctx.startAbility(want, splitOptions);
      return true;
    } catch (e) {
      hilog.warn(DOMAIN, TAG, 'split start failed, fallback: %{public}s', JSON.stringify(e));
    }
    // Split params unsupported, fall back to plain launch
    const plainWant: Want = { bundleName: want.bundleName, abilityName: want.abilityName };
    try {
      await ctx.startAbility(plainWant);
      return true;
    } catch (e) {
      hilog.error(DOMAIN, TAG, 'startAiPanel failed: %{public}s', JSON.stringify(e));
      return false;
    }
  }
  ```
5. 其他能力。
  - 双击专注：双击任意一栏的K线收起该栏详情，K线连同标题行占满整栏，再双击恢复；双栏对比时左右栏各自独立。布局切换由宿主个股页持有，Canvas只上抛双击事件，切换时实例不销毁、靠约束变化重绘，同一只股票始终只有一份绘制逻辑。
  - K线自适应重绘：Canvas按当前画布宽高全量计算布局，可见蜡烛数、价格区间、成交量与日期轴分区都随宽度推导，栏宽变化（侧边栏展开收起、分栏推挤、专注切换）直接重绘，不需要多套绘制代码。
  - 沉浸式底色穿透：主窗与独立窗各自设置全屏布局，底色穿透状态栏与导航条，内容按避让高度留白；避让值按窗口隔离，避免分屏时两个窗口互相覆盖。

#### 环境准备

- 本示例基于DevEco Studio 7.0.0 Release版本进行编译运行。
- 本示例基于API Version 26 Release版本进行开发与验证。

#### 工程目录

```
├──entry/src/main/ets                             // 代码区
│  ├──aiability
│  │  └──AiAbility.ets                            // AI独立窗口Ability（multiton）
│  ├──common
│  │  ├──Breakpoint.ets                           // 断点与尺寸常量
│  │  ├──Lang.ets                                 // 系统语言判断与字符串资源解析
│  │  └──Theme.ets                                // 亮色主题色值
│  ├──components
│  │  ├──AiPanelView.ets                          // AI对话面板（气泡+输入）
│  │  ├──KLineChart.ets                           // Canvas自适应K线（双击专注）
│  │  ├──StockDetailPanel.ets                     // 个股详情（价格/分布/对比入口）
│  │  ├──StockListPanel.ets                       // 自选股列表
│  │  └──TopBar.ets                               // 顶栏（侧边栏开关/AI入口）
│  ├──data
│  │  └──MockStockData.ets                        // 模拟行情数据
│  ├──entryability
│  │  └──EntryAbility.ets                         // 主窗Ability（沉浸式避让）
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets                   // 备份框架Ability（模板默认）
│  ├──event
│  │  └──AppEvents.ets                            // 进程内事件（AI_FORCE_CLOSE等）
│  ├──model
│  │  ├──AiTaskModel.ets                          // AI会话模型
│  │  └──StockTypes.ets                           // 股票实体与K线数据类型
│  ├──pages
│  │  ├──AiPanelPage.ets                          // AI窗口页面（独立避让）
│  │  └──Index.ets                                // 主页面（侧边栏+条件挂载Navigation）
│  ├──service
│  │  ├──AiAbilityLauncher.ets                    // AI窗口拉起封装
│  │  ├──MockAiService.ets                        // 模拟AI应答（文案取自字符串资源）
│  │  └──WindowGeometry.ets                       // 浮动窗贴右布局
│  └──store
│     └──AppStore.ets                             // 进程级业务状态（栈同步）
├──entry/src/main/module.json5                    // Ability配置
└──entry/src/main/resources                       // 应用资源目录
   ├──base
   │  ├──element
   │  │  ├──color.json                            // 颜色资源（主窗与AI窗启动背景）
   │  │  └──string.json                           // 默认文案
   │  ├──media                                    // 应用图标与侧边栏图标
   │  └──profile
   │     ├──backup_config.json                    // 备份配置
   │     ├──easy_go.json                          // 平行视界购物模式配置
   │     └──main_pages.json                       // 页面路由清单
   ├──dark/element
   │  └──color.json                               // 深色启动窗背景
   ├──en_US/element
   │  ├──color.json                               // 启动窗背景色（英文目录）
   │  └──string.json                              // 英文文案
   └──zh_CN/element
      ├──color.json                               // 启动窗背景色（中文目录）
      └──string.json                              // 中文文案
```

#### 参考文档

[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)

[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)

[Canvas](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-components-canvas-canvas)

[window（窗口管理）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-window)

[UIAbility内组件启动模式](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability-launch-type)

[平行视界](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-easygo-parallel)

#### 示例代码

[股票行情折叠屏适配解决方案示例代码](https://gitcode.com/scenario_samples/FoldableStockTickerDisplay)
