---
title: "HID无感解锁解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/hidpassiveunlocksolution-0000002779701672
fileName: hidpassiveunlocksolution-0000002779701672
lang: cn
section: "行业解决方案 > 行业分类 > 实用工具类行业解决方案 > 关键场景示例"
updated: "2026-11-06 04:34:27"
---
# HID无感解锁解决方案

#### 场景介绍

用户携带已绑定的手机靠近车辆，系统完成自动回连后，解锁动作由车端自行判断是否触发，全程无需主动操作。

范围说明：本方案仅覆盖HOGP设备的连接方案，重点描述应用侧首次绑定与连接流程。本方案不涉及车端解锁逻辑、钥匙下发与权限管理等无感钥匙完整业务。该连接方案同样适用于标准HOGP外设（如鼠标、键盘）的首次绑定连接。

本方案主要聚焦应用侧首次绑定连接过程，不涉及车端解锁本身。绑定流程为：扫描周边HID设备→建立GATT连接→发起系统配对→查询并连接远端设备的蓝牙Profile。首次连接完成后，后续回连由系统自动完成。在开发过程中，扫描过滤、权限申请、配对后服务发现和现场日志排查上仍有几个典型难点：

- HID广播识别与过滤：不少HID设备广播不带HID UUID，只按UUID过滤会漏；全量扫描又会混入非HID设备。加上不可连接广播重复上报、同一设备高频刷新、弱信号干扰排序，扫描结果质量难保证。
- 基础权限保障：ohos.permission.ACCESS_BLUETOOTH是用户授权权限，先用requestPermissionsFromUser()弹框申请；用户拒绝过一次后系统不再弹框，改用requestPermissionOnSetting()引导用户去设置页手动开启。
- 配对后查Profile可能为空：配对后可能触发重新服务发现，此时查Profile会得到空列表，不能直接判失败；应重新调getServices()，服务发现完成后再重试查询Profile，且只重试一次，避免死循环。
- 现场问题难定位：连接问题多发生在用户现场，没日志很难排查；扫描、连接、配对、Profile查询等关键阶段都要记录日志，便于上传到日志服务做后续分析。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/jip9-zWATYC60KjB_z_WAQ/zh-cn_image_0000002809335985.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A6B8EB6D0C3AD21D2C20E2E739E6A92430CA0535877486850B0ADBC7352CE79)

#### 实现思路

方案聚焦首次绑定的核心业务链路：BLE扫描→GATT连接→系统配对→Profile查询与连接（HID接入）。整个过程由蓝牙回调事件驱动，每个关键阶段都有日志记录，某个环节失败时能拿到足够的信息定位问题。

1. 扫描
  扫描先按HID服务UUID过滤，倒计时内仍无结果自动转全量兜底，两个阶段都过滤弱信号与不可连接设备。
  1. 蓝牙开关检查与自动续扫
    扫描前先检查蓝牙开关状态，未开启则提示用户、置自动续扫标记并尝试拉起蓝牙；蓝牙开启事件到达后再自动续扫。
    ```
    if (btState !== access.BluetoothState.STATE_ON && btState !== access.BluetoothState.STATE_BLE_ON) {
      this.statusText = BleStatus.BT_OFF;
      this.showToast($r('app.string.toast_bluetooth_off'));
      this.pendingAutoScan = true;
      try {
        access.enableBluetooth();
      } catch (err) {
        const e = err as BusinessError;
        LogUtils.error(`enableBluetooth error: ${JSON.stringify(e)}`);
      }
      return;
    }
    ```
  2. 权限申请与设置页兜底
    ohos.permission.ACCESS_BLUETOOTH是用户授权权限：先requestPermissionsFromUser()弹框申请；用户拒绝过一次后系统不再弹框，改用requestPermissionOnSetting()引导去设置页再次申请。
    ```
    const result = await atManager.requestPermissionsFromUser(context, permissions);
    const dialogShownResults: Array<boolean> | undefined = result.dialogShownResults;
    const dialogShown: boolean = dialogShownResults !== undefined
      && dialogShownResults.length > 0 && dialogShownResults[0];
    if (!dialogShown) {
      const askPermissionAgain = await atManager.requestPermissionOnSetting(context, permissions);
      return askPermissionAgain[0] === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;
    }
    const authResults: Array<abilityAccessCtrl.GrantStatus> | undefined = result.authResults;
    return authResults !== undefined && authResults.length > 0
      && authResults[0] === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;
    ```
  3. 按HID服务UUID过滤扫描
    首阶段按HID服务UUID构造ScanFilter过滤扫描，配合平衡占空比和激进匹配模式提高命中率；启动失败捕获异常并记录业务日志。
    ```
    const filterByServiceUuid: ble.ScanFilter = { serviceUuid: BleConstants.HID_SERVICE_UUID };
    const filters: Array<ble.ScanFilter> = [filterByServiceUuid];
    const options: ble.ScanOptions = {
      dutyMode: ble.ScanDuty.SCAN_MODE_BALANCED,
      matchMode: ble.MatchMode.MATCH_MODE_AGGRESSIVE
    };
    this.deviceList = [];
    this.devicePages = [];
    this.isFallbackScan = false;
    try {
      ble.startBLEScan(filters, options);
      this.isScanning = true;
      this.statusText = BleStatus.SCANNING;
      LogUtils.info('filtered scan started');
      this.startScanCountdown();
      BleLog.add($r('app.string.log_scan_started'));
    } catch (err) {
      const e = err as BusinessError;
      LogUtils.error(`startBLEScan error: ${JSON.stringify(e)}`);
      this.statusText = BleStatus.SCAN_START_FAILED;
      BleLog.add($r('app.string.log_scan_start_failed', e.message));
    }
    ```
  4. 扫描超时与全量兜底切换
    扫描启动同时起倒计时：归零停止扫描并提示超时；剩余时间到兜底阈值仍无结果时切换全量扫描，避免漏掉广播不带HID UUID的设备。
    ```
    this.scanTimerId = setInterval(() => {
      this.scanRemaining--;
      if (this.scanRemaining <= 0) {
        this.stopScan();
        this.statusText = BleStatus.SCAN_TIMEOUT;
        BleLog.add($r('app.string.log_scan_timeout'));
      } else if (!this.isFallbackScan && this.scanRemaining <= BleConstants.SCAN_FALLBACK_REMAINING
        && this.deviceList.length === 0) {
        this.switchToFallbackScan();
      }
    }, 1000);
    ```
  5. 扫描结果过滤与列表维护
    每批结果逐条检查：不可连接设备跳过；兜底阶段用isHidAdvertisement()解析广播识别HID，非HID跳过；RSSI不高于-80dBm的弱信号丢弃；mergeScanResult()去重合并、信号变化达到5dB及以上才刷新。有变化时按RSSI排序并分页展示。
    ```
    for (let i = 0; i < results.length; i++) {
      const result: ble.ScanResult = results[i];
      if (!result.connectable) {
        continue;
      }
      if (this.isFallbackScan) {
        const isHid: boolean = isHidAdvertisement(result.data);
        LogUtils.info(`scan[fallback]: ${result.deviceId} name=${result.deviceName} rssi=${result.rssi} connectable=${result.connectable} hid=${isHid} adv=${toHexString(result.data)}`);
        if (!isHid) {
          continue;
        }
      } else {
        LogUtils.info(`scan[filtered]: ${result.deviceId} name=${result.deviceName} rssi=${result.rssi} adv=${toHexString(result.data)}`);
      }
      if (result.rssi <= BleConstants.RSSI_MIN_DBM) {
        LogUtils.info(`scan: drop weak rssi ${result.deviceId} rssi=${result.rssi}`);
        continue;
      }
      if (mergeScanResult(workingList, result)) {
        changed = true;
      }
    }
    if (changed) {
      workingList.sort(compareByRssi);
      this.deviceList = workingList;
      this.devicePages = chunkArray<BleDeviceInfo>(workingList, UiDims.DEVICES_PER_SWIPER_PAGE);
    }
    ```
2. 连接
  进连接页先停扫描，创建GATT客户端发起连接，30秒定时器超时兜底，后续流程由连接状态回调驱动。
  1. 创建GATT客户端并发起连接
    createGattClientDevice()创建客户端，订阅BLEConnectionStateChange事件后调connect()发起连接。
    ```
    const client: ble.GattClientDevice = ble.createGattClientDevice(deviceId);
    this.gattClient = client;
    client.on('BLEConnectionStateChange', this.onBleConnectionStateChange);
    client.connect();
    ```
  2. 连接超时兜底
    connect()是异步的，同时起30秒定时器兜底；超时仍未连上就终止等待、提示超时并释放资源，避免一直卡在“连接中”。
    ```
    this.connectTimerId = setTimeout(() => {
      this.connectTimerId = -1;
      if (this.isConnecting) {
        LogUtils.error('connect timeout');
        this.isConnecting = false;
        this.isBusy = false;
        this.statusText = BleStatus.CONNECT_TIMEOUT;
        BleLog.add($r('app.string.log_connect_timeout'));
        this.showToast(BleStatus.CONNECT_TIMEOUT);
        this.releaseGattClient();
      }
    }, BleConstants.CONNECT_TIMEOUT_MS);
    ```
  3. 连接状态回调处理
    收到STATE_CONNECTED清定时器并做服务发现后转配对；收到STATE_DISCONNECTED按连接建立前/后区分“连接失败”和“连接已断开”，最后统一释放GATT客户端。
    ```
    const connectState: ble.ProfileConnectionState = state.state;
    if (connectState === constant.ProfileConnectionState.STATE_CONNECTED) {
      LogUtils.info('BLE connected');
      this.clearConnectTimer();
      this.isConnecting = false;
      this.statusText = BleStatus.CONNECTED;
      BleLog.add($r('app.string.log_ble_connected'));
      this.getServicesThenPair(this.targetDeviceId);
    } else if (connectState === constant.ProfileConnectionState.STATE_DISCONNECTED) {
      LogUtils.info('BLE disconnected');
      this.clearConnectTimer();
      if (this.isConnecting) {
        this.isConnecting = false;
        this.isBusy = false;
        this.statusText = BleStatus.CONNECT_FAILED;
        this.showToast(BleStatus.CONNECT_FAILED);
        BleLog.add($r('app.string.log_connect_failed_before_established'));
      } else {
        this.isBusy = false;
        this.statusText = BleStatus.DISCONNECTED;
        BleLog.add($r('app.string.log_disconnected'));
      }
      this.releaseGattClient();
    }
    ```
  4. GATT客户端释放
    失败、超时或断开后统一走releaseGattClient()：off解订阅、disconnect断开、close关闭，每步独立捕获异常，保证释放链完整执行。
    ```
    releaseGattClient(): void {
      const client: ble.GattClientDevice | null = this.gattClient;
      this.gattClient = null;
      if (client === null) {
        return;
      }
      try {
        client.off('BLEConnectionStateChange', this.onBleConnectionStateChange);
      } catch (err) {
        const e = err as BusinessError;
        LogUtils.error(`client off error: ${JSON.stringify(e)}`);
      }
      try {
        client.disconnect();
      } catch (err) {
        const e = err as BusinessError;
        LogUtils.error(`client disconnect error: ${JSON.stringify(e)}`);
      }
      try {
        client.close();
      } catch (err) {
        const e = err as BusinessError;
        LogUtils.error(`client close error: ${JSON.stringify(e)}`);
      }
    }
    ```
3. 配对
  服务发现完成后发起系统配对，进度通过bondStateChange事件跟踪。
  1. 服务发现后转入配对
    BLE连上后先getServices()做一次服务发现并记录结果，完成后转配对；客户端已被释放或更换时跳过，避免操作失效客户端。
    ```
    client.getServices((err: BusinessError, services: Array<ble.GattService>) => {
      if (this.gattClient !== client) {
        LogUtils.info('gatt client changed or released, skip pair');
        return;
      }
      if (err) {
        LogUtils.error(`getServices before pair error: ${JSON.stringify(err)}`);
        BleLog.add($r('app.string.log_get_services_failed', err.message));
      } else {
        LogUtils.info(`getServices before pair success, count: ${services.length}`);
        BleLog.add($r('app.string.log_get_services_result', services.length));
      }
      this.startPair(deviceId);
    });
    ```
  2. 发起系统配对
    调connection.pairDevice()触发系统配对，Promise只反映发起结果，配对进度以bondStateChange事件为准。
    ```
    connection.pairDevice(deviceId)
      .then(() => {
        LogUtils.info('pairDevice done, waiting for bondStateChange');
      })
      .catch((err: BusinessError) => {
        LogUtils.error(`pairDevice error: ${JSON.stringify(err)}`);
        this.isBusy = false;
        this.statusText = BleStatus.PAIR_FAILED;
        BleLog.add($r('app.string.log_pair_failed', err.message));
      });
    ```
  3. 配对状态跟踪
    bondStateChange按deviceId过滤后分派：BOND_STATE_BONDED配对成功，接着查Profile；BOND_STATE_BONDING配对中，继续等；其他状态按失败或取消处理，提示后释放GATT客户端。
    ```
    if (data.state === connection.BondState.BOND_STATE_BONDED) {
      LogUtils.info('paired successfully');
      this.statusText = BleStatus.PAIR_SUCCESS;
      BleLog.add($r('app.string.log_pair_success'));
      this.queryProfileUuids(this.targetDeviceId, false);
    } else if (data.state === connection.BondState.BOND_STATE_BONDING) {
      LogUtils.info('bonding in progress');
      BleLog.add($r('app.string.log_pairing'));
    } else {
      LogUtils.info('pair failed or cancelled');
      this.isBusy = false;
      this.statusText = BleStatus.PAIR_FAILED;
      BleLog.add($r('app.string.log_pair_failed_or_cancelled'));
      this.releaseGattClient();
    }
    ```
4. HID连接
  配对成功后查询并连接远端设备的蓝牙Profile，完成外设接入。
  1. 查询远端Profile
    用getRemoteProfileUuids()查远端设备的Profile：列表非空即转入Profile连接；为空不能直接判失败，进入服务发现重试分支；isRetry标记保证只重试一次，避免死循环。
    ```
    connection.getRemoteProfileUuids(deviceId, (err: BusinessError, data: Array<connection.ProfileUuids>) => {
      if (err) {
        LogUtils.error(`getRemoteProfileUuids error: ${JSON.stringify(err)}`);
        this.isBusy = false;
        this.statusText = BleStatus.QUERY_PROFILE_FAILED;
        BleLog.add($r('app.string.log_query_profile_failed', err.message));
        return;
      }
      if (data.length > 0) {
        this.statusText = BleStatus.PROFILE_FOUND;
        BleLog.add($r('app.string.log_profile_found', data.length));
        this.connectAllowedProfiles(deviceId);
      } else {
        if (isRetry) {
          this.isBusy = false;
          this.statusText = BleStatus.PROFILE_EMPTY_AFTER_RETRY;
          BleLog.add($r('app.string.log_profile_empty_after_retry'));
        } else {
          this.statusText = BleStatus.PROFILE_EMPTY;
          BleLog.add($r('app.string.log_profile_empty_retry'));
          this.getServicesThenRetry(deviceId);
        }
      }
    });
    ```
  2. Profile为空时重新服务发现并重试
    配对后某些情况会触发重新服务发现，此时查Profile得到空列表；重新调getServices()、待服务发现完成后再查一次（isRetry置true），仍空就以“Profile仍为空”结束流程。
    ```
    this.gattClient.getServices((err: BusinessError, services: Array<ble.GattService>) => {
      if (err) {
        LogUtils.error(`getServices error: ${JSON.stringify(err)}`);
        this.isBusy = false;
        this.statusText = BleStatus.GET_SERVICES_FAILED;
        BleLog.add($r('app.string.log_get_services_failed', err.message));
        return;
      }
      LogUtils.info(`getServices success, count: ${services.length}`);
      this.statusText = BleStatus.GET_SERVICES_SUCCESS;
      BleLog.add($r('app.string.log_get_services_success', services.length));
      this.queryProfileUuids(deviceId, true);
    });
    ```
  3. 连接系统允许的Profile
    查到Profile后调connectAllowedProfiles()，把系统允许的Profile（如HID）一次连上，外设接入完成。
    ```
    connection.connectAllowedProfiles(deviceId)
      .then(() => {
        this.isBusy = false;
        this.statusText = BleStatus.DEVICE_CONNECTED;
        LogUtils.info('connectAllowedProfiles success');
        BleLog.add($r('app.string.log_device_connected'));
      })
      .catch((err: BusinessError) => {
        LogUtils.error(`connectAllowedProfiles error: ${JSON.stringify(err)}`);
        this.isBusy = false;
        this.statusText = BleStatus.PROFILE_CONNECT_FAILED;
        BleLog.add($r('app.string.log_profile_connect_failed', err.message));
      });
    ```
5. 日志记录
  关键节点同时记两条日志：业务日志供应用内日志页实时查看，系统日志供现场问题提取分析。
  1. 业务日志记录
    扫描、连接、配对、Profile查询的每个关键节点都调用BleLog.add()：最新日志置顶、超过上限自动裁剪、同步到AppStorage供日志页实时查看。
    ```
    static add(messageRes: Resource): void {
      BleLog.nextSeq++;
      const timeText: string = formatClockTime(new Date());
      BleLog.entries.unshift(new BleLogEntry(BleLog.nextSeq, timeText, messageRes));
      if (BleLog.entries.length > BleConstants.LOG_MAX_COUNT) {
        BleLog.entries.splice(BleConstants.LOG_MAX_COUNT);
      }
      BleLog.syncToStorage();
    }
    ```
  2. 系统日志封装
    LogUtils封装hilog，把同样的节点以英文输出到系统日志；现场出问题时从设备提取这部分关键日志，上传到自己的日志服务做后续排查。
    ```
    static info(message: string): void {
      hilog.info(BleConstants.LOG_DOMAIN, BleConstants.LOG_TAG, '%{public}s', message);
    }
    
    static warn(message: string): void {
      hilog.warn(BleConstants.LOG_DOMAIN, BleConstants.LOG_TAG, '%{public}s', message);
    }
    
    static error(message: string): void {
      hilog.error(BleConstants.LOG_DOMAIN, BleConstants.LOG_TAG, '%{public}s', message);
    }
    ```

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 权限说明

- 获取蓝牙权限：ohos.permission.ACCESS_BLUETOOTH。

#### 工程目录

```
HIDPassiveUnlockSolution
├── AppScope/                                  // 应用级配置与资源
│   ├── app.json5                              // 应用配置
│   └── resources/base/                        // 应用名与应用图标
├── entry/                                     // 主模块
│   ├── build-profile.json5                    // 模块构建配置
│   ├── hvigorfile.ts                          // 模块构建脚本
│   ├── obfuscation-rules.txt                  // 代码混淆规则
│   ├── oh-package.json5                       // 模块依赖配置
│   └── src/main/
│       ├── module.json5                       // 模块配置与蓝牙权限声明
│       ├── ets/
│       │   ├── common/
│       │   │   ├── BleConstants.ets           // 蓝牙业务常量
│       │   │   ├── BleLog.ets                 // 连接流程业务日志
│       │   │   ├── BleModels.ets              // 数据模型
│       │   │   ├── BleStatus.ets              // 全流程状态文案
│       │   │   └── UiConstants.ets            // UI颜色与尺寸常量
│       │   ├── components/
│       │   │   └── RadarScan.ets              // 雷达扫描动画组件
│       │   ├── entryability/
│       │   │   └── EntryAbility.ets           // UIAbility入口
│       │   ├── entrybackupability/
│       │   │   └── EntryBackupAbility.ets     // 备份恢复扩展Ability
│       │   ├── pages/
│       │   │   ├── Index.ets                  // 扫描主页
│       │   │   ├── DeviceConnectPage.ets      // 设备连接页
│       │   │   └── ConnectLogPage.ets         // 连接日志页
│       │   └── utils/
│       │       ├── ArrayUtils.ets             // 数组工具
│       │       ├── BLEUtils.ets               // BLE广播解析与扫描结果工具
│       │       ├── LogUtils.ets               // 日志封装
│       │       └── TimeUtils.ets              // 时间格式化工具
│       └── resources/
│           ├── base/                          // 默认资源：中文字符串、图标、页面与路由配置
│           ├── dark/                          // 深色模式颜色资源
│           ├── en_US/                         // 英文字符串资源
│           └── zh_CN/                         // 中文字符串资源
├── build-profile.json5                        // 工程构建配置
├── code-linter.json5                          // Code Linter规则配置
├── hvigorfile.ts                              // 工程构建脚本
├── hvigor/hvigor-config.json5                 // Hvigor构建插件版本配置
└── README.md                                  // 工程说明文档
```

#### 参考文档

- @ohos.bluetooth.ble（蓝牙ble模块）API参考
- @ohos.bluetooth.connection（蓝牙connection模块）API参考
- @ohos.bluetooth.access（蓝牙access模块）API参考
- 开发指南：查找设备（BLE扫描与广播）

#### 示例代码

[HID无感解锁解决方案示例代码](https://gitcode.com/scenario_samples/HidPassiveUnlockSolution)
