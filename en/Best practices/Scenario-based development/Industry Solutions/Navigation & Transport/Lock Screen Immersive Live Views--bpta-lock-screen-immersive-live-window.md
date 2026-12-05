---
title: "Lock Screen Immersive Live Views"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-lock-screen-immersive-live-window
fileName: bpta-lock-screen-immersive-live-window
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Navigation & Transport"
updated: "2026-11-23 13:52:26"
---
# Lock Screen Immersive Live Views

#### Overview

In application development, the ability to show real-time information for users is crucial for enhancing user experience. As an efficient interaction component, live views can help users focus on ongoing tasks and quickly view and process these tasks, featuring a specific period, timeliness, and updates. Lock screen immersive live views provide users with real-time access to essential application activity details directly on the lock screen, eliminating the need to unlock their device and enter the application. These live views are especially suitable for scenarios with high real-time requirements, where users need to stay updated on the current status. Examples include dynamically displaying vehicle locations in the ride-hailing scenario, updating the food delivery progress in the instant delivery scenario, and showing electronic boarding passes in the flight scenario. [Live View Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/live-view-kit-guide) helps you quickly integrate the live view function and easily achieve an immersive display effect on the lock screen.

**Figure 1**Displaying real-time information for users

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/f3tR4tMQQgSXuUqqDKV1Lg/en-us_image_0000002795565312.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B39B221126FE93094895FAF4CA6FB6B02BDC29EA83E19CABDEA614700B18A1B2)

After exiting the main page of navigation, a user can swipe down the notification panel or tap the live view capsule to quickly obtain the latest navigation information. After entering the lock screen state, the user device can display navigation information in an immersive manner on the lock screen. This design ensures continuous visibility of core service flows while allowing users to stay updated with minimal effort.

The following uses the development practice of lock screen immersive live views for lane-level navigation as an example to describe the implementation principles, development process, and FAQs during the development of lock screen immersive live views.

#### Preparations

**Figure 2** Tapping a live view on the lock screen to display a lock screen immersive live view

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/Sq0Gt6ThQM6oMEu61BUcEg/en-us_image_0000002824005347.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F5EBF1061DFDE7BE77C8248467226C6451D0859927F486257C85D061BD8394F)

The creation of a lock screen immersive live view depends on the live view function. Users have to tap a live view to expand an entire lock screen immersive live view widget. Therefore, to create a lock screen immersive live view, you need to apply for both the live view permission and lock screen immersive live view permission for your application. For details, please refer to [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-preparations) in the Live View Kit documentation.

#### Experiencing a Lock Screen Immersive Live View

The core function of lock screen immersive live views is to display key information and dynamic data in real time. The efficient real-time update mechanism ensures that the UI content is instantly synchronized with the latest status, allowing users to obtain the latest information at any time. This function not only helps users efficiently grasp important information, but also enhances the credibility and user experience of your application. In typical application scenarios, lane-level navigation can update the lane and navigation information of vehicles in real time, and a music application can update songs and song covers to provide details about the currently playing song.

**Figure 3** Lock screen immersive live view for lane-level navigation

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/_H387-WbTYuSvAFBxJ8xFw/en-us_image_0000002824005345.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC80CEA7199EA87A49969EA3B7B5A55DCC3FD394ECA0B82F0D49D1E32DA3EAE4)

Due to the unique nature of the lock screen status, lock screen immersive live views are usually updated passively. Therefore, a proper update policy is required. In lane-level navigation, for example, the lane information should be updated when the lane of a user's vehicle changes, and the navigation information should be updated periodically to keep the content up-to-date. In this way, users can stay informed while focusing on important details with minimized distractions.

#### Implementation Principles

**Figure 4** Architecture of lock screen immersive live views

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/rE8FXHJaSG2ARtnBLVYPIw/en-us_image_0000002795405372.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFA936823BB63217E576E0165B34A21B27B07574EB839E69DE8CE857B08ED580)

The creation and update of lock screen immersive live views depend on [Live View Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/live-view-kit-guide). The process is as follows:

1. Live view creation: The application main process creates a live view by calling Live View Kit.
2. Association between the live view and a lock screen immersive live view: During live view creation, pass the name of LiveViewLockScreenExtensionAbility in parameters to associate the live view with a lock screen immersive live view. This step needs to be implemented by calling the liveViewManager module in Live View Kit. For details, please refer to App Development.
3. Data receiving: The application main process receives data from the data source through a background continuous task.
4. The application main process publishes a common event for data passing.
5. Lock screen immersive live view update:
  1. The lock screen immersive live view subscribes to the common event and receives the data.
  2. After detecting data update, the lock screen immersive live view updates the displayed data.

#### Creating a Lock Screen Immersive Live View

#### When to Use

A lock screen immersive live view can be created through the association of [LiveViewLockScreenExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-lock-screen-ability) with a live view object and through a callback.

#### How to Develop

When creating a live view, you need to specify the name of [LiveViewLockScreenExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-lock-screen-ability) in the live view object so that the system can correctly associate and render the lock screen immersive live view.

1. Write the name of LiveViewLockScreenExtensionAbility to the live view object created during live view creation.
  ```
  import { liveViewManager } from '@kit.LiveViewKit';
  // ...
      // Construct live window request body.
      let liveView: liveViewManager.LiveView = {
        id: 0,
        sequence: this.sequence,
        // Application scenarios of the live window. NAVIGATION: Navigation.
        event: 'NAVIGATION',
        liveViewData: {
          // Live view capsule related parameters
          capsule: {
            type: liveViewManager.CapsuleType.CAPSULE_TYPE_TEXT,
            status: 1,
            icon: 'turn_right_light_square.png',
            backgroundColor: this.getStringSync($r('app.string.live_view_background').id),
            title: this.getStringSync($r('app.string.live_view_title').id),
          },
          // Live view card related parameters
          primary: {
            title: this.getStringSync($r('app.string.live_view_title').id),
            content: [{ text: this.getStringSync($r('app.string.live_view_content').id) }],
            // Add LiveViewLockScreenExtensionAbility name to build lock screen live view
            liveViewLockScreenAbilityName: 'LiveViewExtAbility',
            liveViewLockScreenAbilityParameters: { liveViewParameters: '' },
            keepTime: 0,
            clickAction: await LiveViewUtil.buildWantAgent()
          }
        }
      };
  ```
2. Configure the name of LiveViewLockScreenExtensionAbility in the module.json5 file of your application.
  ```
  "extensionAbilities": [
    {
      // Keep it consistent with LiveViewLockScreenExtensionAbility name in live view instance
      "name": "LiveViewExtAbility",
      "type": "liveViewLockScreen",
      // LiveViewLockScreenExtensionAbility location
      "srcEntry": "./ets/liveview/LiveViewExtAbility.ets",
      "exported": false
    }
  ],
  ```
3. Complete creation of the lock screen immersive live view page in the onSessionCreate() method of LiveViewLockScreenExtensionAbility.
  ```
  // Core logic when creating UI session.
  onSessionCreate(_want: Want, session: UIExtensionContentSession): void {
    // ...
    try {
      session.loadContent('liveview/LockScreenPage');
    } catch (error) {
      const err: BusinessError = error as BusinessError;
      hilog.error(0x0000, TAG, `Session load content failed. code: ${err.code}, message: ${err.message}`);
    }
  }
  ```

#### Updating a Lock Screen Immersive Live View in Real Time

#### When to Use

After a lock screen immersive live view is created through the [LiveViewLockScreenExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-lock-screen-ability) lifecycle callback, the live view needs to be updated in real time to meet users' requirements for obtaining information updates in a timely manner. This section describes how to update a lock screen immersive live view in real time.

**Figure 5** Real-time update of a lock screen immersive live view

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/CN77npnwTQW0Q5_KEFpT1A/en-us_image_0000002823965355.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3BFB5649226CC3F21F6A60831D6F75BA1913EA4508D2DB7FA67625EA281D7A8)

#### How to Develop

Data communication between the immersive live view process and the application main process must meet both real-time requirements and initialization needs in different scenarios. The following lists the recommended schemes in different scenarios:

1. Common event scheme (applicable to most scenarios): Register and listen to a common event to implement data communication between the lock screen immersive live view process and the application main process.
  - Advantage: Easy to implement and supports cross-process broadcast communication.
  - Disadvantage: Initial data cannot be obtained.
2. liveViewLockScreenAbilityParameters parameter scheme (applicable to scenarios where initialization is required): The data is carried in liveViewLockScreenAbilityParameters of a live view object, and can be obtained through want when a lock screen immersive live view is started.
  - Advantage: Initial data can be obtained immediately upon startup.
  - Disadvantage: Data cannot be updated. If an update is required, the lock screen immersive live view needs to be restarted, which may cause screen flickering.
3. File sharing scheme (applicable to large-scale data transmission, use with caution): The application main process saves data to the sandbox file. The immersive live view process listens to file content change and obtains the data.
  - Advantage: This scheme is suitable for large-scale data transmission and persistent storage.
  - Disadvantage: The file read and write efficiency is low. The lock screen immersive live view process cannot directly obtain the sandbox path. So the application main process needs to pass the sandbox path in other ways.

Considering the implementation complexity, performance, and service requirements, you are advised to use the common event scheme if there are no special requirements on initial data. This scheme strikes a balance between implementation difficulty and function completeness, and can meet communication requirements in most scenarios.

If you have special requirements for the initial data of the lock screen immersive live view, you can combine the **liveViewLockScreenAbilityParameters** parameter scheme and the common event scheme. Use **liveViewLockScreenAbilityParameters** to transfer initial data, and register and listen to a common event to update data. The following uses the common event scheme as an example to describe how to update the lock screen immersive live view in real time.

**Figure 6** Sequence diagram for real-time update of a lock screen immersive live view

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/7NXuNVMBTfGTIqKwLuZmXw/en-us_image_0000002823965357.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=15F9CFE03040BAE61855C2202492864EE42548BFC6E12643DEAF4E19B19B8270)

1. Apply for a background continuous task to ensure that common events can be published in the background to transfer updated data.
  - Before applying for a background continuous task, ensure that the background running permission has been declared for your application in the module.json5 file.
    ```
    "requestPermissions": [
      {
        "name": "ohos.permission.KEEP_BACKGROUND_RUNNING",
        "reason": "$string:reason_background",
        "usedScene": {
          "abilities": [
            "EntryAbility"
          ],
          "when": "always"
        }
      },
    ],
    ```
  - Create a continuous task for your application and declare the continuous task type.
    ```
    import { backgroundTaskManager } from '@kit.BackgroundTasksKit';
    // ...
      // Internal method to manage background tasks
      private startContinuousRunningTask() {
        // Configure WantAgent for background operation
        let wantAgentInfo: wantAgent.WantAgentInfo = {
          wants: [
            {
              bundleName: 'com.example.mapliveviewsample',
              abilityName: 'EntryAbility'
            }
          ],
          actionType: wantAgent.OperationType.START_ABILITY,
          requestCode: 0,
          actionFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG]
        };
    
        try {
          // Acquire WantAgent for background operations
          wantAgent.getWantAgent(wantAgentInfo).then((wantAgentObj: WantAgent) => {
            try {
              hilog.info(0x0000, TAG, '%{public}s', 'Operation startBackgroundRunning begin.');
              // Required background resource types
              const list: string[] = ['location'];
              // Request background running permission
              if (canIUse('SystemCapability.ResourceSchedule.BackgroundTaskManager.ContinuousTask')) {
                backgroundTaskManager.startBackgroundRunning(this.context, list, wantAgentObj).then(() => {
                  hilog.info(0x0000, TAG, '%{public}s', 'Operation startBackgroundRunning succeeded.');
                }).catch((error: BusinessError) => {
                  hilog.error(0x0000, TAG, '%{public}s',
                    `Failed to Operation startBackgroundRunning. code is ${error.code} message is ${error.message}`);
                });
              }
            } catch (error) {
              hilog.error(0x0000, TAG, '%{public}s',
                `Failed to Operation startBackgroundRunning. code is ${(error as BusinessError).code} message is ${(error as BusinessError).message}`);
            }
          });
        } catch (error) {
          hilog.error(0x0000, TAG, '%{public}s',
            `Failed to Operation getWantAgent. code is ${(error as BusinessError).code} message is ${(error as BusinessError).message}`);
        }
      }
    ```
2. Publish a common event to transfer the updated data to the lock screen immersive live view.
  Call the [commonEventManager.publish()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagerpublish) API on the application main page to publish the common event **live_view_lock_screen**, and attach the creation and update data of the lock screen immersive live view to the **parameters** attribute of [CommonEventPublishData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventpublishdata).
  ```
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  // ...
              // Prepare common event data
              let options: commonEventManager.CommonEventPublishData = {
                data: 'data',
                bundleName: 'com.example.mapliveviewsample',
                parameters: {
                  'laneData': routeData.laneData
                }
              };
              // Publish system event for lock screen updates
              commonEventManager.publish('live_view_lock_screen', options, (error: BusinessError) => {
                if (error) {
                  hilog.error(0x0000, TAG, '%{public}s',
                    `Failed to publish commonEvent. code is ${error.code} message is ${error.message}`);
                } else {
                  hilog.info(0x0000, TAG, '%{public}s', 'Succeeded in publishing commonEvent.')
                }
              });
  ```
3. Subscribe to the common event to update the lock screen immersive live view.
  The lock screen immersive live view process calls the [commonEventManager.createSubscriber()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagercreatesubscriber) API to create a subscriber in [LiveViewLockScreenExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-lock-screen-ability) for the common event **live_view_lock_screen** created on the main page, and uses [AppStorage: Storing Application-wide UI State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage) to transfer the data passed by the main page to **LockScreenPage.ets** to create and update the lock screen immersive live view.
  ```
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  // ...
  
      // Initialize event subscription.
      let subscribeInfo: commonEventManager.CommonEventSubscribeInfo = {
        events: ['live_view_lock_screen'],
        publisherBundleName: 'com.example.mapliveviewsample',
        priority: 0
      };
      commonEventManager.createSubscriber(subscribeInfo,
        (error: BusinessError, data: commonEventManager.CommonEventSubscriber) => {
          if (error) {
            hilog.error(0x0000, TAG, '%{public}s',
              `Failed to create subscriber. code is ${error.code} message is ${error.message}.`);
            return;
          }
          this.subscriber = data;
          hilog.info(0x0000, TAG, '%{public}s', 'Succeeded in creating subscriber.');
          // Event handling logic.
          commonEventManager.subscribe(this.subscriber,
            async (error: BusinessError, data: commonEventManager.CommonEventData) => {
              if (error) {
                hilog.error(0x0000, TAG, '%{public}s',
                  `Failed to subscribe commonEvent. code is ${error.code} message is ${error.message}.`);
                return;
              }
              hilog.info(0x0000, TAG, '%{public}s', 'Succeeded in subscribe commonEvent success.');
              if (data.parameters) {
                let laneData = data.parameters['laneData'] as LaneData;
                AppStorage.setOrCreate('laneData', laneData);
                hilog.info(0x0000, TAG, '%{public}s', 'Succeeded in receive commonEvent.');
              }
            });
        })
  ```

#### Ending a Lock Screen Immersive Live View

#### When to Use

When the user no longer needs to obtain information in real time, your application should end the live view and lock screen immersive live view promptly to optimize device performance and battery life and avoid unnecessary power consumption.

#### How to Develop

To ensure that system resources can be completely released when the lock screen immersive live view ends, perform the following steps in sequence:

1. Stop data receiving from the data source: Disable the data input channel and stop data collection. This development practice is to stop a timer task to stop updating lane data.
  ```
  // Clear periodic updates
  if (this.updateInterval !== undefined) {
    clearInterval(this.updateInterval);
    this.updateInterval = undefined;
    hilog.info(0x0000, TAG, 'Timer has been cleared');
  }
  ```
2. End UI updates: Stop updating and displaying content in the live view and immersive live view.
  ```
  // Close live view.
  public async closeLiveView() {
    // Ensure that the sequence is greater than the current live window page.
    this.sequence++;
    this.defaultLiveView = await this.createPrimaryLiveView();
    await liveViewManager.stopLiveView(this.defaultLiveView).then(() => {
      this.sequence = 0;
      this.defaultLiveView = undefined;
      hilog.info(0x0000, TAG, '%{public}s', 'Succeeded in stopping liveView, result: %{public}');
    }).catch((error: BusinessError) => {
      hilog.error(0x0000, TAG, '%{public}s',
        `Failed to stop liveView. Cause code: ${error.code}, message: ${error.message}`);
    });
    return;
  }
  ```
3. End the associated background continuous tasks.
  ```
  // Stop background tasks
  try {
    if (canIUse('SystemCapability.ResourceSchedule.BackgroundTaskManager.ContinuousTask')) {
      backgroundTaskManager.stopBackgroundRunning(this.context).then(() => {
        hilog.info(0x0000, TAG, '%{public}s', 'Operation stopBackgroundRunning succeeded');
      }).catch((error: BusinessError) => {
        hilog.error(0x0000, TAG, '%{public}s',
          `Operation stopBackgroundRunning failed. code is ${error.code} message is ${error.message}`);
      });
    }
  } catch (error) {
    hilog.error(0x0000, TAG, '%{public}s',
      `Operation stopBackgroundRunning failed. code is ${(error as BusinessError).code} message is ${(error as BusinessError).message}`);
  }
  ```

#### Adapting a Lock Screen Immersive Live View to Multiple Device Forms

#### When to Use

**Figure 7** Lock screen live view comparison in the folded and unfolded states of a phone

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/y6MLbydETieKAajBO0nhRw/en-us_image_0000002795565310.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C0BE202692784FB8B8B0347C9F67B3D9CC5EEA53B78A4A967F47E17730043B9)

To adapt to live view widgets of different sizes and diverse device forms, immersive live view display should adopt an adaptive multi-breakpoint layout scheme to ensure adaptive layout across various products. For details, see [Breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301).

The layout of the lock screen immersive live view varies with device forms, mainly in the folded and unfolded states of phones. When a phone is unfolded, the height-width ratio of the lock screen immersive live view decreases, and the page becomes wider. However, regardless of the device form, horizontal breakpoints are sm breakpoints. For details, see [Definition of Breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section186821126131515). Therefore, height-width ratio–based vertical breakpoints need to be used for layout differentiation to accommodate different device forms.

#### How to Develop

1. Register a page layout change listener in LiveViewLockScreenExtensionAbility.
  ```
  import { AbilityConstant, UIExtensionContentSession, Want } from '@kit.AbilityKit';
  import { display, window } from '@kit.ArkUI';
  // ...
      try {
        // Window size listener.
        const extensionWindow = session.getUIExtensionWindowProxy();
        extensionWindow.on('windowSizeChange', (windowSize: window.Size) => {
          this.updateBreakPoint(windowSize);
        });
      } catch (error) {
        const err: BusinessError = error as BusinessError;
        hilog.error(0x0000, TAG, `Session update break point failed. code: ${err.code}, message: ${err.message}`);
      }
  ```
2. When detecting that the layout of the lock screen immersive live view changes, trigger re-calculation of the vertical breakpoints.
  ```
  import { display, window } from '@kit.ArkUI';
  // ...
    // Distinguish page layout using vertical breakpoints.
    private updateBreakPoint(windowSize: window.Size): void {
      try {
        let windowWidthVp: number = windowSize.width / display.getDefaultDisplaySync().densityPixels;
        let windowHeightVp: number = windowSize.height / display.getDefaultDisplaySync().densityPixels;
        let windowRatio: number = windowWidthVp / windowHeightVp;
        let verticalBreakpoint: string = Constants.BREAK_POINT_SM;
        // Vertical breakpoints are distinguished by aspect ratio.
        if (windowRatio < 0.8) {
          verticalBreakpoint = Constants.BREAK_POINT_SM;
        } else if (windowRatio > 1.2) {
          verticalBreakpoint = Constants.BREAK_POINT_LG;
        } else {
          verticalBreakpoint = Constants.BREAK_POINT_MD;
        }
        if (this.verticalBreakpoint !== verticalBreakpoint) {
          this.verticalBreakpoint = verticalBreakpoint;
          AppStorage.setOrCreate('verticalBreakpoint', this.verticalBreakpoint);
        }
        hilog.info(0x0000, TAG, `updateBreakpoint ${verticalBreakpoint}`);
      } catch (error) {
        hilog.error(0x0000, TAG, `updateBreakpoint catch err:`, (error as BusinessError).message);
      }
    }
  ```
3. Use the vertical breakpoint listening mechanism in LockScreenPage to dynamically switch the layout based on the window size.
  ```
  @StorageLink('verticalBreakpoint') verticalBreakpoint: string = Constants.BREAK_POINT_SM;
  @StorageProp('laneData') laneData: LaneData | undefined = undefined;
  
  build() {
    Stack({ alignContent: Alignment.Top }) {
      Image(this.verticalBreakpoint === Constants.BREAK_POINT_MD ? $r('app.media.ic_lock') : $r('app.media.ic_lock_md'))
        .width('100%')
        .height('100%')
  
      Row() {
        Stack() {
          Image($r('app.media.ic_light'))
            .width(this.verticalBreakpoint === Constants.BREAK_POINT_MD ? 73.5 : 106)
            .height(this.verticalBreakpoint === Constants.BREAK_POINT_MD ? 36 : 52)
          Text(JSON.stringify(this.laneData?.lightTime ?? 90))
            .fontColor($r('sys.color.white'))
            .fontSize(this.verticalBreakpoint === Constants.BREAK_POINT_MD ? 24 : 30)
            .margin({ right: this.verticalBreakpoint === Constants.BREAK_POINT_MD ? 8 : 16 })
        }
        .alignContent(Alignment.End)
      }
      .width(this.verticalBreakpoint === Constants.BREAK_POINT_MD ? 73.5 : 106)
      .height(this.verticalBreakpoint === Constants.BREAK_POINT_MD ? 36 : 52)
      .position({
        // Layout based on vertical breakpoint.
        right: 20,
        top: this.verticalBreakpoint === Constants.BREAK_POINT_MD ? 32 : 25
      })
    }
    .width('100%')
    .height('100%')
    .alignContent(Alignment.Center)
  }
  ```

#### FAQs

#### Power Consumption Increases After an Application Integrates the Lock Screen Immersive Live View

After an application integrates the lock screen immersive live view, its power consumption may increase due to real-time update of the lock screen immersive live view. The optimization policy is to use the intelligent background update mechanism, which triggers live view update and data synchronization only when the application runs in the background. You can use the [appManager.getRunningProcessInformation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appmanager#appmanagergetrunningprocessinformation) API to obtain the information about the running process of the application, and determine the running status of the current process based on **state** in the returned [ProcessInformation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-processinformation) module.

```
// Set up periodic state checking
this.updateInterval = setInterval(() => {
  // Monitor application state changes
  appManager.getRunningProcessInformation().then((data: Array<appManager.ProcessInformation>) => {
    hilog.info(0x0000, TAG, '%{public}s', 'Success to getRunningProcessInformation');
    // Handle background state
    if (data[0].state === appManager.ProcessState.STATE_BACKGROUND) {
      // ...
    }
  }).catch((error: BusinessError) => {
    hilog.error(0x0000, TAG, '%{public}s',
      `Failed to getRunningProcessInformation. code is ${error.code} message is ${error.message}`);
  });
}, 1000)
```

#### Sample Code

- Live View on the Lock Screen
