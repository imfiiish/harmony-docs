---
title: "Wearable App Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-smartwatch
fileName: bpta-smartwatch
lang: en
section: "Best practices > Multi-device development > Multi-Device Experience Optimization > Wearables"
updated: "2026-11-23 13:52:01"
---
# Wearable App Development

A wearable is a wrist-worn device that provides communication capabilities and data interaction with mobile devices. It includes both adult smartwatches and children's smartwatches. Wearables have the following key characteristics:

- Small watch display available in two form factors: circular and square. Circular displays provide a circular display area, while square displays provide a rounded-rectangle display area.
- Convenient to view because they are worn on the wrist.
- Small battery capacity, typically less than 1000 mAh.
- Support for a richer set of sensors.

Currently, the main wearable products include WATCH 5, WATCH Ultimate 2, and the HUAWEI WATCH KIDS X series.

| Product Name | Illustration |
| --- | --- |
| WATCH 5 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/C8M_ZryaT5etjFFMGviulw/en-us_image_0000002795564326.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1F0202DAA28F77C4EEFE80267CA754FAA0E2A695834636A33013A331C790ABE) |
| WATCH Ultimate 2 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/6ytu5Z7KRAuWW-onvuupsA/en-us_image_0000002795564322.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C68AC917808114184500C0742D52815A4AA0132A52E9BDFCE3825BF942A602A) |
| HUAWEI WATCH KIDS X series | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/H082txLMQJOp6wmknpXCow/en-us_image_0000002824004347.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=3733271080C1B52DE56911D0C70B4C8D8F52C11BC8E09740FCB5214138820E53) |

- This guide focuses on development guidance for improving user experience of wearable apps. For general guidance on the fundamental capabilities for developing apps across multiple device types, see One-Time Development for Multi-Device Deployment.
- In addition to the general requirements for wearable apps, children's smartwatch apps are subject to additional review requirements and submission materials during app release. Before development, refer to Child Smartwatch App Release Precautions.

#### Hardware Specifications

#### Display Specifications

Wearables do not support screen rotation. The screen rotation angle is fixed at 0°, and the default screen orientation is portrait. The following table uses WATCH 5 and HUAWEI WATCH KIDS X1 Pro as examples to show their display specifications.

| Product Name | Display Specifications (Width × Height) | Illustration |
| --- | --- | --- |
| WATCH 5 | Resolution (vp, rounded down): 233 × 233 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/r6TpNf4TTqumbOL8YgPCOA/en-us_image_0000002823964385.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5770ED9702F10AC0D90894558A9D5683400219F10920F69B03E6E9C1C883C55) |
| Resolution (px): 466 × 466 |  |  |
| HUAWEI WATCH KIDS X1 Pro | Resolution (vp, rounded down): 240 × 204 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/5r0zKGfTTLOFKUaPaTij8Q/en-us_image_0000002823964367.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6350D7989CA172B9E4BD3F58553B613EDF39EF27C78651CB47A2174F147B1C0) |
| Resolution (px): 480 × 408 |  |  |

For other wearable products, you can obtain the display resolution (in pixels) by calling [getDefaultDisplaySync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetdefaultdisplaysync9) in the [display](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display) module, and then convert it to vp using [px2vp()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#px2vp12).

#### Camera Hardware Information

Some wearable products (such as HUAWEI WATCH KIDS X series) are equipped with both front and rear cameras. When developing camera-related features, pay attention to the camera mounting angle and the preview stream rotation angle. For details, see [Camera Lens Installation Angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term#camera-lens-installation-angle) and [Preview Rotation Angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term#preview-rotation-angle). The camera parameters are listed in the following tables.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Screen rotation (rotation) | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |
| Front camera illustration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/Xuh5Tt_KTr68IsWEOvh1IA/en-us_image_0000002795564312.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C34C0342C8F01E493CFD1B867DA388CE9F5F259C8A22154DB99F2144F9891B4) | Not supported | Not supported | Not supported |
| Front camera lens angle | 0° | Not supported | Not supported | Not supported |
| Preview stream rotation angle of the front camera | 0° | Not supported | Not supported | Not supported |

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Screen rotation (rotation) | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |
| Rear camera illustration | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/R2kk2rqtRZmIsAf-a3tgBg/en-us_image_0000002795404400.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=90124958C3F6D20AA716880FDE01EADE5288B61EB3634D4C0185D50CB8C19C5A) | Not supported | Not supported | Not supported |
| Rear camera lens angle | 0° | Not supported | Not supported | Not supported |
| Preview stream rotation angle of the rear camera | 0° | Not supported | Not supported | Not supported |

#### Innovations and User Experience Enhancements

#### Rotating Crown Interaction

The crown (upper button) on a wearable supports both press and rotation interactions. Rotating the crown provides real-time interaction feedback. The system handles crown rotation events through the [onDigitalCrown()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-crown#ondigitalcrown) callback and provides built-in crown interaction support for commonly used components.

Key features:

- Event handling: Rotating the crown triggers the onDigitalCrown() callback in real time.
  ```
  Text(this.count.toString())
    // ...
    .onDigitalCrown((event: CrownEvent) => {
      event.stopPropagation();
      this.count += event.degree;
    })
  ```
- System integration: Components such as scrollable components automatically respond to the crown rotation direction.

The following components support crown interaction by default:

- Scrollable components: Slider, Scroll, ArcSwiper, and Refresh
- Collection components: List, Grid, WaterFlow, and ArcList
- Date and time components: DatePicker and TimePicker
- Text selection component: TextPicker

You can customize crown event handling through the provided APIs to deliver richer interaction experiences. For details about developing crown interactions on wearables, see [Crown Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-crown).

- The crown feature depends on hardware support. Make sure that the target wearable is equipped with a crown. Otherwise, crown interaction events are not generated.
- For wearables that do not support a crown, avoid designing core interactions that depend on crown rotation. Instead, use touch interactions, such as tapping, swiping, or standard list operations.

#### Smart Gestures

Smart gestures are a unique interaction method available on wearables in addition to touchscreen, crown, and button interactions. In situations where one-handed operation is required, users can control the wearable and switch selections by tapping their fingers or sliding their knuckles.

- Make sure that the target wearable supports smart gestures. You can check whether the smart gestures option is available under Settings > Hand gestures. If the wearable does not support smart gestures, gesture events are not generated.
- To use smart gestures, ensure that the feature is enabled on the wearable.

**Interaction scenarios**

- Time-sensitive controls that require immediate user action, such as answering phone calls or dismissing alarms.
- Convenient control for frequently used features, such as switching to the next track in the media control center.
- Scenarios where two-handed touch interaction is inconvenient, such as remote photography.

**Gesture types**

- Pinch to confirm: Quickly touch the thumb and index finger together twice to confirm the operation associated with the current focus. This gesture is commonly used to confirm buttons or pause and resume music playback.

How it works: After the system recognizes the gesture, it triggers the component's [onKeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key#onkeyevent) event with **KeyCode.KEYCODE_ENTER** as the key code and **KeyType.Down** as the event type. The app can perform the corresponding action when these conditions are met, such as pausing music.

Sample code:

```
.onKeyEvent((event: KeyEvent) => {
  if (event.keyCode === KeyCode.KEYCODE_ENTER && event.type === KeyType.Down) {
    // Trigger the pinching gesture
    this.oneButton1Color = '#ffe3ba51';
    this.oneButton1Text = 'Confirm';
  }
})
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/YYHAiVhQQDOFQvv6J81TaA/en-us_image_0000002824004373.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A5FEE9107F90299591CB9D0ED6ACB5D38FE4C64A3E207DDC6C4D0CAF87FD775)

- Swipe to switch focus: Quickly slide your thumb from the second joint of the index finger toward the fingertip twice to switch the current focus and prepare for the next action. After switching the focus, perform a confirmation gesture to complete the operation. This gesture can be used to switch the focus to a cancel button or a next track button for scenarios such as dismissing messages or switching songs.

How it works: After the system recognizes the gesture, it triggers the [onBlur](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event#onblur) event on the component losing focus and the [onFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event#onfocus) event on the component gaining focus. The app can perform the corresponding actions when these events are triggered, such as highlighting the focused component by changing its style.

Sample code:

```
.onFocus(() => {
  this.oneButton1Color = '#ff57c853';
  this.oneButton1Text = 'Hover';
  this.oneButton2Text = 'Two';
})
.onBlur(() => {
  this.oneButton1Color = '';
  this.oneButton1Text = 'One';
})
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/MBCvlWHARIGke9UdClTR4Q/en-us_image_0000002824004349.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF741E28BFA56A9CA07D7B61B3FD18BCEB26DF84192234042C9733EE421C66D4)

Smart gesture interactions require the target component to have focus. First, call [activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#activate14) to activate the focus state for the current page.

```
this.getUIContext().getFocusController().activate(true, false);
```

After the focus state is activated, call [requestFocus()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#requestfocus12) to assign focus to the target component. Smart gesture interactions are then enabled. The following example sets the button whose ID is **btn1** to receive focus by default after the page is rendered.

```
// register a button to get focus by default.
this.getUIContext().getFocusController().requestFocus('btn1');
```

When the page is exited, set the focus activation state of the current page to **false**.

```
aboutToDisappear(): void {
  this.getUIContext().getFocusController().activate(false);
}
```

#### Power Consumption Optimization

To extend the battery life of wearables and provide users with a longer-lasting and smoother experience, follow these recommendations.

- Display optimization
  1. Enable the dark theme by default to reduce display power consumption.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/Henc1cfoRLmSliNpn4Cm7Q/en-us_image_0000002795404374.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C9EC100D7CDB18B0DC26C1DACBC1BEA8153E4B0C15771F74A316E060F228107)
  2. Keep the screen on only when necessary, such as during video playback, gaming, or navigation.
- Background app management
  1. Start critical service apps, such as alarm, calendar, email, and instant messaging (IM) apps, only when required.
  2. Except when launched by a foreground app, alarm, calendar, email, and IM apps should start only when necessary. Non-essential apps must not start automatically under any circumstances.
- Location service guidelines
  1. Allow background GPS access only for core features, such as navigation and fitness tracking.
  2. Do not access location services in the background unless the operation is initiated through user interaction.

If your app needs to keep the screen on in scenarios such as navigation or video playback, implement the feature as follows.

1. Obtain a **window** instance by calling [window.getLastWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-f#windowgetlastwindow9) in **EntryAbility**.
  ```
  onWindowStageCreate(windowStage: window.WindowStage): void {
    let windowClass: window.Window | undefined = undefined;
    window.getLastWindow(this.context, (err: BusinessError, data: window.Window) => {
      const errCode: number = err.code;
      if (errCode) {
        hilog.error(0x0000, TAG, 'Failed to obtain the top window. Cause: ' + JSON.stringify(err));
        return;
      }
      windowClass = data;
      hilog.info(0x0000, TAG, 'Succeeded in obtaining the top window. Data: ' + JSON.stringify(data));
      AppStorage.setOrCreate('windowClass', windowClass);
    });
    // ...
  }
  ```
2. Call [setWindowKeepScreenOn()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowkeepscreenon9) on the **window** instance and set **isKeepScreenOn** to **true** to keep the screen on.
  ```
  // Window object obtained from EntryAbility, which is used to ensure that the screen is steady on during navigation.
  @StorageLink('windowClass') windowClass: window.Window | undefined = undefined;
  // ...
  
  aboutToAppear(): void {
    // ...
    if (this.windowClass) {
      this.windowClass.setWindowKeepScreenOn(true, (err: BusinessError) => {
        const errCode: number = err.code;
        if (errCode) {
          hilog.error(0x0000, TAG,
            `Failed to set the screen to be always on. Cause code: ${err.code}, message: ${err.message}`);
          return;
        }
        hilog.info(0x0000, TAG, 'Succeeded in setting the screen to be always on.');
      });
    }
  }
  ```
3. To disable the keep-screen-on feature, call [setWindowKeepScreenOn()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowkeepscreenon9) again and set **isKeepScreenOn** to **false**.

#### Cross-Device Connectivity

Communication between a phone and a wearable is a core development scenario for wearable apps. [Wear Engine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api) provides standardized APIs for implementing cross-device interactions. The basic development process is as follows:

1. Call **wearEngine.getDeviceClient()** to obtain the client of the device module.
  ```
  export class ConnectUtil {
    // Peer communication device entity class object
    device?: wearEngine.Device;
    // Unique ID of the peer communication device.
    deviceRandomId?: string;
    // Used to obtain linked devices
    deviceClient?: wearEngine.DeviceClient;
    // ...
  
    constructor(context: Context) {
      if (canIUse('SystemCapability.Health.WearEngine')) {
        this.deviceClient = wearEngine.getDeviceClient(context);
        // ...
      }
    }
    // ...
  }
  ```
2. Obtain the devices that are currently connected and support the wearEngine capability set.
  ```
  // Obtains the information about the peer device connected to the peer device
  // and listens on the communication between the peer device and the peer device.
  async getConnectedDevices(): Promise<void> {
    try {
      if (canIUse('SystemCapability.Health.WearEngine')) {
        let devices: wearEngine.Device[] = await this.deviceClient?.getConnectedDevices() as wearEngine.Device[];
        this.device = devices[0];
        this.deviceRandomId = devices[0].randomId;
      }
      await this.registerMessageReceiver();
    } catch (err) {
      hilog.error(0x0000, TAG, 'getConnectedDevices is err' + JSON.stringify(err));
    }
  }
  ```
3. Obtain the client of the P2P module for interconnection and communication.
  ```
  export class ConnectUtil {
    // ...
    // Used to p2p
    p2pClient?: wearEngine.P2pClient;
    // ...
  
    constructor(context: Context) {
      if (canIUse('SystemCapability.Health.WearEngine')) {
        // ...
        this.p2pClient = wearEngine.getP2pClient(context);
      }
    }
    // ...
  }
  ```
4. Subscribe to events for messages sent from the peer app to the local app.
  ```
  // Callback Method for Listening to Peer Communication.
  private onMsgCallback: Callback<wearEngine.P2pMessage> = (data: wearEngine.P2pMessage): void => {
    // Decodes the intercepted content into a character string.
    let decoder: util.TextDecoder = util.TextDecoder.create();
    if (canIUse('SystemCapability.Health.WearEngine')) {
      let str: string = decoder.decodeToString(data.content);
      promptAction.openToast({
        message: 'message: ' + str,
        duration: 2000
      });
    }
  }
  
  // Listening to the communication between the peer end.
  async registerMessageReceiver(): Promise<void> {
    try {
      if (canIUse('SystemCapability.Health.WearEngine')) {
        await this.p2pClient?.registerMessageReceiver(this.deviceRandomId, appParam, this.onMsgCallback);
        hilog.info(0x0000, TAG, 'registerMessageReceiver is ok');
      }
    } catch (err) {
      hilog.error(0x0000, TAG, 'registerMessageReceiver is err ', JSON.stringify(err));
    }
  }
  
  // Disabling the interception of peer communication.
  async unregisterMessageReceiver(): Promise<void> {
    try {
      if (canIUse('SystemCapability.Health.WearEngine')) {
        await this.p2pClient?.unregisterMessageReceiver(this.deviceRandomId, appParam, this.onMsgCallback);
        hilog.info(0x0000, TAG, 'unregisterMessageReceiver is ok');
      }
    } catch (err) {
      hilog.error(0x0000, TAG, 'unregisterMessageReceiver is err ', JSON.stringify(err));
    }
  }
  ```
5. Send a message to the peer device.
  ```
  // Method of sending messages to the peer end
  async sendMessage(message: string): Promise<void> {
    try {
      let p2pMessage: wearEngine.P2pMessage = this.getP2pMessage(message);
      if (canIUse('SystemCapability.Health.WearEngine')) {
        let value = await this.p2pClient?.sendMessage(this.deviceRandomId, appParam, p2pMessage);
        hilog.info(0x0000, TAG, 'sendMessage value is' + JSON.stringify(value))
      }
    } catch (err) {
      hilog.error(0x0000, TAG, 'sys sendMessage is err ' + JSON.stringify(err));
    }
  }
  ```

- Some wearables may not support WearEngine. Therefore, be sure to account for device differences during development. Before calling any WearEngine APIs, use canIUse to check whether the required capability is supported. This helps ensure app stability and prevents crashes caused by compatibility issues. For details, see Multi-Device Application Development.
- To implement cross-device communication with Wear Engine, your app must obtain the required Wear Engine permission. For details, see Applying for Wear Engine Kit Integration.
- The implementation principles for communication between phone and wearable apps are the same on both sides. For detailed development guidance, see Phone-Watch Interconnection and Heart Rate Monitoring.

#### Notifications

Notifications on wearables can originate from the following sources:

- Phone app notifications: After notification permission is granted to Huawei Health, notifications from apps on the paired phone are synchronized to the wearable.
- Phone-initiated notifications: A phone app uses the Wear Engine APIs to send notifications directly to the wearable.
- Local wearable notifications: A wearable app publishes notifications locally through Notification Kit.

**Phone app notifications**

In the Huawei Health app, open the notification settings page and enable notification access for the desired phone apps. Notifications from those apps are then synchronized to the paired Huawei wearable in real time.

**Phone-initiated notifications**

A phone app can proactively send notifications to a wearable by calling [notify()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#notify) in [Wear Engine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api). The development process is as follows:

1. Obtain the **Notify** client class through [wearEngine.getNotifyClient()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#wearenginegetnotifyclient).
  ```
  // Used to notify message
  notifyClient: wearEngine.NotifyClient | undefined;
  ```
  Obtain the client of the **Notify** module using the context of the ability where the current component resides.
  ```
  try {
    this.connectUtils.notifyClient = wearEngine.getNotifyClient(this.getUIContext().getHostContext());
  } catch (err) {
    hilog.error(0x0000, TAG,
      `Failed to get notify client. Cause code: ${err.code}, message: ${err.message}`);
  }
  ```
2. Use NotifyClient.[notify()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#notify) to send template-based notifications from a phone to a wearable.
  ```
  /*
   * Method of notifying a message to watch.
   */
  notifyMessage() {
    // Configure the notification content.
    // Including the package name of the notification source, notification title, and notification content.
    let type1Notification: wearEngine.Notification = {
      type: wearEngine.NotificationType.NOTIFICATION_WITHOUT_BUTTONS,
      bundleName: 'com.example.smartwatchmapnavigation',
      title: 'smartwatchmapnavigation',
      text: 'walk navigation start',
    }
    let options: wearEngine.NotificationOptions = {
      notification: type1Notification,
      onAction: (feedback: wearEngine.NotificationFeedback) => {
        hilog.info(0x000, TAG,
          `one button notify get feedback is ${feedback.action ? feedback.action : feedback.errorCode}`);
      }
    }
  
    // Sends a notification to the watch based on notifyClient.
    // This method can be invoked only by apps on mobile phones.
    this.notifyClient!.notify(this.deviceRandomId, options).then(result => {
      hilog.info(0x000, TAG, `Succeeded in sending notification.`);
    }).catch((error: BusinessError) => {
      hilog.error(0x000, TAG, `Failed to send notification. Code is ${error.code}, message is ${error.message}`);
    })
  }
  ```

Calling NotifyClient.[notify()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wearengine_api#notify) in Wear Engine requires the Wear Engine permission. For details, see [Applying for Wear Engine Kit Integration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wearengine_apply).

**Local wearable notifications**

A wearable app can publish local notifications through the [NotificationManager module](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager).

1. Request notification authorization.
  You can determine whether the user has granted authorization based on the error code returned by **requestEnableNotification**. An error code of 1600004 indicates that the user has denied the authorization request.
  ```
  aboutToAppear() {
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    notificationManager.isNotificationEnabled().then((data: boolean) => {
      hilog.info(DOMAIN_NUMBER, TAG, "isNotificationEnabled success, data: " + JSON.stringify(data));
      if (!data) {
        notificationManager.requestEnableNotification(context).then(() => {
          hilog.info(DOMAIN_NUMBER, TAG, `[ANS] requestEnableNotification success`);
        }).catch((err: BusinessError) => {
          if (1600004 == err.code) {
            hilog.error(DOMAIN_NUMBER, TAG,
              `[ANS] requestEnableNotification refused, code is ${err.code}, message is ${err.message}`);
          } else {
            hilog.error(DOMAIN_NUMBER, TAG,
              `[ANS] requestEnableNotification failed, code is ${err.code}, message is ${err.message}`);
          }
        });
      }
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN_NUMBER, TAG, `isNotificationEnabled fail, code is ${err.code}, message is ${err.message}`);
    });
  }
  ```
2. Create a **NotificationRequest** object and publish a notification.
  ```
  Button ('Notification sending')
    .onClick(()=>{
      let notificationRequest: notificationManager.NotificationRequest = {
        id: 1,
        content: {
          // General text type notification.
          notificationContentType: notificationManager.ContentType.NOTIFICATION_CONTENT_BASIC_TEXT,
          normal: {
            title: 'test_title',
            text: 'test_text',
            additionalText: 'test_additionalText',
          }
        }
      };
      notificationManager.publish(notificationRequest, (err: BusinessError) => {
        if (err) {
          hilog.error(DOMAIN_NUMBER, TAG, `Failed to publish notification. Code is ${err.code}, message is ${err.message}`);
          return;
        }
        hilog.info(DOMAIN_NUMBER, TAG, 'Succeeded in publishing notification.');
      });
    })
  ```

As capability support varies across devices, use [canIUse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-syscap#caniuse) to check whether the required capability is supported before calling the corresponding APIs. This helps ensure app stability and prevents crashes caused by compatibility issues. For details, see [Multi-Device Application Development](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-function#多设备应用开发).

#### Minor Mode Adaptation

Apps for children's smartwatches are designed for child users. Apps in categories such as early education, content consumption, social interaction, audio and video, and games should carefully evaluate the requirements for protecting minors. If your app needs to adjust its content, feature entry points, or usage duration based on the system's minor mode, adapt your app to support this capability.

For APIs related to minor mode, see the [minorsProtection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection) capability in [Account Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-kit-guide). Depending on your app scenario, you can obtain the minor mode status, retrieve the user's age group, or guide users to enable minor mode.

#### Device Adaptation FAQs

#### Project Debugging

**How Do I Debug an App on a Wearable?**

Problem: After obtaining a wearable, you may not know how to deploy and debug your app on the device.

Solution: Wearables support Wi-Fi wireless debugging with automatic signing. Follow these recommendations when debugging:

1. Debugging mode: Use Wi-Fi wireless debugging (automatic signing supported). For details, see Running Your App on a Local Real Device In Wireless Mode.
2. Connection stability: The Wi-Fi debugging connection is disconnected when the wearable screen turns off. To maintain a stable debugging session, increase the screen timeout in settings.
3. Device authorization: During the first debugging session, the wearable displays a prompt asking you to trust the device. Tap trust to allow the IDE to connect.

#### Project Configuration

**How Do I Configure a Wearable App Project?**

Problem: You may not know which project configurations are required for wearables or how the project configuration differs between adult smartwatches and children's smartwatches.

Solution: To develop an app for a wearable, set **deviceTypes** to **wearable** in the **module** section of the **module.json5** file. If your project currently targets lightweight smartwatches and you want to migrate it to support adult smartwatches, see [FA Project Migration](#section14111733132515).

For adult smartwatch apps, no additional configuration is required after completing the preceding steps. For children's smartwatch apps, you must also configure the distribution policy for children's smartwatches. In addition, ensure that DevEco Studio 6.1.0 Release or later is installed. Perform the following steps:

1. Create distributionFilter_config.json in the resources/base/profile directory. Configure the square display and screen size in the file as follows:
  ```
  {
    "distributionFilter": {
      "screenShape": {
        "policy": "include",
        "value": [
          "rect"
        ]
      },
      "screenWindow": {
        "policy": "include",
        "value": [
          "480*408"
        ]
      }
    }
  }
  ```
2. Associate the distribution policy file with module.json5 and declare the device characteristics for children's smartwatches. The following snippet shows the required configuration. Merge it into the module section according to your project structure.
  ```
  {
    "module": {
      "deviceTypes": [
        "wearable"
      ],
      "metadata": [
        {
          "name": "string",
          "value": "string",
          "resource": "$profile:distributionFilter_config"
        }
      ],
      "requiredDeviceFeatures": {
        "wearable": [
          "child"
        ]
      }
    }
  }
  ```
3. For child smartwatch app projects, the API version must be API 23 or later. To meet this requirement, modify the relevant fields in the project-level build-profile.json5 file as follows:
  ```
  {
    "targetSdkVersion": "6.1.0(23)",
    "compatibleSdkVersion": "6.1.0(23)"
  }
  ```

#### Package Management Policy

**For app projects developed using the layered architecture based on the "One-Time Development for Multi-Device Deployment" paradigm, how should HAP packages for wearables and other device types be managed?**

Problem: You may not know how to manage HAP packages when your app uses the "One-Time Development for Multi-Device Deployment" paradigm to manage phone and wearable apps within a single project.

Solution: Since apps on wearables often differ significantly from those on other devices in terms of UI design and functionality, it is recommended that separate HAP packages be used for precise adaptation.

- Separate HAP packages for precise adaptation: Since wearables and other device types differ significantly in UI design and functionality, create separate HAP packages to build modular components for phones/tablets and wearables, enabling device-specific UX design, resource optimization, and customized user experiences.
- For child smartwatch apps, the same app cannot currently be precisely distributed to both adult smartwatches and child smartwatches. Use separate projects or separate HAP packages for development and release.

For details, see the content related to the product customization layer in [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### App Release

**Watch app release precautions**

Problem: You may have questions about releasing a watch app that targets wearables and lite wearables.

1. When releasing a watch app, the system supports only Watch as the device type, without distinguishing between wearables and lite ones.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/GjU1YjD1RV-OfjV_2L44OA/en-us_image_0000002823964389.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEDEA92C4B22D2814FE5FC9213FA261D3873C4888C4AE5A25E3BBD5AF5946621)
2. If an app supports both wearables and lite ones, it is unclear whether their corresponding release packages are required for the app release.

Solution:

1. Click OK. On the release page, select the target device type.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/phnHR6CXTrWrIb1gRuHwWA/en-us_image_0000002795564316.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=19EB0ECB74E8BEB296143037EA077F94294493F47137D0BD590F34476D04E6D7)
2. Wearables support both ArkTS and JS, whereas lite wearables support only JS. If your app release package supports both wearables and lite wearables, you do not need to distinguish between release packages. If your app release package supports only one type of wearable device, you must create separate App IDs for wearables and lite wearables and upload the corresponding release packages.
3. For details about how to create an app, see Creating a HarmonyOS App.

In addition to the preceding procedure, child smartwatch apps are subject to additional review requirements and submission materials. For details, see [Child Smartwatch App Release Precautions](#section46521457810).

#### Functionality Development

**The app works properly on one wearable but crashes or a feature does not respond on another wearable.**

Problem: You may find that your app works properly on one wearable but crashes, exits unexpectedly, or a feature does not respond on another wearable.

Possible cause: Different wearables vary in hardware configurations and supported system capabilities. Your app may not be fully adapted to these device differences.

Solution:

1. Check capabilities before calling APIs. Before calling a related API, use the canIUse API to check whether the required capability is available, ensuring app stability. For details, see Multi-Device Application Development.
2. Verify hardware support. If a feature does not respond, check whether the device supports the required hardware capability. For example, if rotary crown events are not received, first verify that the wearable is equipped with a rotary crown.

**Synchronous or asynchronous APIs do not work properly after migrating an FA project.**

Problem: You may find that synchronous or asynchronous APIs no longer work properly after migrating your project.

Solution: Update the API invocation pattern. For example, for the [huks.generateKeyItem()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksgeneratekeyitem9) API, change the original implementation:

```
huks.generateKeyItem(alias, options, callback);
```

to:

```
try {
  const data = await huks.generateKeyItem(alias, options);
  // Result of successful processing.
} catch (error) {
  // Capture and handle exceptions.
}
```

**Communication with the phone stops working after migrating an FA project.**

Problem: You may find that communication between the wearable app and the phone no longer works after migrating your FA project.

Possible cause: The app uses fingerprint information to authenticate inter-app communication. After migration, the app ID changes. If the fingerprint in the configuration file is not updated, communication fails.

Solution: Run the **"hdc shell bm dump –n YourBundleName | grep appIdentifier"** command to obtain the app ID of the wearable app, and update the **fingerprint** value in the configuration files of both the wearable app and the phone app.

#### Child Smartwatch App Release Precautions

Child smartwatch apps are subject to additional review requirements and submission material requirements during release.

The general release configuration and process are described in [Releasing a HarmonyOS App](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-0000002271695230). In addition to meeting the release requirements for wearable apps, child smartwatch apps must also meet the following additional requirements:

1. Complete the child smartwatch app onboarding access application before development.
2. Complete a self-check against the child smartwatch app release criteria after app development is complete.
3. Submit the self-check acknowledgment for the [Third-Party App Rules for HUAWEI WATCH KIDS](https://developer.huawei.com/consumer/cn/blog/topic/03221419654967032).

The following sections describe these requirements in detail.

1. Apply for child smartwatch app onboarding approval.
  Before developing a child smartwatch app, send an email with the subject **Huawei Child Smartwatch App Onboarding Application** to *developer@huawei.com*. Include the following information in the email. If you have already contacted a Huawei representative, you can submit the required information directly to the representative, who will configure the app trustlist. Huawei representatives include Business Development (BD) and Solution Architect (SA) contacts.
  |  |  |
  | --- | --- |
  | *App name* | *xxx* |
  | *Bundle name* | *xxx.xxx.xxx* |
  | *App version* | *xxx* |
  | *App ID* | *xxx (For details about how to create an app ID, see [Creating an App ID for a HarmonyOS App](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506#section16423184171915).)* |
  | *Target wearable* | *Child smartwatches only; or adult smartwatches and child smartwatches.* |
  | *Is the app name the same as that of the adult smartwatch app?* | *Yes/No* *(If the app name is the same, the package name must be different.)* |
  | *Is the app name the same as that of apps on phones, tablets, PCs, or other device types?* | *Yes/No* *(If the app name is the same, the package name must be different.)* |
  | *Developer name* | *xxx* |
  | *Additional information (required)* | *Include an app introduction, the percentage of free content, a description of app features, and any other relevant information. The format is not restricted.* |
  The application result will be provided within 10 working days.
2. Development Preparation
  After your application is approved, evaluate and develop your app in accordance with the *[Third-Party App Rules for HUAWEI WATCH KIDS](https://developer.huawei.com/consumer/cn/blog/topic/03221419654967032)*. After development is complete, send the self-check acknowledgment for the rules to *developer@huawei.com*.
3. Submit your app.
  After the child smartwatch app is developed, select smartwatch as the device type when submitting the app. Child smartwatch apps are submitted under the smartwatch category. For the general release configuration and submission process, see [Releasing a HarmonyOS App](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-0000002271695230). During submission, ignore the following dialog box and click **Confirm** or close the dialog box to continue.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/TJrU4oAjSpaRPGjuQXdwSA/en-us_image_0000002795564334.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FA770ED3825DA183305B73B61E85A47BA569FE102CBBB03AFB2E352679233A9)
4. Select app categories and tags.
  **Category**: Select the appropriate category based on your app's characteristics (for example, **Music**, **Entertainment**, or **Kids**). Selecting the **Apps**/**Kids** category is optional.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/OIKPW4TZSheeHrNN8pFO_A/en-us_image_0000002824004359.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=831FA6E043F0F2B0D3B7B7AED80710E688BFACD16EABDAFC5BB463D4C3CAED2D)
  **App tags**: Select at least one tag as the primary app tag based on your app's characteristics. You can optionally select one or more additional tags. Selecting the **Kids** tag is optional.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/glhcMmW5RVKA7Uoh3foGAQ/en-us_image_0000002824004353.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=950ABBB1C709FD99E80143E1D34A19CF72868F091971D0B51EB992D1A080D417)

#### FA Project Migration

Wearables are compatible with the FA model. This section describes how to migrate a [lite wearable](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-lite-wearable-guide) project developed with JS to wearables, enabling the app to continue working after migration and adapt to the new device type.

Using a [lite wearable app](https://gitcode.com/HarmonyOS_Samples/BestPracticeSnippets/blob/master/LiteWearable/README.en.md) as an example, the following steps describe how to migrate a JS-based project to wearables:

1. Create a project in DevEco Studio.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/drcHtsoNS220KvFPO2TQ_g/en-us_image_0000002795404394.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2740E012377537CF6D0F16E319F52AE67E0A3BF65E7391EB299DBCBD7B4CF1E)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/JHDaRI2kTSWgL32V5MNu0Q/en-us_image_0000002823964373.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C35130889A0D7088B16C89E58CF366B1E5D658A91969B066FE3634ACF6F7BEB)
  Right-click the **Project** directory and choose **New** > **Module** from the shortcut menu to create a module.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/lf-vyYgKR5aiTBa4rYl-Ow/en-us_image_0000002824004351.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=23628E6BF67CF09301BD0788F276DE80EFEDBB3FB3F0E95178BD5284B7DB9B61)
  Select **Empty Ability** and click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/YiZvRWDEQhCwi7W6jkCBOg/en-us_image_0000002795404382.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEAF910E4006FE43DD98073AC277C05F9259461E8FEBE93E14C7E10A44EBA476)
  Retain the default settings and click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/nw_TiQhCT8OoGUY2VpKGiQ/en-us_image_0000002824004365.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=C27496CB5A17782A08B2B9051CF708C488582F6A5BBC1D766114ED6803F2C261)
  To make the project compatible with wearables, you need to change **Ability name** to **HiWearMainAbility**. Click **Finish**. The module compatible with wearables has been created.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/t0pd4zskRMSt2FiUcSucoQ/en-us_image_0000002795404386.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=88FF15DF20A5F76296A06972CD6FB769C4E1BBDAE22D25D22BEFD7730FF586A5)
  Delete the **entry** module created by default. The basic framework for porting a lite wearable project has been created.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/VpWMRd2uT1W8_-F_jhPWPw/en-us_image_0000002795564318.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3611178023FE211133F80DD8D5E800DF18EE2C5E688E88869161D8B76BDC07B)
2. Move the code files and resource files in the **/entry/src/main/js** directory of the original lite wearable project to the corresponding directories in the new project.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/bKUS9B6RTq-Y6NyBQWC6-g/en-us_image_0000002795564314.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=638D6577660FE5A675D4C77025A7109CE12300DE28F3ED464E95FD9E4F9E2683)
3. Modify the configuration files required for adapting to wearables.
  After migrating the files, modify **config.json**. Modify the reference of resource files. If there are new page files in the **pages** directory, add them to the **config.json** file. Change the value of **designWidth** to **466**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/O55FMb9qTq2NuWeLuLu0EA/en-us_image_0000002795564336.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDDD409F09F12ABB442D3728B6650DCAA17FE6788937DDCA576AA40C5983106D)
  Add the required permissions to the **config.json** file. If the vibration function is used in the original project, add the vibration permission.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/UI0cTZzJSc-RoeqdWaR6WA/en-us_image_0000002795564328.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0C948E4155F59B3628A1D54038680D81966DE748FE10CA725D85E8D80265476)
4. Adapt the code. The synchronization/asynchronization mechanism of lite wearables is different from that of wearables. Therefore, you need to modify related APIs during the migration. The following uses the Huks API as an example to describe the modification.
  ```
  huks.generateKeyItem(alias, options, callback);
  ```
  The callback is executed synchronously on a lite wearable, but asynchronously on a wearable. Therefore, you need to add **await** to the code to ensure that the code is executed synchronously on wearables:
  ```
  try {
    const data = await huks.generateKeyItem(alias, options);
    // Result of successful processing.
  } catch (error) {
    // Capture and handle exceptions.
  }
  ```
