---
title: "行情看盘解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/marketanalysisandtradingview-0000002772874458
fileName: marketanalysisandtradingview-0000002772874458
lang: cn
section: "行业解决方案 > 行业分类 > 金融理财类行业解决方案 > 关键场景示例"
updated: "2026-10-29 02:08:16"
---
# 行情看盘解决方案

#### 场景介绍

用户在交易时段需要持续跟踪自选股行情，但行情往往只在打开应用时才能看到：应用退到后台后进程挂起、推送中断，桌面场景下更是完全没有行情触达，只能反复打开应用确认价格，既耗时又容易错过买卖时机。本文介绍如何用桌面卡片与全局浮窗补齐盯盘能力，并结合屏幕常亮提升盯盘体验。

本示例用[ArkTS卡片](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-form-overview)提供手动刷新与实时推送两张2×2桌面卡片；用[闪控球](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/floatingball-guide)和[闪控窗](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/float-view-guide)承担应用退后台后的全局浮窗盯盘，闪控球常驻屏幕轮播行情，点击可展开闪控窗查看自选列表；屏幕常亮通过[window](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-window)的setWindowKeepScreenOn接口实现，支持全局开关与页面级常亮两种模式。

本示例适用于下述场景：

- 屏幕常亮：进入个股详情页即自动开启屏幕常亮（setWindowKeepScreenOn），屏幕不熄灭、无需反复点亮；
- 桌面卡片：不打开应用时，桌面2×2卡片让行情始终可见。手动刷新卡点击“刷新”经call事件拉起应用后台更新一轮最新行情，应用存活期间实时推送卡随行情引擎每3秒自动跳动，应用退后台或被杀后由系统被动刷新按定点/定时配额兜底，服务端接入Push后还可经代理刷新直接更新卡片字段、不依赖进程存活；
- 浮窗盯盘：在其他应用中操作时，闪控球与闪控窗提供脱离应用界面的全局浮窗盯盘。闪控球每3秒轮播下一只自选股的名称与涨跌幅，单击展开闪控窗查看完整自选列表，支持列表态/横幅态两种形态切换，点击个股直达详情页并自动关闭浮窗，无需在应用间反复切换打断当前操作。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/_gtsbi3vT-GRZsIaMxbquQ/zh-cn_image_0000002802154843.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8D0DF38F90FE00107380A930C5BBC7809CCEB52865052EC7C8A370D85F0FBCB)

#### 实现思路

1. 行情引擎：随机游走模拟与游走状态持久化。
  本地行情每3秒推进一轮，游走状态持久化保证序列连续。StockMonitorViewModel单例驱动引擎，每轮tick对全部股票做随机游走，结果同步到AppStorage的stockListData/currentMajor_indices/mergedStockList三个键，并联动自选列表刷新卡片与浮窗。游走价通过PreferencesUtil持久化，冷启动时恢复。
  ```
  private tick(force: boolean = false): void {
    // Deliver the manual intent remembered during the cold-start race: this round's payload has
    // manual = true and the manual card updates normally
    const manual: boolean = force || this.pendingForceRefresh;
    this.pendingForceRefresh = false;
    const stocks: StockInfo[] = AppStorage.get<StockInfo[]>('stockListData') ?? [];
    const indices: StockInfo[] = AppStorage.get<StockInfo[]>('currentMajor_indices') ?? [];
    const updatedStocks: StockInfo[] = this.simulate(stocks);
    const updatedIndices: StockInfo[] = this.simulate(indices);
    AppStorage.setOrCreate<StockInfo[]>('stockListData', updatedStocks);
    AppStorage.setOrCreate<StockInfo[]>('currentMajor_indices', updatedIndices);
    AppStorage.setOrCreate<StockInfo[]>('mergedStockList', [...updatedStocks, ...updatedIndices]);
    // Persist the walk state: a cold start after the app is killed (for example launched by a
    // card "Refresh") continues from the current prices and the series never rewinds
    PreferencesUtil.putPriceMap(this.priceMap);
    // Link: watchlist -> card push + floating ball carousel
    WatchStockModel.getInstance().updateWatchedStocks(manual);
  }
  ```
2. 桌面卡片：跨进程共享文件与四种刷新机制。
  本示例提供手动刷新卡（StockFormCard）与实时推送卡（StockPushCard）两张2×2卡片：手动刷新卡数值仅在用户点击"刷新"时更新，实时推送卡随行情每3秒自动跳动。主进程与卡片进程相互独立，行情数据经应用沙箱共享文件传递。两张卡片最多渲染10只，2×2卡片可视约3行，超出部分在卡片内上下滑动查看。
  卡片配置声明：在form_config.json中声明两张卡片。配置卡片名称、页面路径、是否启用更新、定点刷新时间与定时刷新周期；实时推送卡额外开启dataProxyEnabled以支持Push代理刷新。
  卡片生命周期管理：在EntryFormAbility中继承FormExtensionAbility。实现onAddForm、onFormEvent、onUpdateForm回调，分别承接卡片创建、事件触发、系统刷新等生命周期节点；onUpdateForm仅回调formId，靠onAddForm登记的formId区分手动刷新卡与实时推送卡。
  卡片初始数据下发：onAddForm中通过formBindingData.createFormBindingData构造初始数据。重读共享文件中最近一次自选行情，卡片上屏即是最新数据（无自选时展示空态）：
  ```
  onAddForm(want: Want): formBindingData.FormBindingData {
    const formId: string = (want.parameters?.[formInfo.FormParam.IDENTITY_KEY] ?? '') as string;
    const formName: string = (want.parameters?.[formInfo.FormParam.NAME_KEY] ?? '') as string;
    // ...
    // Register formId -> card name (persisted): onUpdateForm only receives a formId, so the
    // registry is what tells the manual card and the push card apart
    if (formId.length > 0 && formName.length > 0) {
      const registry: Record<string, string> = CardDataStore.loadRegistry(this.context);
      registry[formId] = formName;
      CardDataStore.saveRegistry(this.context, registry);
    }
    // Initialize the new card with the latest quotes from the shared file (the card shows its
    // empty state when nothing is watched)
    const payload: CardPayload = CardUtil.getCachedCardPayload(this.context);
    const bindingData: formBindingData.FormBindingData =
      formBindingData.createFormBindingData(this.buildFormDataByCard(formName, payload));
    // Push proxy refresh (device side ready): declare the fields of the push card that the
    // server Push message can proxy-refresh
    if (formName === PUSH_CARD_NAME) {
      bindingData.proxies = this.buildPushCardProxies(formId);
    }
    // Push once actively so the card shows the latest quotes the moment it appears
    this.pushLatestQuotes(formId, formName, 'onAddForm');
    return bindingData;
  }
  ```
  卡片数据接收：两卡片均通过LocalStorageProp接收下发字段，字段变化时自动驱动UI刷新。手动刷新卡接收finalWatchList自选数组、syncTimeText同步时间与refreshTick手动轮次信号；实时推送卡因Push刷新消息的formData仅支持标量value、数组无法随消息携带，改用扁平标量槽位：
  ```
  /** Watchlist quotes delivered by the main process (user-action deliveries only on this card) */
  @LocalStorageProp('finalWatchList') cardStockList: WatchedStockInfo[] = [];
  /**
   * Sync time text: accurate to the second, for the header display only; it does not drive the transition restore
   * (see refreshTick)
   */
  @LocalStorageProp('syncTimeText') syncTimeText: string = '';
  /**
   * Manual round signal: the millisecond timestamp of the delivery; two manual rounds are
   * always different. @Watch only fires when the value changes, and syncTimeText stays the
   * same for two refreshes within one second, so the restore of the "Syncing..." transition is
   * driven by the always-changing refreshTick
   */
  @LocalStorageProp('refreshTick') @Watch('onManualRoundDelivered') refreshTick: number = 0;
  ```
  ```
  @LocalStorageProp('stock1Name') stock1Name: string = '';
  @LocalStorageProp('stock1Code') stock1Code: string = '';
  @LocalStorageProp('stock1Price') stock1Price: string = '';
  @LocalStorageProp('stock1Rate') stock1Rate: string = '';
  // Slots 2 - 9 follow the same pattern (Name / Code / Price / Rate per slot)
  // ...
  @LocalStorageProp('stock10Name') stock10Name: string = '';
  @LocalStorageProp('stock10Code') stock10Code: string = '';
  @LocalStorageProp('stock10Price') stock10Price: string = '';
  @LocalStorageProp('stock10Rate') stock10Rate: string = '';
  ```
  卡片刷新机制：本示例覆盖4种刷新机制，可按业务的刷新频率和服务端能力选择。
  点击图标刷新：手动刷新卡底部整条"刷新"栏点击后通过[postCardAction](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-postcardaction)的call事件拉起应用到后台，EntryAbility注册callee监听接收后推进一轮最新行情并回推全部卡片。call事件拉起UIAbility到后台需在module.json5中配置ohos.permission.KEEP_BACKGROUND_RUNNING权限。
  ```
  private requestCardRefresh(): void {
    this.refreshing = true;
    postCardAction(this, {
      'action': 'call',
      'abilityName': this.abilityName,
      'params': {
        'method': 'refreshQuotes'
      }
    });
  }
  ```
  ```
  private onRefreshQuotesCall = (data: rpc.MessageSequence): CallResult => {
    // ...
    // force = true: bypass the card push throttle so the latest quotes are delivered right after the tap
    StockMonitorViewModel.getInstance().refreshNow(true);
    return new CallResult(0);
  };
  ```
  应用前台主动刷新：应用进程存活期间，行情引擎每3秒经CardUtil推送一次数据。每轮写共享文件后调用formProvider.reloadAllForms批量触发卡片进程的onUpdateForm。
  ```
  static updateCardInfo(watchList: WatchedStockInfo[], force: boolean = false): void {
    const ctx: common.UIAbilityContext | undefined = AppStorage.get<common.UIAbilityContext>('abilityContext');
    if (ctx === undefined) {
      // ...
      return;
    }
    const now: number = Date.now();
    const manual: boolean =
      force || now - CardUtil.lastManualWriteTime < CardUtil.MANUAL_WRITE_GUARD_MS;
    if (force) {
      CardUtil.lastManualWriteTime = now;
    }
    const payload: CardPayload = { syncTime: now, watchList: watchList, manual: manual };
    CardDataStore.savePayload(ctx, payload);
    if (!force && now - CardUtil.lastReloadTime < CARD_REFRESH_THROTTLE_MS) {
      return;
    }
    CardUtil.lastReloadTime = now;
    CardUtil.reloadAll(ctx);
  }
  ```
  ```
  onUpdateForm(formId: string): void {
    const registry: Record<string, string> = CardDataStore.loadRegistry(this.context);
    const formName: string = registry[formId] ?? '';
    if (formName === MANUAL_CARD_NAME) {
      // Manual refresh card: only user-action deliveries (payload.manual = true) update the
      // values; engine auto ticks (manual = false) are skipped so the card keeps the quotes of
      // the last manual refresh
      const payload: CardPayload = CardUtil.getCachedCardPayload(this.context);
      if (!payload.manual) {
        // ...
        return;
      }
    }
    this.pushLatestQuotes(formId, formName, 'onUpdateForm');
  }
  ```
  系统被动刷新：系统按form_config.json中updateDuration与scheduledUpdateTime配置的定点/定时策略触发onUpdateForm回调（[ArkTS卡片被动刷新](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-passive-refresh)），与主动链路共用同一回调，回调内重读共享文件下发最近一次行情，受定点刷新每天50次、定时刷新每天24次额度限制。
  注意应用前台主动刷新仅在进程存活期间生效：进程被冻结或被杀后共享文件停留在最后快照，被动刷新只能重绘旧数据，真实业务应在回调内改走网络数据源拉取最新行情。
  Push推送刷新：在onAddForm中通过bindingData.proxies声明需要Push代理刷新的字段，之后由服务端调用Push Kit下发代理刷新消息，直接更新卡片字段。本示例端侧已就绪：form_config.json为推送卡开启dataProxyEnabled，proxies覆盖syncTimeText与stock1至stock10全部槽位字段：
  ```
  private buildPushCardProxies(formId: string): formBindingData.ProxyData[] {
    const keys: string[] = ['syncTimeText'];
    for (let i: number = 0; i < PUSH_CARD_MAX_ROW; i++) {
      const slot: number = i + 1;
      keys.push('stock' + slot + 'Name');
      keys.push('stock' + slot + 'Code');
      keys.push('stock' + slot + 'Price');
      keys.push('stock' + slot + 'Rate');
    }
    const proxies: formBindingData.ProxyData[] = [];
    for (let i: number = 0; i < keys.length; i++) {
      const proxy: formBindingData.ProxyData = { key: keys[i], subscriberId: formId };
      proxies.push(proxy);
    }
    return proxies;
  }
  ```
  服务端链路：在HarmonyOS 开发者中心开通Push服务，端侧pushService.getToken获取pushToken并与formId、formName、moduleName、abilityName上报应用服务端；服务端[基于服务账号生成鉴权令牌](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-jwt-token)后，调用Push Kit场景化接口下发卡片刷新消息，消息体携带递增的version与标量formData，金融理财垂类单卡每日推送上限150次（详见[ArkTS卡片Push刷新](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-update-by-push)）。
  - Push推送刷新为可选扩展能力：如需启用服务器推送刷新，将pushToken与formId上传至应用服务端，服务端基于服务账号生成鉴权令牌获取token后调用Push接口下发代理刷新消息。本示例不含服务端实现，需与真实行情源做端云联调；端侧声明已就绪，接入服务端即可生效；
  - 卡片行情数据为本地模拟引擎生成（每3秒随机游走），实际使用需对接真实行情数据源；
  - 系统被动刷新受定点刷新每天50次、定时刷新每天24次额度限制，金融场景下高频刷新建议结合应用前台主动刷新或Push推送刷新。
3. 浮窗盯盘编排：权限、创建与绑定。
  FloatPanelController单例的编排顺序如下：
  - 申请FLOAT_VIEW权限；
  - 创建闪控球与闪控窗；
  - setUIContent挂载FloatViewPage；
  - 按自选数计算窗口尺寸；
  - bind绑定（单击闪控球展开闪控窗）；
  - 启动闪控球；
  - 启动3秒轮播并订阅行情广播。
  闪控球每3秒切换下一只自选股展示名称与涨跌幅，个股数值由行情广播实时刷新，与应用内、卡片同拍。
  startAndWait对已停止或初始化失败的旧实例先reset再重建，避免复用旧状态；失败时同样重置，保证下次调用可重试。首页"开始盯盘"按钮与加自选的自动拉起走同一入口，浮窗停止后可随时重新拉起。
  ```
  private async bindControllers(): Promise<void> {
    const watchList: WatchedStockInfo[] = AppStorage.get<WatchedStockInfo[]>('finalWatchList') ?? [];
    if (watchList.length === 0) {
      // ...
      return;
    }
    const ballParams: floatingBall.FloatingBallParams = {
      template: floatingBall.FloatingBallTemplate.NORMAL,
      title: watchList[0].name,
      content: watchList[0].rate,
      backgroundColor: '#333333'
    };
    if (FloatViewController.floatViewController !== undefined &&
      FloatingBallController.floatingBallController !== undefined) {
      try {
        await floatView.bind(FloatViewController.floatViewController,
          FloatingBallController.floatingBallController, ballParams);
      } catch (err) {
        // Bind failure is not fatal: the floating ball still runs without the expanded view
        // ...
      }
    }
  }
  ```
4. 闪控窗内容页：列表态/横幅态与数据通道。
  闪控窗是独立UI实例，数据依赖eventHub推送。FloatViewPage在aboutToAppear中从AppStorage读取初始自选，之后订阅主进程eventHub的'update finalWatchList'事件接收实时行情（WatchStockModel在行情刷新、自选增删时emit）。
  ```
  aboutToAppear(): void {
    const initial: WatchedStockInfo[] | undefined = AppStorage.get<WatchedStockInfo[]>('finalWatchList');
    if (initial !== undefined) {
      this.floatWatchList = initial;
    }
    this.abilityCtx = AppStorage.get<common.UIAbilityContext>('abilityContext');
    // The float view is a UI instance independent of the main window, so @StorageLink does not
    // work across instances; the latest watchlist arrives through this eventHub broadcast
    this.abilityCtx?.eventHub.on('update finalWatchList', (watchList: WatchedStockInfo[]) => {
      this.floatWatchList = watchList;
    });
  }
  ```
5. 自选管理与统一入口。
  WatchStockModel统一管理自选数据。单例持有自选列表（上限10只，preferences持久化），行情刷新与自选增删后联动卡片与浮窗：CardUtil推送全部卡片、eventHub广播浮窗。
  WatchFlow.toggleWatch是三处操作（首页星标、长按菜单、详情页按钮）的统一入口：未盯盘则加入自选并异步拉起浮窗；已盯盘则移除自选，移除最后一只时自动停止浮窗。
  ```
  export function toggleWatch(code: string): WatchFlowResult {
    const model: WatchStockModel = WatchStockModel.getInstance();
    if (model.isStockWatched(code)) {
      model.removeStock(code);
      if (model.getWatchedStocks().length === 0) {
        FloatPanelController.stopIfRunning();
      }
      return WatchFlowResult.REMOVED;
    }
    const stock: StockInfo | undefined = findStock(code);
    if (stock === undefined) {
      return WatchFlowResult.NOT_FOUND;
    }
    const added: boolean = model.addStock(stock);
    if (!added) {
      return WatchFlowResult.FULL;
    }
    // After a successful add, start the floating ball / float view (permission request + create +
    // bind + start). A start failure only logs (startAndWait already resets the controller so the
    // next action can retry) and never blocks the add-to-watchlist flow
    FloatPanelController.startAndWait();
    return WatchFlowResult.ADDED;
  }
  ```
6. 屏幕常亮。
  ScreenKeeper提供两种可叠加的常亮模式。全局模式：首页Toggle开关，AppStorage持久化；页面模式：页面onShown/onHidden配对调用request/release，内部引用计数管理。最终窗口常亮状态=全局开关为true||页面引用计数大于0。
  底层通过window.getLastWindow获取窗口实例后调用setWindowKeepScreenOn设置窗口级标志位，该标志位仅在应用前台生效，退到后台系统自动忽略。个股详情页onShown自动开启常亮并提示，onHidden自动释放。
  ```
  private static async apply(): Promise<void> {
    const finalOn: boolean = ScreenKeeper.isGlobalKeepOn() || ScreenKeeper.pageRefCount > 0;
    try {
      const ctx: common.Context = ScreenKeeper.getContext();
      const win: window.Window = await window.getLastWindow(ctx);
      await win.setWindowKeepScreenOn(finalOn);
      // ...
    } catch (err) {
      // A keep-on failure does not affect the page; the flag is re-applied on the next request
      // ...
    }
  }
  ```
  | 维度 | 全局常亮 | 页面级常亮 |
  | --- | --- | --- |
  | 触发方式 | 首页开关手动开启 | 进入个股详情页自动开启 |
  | 生效范围 | 全应用所有页面 | 仅当前页面 |
  | 释放方式 | 手动关闭 | 离开页面自动释放 |

- 本示例行情数据为本地随机游走模拟，仅用于演示实时刷新链路；真实业务可将StockMonitorViewModel中的simulate方法替换为行情接口轮询或WebSocket推送。
- 闪控球、闪控窗依赖设备能力支持。
- 受限开放权限发布上架前需按官方流程申请。

#### 环境准备

- 本示例基于DevEco Studio 7.0.0 Release版本进行编译运行。
- 本示例基于API Version 26 Release版本进行开发与验证。

#### 权限说明

使用浮窗权限：[ohos.permission.FLOAT_VIEW](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissionfloat_view)。

使用闪控球权限：[ohos.permission.USE_FLOAT_BALL](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissionuse_float_ball)。

拉起应用到后台：[ohos.permission.KEEP_BACKGROUND_RUNNING](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissionkeep_background_running)。

#### 工程目录

```
├──entry/src/main/ets                         // 代码区
│  ├──entryability
│  │  └──EntryAbility.ets                     // 应用入口，数据初始化、卡片call事件接收、防窥监听
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets               // 备份恢复扩展
│  ├──entryformability
│  │  └──EntryFormAbility.ets                 // 卡片扩展，formId注册表路由、按卡片类型下发与Push代理声明
│  ├──pages
│  │  ├──Index.ets                            // 首页，行情列表、自选盯盘、常亮开关
│  │  ├──StockDetailPage.ets                  // 个股详情页，分时图与页面级常亮
│  │  └──FloatViewPage.ets                    // 闪控窗内容页，列表态与横幅态
│  ├──viewmodel
│  │  └──StockMonitorViewModel.ets            // 行情引擎，定时随机游走与游走状态持久化
│  ├──model
│  │  ├──StockInfo.ets                        // 行情与自选数据结构
│  │  ├──StockMockData.ets                    // 本地模拟行情数据源
│  │  └──WatchStockModel.ets                  // 自选股管理，联动卡片与浮窗
│  ├──views
│  │  ├──StockListItem.ets                    // 首页行情行组件
│  │  ├──FloatViewStockList.ets               // 闪控窗列表态组件
│  │  └──FloatViewStockBanner.ets             // 闪控窗横幅态组件
│  ├──utils
│  │  ├──CardDataStore.ets                    // 卡片跨进程共享文件与formId注册表
│  │  ├──CardUtil.ets                         // 卡片数据推送，节流与手动刷新保护
│  │  ├──FloatPanelController.ets             // 浮窗盯盘编排，权限申请与生命周期管理
│  │  ├──FloatViewController.ets              // 闪控窗能力封装
│  │  ├──FloatingBallController.ets           // 闪控球能力封装
│  │  ├──ScreenKeeper.ets                     // 屏幕常亮，全局开关与页面引用计数
│  │  ├──AntiPeepUtils.ets                    // 防窥保护，状态监听与蒙层拉起
│  │  ├──WatchFlow.ets                        // 盯盘操作统一入口，加自选自动拉起浮窗
│  │  ├──PreferencesUtil.ets                  // 首选项工具类
│  │  ├──SecureRandomUtil.ets                 // 安全随机数，cryptoFramework随机源封装
│  │  └──Logger.ets                           // 日志工具类
│  └──widget/pages
│     ├──StockFormCard.ets                    // 手动刷新卡片页面
│     └──StockPushCard.ets                    // 实时推送卡片页面（扁平字段，Push代理刷新就绪）
└──entry/src/main/resources                   // 应用资源目录
```

#### 参考文档

[全链路盯盘开发实践](https://developer.huawei.com/consumer/cn/doc/doccenter-advanced-features/bpta-always-on-market-watch)

[ArkTS卡片概述](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-form-overview)

[卡片页面刷新概述](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-interaction-overview)

[闪控球开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/floatingball-guide)

[闪控窗开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/float-view-guide)

[闪控球窗口floatingBall](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-floatingball)

[闪控窗floatView](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-floatview)

[@ohos.window (窗口)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-window)

#### 示例代码

[行情看盘解决方案示例代码](https://gitcode.com/scenario_samples/MarketAnalysisAndTradingView)
