---
title: "Template-based Notifications on Wearables"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/device_notification
fileName: device_notification
lang: en
section: "Guides and API references > Guides > System > Hardware > Wear Engine Kit > Phone-Side App Development > App Development"
updated: "2026-12-02 11:53:30"
---
# Template-based Notifications on Wearables

The phone-side app sends notifications to the wearable, which displays them using predefined templates. The wearable can vibrate or ring upon receiving the notification, following its system settings. After the operation succeeds, the wearable displays the notification UI as shown below.

This API does not require user authorization, but make sure that you have applied for the message notification permission for your app by referring to [Applying for Integrating Wear Engine Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wearengine_apply). Otherwise, the API call will fail.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/A4o8ANosTfy0F-9QG08j0Q/en-us_image_0000002828549827.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=14BA0C984D27F32C02857882FC871258061394DAF961CF94668EA744C55AB058)

- Template-based notifications can be displayed even if you do not have a corresponding app installed on the wearable.
- Ensure that the wearable is connected to the HUAWEI Health app. Users can query the connection status on the **Devices** screen in the HUAWEI Health app. You can determine whether the wearable is connected by calling [getConnectedDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#getconnecteddevices). If the target device is not included in the returned device list, prompt the user to reconnect it.
- The wearable vibrates or rings when the following conditions are met:
  1. Vibration or ringing is enabled on the wearable.
  2. The wearable is being worn.
  3. Do Not Disturb is disabled on the wearable.
- Notifications will pop up automatically on the wearable when the following conditions are met:
  1. The wearable is being worn.
  2. Do Not Disturb is disabled on the wearable.

#### Sending Notifications to the Wearable

To call this API, you need to apply for the message notification permission on HUAWEI Developers. For details, please refer to [Applying for Integrating Wear Engine Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wearengine_apply).

1. Obtain the list of connected wearables by referring to [Querying Connected Wearables](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/query_connected_devices).
2. Select the wearable to communicate with from the list of connected wearables by referring to [Selecting a Target Device](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/we-device-selection).
3. Call the [getNotifyClient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#wearenginegetnotifyclient) method of [wearEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api) to obtain the [NotifyClient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#notifyclient) object.
4. Define the [NotificationOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#notificationoptions) configuration class.
5. Call the [notify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#notify) method to push notifications from the phone-side app to the wearable.
  ```
  // Step 3: Obtain the NotifyClient object.
  let notifyClient: wearEngine.NotifyClient = wearEngine.getNotifyClient(this.getUIContext().getHostContext());
  
  // Step 4: Construct the NotificationOptions object.
  let button1: wearEngine.NotificationButton = {
    buttonId: wearEngine.ButtonId.FIRST_BUTTON,
    // The maximum length for the button content is 12 bytes.
    content: 'button_1'
  }
  let type1Notification: wearEngine.Notification = {
    type: wearEngine.NotificationType.NOTIFICATION_WITH_ONE_BUTTON,
    // The maximum length for the bundle name and title is 28 bytes.
    bundleName: 'bundleName',
    title: 'title',
    // The maximum length for the message content is 400 bytes.
    text: 'text',
    buttons: [button1]
  }
  let options: wearEngine.NotificationOptions = {
    notification: type1Notification,
    onAction: (feedback: wearEngine.NotificationFeedback) => {
      console.info(`one button notify get feedback is ${feedback.action ? feedback.action : feedback.errorCode}`);
    }
  }
  
  // Step 5: Send a template-based notification to the wearable.
  notifyClient.notify(targetDevice.randomId, options).then(result => {
    console.info(`Succeeded in sending notification.`);
  }).catch((error: BusinessError) => {
    console.error(`Failed to send notification. Code is ${error.code}, message is ${error.message}`);
  })
  ```
