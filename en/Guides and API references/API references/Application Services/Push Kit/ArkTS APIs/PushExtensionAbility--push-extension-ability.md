---
title: "PushExtensionAbility"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-extension-ability
fileName: push-extension-ability
lang: en
section: "Guides and API references > API references > Application Services > Push Kit > ArkTS APIs"
updated: "2026-12-02 11:55:07"
---
# PushExtensionAbility

This module is available only to system apps.

When an app enters the background, the system typically restricts its resource usage (such as CPU), which may prevent the app from completing data synchronization with the app server. Push Kit provides the capability for apps to synchronize updates with the app server even when running in the background. When a background message for starting an app child process arrives at a device, Push Kit will start the child process and transfer the message content to the child process, where you can complete operations such as background data processing and data updates.

**PushExtensionAbility** provides callbacks for message data retrieval and lifecycle destruction. The restrictions are as follows:

- **PushExtensionAbility** is a lightweight, independent child process and is not allowed to wake up the main process.
- This child process is not allowed to call notification APIs, widget APIs, window APIs, pop-up APIs, and live view APIs.
- The child process's lifecycle is controlled based on the specific scenario, lasting less than 10 seconds by default, after which the child process is terminated.

If this extension ability fails to be executed, an error may be returned. Rectify the error based on the error information. For details, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-error-code).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.0.0(10)

#### Constraints

To ensure system security and stability and prevent **PushExtensionAbility** from abusing system resources, the system restricts its capabilities. Referencing certain modules is not supported. For details, please refer to [Appendix](#appendix).

#### Modules to Import

```
import { PushExtensionAbility } from '@kit.PushKit';
```

#### Attributes

**Model restriction:** This attribute can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.0.0(10)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [PushExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-extension-context) | No | No | Context of **PushExtensionAbility**, which inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext). |

#### onReceiveMessage

onReceiveMessage(payload: pushCommon.PushPayload): void

API for receiving the data of a background message that starts an app child process after the app inherits from **PushExtensionAbility**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.0.0(10)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| payload | pushCommon.[PushPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-pushcommon#pushpayload) | Yes | Data of the background message for starting an app child process. |

**Example:**

```
import { PushExtensionAbility, pushCommon } from '@kit.PushKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

const LOG_DOMAIN = 0x0000;
const LOG_TAG = 'PushExtAbility';

// In the following example, PushExtAbility inherits from PushExtensionAbility:
export default class PushExtAbility extends PushExtensionAbility {
  onReceiveMessage(payload: pushCommon.PushPayload): void {
    hilog.info(LOG_DOMAIN, LOG_TAG,'onReceiveMessage');

    try {
      this.updateData(payload.data);
    } catch (err) {
      const e: BusinessError = err as BusinessError;
      hilog.error(LOG_DOMAIN, LOG_TAG, 'updateData failed, code=%{public}d, message=%{public}s', e.code, e.message);
    }
  }

  /**
   * Data update.
   * You can customize the data update logic based on the transparently transmitted data.
   * @param data Transparently transmit data.
   */
  private updateData(data: string): void {
    // Implement the logic of updating data by yourself.
  }
}
```

#### onDestroy

onDestroy(): void

Callback triggered when the **PushExtensionAbility** is destroyed. You are advised to perform operations such as clearing resources in this method.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.0.0(10)

**Example:**

```
import { PushExtensionAbility } from '@kit.PushKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

const LOG_DOMAIN = 0x0000;
const LOG_TAG = 'PushExtAbility';

// In the following example, PushExtAbility inherits from PushExtensionAbility:
export default class PushExtAbility extends PushExtensionAbility {
  onDestroy(): void {
    hilog.info(LOG_DOMAIN, LOG_TAG,'PushExtAbility onDestroy');

    try {
      this.releaseResources();
    } catch (err) {
      const e: BusinessError = err as BusinessError;
      hilog.error(LOG_DOMAIN,LOG_TAG,'releaseResources failed, code=%{public}d, message=%{public}s', e.code, e.message);
    }
  }

  /**
   * Releases resources.
   * Implement the service logic based on your needs.
   */
  private releaseResources(): void {
    // Logic of resource release.
  }
}
```

#### Appendix

**PushExtensionAbility** does not support referencing the following modules.

| Kit | Module |
| --- | --- |
| Notification Kit | [@ohos.notification (Notification)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notification) [@ohos.notificationManager (NotificationManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager) |
| Form Kit | [@ohos.app.form.formProvider (formProvider)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider) [@ohos.app.form.formInfo (formInfo)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo) [@ohos.app.form.formBindingData (formBindingData)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formbindingdata) [@ohos.app.form.FormExtensionAbility (FormExtensionAbility)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability) [@ohos.application.formBindingData (formBindingData)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-formbindingdata) [@ohos.application.formInfo (formInfo)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-forminfo) [@ohos.application.formProvider (formProvider)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-formprovider) |
| ArkUI | [@ohos.prompt (Prompt)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-prompt) [@ohos.promptAction (Prompt)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction) [@ohos.window (Window)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-window) |
| Live View Kit | [core.liveview.liveViewManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager) |
| Call Service Kit | [telephony.voipCall](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall) |
