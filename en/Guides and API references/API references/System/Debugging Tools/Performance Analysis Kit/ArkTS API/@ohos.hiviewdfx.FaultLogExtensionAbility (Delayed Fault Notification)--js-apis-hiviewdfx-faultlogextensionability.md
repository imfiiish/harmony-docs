---
title: "@ohos.hiviewdfx.FaultLogExtensionAbility (Delayed Fault Notification)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-faultlogextensionability
fileName: js-apis-hiviewdfx-faultlogextensionability
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > ArkTS API"
updated: "2026-12-02 12:01:50"
---
# @ohos.hiviewdfx.FaultLogExtensionAbility (Delayed Fault Notification)

This module implements the delayed fault notification feature.

When the crash and freeze events are subscribed by [HiAppEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent), the previous event can be received only after the application restarts. If the application fails to start or remains unresponsive for a long time, the fault may not be reported in time.

This module provides APIs for solving this issue. After the application implements FaultLogExtensionAbility, the system service is expected to start FaultLogExtensionAbility 30 minutes later after the application crashes or freezes.

You can subscribe to and process fault events through [onFaultReportReady](#onfaultreportready).

- The initial APIs of this module are supported since API version 21. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.

#### Constraints

To ensure system security and stability and prevent **FaultLogExtensionAbility** from abusing system resources, the system manages and controls its capabilities. Some modules are not supported for reference. For details, see [Appendix](#appendix).

#### Modules to Import

```
import { FaultLogExtensionAbility } from '@kit.PerformanceAnalysisKit';
```

#### FaultLogExtensionAbility

Implements the delayed fault notification. You can subscribe to and process fault events through [onFaultReportReady](#onfaultreportready).

- After FaultLogExtensionAbility is pulled up, there is only a short period of time to complete fault handling. It is recommended that the handling time not exceed 10 seconds. If the handling is not completed within the timeout period, you can save the state in onDisconnect.
- The timing starts when the app triggers a crash or freeze for the first time after the device is powered on or after FaultLogExtensionAbility was last pulled up. Repeatedly triggering crash or freeze events before FaultLogExtensionAbility is pulled up does not restart the timing.
- If FaultLogExtensionAbility itself crashes, it will not be pulled up again by the system service.

#### Properties

**System capability**: SystemCapability.HiviewDFX.Hiview.FaultLogger

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [FaultLogExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-faultlogextensioncontext) | No | No | Context of the FaultLogExtensionAbility. This context is inherited from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext). |

#### onConnect

onConnect(): void

Called to perform the initialization operation when the system service completes the connection. This API can be overridden selectively.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.HiviewDFX.Hiview.FaultLogger

**Example**

```
export default class MyFaultLogExtension extends FaultLogExtensionAbility {
    onConnect() {
      console.info('onConnect');
    }
}
```

#### onDisconnect

onDisconnect(): void

Called to release resources and clear the running status when the system service completes the disconnection. This API can be overridden selectively.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.HiviewDFX.Hiview.FaultLogger

**Example**

```
export default class MyFaultLogExtension extends FaultLogExtensionAbility {
    onDisconnect() {
      console.info('onDisconnect');
    }
}
```

#### onFaultReportReady

onFaultReportReady(): void

Called to subscribe to and process fault events when the system service notifies the FaultLogExtensionAbility to process faults.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.HiviewDFX.Hiview.FaultLogger

**Example**

```
import { hiAppEvent } from '@kit.PerformanceAnalysisKit';

export default class MyFaultLogExtension extends FaultLogExtensionAbility {
    onFaultReportReady() {
        hiAppEvent.addWatcher({
            name: "watcher",
            appEventFilters: [
                {
                    domain: hiAppEvent.domain.OS,
                    names: [hiAppEvent.event.APP_CRASH, hiAppEvent.event.APP_FREEZE]
                }
            ],
            onReceive: (domain: string, appEventGroups: Array<hiAppEvent.AppEventGroup>) => {
                // Process the fault event.
            }
        });
    }
}
```

#### Appendix

**FaultLogExtensionAbility** does not support the reference to the following modules.

| Kit | Module |
| --- | --- |
| AVSession Kit | [@ohos.multimedia.avsession (AVSession Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession) |
| Ability Kit | [@ohos.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) |
| ArkUI | [@ohos.window (Window)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window) |
| Audio Kit | [@ohos.multimedia.audio (Audio Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio) |
| Background Tasks Kit | [@ohos.backgroundTaskManager (Background Task Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-backgroundtaskmanager) |
| Background Tasks Kit | [@ohos.reminderAgent (reminderAgent)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagent) |
| Background Tasks Kit | [@ohos.reminderAgentManager (Agent-Powered Reminders)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagentmanager) |
| Background Tasks Kit | [@ohos.resourceschedule.backgroundTaskManager (Background Task Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resourceschedule-backgroundtaskmanager) |
| Basic Services Kit | [@ohos.power (System Power Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-power) |
| Basic Services Kit | [@ohos.wallpaper (Wallpaper)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wallpaper) |
| Camera Kit | [@ohos.multimedia.camera (Camera Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera) |
| Camera Kit | [@ohos.multimedia.cameraPicker (Camera Picker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-camerapicker) |
| Connectivity Kit | [@ohos.wifiManager (WLAN)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager) |
| Connectivity Kit | [@ohos.wifiManagerExt (WLAN Extension)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanagerext) |
| Connectivity Kit | [@ohos.wifiext (WLAN Extension)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifiext) |
| IME Kit | [@ohos.inputMethod (Input Method Framework)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod) |
| Media Library Kit | [@ohos.multimedia.movingphotoview (MovingPhotoView)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-movingphotoview) |
| Notification Kit | [@ohos.notification (Notification)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notification) |
| Notification Kit | [@ohos.notificationManager (NotificationManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager) |
| Sensor Service Kit | [@ohos.vibrator (Vibrator)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-vibrator) |
| Telephony Kit | [@ohos.telephony.call (Call)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-call) |
| Telephony Kit | [@ohos.telephony.sim (SIM Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sim) |
| Telephony Kit | [@ohos.telephony.sms (SMS)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sms) |
| User Authentication Kit | [@ohos.userIAM.userAuth (User Authentication)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth) |
