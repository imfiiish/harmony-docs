---
title: "考勤管理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/attendancemanager-0000002774107488
fileName: attendancemanager-0000002774107488
lang: cn
section: "行业解决方案 > 行业分类 > 商务类行业解决方案 > 关键场景示例"
updated: "2026-11-25 03:48:47"
---
# 考勤管理

#### 概述

考勤管理面向办公协同中的员工到岗、外出办公与管理协同场景，替代纸质签到与人工核验。以下场景沿业务进程排列：前四项为四种打卡方式，其后依次为排班、每日状态与到点提醒。

- 地图打卡：到达考勤点设定的范围即可打卡；范围可在地图上选取并设定半径，打卡时可查看当前位置与考勤点的距离。
- Wi-Fi打卡：手机连接办公区指定的Wi-Fi即可打卡；可配置多个Wi-Fi，连接其中任意一个均视为在岗。
- 蓝牙打卡：靠近办公区部署的蓝牙设备即可打卡；信号强度达到要求才算有效，避免隔墙或跨楼层误判。
- 外勤打卡：外出办公时可在现场拍照留证，照片自动叠加拍摄时间与所在位置，提交后进入管理者的待确认列表。
- 班次与排班：支持固定班制、弹性班制与多班次排班三种模式；班次可定义跨越午夜的夜班，可按日期为人员分配班次。
- 每日考勤状态：结合排班与节假日配置，自动给出每天的正常、迟到、早退、缺卡、休息或假期状态；状态仅作反馈，不拦截打卡动作。
- 到点提醒与快捷打卡：临近上下班时间可收到系统通知，点击通知直达打卡并即时回执结果。

#### 地图打卡

#### 场景描述

员工到达考勤点设定的地理围栏范围后，在地图打卡页点击打卡按钮，应用单次定位当前位置并与围栏中心计算球面距离，落在半径内即完成打卡，页面同步展示当前位置与考勤点的实时距离。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/g96Es5zYTFu-minrjzK4TA/zh-cn_image_0000002795287736.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BF76E607754AE1B3DA379E63BCD377D05DC5F2E6524F82E50CF8C1BEFF15A4D)

#### 实现原理

地图打卡的关键点有三个：其一，校验前先确认定位开关与围栏配置；其二，定位服务getCurrentLocation返回WGS84坐标系，而围栏配置与地图展示使用GCJ02坐标系，必须先经坐标转换convertCoordinateSync统一坐标系再比较；其三，用Haversine公式计算当前位置与围栏中心的球面距离，距离不大于围栏半径即命中。

#### 实现约束

- 申请精确定位权限：ohos.permission.LOCATION。
- 申请模糊定位权限，与精确定位权限同时申请：ohos.permission.APPROXIMATELY_LOCATION。
- 访问网络权限，用于地图服务加载：ohos.permission.INTERNET。
- 需要在控制台为应用开通Map Kit服务，且地图打卡依赖真实定位，需真机体验。

#### 开发步骤

构造位置校验入口：先校验定位开关与围栏是否配置，再单次定位当前位置，进入坐标系转换与距离判定。

```
// Location Kit returns WGS84 while the fence is stored in GCJ02; unify the coordinate system before comparing
const gcj02: mapCommon.LatLng = MapUtil.convertToGcj02(location.latitude, location.longitude);

// Compare the distance
const fenceResult: FenceResult = LocationService.isInsideFence(
  gcj02.latitude, gcj02.longitude,
  point.latitude, point.longitude,
  point.radius
);

if (fenceResult.inside) {
  return createMapSuccessResult(point.name, fenceResult.distance, gcj02.latitude, gcj02.longitude);
}
const failed: CheckInVerifyResult = createFailedResult(FailReasonCode.OUT_OF_FENCE);
failed.latitude = gcj02.latitude;
failed.longitude = gcj02.longitude;
failed.distance = fenceResult.distance;
return failed;
```

上述判定命中后即返回携带距离与坐标的成功结果；未命中时返回携带实际距离的失败结果，供页面展示"距离考勤点还有多远"。

#### Wi-Fi打卡

#### 场景描述

手机连接办公区指定的Wi-Fi后即可在Wi-Fi打卡页完成打卡。考勤点支持配置多个Wi-Fi白名单，连接其中任意一个均视为在岗；白名单在管理端按考勤点维护。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/d2LMhoc2RqaYPZ5TyIm9tA/zh-cn_image_0000002794608284.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=500F6E39998E91E2B69A7BBA7394A2964AA15A4E2CB638C219BCE5F9C0DC1D38)

#### 实现原理

Wi-Fi打卡的关键在于拿到**真实BSSID**：wifiManager常规接口获取的BSSID是随机化地址（三方应用无法取得真实MAC），不能用于校验；必须使用定位服务提供的getCurrentWifiBssidForLocating获取当前连接Wi-Fi的真实BSSID（该接口以定位权限为前置条件）。

拿到真实BSSID后与考勤点配置的BSSID白名单逐一比对（大小写不敏感），命中任意一个即成功。

#### 实现约束

- 获取WLAN信息权限，用于读取当前连接Wi-Fi的真实BSSID：ohos.permission.GET_WIFI_INFO。
- 申请精确定位权限：ohos.permission.LOCATION（getCurrentWifiBssidForLocating以定位权限为前置条件）。
- 申请网络信息权限，用于获取当前Wi-Fi连接状态与链路信息：ohos.permission.GET_NETWORK_INFO。
- 需真机连接办公区实际Wi-Fi，模拟器无法取得真实BSSID。

#### 开发步骤

1. 前置校验：白名单是否配置、Wi-Fi开关状态、定位开关状态，任一不满足直接返回对应失败原因。
2. 获取真实BSSID并与白名单匹配：先按wifiList白名单逐项比对，再兼容旧版单BSSID字段。

```
public static verifyWifiCheckIn(point: AttendancePoint): CheckInVerifyResult {
  const hasWifiList: boolean = point.wifiList.length > 0;
  const hasLegacyWifi: boolean = point.wifiBssid.length > 0;
  if (!hasWifiList && !hasLegacyWifi) {
    return createFailedResult(FailReasonCode.WIFI_NOT_CONFIGURED);
  }
  if (!WifiService.isWifiActive()) {
    return createFailedResult(FailReasonCode.WIFI_OFF);
  }
  // Location permission is a prerequisite of getCurrentWifiBssidForLocating
  if (!LocationService.isLocationEnabled()) {
    return createFailedResult(FailReasonCode.LOCATION_OFF_BSSID);
  }

  const currentBssid: string = WifiService.getRealBssid();
  if (currentBssid.length === 0) {
    return createFailedResult(FailReasonCode.BSSID_FAILED);
  }
  const currentUpper: string = currentBssid.toUpperCase();

  // Match against the wifiList whitelist first
  if (hasWifiList) {
    for (let i = 0; i < point.wifiList.length; i++) {
      const item: WifiConfigItem = point.wifiList[i];
      if (item.bssid.toUpperCase() === currentUpper) {
        return createWifiSuccessResult(point.name);
      }
    }
    return createFailedResult(FailReasonCode.WIFI_MISMATCH);
  }
  // Backward compatible: single-BSSID matching
  if (currentUpper === point.wifiBssid.toUpperCase()) {
    return createWifiSuccessResult(point.name);
  }
  return createFailedResult(FailReasonCode.WIFI_MISMATCH);
}
```

匹配命中即返回成功结果；未命中返回WIFI_MISMATCH失败原因，页面据此提示"当前Wi-Fi不在白名单"。

#### 蓝牙打卡

#### 场景描述

办公区部署蓝牙信标（iBeacon模式，固定位置周期广播自身标识），手机靠近信标即可打卡。应用只扫描广播、不与信标建立连接；匹配规则为广播负载命中考勤信标魔数或deviceId在白名单内，且信号强度（RSSI）达到阈值，避免隔墙或跨楼层误判。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/B5QRzSm7R3K-zNKEZYVU2w/zh-cn_image_0000002823729605.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C85A143CDFE069649F1D3CCCFE6858729EE5B654710D07B8ABFED109C7E3629)

#### 实现原理

扫描采用BLE扫描startBLEScan并下发ScanFilter（厂商数据：CompanyId+魔数+全FF掩码），只上报考勤信标、省电降噪。匹配阶段对扫描结果逐项判断：广播负载命中考勤信标魔数或deviceId在白名单内均视为候选，取RSSI最大者与阈值比较。

#### 实现约束

- 申请蓝牙权限，用于扫描考勤信标：ohos.permission.ACCESS_BLUETOOTH。
- 需真机蓝牙硬件，且办公区需部署处于广播模式的考勤信标（iBeacon）。
- ScanFilter过滤数组为空时新版本API返回401，不过滤扫描应传null。

#### 开发步骤

1. 构造信标扫描过滤器：按厂商数据（CompanyId+魔数+全FF掩码）过滤，只上报考勤信标的广播。
  ```
  public static buildSimFilter(): ble.ScanFilter {
    const magic: Uint8Array = new Uint8Array(BleService.SIM_MAGIC);
    const mask: Uint8Array = new Uint8Array([0xFF, 0xFF, 0xFF]);
    const filter: ble.ScanFilter = {
      manufactureId: BleService.SIM_COMPANY_ID,
      manufactureData: magic.buffer,
      manufactureDataMask: mask.buffer
    };
    return filter;
  }
  ```
2. 匹配扫描结果：负载命中或白名单命中视为候选，取信号最大者与RSSI阈值比较，达标即成功。
  ```
  // Match: simulator payload OR whitelisted deviceId; keep the strongest hit
  let best: BleScanItem | null = null;
  for (let i = 0; i < items.length; i++) {
    const item: BleScanItem = items[i];
    let whitelisted: boolean = false;
    for (let j = 0; j < bleList.length; j++) {
      if (bleList[j].deviceId.toUpperCase() === item.deviceId.toUpperCase()) {
        whitelisted = true;
        break;
      }
    }
    if (item.isSimBeacon || whitelisted) {
      if (best === null || item.rssi > best.rssi) {
        best = item;
      }
    }
  }
  
  if (best === null) {
    return createFailedResult(FailReasonCode.BLE_NOT_FOUND);
  }
  if (best.rssi < BleService.RSSI_THRESHOLD) {
    Logger.info(`verifyBleCheckIn: best rssi ${best.rssi} below threshold ${BleService.RSSI_THRESHOLD}`);
    return createFailedResult(FailReasonCode.BLE_TOO_FAR);
  }
  return createBleSuccessResult(point.name);
  ```

RSSI阈值拦截了隔墙、跨楼层的弱信号误判；候选为空与信号过弱分别返回不同失败原因，便于现场排查信标部署。

#### 外勤打卡

#### 场景描述

员工外出办公不在考勤点范围内时，可在外勤打卡面板现场拍照留证：拉起系统相机拍摄，完成后照片自动叠加水印（校准时间、所在位置、坐标、备注），提交后写入打卡记录并进入管理者的待确认列表；凭证照片可通过安全控件一键存入系统相册。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/j-B97NMsTmqJhVPfg-4RxA/zh-cn_image_0000002794610718.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CBB02F0635C0470561EC9DC15AC16075F002C2C0AF88DAACF807E4DD9DB010A)

#### 实现原理

外勤打卡由三段能力组成。

1. 系统相机cameraPicker：无需申请相机权限即可拉起系统相机，saveUri指向应用沙箱临时文件（须预创建空文件，picker只写不建），原图不进入系统相册。
2. NTP时间校准：向公共NTP服务器发起SNTP请求，offset=服务器时间-本地时间，校准失败回退设备时间并在水印中标注，保证水印时间可追溯。
3. Canvas画布组件：将原图与半透明水印带合成，水印文本行按地址长度自动换行、按行数自适应水印带高度。

#### 实现约束

- 访问网络权限，用于NTP时间校准：ohos.permission.INTERNET。
- cameraPicker拉起系统相机无需申请相机权限；照片保存到系统相册使用安全控件SaveButton一键授权（系统临时授权，无需申请相册写入权限）。
- 需真机相机硬件；水印时间依赖NTP服务器可达，离线时回退设备时间。

#### 开发步骤

1. 获取校准时间：SNTP校准产生offset，getNow返回"本地时间+offset"并携带校准标志，供水印标注可信度。
  ```
  public static getNow(): CalibratedTime {
    const time: CalibratedTime = {
      timestamp: Date.now() + NtpTimeService.offsetMs,
      calibrated: NtpTimeService.calibrated
    };
    return time;
  }
  ```
2. 合成水印：原图铺满画布后绘制半透明水印带，水印行含校准标志、时间、位置与坐标；地址过长自动换行，内容x偏移按最长标签测量对齐。
  ```
  private drawWatermark(): void {
    if (!this.photo) {
      return;
    }
    const w: number = this.ctx.width;
    const h: number = this.ctx.height;
    const scale: number = Math.max(w / this.photoW, h / this.photoH);
    const dw: number = this.photoW * scale;
    const dh: number = this.photoH * scale;
    this.ctx.clearRect(0, 0, w, h);
    this.ctx.drawImage(this.photo, (w - dw) / 2, (h - dh) / 2, dw, dh);
    this.ctx.fillStyle = 'rgba(0,0,0,0.5)';
  
    // Watermark text rows: long addresses wrap every 22 chars; band height follows the row count
    const flag: string = ResUtil.str(this.timeCalibrated
      ? $r('app.string.field_calibrated') : $r('app.string.field_not_calibrated'));
    const point: string = ConfigStore.getInstance().getAttendancePoint().name;
    const place: string = this.addressText.length > 0 ? this.addressText : point;
    // ...
    this.ctx.fillRect(0, h - bandH, w, bandH);
    this.ctx.fillStyle = '#FFFFFF';
    // x offset of content after the colon: measured against the longest label
    this.ctx.font = fontLabel;
    let valueX: number = 12;
    for (let i = 0; i < labels.length; i++) {
      const labelW: number = this.ctx.measureText(labels[i] + '：').width;
      valueX = Math.max(valueX, 12 + labelW);
    }
    let y: number = h - bandH + padTop + 16;
    for (let i = 0; i < rows.length; i++) {
      const label: string = rows[i][0];
      const value: string = rows[i][1];
      if (label.length > 0) {
        this.ctx.font = fontLabel;
        this.ctx.fillText(label + '：', 12, y);
      }
      this.ctx.font = fontValue;
      this.ctx.fillText(value, valueX, y);
      y += lineH;
    }
  }
  ```

合成图写入应用沙箱作为审批凭证，随外勤记录进入管理端待确认列表；凭证照片可在详情页通过SaveButton存入系统相册。

#### 班次与排班

#### 场景描述

管理端支持三种排班模式：固定班制（全员统一上下班时间）、弹性班制（窗口内打卡即正常）、班次排班（按日期为人员分配班次）。班次是带名称的工作时段，支持跨越午夜的夜班——结束时间小于开始时间即视为跨零点，时长按跨天计算；排班日历按日期落位班次。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/PMc3pPxfTdqhLJrFYGjkZg/zh-cn_image_0000002794611514.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=58651EB3CD42B0526CA7105A92B77DA3563279E84E20E9D39868ECA7DF0AADC3)

#### 实现原理

班次模型的核心是跨零点判定与时长计算：结束分钟数不大于开始分钟数即为夜班，时长按"当日剩余分钟+次日分钟"累计；排班项是日期到班次的映射，考勤评估与提醒调度都按该映射取当日班次。

#### 实现约束

- 无特殊权限要求；班次、排班数据存放在本机关系型数据库中。

#### 开发步骤

实现夜班判定与时长计算：结束分钟数小于等于开始分钟数即跨零点，时长按跨天累计。

```
/**
 * Whether the shift crosses midnight (night shift).
 */
export function isCrossDayShift(shift: Shift): boolean {
  return shift.endMinutes <= shift.startMinutes;
}

/**
 * Shift duration in minutes (night shifts span two days).
 */
export function shiftDurationMinutes(shift: Shift): number {
  if (isCrossDayShift(shift)) {
    return 24 * 60 - shift.startMinutes + shift.endMinutes;
  }
  return shift.endMinutes - shift.startMinutes;
}
```

该判定同时被考勤评估（缺卡判定的时间比较）与提醒调度（夜班提醒顺延次日）复用，是排班模块的公共基础。

#### 每日考勤状态

#### 场景描述

考勤评估以天为单位：结合当日班次与节假日配置，自动给出正常、迟到、早退、缺卡、休息或假期状态；状态仅作反馈展示，不拦截打卡动作。迟到、早退、缺卡的判定规则与"首末记录映射"相关，外勤打卡豁免迟到。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/krU31A-XT069raVax0GJyg/zh-cn_image_0000002823856865.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7B4A1CEF34732515D7C3B384B9AC5C7828D083007A990BB2F4A05A8ADF9D5CA)

#### 实现原理

取当天全部成功记录按时序排列，第一条映射为上班卡、最后一条下班类型记录映射为下班卡。迟到=上班卡晚于班次开始（外勤打卡以水印时间为准，豁免迟到）；早退=下班卡早于班次结束（只有上班卡不判早退）；缺卡=对应时段已过仍无记录（当天未到下班时间不判，历史日期无条件判）；节假日与未排班日直接按休息/假期返回，不参与迟到缺卡判定。

#### 实现约束

- 无特殊权限要求；评估数据来自本机关系型数据库与偏好设置。

#### 开发步骤

首末记录映射与四类异常判定：按成功记录的时序取首条与末条下班记录，分别计算迟到、早退、缺卡。

```
/*
 * Decided by the first and last successful records in chronological order:
 * the last CHECK_OUT record maps to check-out; the first maps to check-in
 */
let first: CheckInRecord | undefined = undefined;
let lastOut: CheckInRecord | undefined = undefined;
for (let i = 0; i < dayRecords.length; i++) {
  if (dayRecords[i].result === CheckInResult.SUCCESS) {
    if (first === undefined) {
      first = dayRecords[i];
    }
    if (dayRecords[i].type === CheckInType.CHECK_OUT) {
      lastOut = dayRecords[i];
    }
  }
}
const nowMin: number = minutesOfDay(nowTs);
// Past days: missed judgment applies unconditionally (the day has ended); today is judged by the current minute count
const isPastDay: boolean = dateKey.length > 0 && dateKey < dateKeyOf(nowTs);

// Overnight shift: the check-out time wraps past 24:00, so "missed judgment due" compares minute values (e.g. 06:00 → due after 6am that day)
// Field check-in exempts from late: on-site completion uses the watermark time; later than shift start is not late
const late: boolean = first !== undefined && first.method !== CheckInMethod.FIELD
  && minutesOfDay(first.timestamp) > shiftStart;
// Early leave: requires a check-out record earlier than shift end (check-in only ≠ early leave)
const early: boolean = lastOut !== undefined && minutesOfDay(lastOut.timestamp) < shiftEnd;
// Missed check-in: the corresponding period has passed with no record
const checkInMiss: boolean = first === undefined && (isPastDay || nowMin >= shiftStart);
const checkOutMiss: boolean = lastOut === undefined && (isPastDay || nowMin >= shiftEnd);
```

评估结果驱动"我的"页面状态卡、月度报表与提醒文案；节假日与未排班日在进入判定前即短路返回，不产生迟到缺卡结论。

#### 到点提醒与快捷打卡

#### 场景描述

临近上下班时间，系统发出到点提醒通知；员工点击通知直达打卡，无需进入页面即可完成打卡并收到结果回执通知，记录同步写入打卡列表。固定/弹性班制按周循环提醒，班次排班按日历提醒且夜班自动顺延次日。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/QQACfV_PQIKynpdopYWl7A/zh-cn_image_0000002795296920.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=377E4BCC12494C0B7DE965C5BAAAC3FEDFA2D8E1EA451DF8B0B4F69DF3BDCD17)

#### 实现原理

提醒由代理提醒reminderAgentManager发布：固定/弹性班制用周循环闹钟提醒，班次排班用日历提醒（夜班下班跨零点自动顺延到次日）；提醒请求携带wantAgent，点击通知深链拉起应用执行无界面快捷打卡。快捷打卡复用与手动打卡相同的OR模式校验引擎（围栏→Wi-Fi→蓝牙串行尝试），结果以系统通知回执并写入打卡记录。

#### 实现约束

- 申请代理提醒权限，用于上下班到点提醒通知：ohos.permission.PUBLISH_AGENT_REMINDER。
- 代理提醒需在控制台为应用申请"事件提醒"权益并重新签名，否则提醒发布失败（错误码1700002）。
- 快捷打卡的范围校验依赖真实定位与Wi-Fi，需真机体验。

#### 开发步骤

1. 发布代理提醒：按考勤配置构造周循环/日历提醒，注入本地化文案与深链wantAgent；发布失败按错误码区分"未授权权益"与"系统拒绝"并回填能力状态。
  ```
  private static async publish(request: reminderAgentManager.ReminderRequest,
    isCheckIn: boolean): Promise<boolean> {
    try {
      // reminderAgent carries plain strings (no $r support); resolve the
      // current-locale text through the app ResourceManager.
      const title: string = ResUtil.str(isCheckIn
        ? $r('app.string.reminder_title_in') : $r('app.string.reminder_title_out'));
      const content: string = ResUtil.str(isCheckIn
        ? $r('app.string.reminder_content_in') : $r('app.string.reminder_content_out'));
      request.title = title;
      request.content = content;
      // B4: tapping the reminder notification deep-links the quick check-in
      request.wantAgent = ReminderScheduler.quickCheckInWantAgent(isCheckIn);
      const id: number = await reminderAgentManager.publishReminder(request);
      Logger.info(`ReminderScheduler: published ${isCheckIn ? 'check-in' : 'check-out'} reminder id=${id}`);
      ReminderScheduler.setCapability(ReminderCapability.READY, 0);
      return true;
    } catch (e) {
      const err: BusinessError = e as BusinessError;
      Logger.error(`ReminderScheduler publish failed: ${err.code} ${err.message}`);
      ReminderScheduler.setCapability(err.code === 1700002
        ? ReminderCapability.NOT_AUTHORIZED : ReminderCapability.SYSTEM_REFUSED, err.code);
      return false;
    }
  }
  ```
2. 深链快捷打卡：通知点击拉起应用后执行无界面打卡，复用OR模式校验引擎，成功写入记录并回执通知。
  ```
  // OR-mode verification, same as the manual flow: geofence -> Wi-Fi -> BLE
  let result: CheckInVerifyResult | null = null;
  try {
    const fenceResult: CheckInVerifyResult = await CheckInEngine.verifyMapCheckIn(point);
    result = fenceResult.passed ? fenceResult : CheckInEngine.verifyWifiCheckIn(point);
    if (result && !result.passed) {
      result = await CheckInEngine.verifyBleCheckIn(point);
    }
  } catch (e) {
    Logger.error(`QuickCheckIn verify failed: ${(e as Error).message}`);
    result = null;
  }
  
  // Persist + notify
  if (result && result.passed) {
    const record: CheckInRecord = createEmptyCheckInRecord();
    record.id = String(Date.now()) + '_quick_' + RandomUtil.nextInt();
    record.timestamp = Date.now();
    record.type = type;
    record.result = CheckInResult.SUCCESS;
    record.method = result.method;
    record.latitude = result.latitude;
    record.longitude = result.longitude;
    record.distance = result.distance;
    record.pointName = result.pointName;
    ConfigStore.getInstance().addRecord(record);
    CheckInSound.play();
    // ...
    return true;
  }
  ```

打卡结果无论成败都以系统通知回执，保证每次快捷打卡有迹可循。

- 本工程需要自己手动开通地图服务：在控制台为应用开通Map Kit服务配置详情。
- 代理提醒需为应用申请"事件提醒"权益并重新签名，否则提醒发布失败（错误码1700002）。
- 首次运行自动初始化本地数据库与偏好配置。

#### 环境准备

- 本方案基于DevEco Studio 26.0.0 Release版本进行编译运行。
- 本方案基于API Version 26 Release版本进行开发与验证。
- 支持设备类型：直板机（地图/Wi-Fi/蓝牙/外勤打卡与代理提醒依赖真实硬件，需真机体验）。

#### 示例代码

[考勤管理示例代码](https://gitcode.com/scenario_samples/AttendanceManager)
