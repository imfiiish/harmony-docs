---
title: "How do I ensure that a foldable phone adapts to rotation in the unfolded state but does not in the folded state?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-362
fileName: faqs-arkui-362
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I ensure that a foldable phone adapts to rotation in the unfolded state but does not in the folded state?

1. Add "orientation": "unspecified" to the module.json5 file.
  ```
  // module.json5
  {
    "module": {
      "abilities": [
        {
          "name": "EntryAbility",
          "orientation":"unspecified"  // Unspecified orientation mode, determined by the system
        }
      ]
    }
  }
  ```
2. Set a listener in the onWindowStageCreate API in EntryAbility.ets. When the device is unfolded, allow the screen orientation to follow the system orientation, including portrait, landscape, reverse portrait, and reverse landscape. When the device is folded, set the screen orientation to a fixed portrait mode.
  ```
  import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { display, window } from '@kit.ArkUI';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  export default class EntryAbility extends UIAbility {
    onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onCreate');
    }
  
    onDestroy(): void {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onDestroy');
    }
  
    onWindowStageCreate(windowStage: window.WindowStage): void {
      // Main window is created, set main page for this ability
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
  
  
      windowStage.loadContent('pages/Index', (err) => {
        if (err.code) {
          hilog.error(0x0000, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err) ?? '');
          return;
        }
        hilog.info(0x0000, 'testTag', 'Succeeded in loading the content.');
      });
  
      windowStage.getMainWindow().then((windowObj) => {
        // Set orientation based on fold status: auto-rotation when expanded, portrait when folded
        let orientation = display.getFoldStatus() === display.FoldStatus.FOLD_STATUS_EXPANDED ?
          window.Orientation.AUTO_ROTATION : window.Orientation.PORTRAIT;
        windowObj?.setPreferredOrientation(orientation);
  
        // Monitor the unfolded or folded state of the foldable screen
        display.on('foldStatusChange', (foldStatus: display.FoldStatus) => {
          orientation = foldStatus === display.FoldStatus.FOLD_STATUS_EXPANDED ? window.Orientation.AUTO_ROTATION :
            window.Orientation.PORTRAIT;
          try {
            windowObj?.setPreferredOrientation(orientation, (err: BusinessError) => {
              if (err.code) {
                console.error(`Failed to set window orientation. Cause code: ${err.code}, message: ${err.message}`);
                return;
              }
              console.info('Succeeded in setting window orientation.');
            });
          } catch (exception) {
            console.error(`Failed to set window orientation. Cause code: ${exception.code}, message: ${exception.message}`);
          }
        })
      });
    }
  
    onWindowStageDestroy(): void {
      // Main window is destroyed, release UI related resources
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageDestroy');
    }
  
    onForeground(): void {
      // Ability has brought to foreground
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onForeground');
    }
  
    onBackground(): void {
      // Ability has back to background
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onBackground');
    }
  }
  ```
