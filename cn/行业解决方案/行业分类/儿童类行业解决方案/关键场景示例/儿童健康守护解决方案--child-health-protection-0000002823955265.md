---
title: "儿童健康守护解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/child-health-protection-0000002823955265
fileName: child-health-protection-0000002823955265
lang: cn
section: "行业解决方案 > 行业分类 > 儿童类行业解决方案 > 关键场景示例"
updated: "2026-11-25 03:48:44"
---
# 儿童健康守护解决方案

#### 概述

在儿童健康用眼场景中，护眼守护不是简单限制时长，而是"时长改不了、距离看得住、提醒弹得准"的完整链路。本文基于 [Camera Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-overview)（双流预览 + ImageReceiver 帧捕获）、Core Vision Kit（faceDetector 人脸关键点检测）、[Image Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/image-overview)（图像解码）、[ArkData Preferences](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/data-mgmt-overview)（数据持久化）以及 Crypto Architecture Kit（PIN 摘要），围绕两类核心场景，提供完整的护眼守护能力：

- 防沉迷时长守护：前台播放逐秒累计观看时长，达到家长设定的每日上限自动暂停并弹窗提醒；时长只用单调时钟度量、跨启动保留，儿童修改系统时间偷不走时长，也伪造不出"新的一天"；检测到时间篡改立即冻结额度，播放暂停、页面出现冻结遮罩，解冻、关闭守护、修改上限等削弱保护的操作都必须先通过家长 PIN 验证，连续错 5 次锁定 60 秒。
- 观看距离提醒：完全无预览界面的状态下用前置摄像头持续采集人脸帧，faceDetector 检测双眼关键点，按 d = k / ipdPx 估算儿童到屏幕的距离；低于 50cm 持续 6 秒暂停播放并弹提醒，回到安全距离 6 秒自动解除；30 秒冷却防打扰，长时间无脸判定为"遮挡摄像头"，防止儿童捂住摄像头绕过；环境光过暗时不做距离判定，单独提示"光线过暗"。

#### 防沉迷时长守护

#### 场景描述

应用在前台播放视频时逐秒累计观看秒数，达到家长设定的每日上限后暂停播放并弹窗提醒；累计时长跨启动保留。时长只用单调时钟度量：回拨系统时间偷不走已用时长，前跳系统时间或修改日期也伪造不出"新的一天"来刷新额度。

检测到时间篡改后，账本进入冻结态：播放暂停、页面出现冻结遮罩；只有家长完成服务器时间同步才能解冻。任何削弱保护的操作——关闭守护开关、修改观看上限、解冻账本——都必须先通过家长 PIN 门控；PIN 只存 SHA-256 摘要，连续错 5 次锁定 60 秒，锁窗用单调钟计时，改系统时间无法缩短。

效果预览（中文 / 英文）：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/pblB10RuSfCSQikewbOlpw/zh-cn_image_0000002795478206.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC7B09D36EA148D9FED00674DB1C22B851C67BF34AED34B3B8ACDF30CAD3F1AF)

#### 实现原理

防篡改计时的核心是"两钟分工"：

| 时钟 | 来源 | 特性 | 职责 |
| --- | --- | --- | --- |
| 单调钟 | process.uptime()（自开机起算，不含深度睡眠） | 不受修改系统时间影响，设备重启后清零 | 唯一负责时长度量 |
| 墙钟 | Date.now() | 可被用户修改 | 只负责额度归属日判定与展示 |

每次退后台/回前台时将（墙钟, 单调钟）检查点持久化到 ArkData Preferences；回前台时交叉比对两个时钟的流逝量，差值超过 5 分钟容差即判定时间篡改并冻结额度；前台期间每 5 秒巡逻一次，秒级捕获前台改时钟行为。配额日推进要求"墙钟流逝量 ≈ 单调钟流逝量"通过校验，改日期无法伪造新的一天；额度日边界按锚定时区计算，切换系统时区不影响。

账本把 frozen 与"今日已用分钟"通过 AppStorage.setOrCreate 把状态实时共享给绑定的页面，页面用 @StorageProp 订阅，冻结瞬间 UI 即变。PIN 使用 Crypto Architecture Kit 的 cryptoFramework 计算 SHA-256 摘要，只存摘要不存明文；连续错 5 次锁定 60 秒，锁窗用单调钟计时，改系统时间无法缩短。门控弹窗先缓存"待执行动作"，PIN 验证通过后才真正执行；取消或验证失败则回弹 UI 状态实时同步到账本，保证"先验证、后落盘"。

| 概念 | 来源 | 特性 | 职责 |
| --- | --- | --- | --- |
| 额度日 | 由 TimeSource 基于单调钟推算出的“当前真实日期” | 不可篡改、单调递增，即使修改系统时间，只要单调钟连续，该日期不会跳变或回退 | 决定“今日已用分钟”何时清零。只有当额度日发生变更时，才触发新的一天额度初始化。 |
| 配额日 | 标记当前生效的限额规则属于哪一天（通常与额度日一致，但可受服务器同步影响） | 用于区分不同时间段下发的配额策略（如：工作日限额 vs 周末限额） | 标记每一分钟观看记录所属的“账本周期”，确保跨天时的数据准确归集，防止因时间跳跃导致统计错乱。 |

- 访问网络权限：ohos.permission.INTERNET（在线视频播放、服务器时间同步解冻）
- 观看账本使用 ArkData（Preferences）持久化；PIN 摘要使用系统 Crypto Architecture Kit（cryptoFramework）计算；无三方库依赖，无特殊硬件约束。

#### 开发步骤

1. 定义时间源封装，约束"时长只信单调钟"（utils/TimeSource.ets）。时长只依赖单调钟（process.uptime()，自开机起算、不受系统时间修改影响），墙钟只用于"归属于哪一天"的判定与展示：
  ```
  /**
   * Time source wrapper.
   *
   * Core principles:
   * - Duration is measured only with the monotonic clock (process.uptime(), starts at boot,
   *   excludes deep sleep, unaffected by system time changes).
   * - Wall time (Date.now()) is used only to decide "which day it belongs to" and for display;
   *   it never participates in duration calculation.
   */
  export class TimeSource {
    /** Wall time (tamperable), in milliseconds. */
    static getWallMs(): number {
      return Date.now();
    }
  
    /** Monotonic time (not tamperable), in milliseconds; resets to zero after device reboot. */
    static getMonoMs(): number {
      return process.uptime() * 1000;
    }
  }
  ```
2. 回前台时与上次检查点交叉比对（utils/DurationLedger.ets）。每次退后台时把（墙钟, 单调钟）检查点持久化；回前台时交叉比对两个时钟各自的流逝量，差值超过 5 分钟容差即判定时间篡改并冻结额度：
  ```
  /**
   * Returning to the foreground: cross-check against the last checkpoint first,
   * then open a new session.
   */
  async startSession(): Promise<ResumeCheck> {
    if (this.inSession) {
      hilog.info(DOMAIN, TAG, 'startSession skipped: session already in progress');
      return { tamperDetected: false, reason: 'session already in progress' };
    }
    const wallNow: number = TimeSource.getWallMs();
    const monoNow: number = TimeSource.getMonoMs();
    const cp: Checkpoint | null = await this.readCheckpoint();
    let check: ResumeCheck = { tamperDetected: false, reason: 'normal' };
    hilog.info(DOMAIN, TAG,
      'startSession begin: wallNow=%{public}d monoNow=%{public}d checkpoint=%{public}s',
      wallNow, monoNow, cp === null ? 'null' : 'found');
  
    if (cp !== null) {
      const wallDelta: number = wallNow - cp.wallMs;
      const monoDelta: number = monoNow - cp.monoMs;
      const diff: number = Math.abs(wallDelta - monoDelta);
      const trusted: boolean = cp.trusted !== false;
      hilog.info(DOMAIN, TAG,
        'startSession compare: cpWall=%{public}d cpMono=%{public}d wallDelta=%{public}d ' +
          'monoDelta=%{public}d diff=%{public}d tolerance=%{public}d trusted=%{public}s',
        cp.wallMs, cp.monoMs, wallDelta, monoDelta, diff, TOLERANCE_MS, `${trusted}`);
  
      if (!trusted) {
        // Checkpoints written after tampering are untrusted; stay frozen until server sync.
        this.frozen = true;
        await this.saveState();
        check = { tamperDetected: true, reason: 'last time anomaly not yet reconciled with the server' };
        hilog.warn(DOMAIN, TAG, 'startSession untrusted checkpoint: keep frozen');
      } else if (monoNow < cp.monoMs) {
        /* Monotonic clock went backwards => the device rebooted. History is already on disk
           and unaffected; whether the wall clock was edited while powered off cannot be
           verified locally, so only server time sync can cover that case. */
        check = {
          tamperDetected: false,
          reason: 'device reboot detected; history restored from the local ledger'
        };
        hilog.warn(DOMAIN, TAG,
          'startSession reboot detected: monoNow=%{public}d cpMono=%{public}d',
          monoNow, cp.monoMs);
      } else if (diff > TOLERANCE_MS) {
        /* The wall clock was edited: rolling it back steals no duration (the monotonic clock
           is unaffected) and jumping it forward cannot change day attribution (sessions belong
           to the checkpoint chain). Freeze first, then reconcile with the server. */
        this.frozen = true;
        await this.saveState();
        check = {
          tamperDetected: true,
          reason: `time anomaly: wall clock advanced ${Math.round(wallDelta / 1000)}s ` +
            `while only ${Math.round(monoDelta / 1000)}s actually elapsed`
        };
        hilog.warn(DOMAIN, TAG,
          'startSession tamper detected: diff=%{public}d tolerance=%{public}d',
          diff, TOLERANCE_MS);
      }
    }
  
    this.inSession = true;
    this.monoStart = monoNow;
    this.wallStart = wallNow;
    // Checkpoints written during tampering are marked untrusted so they are never used as
    // a normal baseline again.
    await this.writeCheckpoint(wallNow, monoNow, !this.frozen);
    // The periodic patrol for this session kicks off here: foreground clock edits are caught in seconds.
    this.startTamperCheck();
    this.mirror();
    hilog.info(DOMAIN, TAG,
      'startSession end: tamper=%{public}s frozen=%{public}s reason=%{public}s',
      `${check.tamperDetected}`, `${this.frozen}`, check.reason);
    return check;
  }
  ```
3. 前台每 5 秒巡逻，秒级捕获前台改时钟（utils/DurationLedger.ets）。会话期间每 5 秒比对一次墙钟与单调钟的流逝量，发现漂移立即冻结，先推 UI 再落盘：
  ```
  /** One patrol: compare wall and monotonic elapsed time since the session start; freeze on drift. */
  private async patrolTamper(): Promise<void> {
    if (!this.inSession || this.frozen) {
      return;
    }
    const wallDelta: number = TimeSource.getWallMs() - this.wallStart;
    const monoDelta: number = TimeSource.getMonoMs() - this.monoStart;
    if (Math.abs(wallDelta - monoDelta) <= TOLERANCE_MS) {
      return;
    }
    this.frozen = true;
    hilog.warn(DOMAIN, TAG,
      'patrolTamper: tamper detected, wallDelta=%{public}d monoDelta=%{public}d tolerance=%{public}d',
      wallDelta, monoDelta, TOLERANCE_MS);
    // Push to the UI first, then persist: pages see the frozen banner within seconds.
    this.mirror();
    await this.saveState();
  }
  ```
4. 在 Ability 生命周期接入账本（entryability/EntryAbility.ets）。账本在 EntryAbility.onCreate 中通过 AntiAddictionManager 初始化一次，前后台切换时分别结算：
  ```
  onForeground(): void {
    // Ability has brought to foreground
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onForeground');
    AntiAddictionManager.whenReady()
      .then(() => AntiAddictionManager.getLedger().onForeground())
      .then((check) => {
        if (check.tamperDetected) {
          hilog.warn(DOMAIN, 'testTag', 'time tamper detected: %{public}s', check.reason);
        }
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, 'testTag', 'onForeground ledger error: %{public}s', JSON.stringify(err));
      });
  }
  
  onBackground(): void {
    // Ability has back to background
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onBackground');
    AntiAddictionManager.whenReady()
      .then(() => AntiAddictionManager.getLedger().onBackground())
      .catch((err: BusinessError) => {
        hilog.error(DOMAIN, 'testTag', 'onBackground ledger error: %{public}s', JSON.stringify(err));
      });
  }
  ```
  AntiAddictionManager 是防沉迷模块的统一单例入口，在 EntryAbility.onCreate 中初始化一次，页面与 Ability 生命周期回调都从它取同一个账本实例，避免多处各建实例造成数据不一致。
5. 视频页秒级计时，归属日取自账本的可信配额日（pages/VideoPlayerPage.ets）。每秒累计观看秒数，只有通过校验的真实跨天（或家长服务器同步）才切换归属日并重新计数，且每 5 秒落盘一次防止异常退出丢失：
  ```
  private startWatchTimer(): void {
    if (this.watchTimerId !== -1) {
      return;
    }
    this.watchTimerId = setInterval(() => {
      if (!this.playing || !this.antiAddictionEnabled || this.ledgerFrozen) {
        return;
      }
      const dayKey: string = this.watchDayKey();
      if (dayKey !== this.watchDay) {
        // A verified day rollover (or a parent server re-sync) starts a fresh quota day;
        // the previous day's seconds never leak into the new day's limit.
        this.watchDay = dayKey;
        this.watchedSeconds = 0;
      }
      this.watchedSeconds += WATCH_TICK_MS / 1000;
      // Flush every 5 s so an abnormal exit does not lose the whole timer window.
      if (this.watchedSeconds % 5 === 0) {
        this.persistWatchedSeconds();
      }
      this.checkAntiAddictionLimit();
    }, WATCH_TICK_MS);
  }
  ```
6. 账本状态实时共享到 AppStorage（utils/DurationLedger.ets）。冻结态与今日已用分钟实时共享到 AppStorage，页面通过 @StorageProp 订阅实时刷新：
  ```
  /** Mirror ledger state to AppStorage: pages subscribe via @StorageProp for live updates. */
  private mirror(): void {
    AppStorage.setOrCreate(STORAGE_LEDGER_FROZEN, this.frozen);
    AppStorage.setOrCreate(STORAGE_LEDGER_USED_MIN, Math.round(this.getTodayUsedMs() / 60000));
  }
  ```
7. PIN 摘要存储与锁定（utils/ParentGateStore.ets）。PIN 只存 SHA-256 十六进制摘要，明文不落盘；连续错 5 次后以单调钟起算锁定 60 秒：
  ```
  /** SHA-256 hex digest of the input; the plaintext PIN never touches disk. */
  private static async sha256Hex(input: string): Promise<string> {
    const md: cryptoFramework.Md = cryptoFramework.createMd('SHA256');
    const encoder: util.TextEncoder = new util.TextEncoder();
    const blob: cryptoFramework.DataBlob = { data: encoder.encodeInto(input) };
    await md.update(blob);
    const digest: cryptoFramework.DataBlob = await md.digest();
    let hex: string = '';
    for (let i = 0; i < digest.data.length; i++) {
      const byte: number = digest.data[i];
      hex += byte < 16 ? `0${byte.toString(16)}` : `${byte.toString(16)}`;
    }
    return hex;
  }
  
  /**
   * Verify a PIN: a correct match resets the failure count; a wrong one counts up and
   * locks after the limit. Returns false while locked, on format errors, or on wrong PINs.
   */
  static async verifyPin(pin: string): Promise<boolean> {
    if (!ParentGateStore.isReady() || ParentGateStore.isLocked() || !ParentGateStore.isValidPin(pin)) {
      return false;
    }
    const hash: string = await ParentGateStore.sha256Hex(pin);
    if (hash === ParentGateStore.pinHash) {
      ParentGateStore.failCount = 0;
      ParentGateStore.persistFailCount();
      return true;
    }
    ParentGateStore.failCount += 1;
    if (ParentGateStore.failCount >= MAX_FAIL_COUNT) {
      ParentGateStore.lockMonoMs = TimeSource.getMonoMs() + LOCK_MS;
      ParentGateStore.persistLock();
      hilog.warn(DOMAIN, TAG, 'verifyPin: too many failures, locked for %{public}d ms', LOCK_MS);
    }
    ParentGateStore.persistFailCount();
    return false;
  }
  ```
8. 门控弹窗验证流程（components/ParentGateDialog.ets）。验证模式先做格式校验，再比对摘要；通过后关闭弹窗并触发回调，失败则清空输入并刷新锁定倒计时提示：
  ```
  /** Verify mode: check the stored PIN; a pass closes the dialog and fires onVerified. */
  private handleVerify(pin: string): void {
    if (!ParentGateStore.isValidPin(pin)) {
      this.hint = ParentGateHint.InvalidPin;
      return;
    }
    ParentGateStore.verifyPin(pin).then((ok: boolean) => {
      if (ok) {
        this.controller?.close();
        this.onVerified();
        return;
      }
      this.pinInput = '';
      this.refreshLock();
      this.hint = this.lockRemainSec > 0 ? ParentGateHint.None : ParentGateHint.WrongPin;
    }).catch(() => {
      this.hint = ParentGateHint.WrongPin;
    });
  }
  ```
9. 设置页"先弹门控、验证后才落盘"的延迟写入（pages/MinePage.ets）。打开守护开关直接生效；关闭守护会削弱保护，开关先回弹，PIN 验证通过后才真正写入：
  ```
  /** Toggle ON is free; toggle OFF weakens the guard, so it needs the parental PIN. */
  private onAntiToggleChange(isOn: boolean): void {
    if (isOn === this.antiAddictionEnabled) {
      return;
    }
    if (isOn) {
      SettingsStore.setAntiAddictionEnabled(true).catch(() => {
      });
      return;
    }
    // Snap back until verified; the real write happens only after the gate passes.
    this.antiToggle = true;
    this.requestGate(() => {
      SettingsStore.setAntiAddictionEnabled(false).catch(() => {
      });
    });
  }
  ```
  每日观看上限用 Slider 调节（5~120 分钟、步长 5），滑动结束时若与当前值不同则先弹 PIN 门控，验证通过才写入；取消则通过 syncToggleMirrors() 把滑块回弹到当前生效值。
10. 服务器时间同步解冻账本（pages/UsageDemoPage.ets）。解冻同样削弱保护，同步按钮先弹 PIN 门控弹窗，门控验证通过后才执行服务器时间同步，由账本校正日期归属并解除冻结：
  ```
  /**
   * Server time sync, run only after the parental gate verifies the PIN. Corrects day
   * attribution from the server and lifts the freeze.
   */
  private syncServerTime(): void {
    AntiAddictionManager.whenReady()
      .then(() => AntiAddictionManager.getLedger().syncServerTime())
      .then((msg: string) => {
        this.appendLog(this.str1($r('app.string.usage_log_sync'), msg));
      })
      .catch(() => {
        // Sync failed; the ledger stays untouched and can be retried after re-verification.
      });
  }
  ```

#### 观看距离提醒

#### 场景描述

儿童观看视频期间，应用在完全无预览界面的状态下用前置摄像头持续采集人脸帧，检测双眼关键点，按 d = k / ipdPx 估算儿童到屏幕的距离；同时按图像亮度检测环境光，过暗时不做距离判定，单独提示"光线过暗"。

儿童持续低于 50cm 观看 6 秒即弹提醒并暂停播放；回到 50cm 以外 6 秒才解除；两次提醒间有 30 秒冷却；长时间完全无脸判定为"遮挡摄像头"（防绕过）。确认提醒后恢复播放并重新观察，若仍低于 50cm，6 秒后再次提醒。

效果预览（中文 / 英文）：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/5Tg47YFwRvuTmIFS_coWbg/zh-cn_image_0000002795666638.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB3B355A2C0586E624EAB21BAB0D41287079ADB712DD207DDF687333CAF16F2F)

#### 实现原理

Camera Kit 建立双流预览——一路 PreviewOutput 送 XComponent 显示（后台监听模式传空 surfaceId 则不建该路），另一路送 ImageReceiver 做帧捕获。捕获帧格式以内容魔数（JPEG SOI 0xFFD8）判别而非 profile 声明：JPEG 走 Image Kit 的 ImageSource 解码，YUV_420_SP 只取 Y 平面拼灰度 RGBA_8888 图（faceDetector 仅接受 RGBA_8888 的 PixelMap）；最长边降采样到 320px 控制 faceDetector 耗时。相机异步推帧、监控定时拉帧，用"最新帧缓存"衔接两种节拍。

DistanceGuard 是无相机/UI 依赖的纯状态机：输入"本帧距离或无效值"，输出状态快照。滑窗中位数抗抖动，进入/退出阈值加滞回带防抖，冷却计时防打扰，遮挡计时（occlusionMs）防绕过，环境光过暗走独立状态不误报。DistanceMonitor 按采样间隔定时拉帧驱动状态机；页面在 alertJustFired 时暂停播放并弹窗。

#### 实现约束

- 访问网络权限：ohos.permission.INTERNET（在线视频流播放）
- 距离检测依赖设备前置摄像头，请在真机上验证；模拟器无真实相机帧输出
- faceDetector 仅支持 RGBA_8888 格式 PixelMap 的图片检测
- 未标定设备使用默认档案（k=1500）精度较差，建议先完成真机标定（见本场景开发步骤 12）

#### 开发步骤

1. 运行时相机权限申请（utils/CameraPermission.ets）。ohos.permission.CAMERA 是 user_grant 权限，除 module.json5 声明外还必须运行时向用户申请：
  ```
  /**
   * Runtime camera permission request.
   *
   * ohos.permission.CAMERA is a user_grant permission: besides declaring it in module.json5,
   * you must also request it from the user via requestPermissionsFromUser before using the
   * camera. Calling it again after granting does not re-show the dialog; it returns the
   * grant result directly.
   */
  export async function requestCameraPermission(context: common.UIAbilityContext): Promise<boolean> {
    const atManager = abilityAccessCtrl.createAtManager();
    const permissions: Array<Permissions> = [CAMERA_PERMISSION];
    try {
      const result = await atManager.requestPermissionsFromUser(context, permissions);
      for (let i = 0; i < result.authResults.length; i++) {
        if (result.authResults[i] === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED) {
          return true;
        }
      }
      return false;
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(0x0000, TAG, 'requestPermissionsFromUser failed: %{public}s', err.message);
      return false;
    }
  }
  ```
2. 从设备支持的预览档位中挑选接近 640x480 的 YUV_420_SP/JPEG 档（utils/CameraFrameSource.ets）。ImageReceiver 的捕获格式必须与 previewProfile 匹配，其他格式没有捕获通路：
  ```
  /**
   * Pick a preview profile close to 640x480 from the device's supported preview profiles.
   * Only YUV_420_SP and JPEG are accepted: the ImageReceiver format used for frame capture
   * must match the previewProfile; other formats (RGBA/P010, etc.) have no capture path.
   */
  function pickPreviewProfile(profiles: Array<camera.Profile>): camera.Profile | undefined {
    let best: camera.Profile | undefined = undefined;
    let bestScore: number = Number.MAX_VALUE;
    for (const profile of profiles) {
      const w: number = profile.size.width;
      const h: number = profile.size.height;
      if (w < 320 || h < 240 || w > 1920 || h > 1080) {
        continue;
      }
      const isYuv: boolean = profile.format === camera.CameraFormat.CAMERA_FORMAT_YUV_420_SP;
      const isJpeg: boolean = profile.format === camera.CameraFormat.CAMERA_FORMAT_JPEG;
      if (!isYuv && !isJpeg) {
        continue;
      }
      const formatPenalty: number = isYuv ? 0 : 20;
      const score: number = Math.abs(w - 640) + Math.abs(h - 480) + formatPenalty;
      if (score < bestScore) {
        bestScore = score;
        best = profile;
      }
    }
    return best;
  }
  ```
3. 双流预览 + ImageReceiver 帧捕获链路搭建（utils/CameraFrameSource.ets）。一路流送 ImageReceiver 捕获，一路送 XComponent 显示；监听必须在会话启动前挂好，否则启动阶段的帧可能塞满 BufferQueue 导致后续不再触发 imageArrival：
  ```
  /* The ImageReceiver format parameter currently only supports ImageFormat.JPEG;
     passing the camera enum raises "invalid type". It is just a default declaration;
     the real output format is decided by the previewProfile, and the actual components
     are handled per-frame during capture. */
  const receiverSize: image.Size = {
    width: profile.size.width,
    height: profile.size.height
  };
  let receiver: image.ImageReceiver;
  try {
    receiver = image.createImageReceiver(receiverSize, image.ImageFormat.JPEG, RECEIVER_CAPACITY);
  } catch (error) {
    const err = error as BusinessError;
    this.logError('createImageReceiver', error);
    await this.stop();
    return context.resourceManager.getStringSync($r('app.string.err_create_receiver').id, err.message);
  }
  this.receiver = receiver;
  const receiverSurfaceId: string = await receiver.getReceivingSurfaceId();
  // The listener must be attached before the session starts, otherwise the frames at
  // startup may fill the BufferQueue and no imageArrival fires afterwards.
  receiver.on('imageArrival', () => {
    this.onImageArrival();
  });
  
  // First path: capture frames for face detection.
  const frameOutput: camera.PreviewOutput =
    manager.createPreviewOutput(profile, receiverSurfaceId);
  this.frameOutput = frameOutput;
  /* Second path: XComponent display. In background-listen mode (empty previewSurfaceId)
     the display path is not built; if the device does not support dual streams, degrade
     to capture-only, distance detection still works. */
  try {
    if (previewSurfaceId.length > 0) {
      this.displayOutput = manager.createPreviewOutput(profile, previewSurfaceId);
    }
  } catch (error) {
    this.logError('createDisplayOutput', error);
    this.profileText += context.resourceManager.getStringSync($r('app.string.profile_no_preview_suffix').id);
  }
  
  const input: camera.CameraInput = manager.createCameraInput(device);
  this.cameraInput = input;
  await input.open();
  
  const session: camera.Session = manager.createSession(camera.SceneMode.NORMAL_PHOTO);
  this.session = session;
  session.beginConfig();
  session.addInput(input);
  session.addOutput(frameOutput);
  if (this.displayOutput !== undefined) {
    session.addOutput(this.displayOutput);
  }
  await session.commitConfig();
  await session.start();
  ```
4. 帧格式按内容魔数判别（utils/CameraFrameSource.ets）。前置相机实际输出可能是 YUV_420_SP，而声明为 JPEG 的 ImageReceiver 并不会自动转码，因此用 JPEG SOI（0xFFD8）内容魔数决定解码路径：
  ```
  component = await frame.getComponent(image.ComponentType.JPEG);
  if (component.byteBuffer === undefined || component.byteBuffer.byteLength === 0) {
    throw new Error(this.str($r('app.string.err_frame_no_pixels')));
  }
  const bytes: Uint8Array = new Uint8Array(component.byteBuffer);
  const isJpeg: boolean = bytes.length > 2 && bytes[0] === 0xFF && bytes[1] === 0xD8;
  ```
5. faceDetector 检测人脸并取眼部关键点（utils/CameraFrameSource.ets）。解码得到 RGBA_8888 PixelMap 后交给 faceDetector 检测：
  ```
  const visionInfo: faceDetector.VisionInfo = { pixelMap: pixelMap };
  const faces = await faceDetector.detect(visionInfo);
  ```
  faceDetector 返回的 points 顺序为左眼中心、右眼中心、鼻子、左右嘴角，取前两个点计算双眼像素间距 ipdPx，并用人脸框宽度做合理性过滤：
  ```
  const face = faces[bestIndex];
  if (face.points.length < 2) {
    this.latest = null;
    return;
  }
  // faceDetector point order: left eye center, right eye center, nose, mouth corners.
  const p0 = face.points[0];
  const p1 = face.points[1];
  const dx: number = p0.x - p1.x;
  const dy: number = p0.y - p1.y;
  const ipdPx: number = Math.sqrt(dx * dx + dy * dy);
  // The eye distance must fall in a plausible range of the face box width; this filters
  // dirty frames caused by swapped keypoints.
  if (ipdPx < face.rect.width * 0.15 || ipdPx > face.rect.width * 1.2) {
    this.latest = null;
    return;
  }
  ```
6. 测距估算与姿态/广角畸变补偿（utils/DistanceEstimator.ets）。d = k / ipdPx，叠加偏航姿态补偿与广角径向畸变补偿；低置信度、大偏航、环境光过暗或 ipdPx 异常的帧返回 -1，不参与判定：
  ```
  /**
   * Estimate the distance.
   * @returns Distance in cm; -1 means the frame is invalid.
   */
  static estimate(sample: FaceSample, profile: CalibrationProfile, darkLux: number): number {
    if (sample.confidence < DistanceEstimator.MIN_CONFIDENCE) {
      return -1;
    }
    if (Math.abs(sample.yawDeg) > DistanceEstimator.MAX_YAW_DEG) {
      return -1;
    }
    if (sample.ambientLux < darkLux) {
      return -1;
    }
    if (sample.ipdPx <= 1) {
      return -1;
    }
  
    // Pose compensation: yaw shortens the projection of the eye line on the image plane.
    const yawRad: number = sample.yawDeg * Math.PI / 180;
    const correctedIpd: number = sample.ipdPx / Math.max(0.5, Math.cos(yawRad));
  
    // Wide-angle distortion compensation: the farther from the image center, the more the
    // face is stretched (pixels enlarged -> distance underestimated).
    const dx: number = (sample.boxCenterX - sample.frameW / 2) / (sample.frameW / 2);
    const dy: number = (sample.boxCenterY - sample.frameH / 2) / (sample.frameH / 2);
    const r2: number = Math.min(1, dx * dx + dy * dy);
    const distortion: number = 1 + DistanceEstimator.DISTORTION_COEF * r2;
    const ipdPx: number = correctedIpd / distortion;
  
    return profile.k / ipdPx;
  }
  ```
  k = d0Cm × w0Px 由标定产生（见本场景开发步骤 12）。未标定时使用默认档案（k=1500），精度较差，首次使用建议先标定。
7. 判定参数默认值（model/DistanceModels.ets）。低于 50cm 持续 6 秒提醒、回到 50cm 外 6 秒解除，两次提醒冷却 30 秒，采样间隔 300ms：
  ```
  /** Default judgment parameters: alert after closer than 50cm for 6s, clear after beyond 50cm for 6s. */
  export function defaultGuardConfig(): GuardConfig {
    return {
      nearCm: 50,
      exitCm: 50,
      holdMs: 6000,
      cooldownMs: 30000,
      occlusionMs: 10000,
      sampleIntervalMs: 300,
      darkLux: 15
    };
  }
  ```
8. 状态机喂帧判定（utils/DistanceGuard.ets）。滑窗中位数平滑后与进入/退出阈值比较，滞回带内保持原状态不中断计时；时间戳一律使用单调钟，改系统时间不影响判定：
  ```
  /**
   * Feed one frame.
   * @param distanceCm Estimated distance; -1 means no valid face distance.
   * @param nowMs Monotonic clock (do not use Date.now, to stay immune to system time tampering).
   */
  feed(distanceCm: number, nowMs: number): GuardStatus {
    // Accumulate near duration (by the interval from the previous frame to this one).
    if (this.lastTickMs > 0 && this.state === EyeCareState.NEAR) {
      this.nearDurationMs += Math.max(0, nowMs - this.lastTickMs);
    }
    this.lastTickMs = nowMs;
    this.alertJustFired = false;
  
    if (distanceCm < 0) {
      this.handleInvalidFrame(nowMs);
      return this.snapshot(-1);
    }
  
    // A valid face arrived; clear the occlusion timer.
    this.noFaceSince = 0;
    this.window.push(distanceCm);
    if (this.window.length > DistanceGuard.WINDOW_SIZE) {
      this.window.shift();
    }
    const smooth: number = this.median(this.window);
  
    if (smooth < this.cfg.nearCm) {
      this.farSince = 0;
      if (this.nearSince === 0) {
        this.nearSince = nowMs;
      }
      if (nowMs - this.nearSince >= this.cfg.holdMs) {
        this.state = EyeCareState.NEAR;
        this.maybeFireAlert(nowMs);
      }
    } else if (smooth > this.cfg.exitCm) {
      this.nearSince = 0;
      if (this.farSince === 0) {
        this.farSince = nowMs;
      }
      if (this.state === EyeCareState.NEAR && nowMs - this.farSince >= this.cfg.holdMs) {
        this.state = EyeCareState.OK;
      } else if (this.state !== EyeCareState.NEAR) {
        this.state = EyeCareState.OK;
      }
    } else {
      // Inside the hysteresis band between enter/exit thresholds: keep the state, do not
      // interrupt the timers.
      if (this.state !== EyeCareState.NEAR && this.state !== EyeCareState.OK) {
        this.state = EyeCareState.OK;
      }
    }
  
    return this.snapshot(smooth);
  }
  ```
9. 监控调度定时拉帧（utils/DistanceMonitor.ets）。每次 tick 拉取最新人脸采样，估算距离后喂给状态机；环境光过暗单独走 feedDark，不误报为"无脸"：
  ```
  private tick(): void {
    const profile: CalibrationProfile = this.store.getProfile();
    const sample: FaceSample | null = this.source.nextSample();
    let distanceCm: number = -1;
    let nowMs: number = 0;
  
    if (sample !== null) {
      nowMs = sample.timestampMs;
      distanceCm = DistanceEstimator.estimate(sample, profile, this.config.darkLux);
      if (distanceCm < 0 && sample.ambientLux < this.config.darkLux) {
        // Low light gets its own state so it is not mistaken for "no face".
        const status: GuardStatus = this.guard.feedDark(nowMs);
        if (this.callback !== undefined) {
          this.callback(status);
        }
        return;
      }
    } else {
      // No face: still use the monotonic clock so occlusion timing stays sane after a
      // system time change.
      nowMs = process.uptime() * 1000;
    }
  
    const status: GuardStatus = this.guard.feed(distanceCm, nowMs);
    if (this.callback !== undefined) {
      this.callback(status);
    }
  }
  ```
10. 视频页后台监听模式接入（pages/VideoPlayerPage.ets）。关键点是传空 surfaceId：画面不出现在屏幕上，仅后台采帧看距离；权限被拒时静默跳过距离监控，不打扰播放：
  ```
  private async startDistanceWatch(): Promise<void> {
    const context = this.context;
    if (context === undefined || this.cameraRunning || this.cameraStarting) {
      return;
    }
    this.cameraStarting = true;
    try {
      if (!this.permissionGranted) {
        this.permissionGranted = await requestCameraPermission(context);
      }
      if (!this.permissionGranted) {
        // Skip distance monitoring silently when permission is denied; do not disturb playback.
        return;
      }
      // Wait for the previous release so the camera is not reopened mid-release.
      await this.stopPromise;
      if (this.cameraRunning) {
        return;
      }
      // Key point: an empty preview surface keeps the camera image off screen; frames are
      // captured only in the background to watch the distance.
      const message: string = await this.source.start(context, '');
      if (message.length > 0) {
        return;
      }
      this.cameraRunning = true;
      if (this.monitor === undefined) {
        this.monitor = new DistanceMonitor(this.source, this.store);
      }
      this.monitor.start((status: GuardStatus) => {
        this.applyGuardStatus(status);
      });
    } finally {
      this.cameraStarting = false;
    }
  }
  ```
11. 提醒触发回调与提醒弹窗（pages/VideoPlayerPage.ets）。低于 50cm 持续 6 秒（alertJustFired）时暂停播放并弹出提醒：
  ```
  /** Distance status callback: 6 s below 50 cm (alertJustFired) pauses playback and pops the reminder. */
  private applyGuardStatus(status: GuardStatus): void {
    if (status.alertJustFired) {
      SettingsStore.addDistanceAlert().catch(() => {
      });
      this.pausePlayback();
      this.nearDistanceDialogController.open();
    }
  }
  ```
  提醒弹窗引导儿童退后到安全距离，确认后恢复播放并重新观察：
  ```
  /** Too-close dialog: fires after staying below 50 cm for 6 s; guides the child to back off. */
  @CustomDialog
  struct NearDistanceDialog {
    controller?: CustomDialogController;
    onConfirm: () => void = () => {};
    onCancel: () => void = () => {};
  
    build() {
      Column({ space: 16 }) {
        Text($r('app.string.dialog_near_title'))
          .fontSize(18)
          .fontWeight(FontWeight.Bold)
          .maxLines(1)
          .width('100%')
          .textAlign(TextAlign.Center)
  
        Text($r('app.string.dialog_near_message'))
          .fontSize(16)
          .fontColor('#5F5E5A')
          .width('100%')
          .textAlign(TextAlign.Center)
  
        Row({ space: 12 }) {
          Button($r('app.string.dialog_confirm'))
            .layoutWeight(1)
            .fontSize(16)
            .backgroundColor(BTN_BLUE)
            .fontColor('#FFFFFF')
            .onClick(() => {
              this.onConfirm();
              this.controller?.close();
            })
          Button($r('app.string.dialog_cancel'))
            .layoutWeight(1)
            .fontSize(16)
            .backgroundColor(DIALOG_BG)
            .fontColor(BTN_BLUE)
            .onClick(() => {
              this.onCancel();
              this.controller?.close();
            })
        }
        .width('100%')
      }
      .padding(24)
      .width('86%')
      .backgroundColor(DIALOG_BG)
    }
  }
  ```
12. 真机标定——让儿童站在已知距离（50cm）处采样，中位数生成设备专属 k 值（pages/RealDistancePage.ets、utils/CalibrationStore.ets）。采样循环持续拉取"新帧且 ipdPx 可信"的样本直至达到目标数量：
  ```
  /* Sampling loop: keep pulling valid face samples from the frame source until the target
     count is reached or the attempt limit is hit. */
  const samples: number[] = [];
  let lastTimestamp: number = -1;
  let attempts: number = 0;
  while (samples.length < TARGET_CALIBRATION_SAMPLES && attempts < CALIBRATION_MAX_ATTEMPTS) {
    const sample: FaceSample | null =
      this.source.getSampleWithin(CALIBRATION_SAMPLE_MAX_AGE_MS);
    // Accept only "new frame with a trusted IPD" samples so one frame is not counted twice.
    if (sample !== null && sample.ipdPx > 1 && sample.timestampMs !== lastTimestamp) {
      samples.push(sample.ipdPx);
      lastTimestamp = sample.timestampMs;
      this.calibrateText = this.str3($r('app.string.calibrate_progress'), samples.length,
        TARGET_CALIBRATION_SAMPLES, sample.ipdPx.toFixed(1));
    }
    attempts += 1;
    await this.delay(CALIBRATION_SAMPLE_INTERVAL_MS);
  }
  ```
  样本取中位数生成 k = 中位数 × d0Cm，持久化为设备专属标定档案：
  ```
  /**
   * Complete calibration with a set of samples.
   * @param ipdSamplesPx IPD pixel widths collected at the known distance d0Cm (30+ frames recommended)
   */
  async calibrate(ipdSamplesPx: number[], d0Cm: number, ageYears: number): Promise<CalibrationProfile> {
    const sorted: number[] = ipdSamplesPx.slice().sort((a: number, b: number) => a - b);
    const median: number = sorted.length === 0 ? 0 : sorted[Math.floor(sorted.length / 2)];
    const profile: CalibrationProfile = {
      k: median * d0Cm,
      d0Cm: d0Cm,
      w0Px: median,
      ageYears: ageYears,
      calibrated: median > 0,
      updatedAt: Date.now()
    };
    await this.save(profile);
    return profile;
  }
  ```

#### 环境准备

本方案基于DevEco Studio 6.1.1 Release版本进行编译运行。

本方案基于API Version 24 Release版本进行开发与验证。

#### 示例代码

[儿童健康守护解决方案示例代码](https://gitcode.com/scenario_samples/ChildHealthCareSolution)
