---
title: "Cross-Workspace Message Notification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-cross-space-notification
fileName: enterprisespace-cross-space-notification
lang: en
section: "Guides and API references > Guides > Application Services > Enterprise Space Kit > Workspace Management"
updated: "2026-12-02 11:49:17"
---
# Cross-Workspace Message Notification

Since API version 26.0.0, cross-workspace message notifications are supported.

#### Use Cases

Enterprise Space Kit provides the cross-workspace message notification capability for apps, supporting bidirectional notification exchange between enterprise and personal workspaces. Enterprise apps can proactively reach personal workspaces, and apps in personal workspaces can synchronize key information to enterprise workspaces.

An enterprise administrator can call the configuration API to control the switch under **Settings > Notifications > Notification management** and choose whether to hide the notification content, as well as obtain the current configuration status in real time through the query API.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager).

| API | Description |
| --- | --- |
| [setNotificationConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#setnotificationconfig)(configs: [NotificationConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#notificationconfig)[]): Promise<void> | Sets the cross-workspace message notification configuration. |
| [getNotificationConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#getnotificationconfig)(): Promise<[NotificationConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#notificationconfig)[]> | Obtains the cross-workspace message notification configuration. |

#### Development Procedure

1. Import the dependent modules of the cross-workspace message notification API.
  ```
  import { spaceManager } from '@kit.EnterpriseSpaceKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { ErrCode } from '../../common/ErrCode';
  ```
2. Encapsulate the cross-workspace message notification API.
  ```
  const TAG = '[Sample_SpaceManagerSample]';
  const DOMAIN = 0xF811;
  
  export class NotificationConfigApi {
    static async setNotificationConfig(configs: spaceManager.NotificationConfig[]): Promise<number> {
      try {
        await spaceManager.setNotificationConfig(configs);
        hilog.info(DOMAIN, TAG, 'Succeeded in setting notification config.');
        return ErrCode.OK;
      } catch (err) {
        hilog.error(DOMAIN, TAG, `Failed to set notification config. Code: ${err.code}, message: ${err.message}`);
        return ErrCode.ERR;
      }
    }
  
    static async getNotificationConfig(): Promise<spaceManager.NotificationConfig[] | undefined> {
      try {
        const configs: spaceManager.NotificationConfig[] = await spaceManager.getNotificationConfig();
        hilog.info(DOMAIN, TAG, `Succeeded in getting notification config. configs: ${JSON.stringify(configs)}`);
        return configs;
      } catch (err) {
        hilog.error(DOMAIN, TAG, `Failed to get notification config. Code: ${err.code}, message: ${err.message}`);
        return undefined;
      }
    }
  }
  ```
3. Import the dependent modules of the cross-workspace message notification service.
  ```
  import { router } from '@kit.ArkUI';
  import { spaceManager } from '@kit.EnterpriseSpaceKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { ErrCode } from '../../common/ErrCode';
  import { NotificationConfigApi } from '../api/NotificationConfigApi'
  ```
4. Implement the cross-workspace message notification service.
  ```
  const TAG = '[Sample_SpaceManagerSample]';
  const DOMAIN = 0xF811;
  
  @Entry
  @Component
  struct NotificationConfigPage {
    async setNotificationConfig() {
      const configs: spaceManager.NotificationConfig[] = [
        {
          workspaceId: 100, // Workspace ID, which is user-defined.
          appIdentifier: '691867************', // Unique ID of an app. Change it based on the actual situation.
          notificationState: spaceManager.NotificationSwitch.ON,
          visibilityState: spaceManager.NotificationVisibilitySwitch.NOTIFICATION_VISIBLE,
          allowVisibilityChange: spaceManager.NotificationVisibilityControl.ALLOW_CHANGE,
        }
      ];
      if (await NotificationConfigApi.setNotificationConfig(configs) !== ErrCode.ERR) {
        // Process the post-logic.
      } else {
        // Handle exceptions.
        hilog.error(DOMAIN, TAG, 'Failed to set notification config!');
        return;
      }
    }
  
    async getNotificationConfig() {
      const configs: spaceManager.NotificationConfig[] | undefined =
        await NotificationConfigApi.getNotificationConfig();
      if (configs === undefined) {
        // Handle exceptions.
        hilog.error(DOMAIN, TAG, 'Failed to get notification config!');
        return;
      }
      // Process the post-logic.
    }
  
    build() {
      Column() {
        Row() {
          Button($r('app.string.setNotificationConfig'))
            .buttonCommonStyle()
            .onClick(() => {
              this.setNotificationConfig();
            })
        }
  
        Row() {
          Button($r('app.string.getNotificationConfig'))
            .buttonCommonStyle()
            .onClick(() => {
              this.getNotificationConfig();
            })
        }
  
        Row() {
          Button($r('app.string.back'))
            .buttonCommonStyle()
            .onClick(() => {
              router.back();
            })
        }
      }
    }
  }
  
  @Extend(Button)
  function buttonCommonStyle() {
    .width(200)
    .height(50)
    .backgroundColor('#6366F1')
    .fontColor('#FFFFFF')
    .fontSize(14)
    .margin({ left: 20, bottom: 5 })
  }
  ```
