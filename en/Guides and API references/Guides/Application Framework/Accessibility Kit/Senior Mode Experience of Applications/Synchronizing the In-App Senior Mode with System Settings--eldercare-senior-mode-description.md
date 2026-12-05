---
title: "Synchronizing the In-App Senior Mode with System Settings"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/eldercare-senior-mode-description
fileName: eldercare-senior-mode-description
lang: en
section: "Guides and API references > Guides > Application Framework > Accessibility Kit > Senior Mode Experience of Applications"
updated: "2026-12-02 11:49:52"
---
# Synchronizing the In-App Senior Mode with System Settings

#### Use Cases

Since API version 26.0.0, you can use the following APIs to set or obtain the Senior mode switch status of your app on the app management screen in **Settings**, and listen for the switch status changes.

1. Querying the Senior mode status: When the app is launched, you can call the **getSeniorModeStateForSelf** API to query the Senior mode status on the app management screen in **Settings**. If Senior mode is enabled on the app management screen in **Settings**, the app should enable its own senior mode. If Senior mode is not enabled, the app should disable its own senior mode.
2. Setting the Senior mode status: When the senior mode is enabled or disabled in the app, you can call the **setSeniorModeStateForSelf** API to notify the device to keep the Senior mode status on the app management screen in **Settings** synchronized.
3. Listening for the Senior mode status changes: When the app process exists, you can use the **onSeniorModeStateChangeForSelf** API provided by Accessibility Kit to listen for the Senior mode status changes on the app management screen in **Settings**. When a change is detected, the app should switch its own senior mode status accordingly.

#### API Description

| API | Description |
| --- | --- |
| getSeniorModeStateForSelf(): Promise<boolean> | Obtains the Senior mode status on the app management screen in **Settings**. |
| setSeniorModeStateForSelf(state: boolean): Promise<void> | Sets the Senior mode status on the app management screen in **Settings**. |
| onSeniorModeStateChangeForSelf(callback: Callback<boolean>): void | Registers a listener for Senior mode status changes on the app management screen in **Settings**. |
| offSeniorModeStateChangeForSelf(callback?: Callback<boolean>): void | Unregisters a listener for Senior mode status changes on the app management screen in **Settings**. |

#### Development Example

1. Import the accessibility module and related common modules.
  ```
  import accessibility from '@ohos.accessibility'
  ```
2. Register a listener for Senior mode status changes on the app management screen in **Settings**.
  Register a listener for Senior mode status changes in the **aboutToAppear** method and unregister the listener in the **aboutToDisappear** method.
  ```
  @Entry
  @Component
  struct Index {
    @State state: boolean = false;
    callBack = (data: boolean)=> {
      console.info(`data: ` + data);
      this.state = data;
      // Refresh the UI when senior mode is enabled or disabled in the app.
    }
  
    async aboutToAppear(): Promise<void> {
      console.info('aboutToAppear');
      accessibility.onSeniorModeStateChangeForSelf(this.callBack);
    }
  
    aboutToDisappear(): void {
      console.info('aboutToDisappear');
      accessibility.offSeniorModeStateChangeForSelf(this.callBack);
    }
  }
  ```
3. Set/Obtain the status of Senior mode on the app management screen in **Settings**.
  ```
   @Entry
   @Component
   struct Index {
     @State state: boolean = false;
  
     async aboutToAppear(): Promise<void> {
       console.info('aboutToAppear');
       // Obtain the status of Senior mode during component initialization.
       this.state = await accessibility.getSeniorModeStateForSelf();
     }
  
     aboutToDisappear(): void {
       console.info('aboutToDisappear');
     }
  
     build() {
       Column() {
         Row() {
         Text(`${'senior mode: '} ${this.state ? 'open' : 'closed'}`)
           .fontSize(18)
         Toggle({ type: ToggleType.Switch, isOn: this.state })
           .onChange(async (isOn: boolean) => {
             console.info(`Toggle state changed to: ${isOn}`);
             if (isOn !== this.state) {
               this.state = isOn;
               // Set the status of Senior mode.
               await accessibility.setSeniorModeStateForSelf(isOn);
             }
           })
        }
       }
       .height('100%')
       .width('100%')
     }
   }
  ```
