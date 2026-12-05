---
title: "Exiting an Application (PC/2-in-1 Device)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-stop-for-2in1
fileName: app-stop-for-2in1
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Lifecycle"
updated: "2026-12-02 11:49:59"
---
# Exiting an Application (PC/2-in-1 Device)

#### Overview

For PCs/2-in-1 devices, the hardware form factors and interaction patterns vary widely, leading to a broad range of application and window exit scenarios. You need to understand the behavioral differences across these exit scenarios and implement logic such as resource release and data saving accordingly to ensure that your application can exit properly.

Common application exit scenarios on PCs/2-in-1 devices include:

- **Close button**: Users click the close button in the three-button area of the main window to close the current application window. This is the most common way to exit a window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/i4YP6fZGS4qOSYSfm10g6g/en-us_image_0000002828548539.png?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=03627F7D407F570B1CEE6FEA408A4FCE4650CF4E4D30E9312C32562D6FC703EE)
- **Dock**: Users right-click an application icon on the dock and choose the exit or close-all-windows option from the shortcut menu to trigger the application-level close process.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/2AaUyB5IS9679xA1c9FneA/en-us_image_0000002828668465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2610A30378EC6FFDB48BBECDB924ECFE7659BB81728882012640646CA0E53A0)
- **Tray**: Users right-click an application icon in the system tray area and choose the exit option from the shortcut menu to trigger the application-level close process.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/Mpb-OBMqQIubRC4Pu2JpiQ/en-us_image_0000002800268584.png?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D9826D350B4E478A2829A41690FAD9351D1CE587DC9530B9D5AE72B8FEAE28F)
- **Shutdown**: When a user shuts down or restarts the system, or performs similar operations, the system closes all applications in sequence and triggers the application exit process.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/170IWABJQT2vX0wH49GxXQ/en-us_image_0000002800108646.png?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5F9C27119B13C57D62981BF5B1174FB15C429283040137F99FE136E2B1A7AD7)

The callback mechanism varies depending on the exit scenario. You can select an appropriate listening mode based on your application requirements. This section describes the exit of a single main window, application process exit, and pre-close mechanism, helping you understand how to develop application exit on PCs/2-in-1 devices. For details about the general mechanism of the application exit process, please refer to App Exit Process.

#### Exiting a Single Main Window

For a single main window, when a user closes the window by clicking the close button, the UIAbility instance and **WindowStage** undergo state changes in a specific lifecycle sequence. Understanding this process helps you release resources and save data at the right time.

**Lifecycle changes**

When a user clicks the window close button, the UIAbility changes from the running state to the destroyed state. Lifecycle callbacks are triggered in the following sequence: **onBackground() -> onDestroy()**. (**onForeground()** has been called when the application is started and will not be triggered again here.)

Likewise, the lifecycle states of **WindowStage** change in the following sequence: **ACTIVE -> INACTIVE -> HIDDEN**.

The detailed process is as follows:

1. The UIAbility is running in the foreground (onForeground has been triggered), and WindowStage is in the focused state (ACTIVE).
2. When the user clicks the close button, the system switches WindowStage to the unfocused state (INACTIVE), and the UIAbility is still in the foreground.
3. Then, WindowStage is switched to the hidden state (HIDDEN), the UIAbility enters the background state, and the system calls the onBackground() callback.
4. Finally, the system destroys the UIAbility instance and calls onWindowStageWillDestroy(), onWindowStageDestroy(), and onDestroy() in sequence.

On a PC/2-in-1 device, when the application window changes from visible to invisible (for example, by clicking the minimize button), the system does not drive the UIAbility to enter the background state. This lifecycle behavior is essentially different from that on phones. For details, please refer to [Differentiated Behavior of UIAbility Lifecycle on Different Devices](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-lifecycle#differentiated-behavior-of-uiability-lifecycle-on-different-devices).

The following example shows how to listen for lifecycle state changes of **WindowStage** and how to implement the exit logic in UIAbility lifecycle callbacks:

```
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
import { window } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN = 0x0000;
const TAG = 'EntryAbility';

export default class EntryAbility extends UIAbility {
  windowStage: window.WindowStage | undefined = undefined;

  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    hilog.info(DOMAIN, TAG, 'onCreate');
  }

  onWindowStageCreate(windowStage: window.WindowStage): void {
    hilog.info(DOMAIN, TAG, 'onWindowStageCreate');
    this.windowStage = windowStage;

    try {
      windowStage.on('windowStageEvent', (data) => {
        let stageEventType: window.WindowStageEventType = data;
        switch (stageEventType) {
          case window.WindowStageEventType.ACTIVE:
            hilog.info(DOMAIN, TAG, 'WindowStage active.');
            break;
          case window.WindowStageEventType.INACTIVE:
            hilog.info(DOMAIN, TAG, 'WindowStage inactive.');
            break;
          case window.WindowStageEventType.HIDDEN:
            hilog.info(DOMAIN, TAG, 'WindowStage hidden.');
            break;
          default:
            break;
        }
      });
    } catch (exception) {
      hilog.error(DOMAIN, TAG,
        `Failed to enable the listener for window stage event changes. Cause: ${JSON.stringify(exception)}`);
    }

    windowStage.loadContent('pages/Index', (err) => {
      if (err.code) {
        hilog.error(DOMAIN, TAG, `Failed to load the content. Cause: ${JSON.stringify(err)}`);
        return;
      }
      hilog.info(DOMAIN, TAG, 'Succeeded in loading the content.');
    });
  }

  onForeground(): void {
    hilog.info(DOMAIN, TAG, 'onForeground');
  }

  onBackground(): void {
    hilog.info(DOMAIN, TAG, 'onBackground');
  }

  onWindowStageWillDestroy(windowStage: window.WindowStage): void {
    try {
      if (this.windowStage) {
        this.windowStage.off('windowStageEvent');
      }
    } catch (exception) {
      hilog.error(DOMAIN, TAG,
        `Failed to disable the listener for windowStageEvent. Cause: ${JSON.stringify(exception)}`);
    }
    hilog.info(DOMAIN, TAG, 'onWindowStageWillDestroy');
  }

  onWindowStageDestroy(): void {
    hilog.info(DOMAIN, TAG, 'onWindowStageDestroy');
  }

  onDestroy(): void {
    hilog.info(DOMAIN, TAG, 'onDestroy');
  }
}
```

- The on('windowStageEvent') API cannot ensure the sequence of lifecycle state transitions. For scenarios where the sequence of state transitions is important, you are advised to use the on('windowStageLifecycleEvent') API since API version 20.
- To listen for the focused/unfocused state of WindowStage, you are advised to use on('windowEvent').

#### Application Process Exit

**Process exit of a single-window application**

For an application that contains only one window, when the window is closed, the corresponding UIAbility instance is destroyed, followed by the **AbilityStage**, and the application process exits. This is the simplest process exit scenario.

**Process exit of a multi-window application**

For an application that contains multiple windows, different windows usually correspond to different UIAbility instances. When a window is closed, only the UIAbility instance corresponding to the window is destroyed, and the application process does not exit. The application process exits only after all windows of the application are closed and all UIAbility instances and their corresponding **AbilityStage** are destroyed.

**Batch exit scenario**

In addition to closing a single window, PCs/2-in-1 devices also support batch exit. In this scenario, all windows of the application are closed in sequence, and the application process exits after all the windows are closed.

- Shutdown: When a user shuts down or restarts the system, the system closes all application windows in sequence, triggering the exit process of each UIAbility. Finally, all application processes exit.
- Tray: When a user right-clicks an application icon in the system tray area and chooses the exit option from the shortcut menu, the system closes all windows of the application in sequence. After all the windows are closed, the process exits.
- Dock: When a user right-clicks an application icon on the dock and chooses the exit or close-all-windows option from the shortcut menu, the system closes all windows of the application in sequence. After all the windows are closed, the app process exits.

In the batch exit scenario, the system closes each window one by one. The exit process of each window is the same as that of a single window. You do not need to carry out additional development, but only need to ensure that resources are correctly released in the **onDestroy()** callback of UIAbility.

#### Pre-close Mechanism

Pre-close refers to the process where the system provides an application with an opportunity to intercept the close process before an application window or the entire application exits. In this phase, the application can execute necessary confirmation or processing logic. For example, when a user attempts to close a window of a document editing application, a dialog box can be displayed, informing the user that there are unsaved documents. The user can then choose to save the documents, discard the changes, or cancel the close operation. This mechanism can be used to reduce the risk of data loss caused by misoperations.

For PCs/2-in-1 devices, the system provides pre-close APIs at multiple levels. You can select proper APIs based on the actual scenario.

| API | Function Level | Triggering Mode | Synchronous/Asynchronous | API Version |
| --- | --- | --- | --- | --- |
| [on('windowStageClose')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage#onwindowstageclose14) | Window | Click the close button in the three-button area of the main window. | Synchronous | 14+ |
| [on('windowWillClose')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#onwindowwillclose15) | Window | Click the close button in the three-button area of the main window. | Asynchronous | 15+ |
| [onPrepareToTerminate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onpreparetoterminate10) | UIAbility | Click the close button, or exit through the dock/tray. | Synchronous | 10+ |
| [onPrepareToTerminateAsync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onpreparetoterminateasync15) | UIAbility | Click the close button, or exit through the dock/tray. | Asynchronous | 15+ |
| [onPrepareTermination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#onpreparetermination15) | AbilityStage | Exit through the dock/tray, or shut down the system. | Synchronous | 15+ |
| [onPrepareTerminationAsync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#onprepareterminationasync15) | AbilityStage | Exit through the dock/tray, or shut down the system. | Asynchronous | 15+ |

You need to apply for the ohos.permission.PREPARE_APP_TERMINATE permission if you need to use onPrepareToTerminate, onPrepareToTerminateAsync, onPrepareTermination, and onPrepareTerminationAsync.

#### Pre-close of a Single Window

When a user attempts to close a single window by clicking the close button, the application can intercept the close process by listening for window close events. You can select the synchronous or asynchronous listening mode based on service requirements.

**Synchronously listening for window close events: on('windowStageClose')**

Use [windowStage.on('windowStageClose')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage#onwindowstageclose14) to listen for the event of clicking the close button in the three-button area of the main window.

```
import { UIAbility } from '@kit.AbilityKit';
import { window } from '@kit.ArkUI';

export default class EntryAbility extends UIAbility {
  onWindowStageCreate(windowStage: window.WindowStage): void {
    windowStage.on('windowStageClose', () => {
      // Check whether there is unsaved data.
      if (this.hasUnsavedData()) {
        // Show a dialog box to prompt the user to save changes.
        this.showSaveDialog();
        return true; // true is returned, and the close process is intercepted.
      }
      return false; // false is returned, and the close process is allowed to proceed.
    });
    windowStage.loadContent('pages/Index');
  }

  private hasUnsavedData(): boolean {
    // Logic for checking whether there is unsaved data.
    return true;
  }

  private showSaveDialog(): void {
    // Logic for showing a dialog box to prompt the user to save changes.
  }
}
```

**Asynchronously listening for window close events: on('windowWillClose')**

Use [window.on('windowWillClose')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#onwindowwillclose15) to listen for the event of closing the main window or a subwindow. The callback function is executed asynchronously. It is applicable to scenarios where asynchronous operations need to be performed (for example, a dialog box is displayed for user confirmation).

```
import { UIAbility } from '@kit.AbilityKit';
import { window } from '@kit.ArkUI';

export default class EntryAbility extends UIAbility {
  onWindowStageCreate(windowStage: window.WindowStage): void {
    let mainWindow = windowStage.getMainWindowSync();
    mainWindow.on('windowWillClose', () => {
      return new Promise<boolean>((resolve) => {
        if (this.hasUnsavedData()) {
          // Show a dialog box asking the user whether to save the changes.
          this.showSaveConfirmDialog((shouldClose: boolean) => {
            if (shouldClose) {
              this.saveData(); // Save the data.
              resolve(false); // Allow the close.
            } else {
              resolve(true); // Cancel the close process.
            }
          });
        } else {
          resolve(false); // No unsaved data. Allow the close.
        }
      });
    });
    windowStage.loadContent('pages/Index');
  }

  private hasUnsavedData(): boolean {
    return true;
  }

  private saveData(): void {
  }

  private showSaveConfirmDialog(callback: (shouldClose: boolean) => void): void {
    // Show a dialog box to prompt the user and return the user's choice through the callback.
    // Example: callback (true) is returned when the user clicks the save-and-close button.
    // callback (false) is returned when the user clicks the cancel button.
    callback(true);
  }
}
```

**UIAbility-level pre-close**

In addition to listening for window close events, you can also use the [onPrepareToTerminate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onpreparetoterminate10) lifecycle callback to detect the exit of a UIAbility and perform necessary pre-close operations before the UIAbility is closed.

```
import { UIAbility, Want } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

export default class EntryAbility extends UIAbility {
  onPrepareToTerminate(): boolean {
    // Start an ability that displays a confirmation dialog box.
    let want: Want = {
      bundleName: 'com.example.myapplication',
      moduleName: 'entry',
      abilityName: 'SaveConfirmAbility'
    };
    this.context.startAbilityForResult(want)
      .then((result) => {
        if (result && result.resultCode === 0) {
          this.context.terminateSelf(); // The user confirms to close the current UIAbility.
        }
      }).catch((err: BusinessError) => {
        this.context.terminateSelf(); // The UIAbility is closed when an exception occurs.
      });
    return true; // true is returned, and the close process is canceled. The UIAbility is actively closed after the asynchronous result is received.
  }
}
```

You can use [onPrepareToTerminateAsync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onpreparetoterminateasync15) to respond asynchronously to the pre-close:

```
import { UIAbility } from '@kit.AbilityKit';

export default class EntryAbility extends UIAbility {
  async onPrepareToTerminateAsync(): Promise<boolean> {
    // Perform the pre-close operation asynchronously, for example, wait for the user's confirmation.
    let shouldClose = await this.waitForUserConfirm();
    return !shouldClose; // If true is returned, the close process is canceled. If false is returned, the close is allowed.
  }

  private waitForUserConfirm(): Promise<boolean> {
    return new Promise((resolve) => {
      // Show a dialog box to wait for the user's confirmation.
      resolve(true); // The user confirms the close.
    });
  }
}
```

When a user attempts to close a single window by clicking the close button, the application can intercept the management process by listening for window exit or UIAbility pre-close events. The system triggers a callback in the following priority order: The on('windowWillClose') of the window is called first. If the application does not register this callback, the on('windowStageClose') of the window is called. If neither of the preceding callbacks is registered, the onPrepareToTerminateAsync or onPrepareToTerminate of the UIAbility is called, and the asynchronous callback is executed first.

#### Pre-close of an Application

When a user attempts to exit the overall application by right-clicking the application icon on the dock or tray, or shutting down the system, the system closes all windows of the application in sequence. In this case, you need to use the **AbilityStage**-level pre-close API to intercept the exit process of the overall application.

**AbilityStage-level pre-close**

Use [AbilityStage.onPrepareTermination()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#onpreparetermination15) to perform the pre-close operation when the user attempts to close the application. This callback is triggered only when the application exits normally (for example, the application is closed through the dock, tray, or system shutdown). It is not triggered when the application is forcibly closed.

```
import { AbilityConstant, AbilityStage } from '@kit.AbilityKit';

export default class MyAbilityStage extends AbilityStage {
  onPrepareTermination(): AbilityConstant.PrepareTermination {
    // Check whether there is unsaved data.
    if (this.hasUnsavedData()) {
      // Show a dialog box to prompt the user to save changes.
      this.showSaveDialog();
      return AbilityConstant.PrepareTermination.CANCEL; // Cancel the close process.
    }
    return AbilityConstant.PrepareTermination.TERMINATE_IMMEDIATELY; // Close the app immediately.
  }

  private hasUnsavedData(): boolean {
    return true;
  }

  private showSaveDialog(): void {
    // Logic for showing a dialog box to prompt the user to save changes.
  }
}
```

You can use [onPrepareTerminationAsync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#onprepareterminationasync15) to respond asynchronously to the pre-close:

```
import { AbilityConstant, AbilityStage } from '@kit.AbilityKit';

export default class MyAbilityStage extends AbilityStage {
  async onPrepareTerminationAsync(): Promise<AbilityConstant.PrepareTermination> {
    let shouldClose = await this.waitForUserConfirm();
    if (shouldClose) {
      return AbilityConstant.PrepareTermination.TERMINATE_IMMEDIATELY;
    }
    return AbilityConstant.PrepareTermination.CANCEL;
  }

  private waitForUserConfirm(): Promise<boolean> {
    return new Promise((resolve) => {
      // Show a dialog box to wait for the user's confirmation.
      resolve(true);
    });
  }
}
```

- For application-level pre-close, pre-close callbacks are triggered in the following priority order: AbilityStage.onPrepareTerminationAsync is preferentially called. If AbilityStage.onPrepareTerminationAsync is not implemented, AbilityStage.onPrepareTermination is called. If neither of them is implemented, onPrepareToTerminate is called sequentially for each running UIAbility in the AbilityStage.
- If a crash occurs in the asynchronous callback onPrepareTerminationAsync, the system considers it as a timeout. If the callback execution takes more than 10 seconds and no result is returned, the application will be forcibly closed.
- During shutdown, the system enforces a response time limit for applications. Your application should complete the pre-close process as soon as possible to prevent the system from forcibly closing it upon timeout.
