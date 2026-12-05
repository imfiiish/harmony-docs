---
title: "BLE蓝牙扫描连接与自动重连方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/btreconnectdemo-0000002757080811
fileName: btreconnectdemo-0000002757080811
lang: cn
section: "行业解决方案 > 行业分类 > 实用工具类行业解决方案 > 关键场景示例"
updated: "2026-10-30 08:00:30"
---
# BLE蓝牙扫描连接与自动重连方案

#### 场景介绍

- 低功耗蓝牙的扫描连接与自动重连是智能家居/穿戴健康类应用的高频场景，如手机连接智能门锁、手环等BLE外围设备时，需长期保持GATT连接稳定，断连后能快速自动恢复。
- 本示例基于@kit.ConnectivityKit（access、ble）实现完整的BLE设备管理闭环，核心能力如下：

| 模块 | 核心能力 | 解决的痛点 |
| --- | --- | --- |
| **扫描发现** | 系统层ScanFilter过滤（UUID）+ 应用层过滤（两级名称提取 + 无名称设备过滤 + MAC归一化去重 + 已保存设备排除） | 设备名称缺失、回调频繁功耗浪费、扫描列表杂乱、同一会话内重复展示 |
| **固化** | addPersistentDeviceId 虚拟MAC固化到蓝牙子系统 | 蓝牙重启后虚拟MAC变更导致重连失败 |
| **连接** | MAC有效性校验+超时机制+旧GattClient清理 + 断连三级分类 | 连接卡死无响应、GattClient资源泄漏、用户主动断开被自动重连反复接回 |
| **重连** | 3次重试 + 并发控制 + 冷启动/蓝牙重启/前台恢复多场景自动恢复 | 意外断连不恢复、历史设备丢失、多设备重连资源竞争 |
| **后台保活** | bluetoothInteraction 长时任务 + 连接状态驱动启停 |  |

**关于经典蓝牙**：本方案仅使用BLE扫描和BLE GATT连接。BLE扫描返回的虚拟MAC地址不能用于经典蓝牙连接（如socket.sppConnect）。两者是不同的协议地址体系、扫描地址不互通、连接方式不同。用 BLE 地址调 connection.pairDevice 配对 → 配对成功后配对列表中同时包含 BLE 和经典蓝牙的配对信息 → 通过 getPairedDevices() + getRemoteDeviceName() 二次匹配设备名，拿到经典蓝牙虚拟 MAC → 再用它调 socket.sppConnect。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/4yEMQmgaSFWudouocCfPeQ/zh-cn_image_0000002777036814.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=62E4CF5C97A34EAF0D7F45A5E0D3BF88B29FA33557E4450CA758FCD6CF11D933)

#### 实现思路

本方案围绕四个核心模块：**扫描发现→连接→固化→重连**和两个独立模块：**日志埋点、后台保活（由蓝牙连接状态驱动）**，形成完整的BLE设备管理闭环。

**流程图:**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/RZmP2IjYR5GcDeRDTmff0w/zh-cn_image_0000002776806740.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A966382D1C3F93A5133E14550847CF6D1D20D9E2C9F86C0F4A4E01C24EE18B5)

#### **扫描发现方案**

本模块解决 BLE 设备从发现到展示给用户全链路的问题，分为扫描和结果过滤两个子模块：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/KN20eDDuTFm4oThXTf1etQ/zh-cn_image_0000002776966906.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFF888A331EA5FD02DABA54567FD19EF790115D86AE93AE2D3D8CE79ECB77E15)

1. 扫描
  **解决的痛点**：大量无关设备上报导致回调频繁、功耗浪费。
  **方案**：通过系统层过滤（ble.ScanFilter）在蓝牙芯片/协议栈层面过滤无关设备，减少回调量和功耗。
  **涉及接口**：
  - ble.startBLEScan(filters?, options?) — BLE扫描启停，filters支持按设备名称、服务UUID等条件在系统层过滤。
  - ble.stopBLEScan() — 停止BLE扫描。
  - ble.on('BLEDeviceFind') — BLE扫描结果订阅。
  - ble.ScanOptions — 扫描参数配置（interval扫描间隔、dutyMode扫描模式、matchMode匹配模式）。
  **流程图**：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/18VvswInSbCiABbkxcTO_Q/zh-cn_image_0000002776806944.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=684AE0B136008B770D14A1540D0ACC8D57BEDFC342F3F53390646DFE8C7D7387)
  **生产环境优化建议**：
  | 优化项 | 说明 |
  | --- | --- |
  | **系统层过滤优先** | 目标设备已知且广播了 serviceUUID 时，务必设置 ScanFilter.serviceUuid，在芯片层过滤可大幅降低功耗和回调频率 |
  | **两阶段扫描策略** | 阶段一：SCAN_MODE_LOW_LATENCY 快速发现；阶段二：发现目标后切换 SCAN_MODE_LOW_POWER 省电监控（dutyMode 决定扫描占空比与功耗） |
  | **后台扫描必须 LOW_POWER** | 长时间后台扫描用 LOW_LATENCY 会导致功耗和发热严重 |
  | **已知设备重连定向扫描** | 已知 MAC 时设置 ScanFilter.deviceId 定向扫描，几乎零冗余回调 |
  | **多目标设备多 filter** | 多个 ScanFilter 之间是 OR 关系，每个 filter 匹配一类设备 |
  | **过滤器数量≤3** | 过滤器资源为所有应用共享，单个应用超过3个可能导致开启扫描失败(2900009) |
  | 参数 | 快速发现 | 省电监控 | 说明 |
  | --- | --- | --- | --- |
  | dutyMode | LOW_LATENCY | LOW_POWER | 扫描占空比（性能/功耗权衡），BALANCED 为折中；本示例前台扫描用 LOW_LATENCY |
  | matchMode | AGGRESSIVE | AGGRESSIVE | 硬件过滤匹配模式：允许误报减少漏扫；STICKY 更严格但易漏扫 |
  | reportMode | NORMAL | NORMAL | 结果上报模式（API 15+，默认NORMAL）：NORMAL 扫到即报；BATCH 批量延迟上报（API 19+，此模式下 interval 才生效）；FENCE_* 围栏模式（进入/离开围栏才上报） |
  | interval | 不设置 | 不设置 | **上报延迟时间（ms），仅 BATCH 批量上报模式下生效**，NORMAL/围栏模式下扫到即报、该值被忽略；BATCH 模式下不设置或取值 [0,5000) 时系统默认 5000ms，缓存超限会提前上报 |
  **使用注意事项**：
  - ScanFilter的使用：ScanFilter中单个filter的多个条件是 AND 关系。
  - interval 是结果上报延迟，不是扫描节奏：仅在 reportMode: ScanReportMode.BATCH（批量上报模式，API 19+）下生效——报文先入芯片缓存队列，延迟 interval 毫秒后批量上报（不设置或取值 [0,5000) 时系统默认 5000ms，缓存超限提前上报），通过降低上报频率让系统更长时间保持休眠以省电。本示例用默认 NORMAL 模式（扫到即报），interval 不生效故不设置。
  - 扫描前需检查蓝牙状态：蓝牙未开启时调用startBLEScan会报错，需先通过 access.getState()确认为STATE_ON。
  - 扫描结束必须清理：页面销毁时调用stopScan()注销BLEDeviceFind监听，否则会持续消耗资源。
  - startScan 内需自清理残留监听：若 ble.on('BLEDeviceFind') 注册后 startBLEScan 抛异常（如过滤器超限2900009），监听器会泄漏，下次扫描将重复注册、同批结果处理两遍。本示例在 startScan 内先 ble.off('BLEDeviceFind')清理后再注册；业务侧仍应在页面销毁时调用 stopScan()。
  - BLEDeviceFind 回调在主线程：只做数据收集，避免耗时操作，UI更新用状态变量驱动。
  - BLE与经典蓝牙地址不互通：BLE扫描返回的虚拟MAC地址不能用于经典蓝牙连接（如socket.sppConnect），两种协议的地址体系完全独立。用 BLE 地址调 connection.pairDevice 配对 → 配对成功后配对列表中同时包含 BLE 和经典蓝牙的配对信息 → 通过 getPairedDevices() + getRemoteDeviceName() 二次匹配设备名，拿到经典蓝牙虚拟 MAC → 再用它调 socket.sppConnect。
  **核心代码**：
  ```
  startScan(filterName?: string, filterServiceUuid?: string): void {
    if (this.isScanning) {
      return;
    }
  
    const btState = this.checkBluetoothState();
    if (btState !== access.BluetoothState.STATE_ON) {
      hilog.error(DOMAIN, TAG, 'Bluetooth is not ON, state: %{public}d', btState);
      return;
    }
  
    this.filterName = filterName ?? '';
    this.filterServiceUuid = filterServiceUuid ?? '';
    this.foundDevices = [];
    this.isScanning = true;
  
    try {
      // Clean up possibly stale listeners first (ble.on may remain registered if the previous startBLEScan threw), to avoid duplicate callbacks
      try {
        ble.off('BLEDeviceFind');
      } catch (err) {
      }
      ble.on('BLEDeviceFind', (data: Array<ble.ScanResult>) => {
        const savedSet: Set<string> = this.buildSavedSet();
        for (let i = 0; i < data.length; i++) {
          try {
            const result: ble.ScanResult = data[i];
            const deviceId: string = result.deviceId;
            const rssi: number = result.rssi;
            let deviceName: string = result.deviceName;
            if (deviceName.length === 0) {
              deviceName = this.parseDeviceNameFromData(result.data);
            }
            const logDeviceId = deviceId;
            hilog.info(DOMAIN, TAG, 'Found device: %{private}s, name: %{public}s, rssi: %{public}d',
              logDeviceId, deviceName, rssi);
            this.addOrUpdateDevice(deviceId, deviceName, rssi, savedSet);
          } catch (err) {
            const parseError = err as BusinessError;
            hilog.warn(DOMAIN, TAG, 'Process scan result[%{public}d] failed, code: %{public}d',
              i, parseError.code);
          }
        }
        if (this.scanResultCallback !== undefined) {
          this.scanResultCallback(this.getFilteredDevices(savedSet));
        }
      });
  
      // Configure scan options
      const scanOptions: ble.ScanOptions = {
        dutyMode: ble.ScanDuty.SCAN_MODE_LOW_LATENCY,
        matchMode: ble.MatchMode.MATCH_MODE_AGGRESSIVE,
        phyType: ble.PhyType.PHY_LE_1M,
        reportMode: ble.ScanReportMode.NORMAL
      };
  
      const filters: Array<ble.ScanFilter> = this.buildScanFilters(this.filterName, this.filterServiceUuid);
      ble.startBLEScan(filters.length > 0 ? filters : null, scanOptions);
      hilog.info(DOMAIN, TAG, 'BLE scan started, filters: %{public}s',
        filters.length > 0 ? JSON.stringify(filters) : 'null');
    } catch (err) {
      const error = err as BusinessError;
      hilog.error(DOMAIN, TAG, 'startScan failed, code: %{public}d, msg: %{public}s', error.code, error.message);
      this.isScanning = false;
    }
  }
  ```
2. 扫描结果过滤
  特别注意事项：在生产环境中，如果业务明确可以通过系统层过滤已能够满足查找到设备，可以不用这个应用层的扫描结果过滤。
  **解决的痛点**：
  1. 系统层无法过滤到准确的扫描设备信息，需要应用层进行二次过滤扫描结果。
  2. BLE扫描经常获取不到完整设备名称。
  3. 无名称设备混杂在列表中，影响用户体验。
  4. 同一设备在一批结果中多次上报，造成列表重复、频繁刷新。
  5. 已保存设备仍出现在扫描列表中，造成"可重复添加"的困惑。
  **方案**：通过**两级名称提取 + 无名称设备过滤 + MAC归一化去重 + 已保存设备排除 + 应用层名称过滤**的应用层二次过滤，从原始扫描结果中提取设备名称并过滤去重，确保扫描结果列表干净无重复。
  **两级名称提取**（BLEDeviceFind回调中，按优先级逐级尝试）：
  - 第1级：ScanResult.deviceName — BLE扫描结果自带名称，部分设备会提供。
  - 第2级：广播数据解析名称（AD Type 0x08/0x09） — 系统名称为空时，从BLE广播包原始字节中遍历AD Structure提取名称。
  **过滤链路流程图：**（BLEDeviceFind回调中，信息提取后逐级过滤）：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/P7MamEdYRK2Dhu3rkSpf-A/zh-cn_image_0000002806087581.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1893E3D255BDCB396C96473329730368E7B064F06E682E06E5A157EBA8AAE03)
  **无名称设备过滤**：两级提取后名称仍为空的设备，直接跳过不加入扫描列表。
  BLE扫描结果中大量设备不广播名称（未配置的蓝牙芯片、其他手机的BLE广播、信标Beacon等）。统一过滤不展示，除非业务明确需要发现所有BLE设备。
  **MAC归一化去重**：同一扫描会话内虚拟MAC地址稳定（官方FAQ），将 deviceId 统一 toUpperCase()后与已发现列表比对，命中只更新RSSI、未命中才新增条目，保证列表不重复、界面不闪烁。
  关于跨扫描会话的MAC轮转，同一物理设备MAC变更后视为新设备；设备身份的长期稳定性由固化机制（addPersistentDeviceId）保证，跨会话的重复展示依赖"已保存设备排除"过滤兜底。
  **已保存设备排除**：每批扫描回调构建一次已保存设备ID的归一化集合（savedSet），已保存设备既不加入列表（addOrUpdateDevice入口拦截），也在展示前二次过滤（getFilteredDevices），因此**扫描进行中点击"连接"成功的设备会立即从扫描列表消失**。
  **生产环境优化建议**：
  | 优化项 | 说明 |
  | --- | --- |
  | **savedSet 每批构建一次** | 已保存设备集合在每批 BLEDeviceFind 回调构建一次并向下传递复用，避免逐条结果全量遍历持久化数据（O(N×M)次对象分配） |
  | **单条结果异常隔离** | 每条扫描结果的解析用 try-catch 包裹，一条畸形广播数据不会中断整批处理 |
  | **名称过滤用应用层子串匹配** | includes 大小写不敏感子串匹配；不下发系统层 ScanFilter.name（其为精确匹配，语义冲突会导致部分名称搜索无结果） |
  | **RSSI 弱信号过滤** | 生产环境可在应用层增加 RSSI 过滤（如 rssi < -90 跳过， -20表示信号极强），极弱信号大概率连不上 |
  **核心代码**：
  ```
  ble.on('BLEDeviceFind', (data: Array<ble.ScanResult>) => {
    const savedSet: Set<string> = this.buildSavedSet();
    for (let i = 0; i < data.length; i++) {
      try {
        const result: ble.ScanResult = data[i];
        const deviceId: string = result.deviceId;
        const rssi: number = result.rssi;
        let deviceName: string = result.deviceName;
        if (deviceName.length === 0) {
          deviceName = this.parseDeviceNameFromData(result.data);
        }
        const logDeviceId = deviceId;
        hilog.info(DOMAIN, TAG, 'Found device: %{private}s, name: %{public}s, rssi: %{public}d',
          logDeviceId, deviceName, rssi);
        this.addOrUpdateDevice(deviceId, deviceName, rssi, savedSet);
      } catch (err) {
        const parseError = err as BusinessError;
        hilog.warn(DOMAIN, TAG, 'Process scan result[%{public}d] failed, code: %{public}d',
          i, parseError.code);
      }
    }
    if (this.scanResultCallback !== undefined) {
      this.scanResultCallback(this.getFilteredDevices(savedSet));
    }
  });
  ```

#### **连接**

**解决的痛点**：连接卡死无响应、GattClient资源泄漏、用户主动断开后被自动重连反复接回。

**方案**：基于GATT客户端实现设备连接，包含MAC地址有效性校验、旧连接清理、超时机制和断连原因三级分类，精准驱动后续行为。

**涉及接口**：

- ble.createGattClientDevice() — 创建GATT客户端实例。
- GattClientDevice.connect() — 发起GATT连接。
- GattClientDevice.disconnect() — 断开GATT连接。
- GattClientDevice.close() — 关闭GATT客户端，释放资源。和连接的基础权限。
- GattClientDevice.on('BLEConnectionStateChange') — 订阅GATT连接状态变化。
- GattClientDevice.getRssiValue() — 读取远端设备RSSI信号强度。

**流程图**：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/4_NJiuSdR2GX3cVAOkfjFQ/zh-cn_image_0000002806172179.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC1164EF403767E734641A8DCF38A03168BC193C8462B7E4115BAAB5B807E636)

**使用注意事项**：

- 连接前必须校验MAC有效性：调用 isValidRandomDeviceId，失效地址直接拒绝并标记重连失败，避免浪费15秒超时等待。
- 连接前必须关闭旧GattClient：同一设备重复调用 createGattClientDevice 会导致多个客户端实例，必须先 disconnect+close 旧实例再创建新的。
- disconnect 和 close 的区别：disconnect 断开连接但不释放资源，close 才是真正释放；必须先 disconnect 再 close，且必须 off('BLEConnectionStateChange') 注销回调。
- 超时定时器必须配对清理：连接成功时 cancelConnectTimeout，否则定时器回调会误触。
- 断连回调中的三级分类是关键：必须根据 isUserDisconnected 和 wasConnecting 区分断连原因，否则用户主动断开也会触发自动重连。
- 用户主动断开必须先标记再断开：先 markUserDisconnect 持久化用户意图，再调用 disconnect/close，确保断连回调中能识别。
- 首次连接成功必须固化：通过 deviceStore.getDeviceName 判断是否新设备，新设备调用 saveDevice 固化虚拟MAC。
- isValidRandomDeviceId 在低API版本可能不存在：需 try-catch 包裹，异常时降级为继续连接。

**核心代码**：

```
connectDevice(deviceId: string, deviceName: string): void {
  const logDeviceId = deviceId;
  this.cancelReconnect(deviceId);
  this.cancelConnectTimeout(deviceId);
  this.deviceStore.clearUserDisconnect(deviceId);
  const isReconnect: boolean = this.reconnectingDevices.has(deviceId);
  this.reconnectFailedDevices.delete(deviceId);
  this.connectingDevices.add(deviceId);
  this.logger.log(LogEvent.CONNECT_START, deviceId, deviceName,
    isReconnect ? 'Auto reconnecting...' : 'User initiated connect', LogLevel.INFO,
    isReconnect ? ReconnectReason.CONNECT_FAIL_RETRY : 'User action');

  try {
    const isValid: boolean = access.isValidRandomDeviceId(deviceId);
    hilog.info(DOMAIN, TAG, 'isValidRandomDeviceId(%{private}s): %{public}s', logDeviceId, isValid.toString());
    if (!isValid) {
      hilog.warn(DOMAIN, TAG, 'Device MAC is invalid, abort connect: %{private}s', logDeviceId);
      this.logger.log(LogEvent.CONNECT_FAIL, deviceId, deviceName,
        'Invalid virtual MAC address, connection rejected', LogLevel.ERROR, 'isValidRandomDeviceId returned false');
      this.connectingDevices.delete(deviceId);
      this.reconnectingDevices.delete(deviceId);
      this.reconnectFailedDevices.add(deviceId);
      this.notifyReconnectStateCallbacks(deviceId, false);
      this.notifyReconnectFailedCallbacks(deviceId, true);
      this.notifyConnectionCallbacks(deviceId, false);
      this.processReconnectQueue();
      return;
    }
  } catch (err) {
    hilog.warn(DOMAIN, TAG, 'isValidRandomDeviceId check failed for %{private}s', logDeviceId);
    this.logger.log(LogEvent.CONNECT_EXCEPTION, deviceId, deviceName,
      'Exception while validating MAC address, continuing to connect', LogLevel.WARN, 'Exception: ' + (err instanceof Object ? String(err) : 'unknown'));
  }

  try {
    const existingClient: ble.GattClientDevice | undefined = this.gattClients.get(deviceId);
    if (existingClient !== undefined) {
      this.logger.log(LogEvent.CONNECT_EXISTING_CLOSE, deviceId, deviceName,
        'Existing GattClient found, closing it before reconnecting', LogLevel.INFO, 'Possible cause: previous connection not cleaned up properly');
      existingClient.off('BLEConnectionStateChange');
      existingClient.disconnect();
      existingClient.close();
      this.gattClients.delete(deviceId);
    }
    const gattClient: ble.GattClientDevice = ble.createGattClientDevice(deviceId);
    this.gattClients.set(deviceId, gattClient);
    gattClient.on('BLEConnectionStateChange', (state: ble.BLEConnectionChangeState) => {
      if (state.deviceId !== deviceId) {
        return;
      }
      if (state.state === constant.ProfileConnectionState.STATE_CONNECTED) {
        hilog.info(DOMAIN, TAG, 'BLE connected: %{public}s', state.deviceId);
        this.cancelConnectTimeout(state.deviceId);
        this.connectingDevices.delete(state.deviceId);
        this.reconnectRetries.delete(state.deviceId);
        const wasReconnecting: boolean = this.reconnectingDevices.has(state.deviceId);
        this.reconnectingDevices.delete(state.deviceId);
        this.reconnectFailedDevices.delete(state.deviceId);
        this.notifyReconnectStateCallbacks(state.deviceId, false);
        this.notifyReconnectFailedCallbacks(state.deviceId, false);
        this.connectedDevices.set(state.deviceId, deviceName);
        const isNewDevice: boolean = this.deviceStore.getDeviceName(state.deviceId).length === 0;
        if (isNewDevice) {
          this.deviceStore.saveDevice(state.deviceId, deviceName);
        }
        this.logger.log(wasReconnecting ? LogEvent.RECONNECT_SUCCESS : LogEvent.CONNECT_SUCCESS,
          state.deviceId, deviceName,
          wasReconnecting ? 'Auto reconnect succeeded, connection restored' : 'Connected successfully', LogLevel.INFO,
          wasReconnecting ? 'Reconnect succeeded' : 'First connection succeeded');
        this.notifyConnectionCallbacks(state.deviceId, true);
        this.updateBackgroundRunningState();
        this.processReconnectQueue();
      } else if (state.state === constant.ProfileConnectionState.STATE_DISCONNECTED) {
        hilog.info(DOMAIN, TAG, 'BLE disconnected: %{private}s', state.deviceId);
        this.cancelConnectTimeout(state.deviceId);
        this.connectedDevices.delete(state.deviceId);
        const disconnectedClient: ble.GattClientDevice | undefined = this.gattClients.get(state.deviceId);
        if (disconnectedClient !== undefined) {
          try {
            disconnectedClient.off('BLEConnectionStateChange');
            disconnectedClient.close();
          } catch (err) {
            hilog.error(DOMAIN, TAG, 'Close gattClient on disconnect failed: %{private}s', state.deviceId);
          }
        }
        this.gattClients.delete(state.deviceId);
        const wasConnecting: boolean = this.connectingDevices.has(state.deviceId);
        if (wasConnecting) {
          this.connectingDevices.delete(state.deviceId);
        }
        const isUserDisconnect: boolean = this.deviceStore.isUserDisconnected(state.deviceId);
        if (isUserDisconnect) {
          this.logger.log(LogEvent.DISCONNECT_USER, state.deviceId,
            this.getDeviceDisplayName(state.deviceId), 'User disconnected', LogLevel.INFO,
            DisconnectReason.USER_TAP);
          this.reconnectingDevices.delete(state.deviceId);
          this.notifyReconnectStateCallbacks(state.deviceId, false);
          this.notifyConnectionCallbacks(state.deviceId, false);
          this.deviceStore.clearUserDisconnect(state.deviceId);
          this.processReconnectQueue();
        } else if (wasConnecting) {
          this.logger.log(LogEvent.DISCONNECT_CONNECTING_FAIL, state.deviceId,
            this.getDeviceDisplayName(state.deviceId),
            'Disconnected while connecting, auto reconnect in ' + RECONNECT_DELAY_MS + 'ms', LogLevel.WARN,
            DisconnectReason.CONNECT_FAILED);
          this.notifyConnectionCallbacks(state.deviceId, false);
          if (this.reconnectingDevices.has(state.deviceId)) {
            this.reconnectingDevices.delete(state.deviceId);
          }
          this.scheduleReconnect(state.deviceId, deviceName, DisconnectReason.CONNECT_FAILED);
        } else {
          this.logger.log(LogEvent.DISCONNECT_UNEXPECTED, state.deviceId,
            this.getDeviceDisplayName(state.deviceId),
            'Unexpectedly disconnected, auto reconnect in ' + RECONNECT_DELAY_MS + 'ms', LogLevel.WARN,
            DisconnectReason.LINK_LOSS);
          this.notifyConnectionCallbacks(state.deviceId, false);
          if (this.reconnectingDevices.has(state.deviceId)) {
            this.reconnectingDevices.delete(state.deviceId);
          }
          this.scheduleReconnect(state.deviceId, deviceName, DisconnectReason.LINK_LOSS);
        }
        this.updateBackgroundRunningState();
      }
    });

    gattClient.connect();
    this.startConnectTimeout(deviceId);
    hilog.info(DOMAIN, TAG, 'Connecting to: %{private}s', logDeviceId);
  } catch (err) {
    hilog.error(DOMAIN, TAG, 'connectDevice failed for %{private}s', logDeviceId);
    this.connectingDevices.delete(deviceId);
    const errMsg: string = err instanceof Object ? String(err) : 'Unknown error';
    this.logger.log(LogEvent.CONNECT_EXCEPTION, deviceId, deviceName,
      'Exception thrown while connecting', LogLevel.ERROR, 'Exception: ' + errMsg);
    if (this.reconnectingDevices.has(deviceId)) {
      this.reconnectingDevices.delete(deviceId);
      this.scheduleReconnect(deviceId, deviceName, 'Connection exception: ' + errMsg);
    }
    this.notifyConnectionCallbacks(deviceId, false);
    this.processReconnectQueue();
  }
}
```

#### **固化**

**解决的痛点**：HarmonyOS中BLE蓝牙扫描返回的是虚拟MAC地址。未固化时，地址会周期变更，导致重连直接失败。

**方案**：通过 addPersistentDeviceId 将虚拟MAC地址持久化到蓝牙子系统映射表，使其长期有效。

**涉及接口**：

- access.addPersistentDeviceId() — 将虚拟MAC地址固化到蓝牙子系统（API 16+）。
- access.getPersistentDeviceIds() — 获取已固化的虚拟MAC地址列表。
- access.deletePersistentDeviceId() — 删除已固化的虚拟MAC地址。
- access.isValidRandomDeviceId() — 校验虚拟MAC地址是否有效。

**流程图**：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/V3QJK3uXQL2VNC13K997Ww/zh-cn_image_0000002806092935.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=6195A5EE787523DAF5343E78B82497B5011D597D530084E10FCD7AEECA9F4658)

**使用注意事项**：

- 固化的本质：HarmonyOS出于信息安全考虑，蓝牙扫描返回的deviceId为虚拟MAC地址而非真实MAC地址，地址机制详见：蓝牙服务开发概述 — 设备地址类型，固化是指蓝牙子系统内部维护虚拟地址与真实地址的映射关系，目的是：改善由于虚拟地址变化，导致应用使用不当而连接失败的场景。
- 固化成功 ≠ 连接成功：固化成功仅代表虚拟MAC能够映射到真实地址，不代表一定能连接成功（对端设备关机、拒绝连接等），需具体问题具体分析。
- 固化后对端虚拟MAC仍会变：固化后的设备虚拟地址还是会周期变化的，并非一直不变。
- 固化MAC和真实地址的映射原则：同一中心设备（如：手机）里蓝牙子系统遵循一个真实地址只映射一个虚拟地址的原则。应用侧难以预知哪些虚拟MAC属于同一设备，建议通过扫描发现新虚拟MAC，结合服务UUID等特征识别是否为同一设备。
- 必须在首次连接成功后立即固化：错过时机则蓝牙重启后地址可能失效，后续重连必然失败。
- 删除设备时必须解除固化：否则系统层残留固化地址可能导致后续重连到已删除的设备。
- deletePersistentDeviceId 是异步Promise：删除失败仅能通过日志观察（成功/失败均记录DEVICE_DELETE_SUCCESS/FAIL事件）；调试阶段更换签名导致身份变化时可能删不掉，需在系统设置"还原网络设置"彻底清理。
- 重连前校验地址有效性：通过 isValidRandomDeviceId 校验，无效地址直接拒绝连接，避免无效等待。
- 固化失败需记录日志：addPersistentDeviceId 需记录失败事件，便于排查。

**核心代码**：

```
private persistDeviceId(deviceId: string): void {
  const logDeviceId = deviceId;
  try {
    access.addPersistentDeviceId(deviceId).then(() => {
      hilog.info(DOMAIN, TAG, 'addPersistentDeviceId success: %{private}s', logDeviceId);
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, 'addPersistentDeviceId failed: %{private}s, code: %{private}s',
        logDeviceId, err.code);
      this.logger.log(LogEvent.DEVICE_SAVE_FAIL, deviceId, '',
        'Failed to persist virtual MAC address', LogLevel.ERROR, 'code: ' + err.code);
    });
  } catch (err) {
    hilog.error(DOMAIN, TAG, 'addPersistentDeviceId exception: %{private}s', logDeviceId);
  }
}
```

#### **重连**

**解决的痛点**：意外断连不恢复、蓝牙重启/应用冷启动后历史设备丢失、多设备同时重连资源竞争。

**需要自动重连的场景**：

| 场景 | 触发方式 | 说明 |
| --- | --- | --- |
| 连接中失败 | 断连回调（wasConnecting=true） | GATT连接尚未建立就断开 |
| 意外断连 | 断连回调（非用户主动、非连接中） | 已连接设备因走远、设备休眠等断开 |
| 连接超时 | 超时定时器回调 | 15秒内无连接响应 |
| 应用冷启动 | EntryAbility.onCreate | 应用启动时历史设备未连接 |
| 蓝牙重启 | stateChange → STATE_ON | 蓝牙关闭再开启后设备丢失 |
| 应用前台恢复 | onForeground | 应用从后台回到前台时设备已断连 |

**重连方案包含三个子模块**：

- 重试策略：断连后延迟3秒发起重连，最多重试3次，耗尽后标记失败并提供手动重连入口。
- 并发控制：同时最多2个设备并发连接，超出上限的设备进入等待队列，连接成功/失败后自动处理队列。
- 多场景恢复：覆盖冷启动、蓝牙重启、应用前台恢复三种场景，自动遍历历史设备发起重连。

**涉及接口**：

- access.on('stateChange') — 监听蓝牙开关状态变化，蓝牙开启时触发自动恢复，蓝牙关闭时清理所有重连状态。
- access.getState() — 查询蓝牙当前开关状态，重连前必须确认蓝牙已开启。
- GattClientDevice.on('BLEConnectionStateChange') — 监听GATT连接状态变化，断连时根据原因判断是否触发重连。
- GattClientDevice.connect() — 发起GATT连接，重连复用连接模块。

**流程图：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/NpIASlT1TKmo79GKHjEIUQ/zh-cn_image_0000002806092999.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BC542AE21900F68D4291035F332DD766BB8A4C176B6971F064AA5714E00C0BE)

**使用注意事项**：

- 断连回调中必须分类判断：根据isUserDisconnected和wasConnecting区分断连原因，只有连接中失败和意外断连才触发重连，用户主动断开不能重连。
- 冷启动重连必须在DeviceStore.init后：tryQuickReconnect依赖getSavedDevices和getUserDisconnectedDevices，需等preferences加载完成。
- 首次onForeground必须跳过：冷启动时onCreate已调用tryQuickReconnect，onForeground首次触发时需跳过，否则会重复发起。
- 蓝牙关闭时必须清理所有状态：取消所有重连定时器、关闭所有GattClient、清空连接/重连集合，否则蓝牙重新开启后残留状态会干扰重连。
- 重连定时器必须可取消：设备连接成功或用户主动断开时需调用cancelReconnect清除定时器，避免误触。
- 并发上限需根据设备能力调整：MAX_CONCURRENT_CONNECTS=2是经验值，低端设备可能需要降为1。
- 重连耗尽后需提供手动入口：标记reconnectFailedDevices并在UI展示"手动重连"按钮，用户点击后retryReconnectFailed清除标记重新开始。

**核心代码**：

```
gattClient.on('BLEConnectionStateChange', (state: ble.BLEConnectionChangeState) => {
  if (state.deviceId !== deviceId) {
    return;
  }
  if (state.state === constant.ProfileConnectionState.STATE_CONNECTED) {
    hilog.info(DOMAIN, TAG, 'BLE connected: %{public}s', state.deviceId);
    this.cancelConnectTimeout(state.deviceId);
    this.connectingDevices.delete(state.deviceId);
    this.reconnectRetries.delete(state.deviceId);
    const wasReconnecting: boolean = this.reconnectingDevices.has(state.deviceId);
    this.reconnectingDevices.delete(state.deviceId);
    this.reconnectFailedDevices.delete(state.deviceId);
    this.notifyReconnectStateCallbacks(state.deviceId, false);
    this.notifyReconnectFailedCallbacks(state.deviceId, false);
    this.connectedDevices.set(state.deviceId, deviceName);
    const isNewDevice: boolean = this.deviceStore.getDeviceName(state.deviceId).length === 0;
    if (isNewDevice) {
      this.deviceStore.saveDevice(state.deviceId, deviceName);
    }
    this.logger.log(wasReconnecting ? LogEvent.RECONNECT_SUCCESS : LogEvent.CONNECT_SUCCESS,
      state.deviceId, deviceName,
      wasReconnecting ? 'Auto reconnect succeeded, connection restored' : 'Connected successfully', LogLevel.INFO,
      wasReconnecting ? 'Reconnect succeeded' : 'First connection succeeded');
    this.notifyConnectionCallbacks(state.deviceId, true);
    this.updateBackgroundRunningState();
    this.processReconnectQueue();
  } else if (state.state === constant.ProfileConnectionState.STATE_DISCONNECTED) {
    hilog.info(DOMAIN, TAG, 'BLE disconnected: %{private}s', state.deviceId);
    this.cancelConnectTimeout(state.deviceId);
    this.connectedDevices.delete(state.deviceId);
    const disconnectedClient: ble.GattClientDevice | undefined = this.gattClients.get(state.deviceId);
    if (disconnectedClient !== undefined) {
      try {
        disconnectedClient.off('BLEConnectionStateChange');
        disconnectedClient.close();
      } catch (err) {
        hilog.error(DOMAIN, TAG, 'Close gattClient on disconnect failed: %{private}s', state.deviceId);
      }
    }
    this.gattClients.delete(state.deviceId);
    const wasConnecting: boolean = this.connectingDevices.has(state.deviceId);
    if (wasConnecting) {
      this.connectingDevices.delete(state.deviceId);
    }
    const isUserDisconnect: boolean = this.deviceStore.isUserDisconnected(state.deviceId);
    if (isUserDisconnect) {
      this.logger.log(LogEvent.DISCONNECT_USER, state.deviceId,
        this.getDeviceDisplayName(state.deviceId), 'User disconnected', LogLevel.INFO,
        DisconnectReason.USER_TAP);
      this.reconnectingDevices.delete(state.deviceId);
      this.notifyReconnectStateCallbacks(state.deviceId, false);
      this.notifyConnectionCallbacks(state.deviceId, false);
      this.deviceStore.clearUserDisconnect(state.deviceId);
      this.processReconnectQueue();
    } else if (wasConnecting) {
      this.logger.log(LogEvent.DISCONNECT_CONNECTING_FAIL, state.deviceId,
        this.getDeviceDisplayName(state.deviceId),
        'Disconnected while connecting, auto reconnect in ' + RECONNECT_DELAY_MS + 'ms', LogLevel.WARN,
        DisconnectReason.CONNECT_FAILED);
      this.notifyConnectionCallbacks(state.deviceId, false);
      if (this.reconnectingDevices.has(state.deviceId)) {
        this.reconnectingDevices.delete(state.deviceId);
      }
      this.scheduleReconnect(state.deviceId, deviceName, DisconnectReason.CONNECT_FAILED);
    } else {
      this.logger.log(LogEvent.DISCONNECT_UNEXPECTED, state.deviceId,
        this.getDeviceDisplayName(state.deviceId),
        'Unexpectedly disconnected, auto reconnect in ' + RECONNECT_DELAY_MS + 'ms', LogLevel.WARN,
        DisconnectReason.LINK_LOSS);
      this.notifyConnectionCallbacks(state.deviceId, false);
      if (this.reconnectingDevices.has(state.deviceId)) {
        this.reconnectingDevices.delete(state.deviceId);
      }
      this.scheduleReconnect(state.deviceId, deviceName, DisconnectReason.LINK_LOSS);
    }
    this.updateBackgroundRunningState();
  }
});
```

#### **后台保活**

**解决的痛点**：应用切后台后系统可能冻结进程，导致GATT连接断开且无法自动重连，直到用户手动切回前台才恢复。

**方案**：当有设备处于连接状态时，申请bluetoothInteraction类型长时任务，防止应用进程被系统挂起；所有设备断开后自动停止长时任务。

**涉及接口**：

- bac[model](entry/src/main/ets/model)kgroundTaskManager.startBackgroundRunning() — 申请长时任务。
- backgroundTaskManager.stopBackgroundRunning() — 停止长时任务。
- wantAgent.getWantAgent() — 构建通知栏点击拉起应用的 WantAgent。

**启停策略**（连接状态驱动）：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/dh_-3elBSaq-PBP1N2kC2A/zh-cn_image_0000002776973484.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=18FE82CAF49FE5469FD6CEB6EA1A6C0377FC52956543DD2884903B22D108A622)

**使用注意事项**：

- 蓝牙连接断开后需在1分钟内重连成功，否则长时任务自动结束。本示例的自动重连机制（3次重试，每次间隔3秒）可确保在1分钟内完成重连尝试。
- 必须在module.json5声明 backgroundModes，否则startBackgroundRunning调用会失败。
- WantAgent配置：通知栏点击后拉起应用，需正确填写bundleName和abilityName。
- 长时任务与重连配合：应用后台保活 + 自动重连双重保障，即使后台连接意外断开也能自动恢复。
- 无连接时不要启动长时任务：避免不必要的后台资源占用，只在有设备连接时才申请。

**核心代码**：

```
private startBackgroundRunning(): void {
  if (this.isBackgroundRunning) {
    return;
  }
  if (this.appContext === undefined) {
    hilog.warn(DOMAIN, TAG, 'startBackgroundRunning: appContext is undefined');
    return;
  }
  try {
    const bundleInfo: bundleManager.BundleInfo =
      bundleManager.getBundleInfoForSelfSync(bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION);
    const wantAgentInfo: wantAgent.WantAgentInfo = {
      wants: [
        { bundleName: bundleInfo.name, abilityName: 'EntryAbility' }
      ],
      actionType: wantAgent.OperationType.START_ABILITY,
      requestCode: 0,
      actionFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG]
    };
    wantAgent.getWantAgent(wantAgentInfo).then((wantAgentObj: WantAgent) => {
      try {
        backgroundTaskManager.startBackgroundRunning(this.appContext,
          backgroundTaskManager.BackgroundMode.BLUETOOTH_INTERACTION, wantAgentObj).then(() => {
          this.isBackgroundRunning = true;
          hilog.info(DOMAIN, TAG, 'startBackgroundRunning succeeded');
          this.logger.log(LogEvent.BG_TASK_START, '', '', 'Background long-running task started (bluetoothInteraction)', LogLevel.INFO,
            '');
        }).catch((error: BusinessError) => {
          hilog.error(DOMAIN, TAG, 'startBackgroundRunning failed, code: %{public}d, msg: %{public}s',
            error.code, error.message);
        });
      } catch (error) {
        hilog.error(DOMAIN, TAG, 'startBackgroundRunning inner failed');
      }
    });
  } catch (error) {
    hilog.error(DOMAIN, TAG, 'startBackgroundRunning outer failed');
  }
}
```

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 权限说明

- 获取蓝牙权限：ohos.permission.ACCESS_BLUETOOTH。
- 获取蓝牙MAC地址固化权限：ohos.permission.PERSISTENT_BLUETOOTH_PEERS_MAC。
- 获取后台长时任务权限：ohos.permission.KEEP_BACKGROUND_RUNNING。

#### 工程目录

```
entry/src/main/ets/
├──entryability/
│   └── EntryAbility.ets          // 应用入口，生命周期管理与蓝牙初始化
├──model/
│   ├── BluetoothManager.ets      // 核心管理器（单例）：扫描/过滤/连接/重连/并发控制
│   ├── DeviceStore.ets           // 设备持久化（单例）：双层持久化（系统层固化+应用层preferences）
│   ├── ConnectionLogger.ets      // 日志系统（单例）：19种结构化连接事件
│   └── BluetoothModel.ets        // 全局常量、配色、数据模型（BleDeviceInfo/SavedDeviceInfo）
└──pages/
    ├── Index.ets                 // 首页：已保存设备列表 + 连接状态 + 重连状态
    ├── ScanPage.ets              // 扫描页：BLE扫描 + 系统层/应用层双层过滤 + 指纹去重
    ├── DeviceDetailPage.ets      // 详情页：单设备连接状态/信号/操作
    └── LogPage.ets               // 日志页：全链路连接事件展示
```

#### 参考文档

- 低功耗蓝牙基础使用
- 蓝牙access模块
- 蓝牙ble模块
- 后台任务管理API参考

#### 示例代码

- BLE蓝牙扫描连接与自动重连示例代码
