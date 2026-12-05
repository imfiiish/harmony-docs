---
title: "@ohos.app.ability.FenceExtensionAbility (FenceExtensionAbility)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-fenceextensionability
fileName: js-apis-app-ability-fenceextensionability
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Location Kit（位置服务） > ArkTS API"
updated: "2026-11-30 07:16:49"
---
# @ohos.app.ability.FenceExtensionAbility (FenceExtensionAbility)

FenceExtensionAbility为开发者提供的地理围栏相关的能力，继承自ExtensionAbility。

本模块首批接口从API version 14开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

本模块接口仅可在Stage模型下使用。

#### 导入模块

```
import { FenceExtensionAbility } from '@kit.LocationKit';
```

#### 约束限制

为保障系统安全性和稳定性，防止FenceExtensionAbility滥用系统资源，系统对其能力进行管控，不支持部分模块的引用，详情请参考[附录](#附录)。

#### FenceExtensionAbility

为开发者提供地理围栏相关的能力，继承自ExtensionAbility。

#### 属性

**系统能力**：SystemCapability.Location.Location.Geofence

**模型约束**：此接口仅可在Stage模型下使用。

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| context | [FenceExtensionContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-fenceextensioncontext) | 否 | 否 | 围栏服务上下文。 |

#### onFenceStatusChange

onFenceStatusChange(transition: geoLocationManager.GeofenceTransition, additions: Record<string, string>): void

接收系统通知的地理围栏事件，根据围栏事件类型和数据进行相应处理。

**系统能力**：SystemCapability.Location.Location.Geofence

**模型约束**：此接口仅可在Stage模型下使用。

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| transition | [geoLocationManager.GeofenceTransition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-geolocationmanager#geofencetransition12) | 是 | 地理围栏事件信息；包含地理围栏ID和具体的地理围栏事件。 |
| additions | Record<string, string> | 是 | 附加信息 |

**示例：**

```
import { FenceExtensionAbility, geoLocationManager } from '@kit.LocationKit';
import { notificationManager } from '@kit.NotificationKit';
import { Want, wantAgent } from '@kit.AbilityKit';

export class MyFenceExtensionAbility extends FenceExtensionAbility {
  onFenceStatusChange(transition: geoLocationManager.GeofenceTransition, additions: Record<string, string>): void {
    // 接受围栏状态变化事件，处理业务逻辑
    console.info(`on geofence transition,id:${transition.geofenceId},event:${transition.transitionEvent},additions:${JSON.stringify(additions)}`);

    // 可以发送围栏业务通知
    let wantAgentInfo: wantAgent.WantAgentInfo = {
      wants: [
        {
          bundleName: 'com.example.myapplication',
          abilityName: 'EntryAbility',
          parameters:
          {
            'geofenceId': transition?.geofenceId,
            'transitionEvent': transition?.transitionEvent,
          }
        } as Want
      ],
      actionType: wantAgent.OperationType.START_ABILITY,
      requestCode: 100
    };
    wantAgent.getWantAgent(wantAgentInfo).then((wantAgentMy) => {
      let notificationRequest: notificationManager.NotificationRequest = {
        id: 1,
        content: {
          notificationContentType: notificationManager.ContentType.NOTIFICATION_CONTENT_BASIC_TEXT,
          normal: {
            title: `围栏通知`,
            text: `on geofence transition,id:${transition.geofenceId},event:${transition.transitionEvent},additions:${JSON.stringify(additions)}`,
          }
        },
        notificationSlotType: notificationManager.SlotType.SOCIAL_COMMUNICATION,
        wantAgent: wantAgentMy
      };
      notificationManager.publish(notificationRequest);
    });
  }
}
```

#### onDestroy

onDestroy(): void

接收FenceExtensionAbility的销毁事件并处理，会在FenceExtensionAbility销毁前回调。

**系统能力**：SystemCapability.Location.Location.Geofence

**模型约束**：此接口仅可在Stage模型下使用。

**示例：**

```
import { FenceExtensionAbility } from '@kit.LocationKit';

class MyFenceExtensionAbility extends FenceExtensionAbility {
  onDestroy(): void {
    // 处理ability销毁事件
    console.info(`on ability destroy`);
  }
}
```

#### 附录

FenceExtensionAbility不支持以下模块的引用。

| Kit | 模块 |
| --- | --- |
| Ability Kit | [@ohos.ability.featureAbility (FeatureAbility模块)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-ability-featureability) |
| Ability Kit | [@ohos.ability.particleAbility (ParticleAbility模块)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-ability-particleability) |
| Ability Kit | [@ohos.bundle.launcherBundleManager (launcherBundleManager模块)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-launcherbundlemanager) |
| Ability Kit | [@ohos.continuation.continuationManager (流转/协同管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-continuation-continuationmanager) |
| Ability Kit | [UIAbilityContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) |
| AppGallery Kit | [privacyManager（隐私管理服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-privacymanager) |
| ArkUI | [@ohos.window (窗口)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-window) |
| Audio Kit | [@ohos.multimedia.audio (音频管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-audio) |
| AVSession Kit | [@ohos.multimedia.avsession (媒体会话管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-avsession) |
| Background Tasks Kit | [@ohos.resourceschedule.backgroundTaskManager (后台任务管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-resourceschedule-backgroundtaskmanager) |
| Background Tasks Kit | [@ohos.reminderAgent (后台代理提醒)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-reminderagent) |
| Background Tasks Kit | [@ohos.reminderAgentManager (后台代理提醒)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-reminderagentmanager) |
| Basic Services Kit | [@ohos.account.appAccount (应用账号管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-appaccount) |
| Basic Services Kit | [@ohos.account.distributedAccount (分布式账号管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-distributed-account) |
| Basic Services Kit | [@ohos.account.osAccount (系统账号管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-osaccount) |
| Basic Services Kit | [@ohos.deviceInfo (设备信息)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-device-info) |
| Basic Services Kit | [@ohos.request (上传下载)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-request) |
| Basic Services Kit | [@ohos.wallpaper (壁纸)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-wallpaper) |
| Camera Kit | [@ohos.multimedia.camera (相机管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-camera) |
| Contacts Kit | [@ohos.connectedTag (有源标签)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-connectedtag) |
| Contacts Kit | [@ohos.contact (联系人)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-contact) |
| Connectivity Kit | [@ohos.nfc.cardEmulation (标准NFC-cardEmulation)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cardemulation) |
| Connectivity Kit | [@ohos.nfc.controller (标准NFC)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-nfccontroller) |
| Connectivity Kit | [@ohos.nfc.tag (标准NFC-Tag)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-nfctag) |
| Connectivity Kit | [nfctech (标准NFC-Tag Nfc 技术)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-nfctech) |
| Connectivity Kit | [tagSession (标准NFC-Tag TagSession)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-tagsession) |
| Form Kit | [@ohos.application.formError (formError)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-application-formerror) |
| MDM Kit | [@ohos.enterprise.adminManager（admin权限管理）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-enterprise-adminmanager) |
| Media Kit | [@ohos.multimedia.media (媒体服务)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-media) |
| Performance Analysis Kit | [@ohos.hidebug (Debug调试)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-hidebug) |
| Sensor Service Kit | [@ohos.vibrator (振动)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-vibrator) |
| Telephony Kit | [@ohos.telephony.call (拨打电话)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-call) |
| Telephony Kit | [@ohos.telephony.data (蜂窝数据)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-telephony-data) |
| Telephony Kit | [@ohos.telephony.observer (observer)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-observer) |
| Telephony Kit | [@ohos.telephony.radio (网络搜索)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-radio) |
| Telephony Kit | [@ohos.telephony.sim (SIM卡管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-sim) |
| Telephony Kit | [@ohos.telephony.sms (短信服务)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-sms) |
| User Authentication Kit | [@ohos.userIAM.userAuth (用户认证)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth) |
