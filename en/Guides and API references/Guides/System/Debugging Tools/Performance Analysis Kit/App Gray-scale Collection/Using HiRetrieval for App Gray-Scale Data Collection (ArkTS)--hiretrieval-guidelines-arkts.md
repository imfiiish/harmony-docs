---
title: "Using HiRetrieval for App Gray-Scale Data Collection (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiretrieval-guidelines-arkts
fileName: hiretrieval-guidelines-arkts
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > App Gray-scale Collection"
updated: "2026-12-02 11:53:11"
---
# Using HiRetrieval for App Gray-Scale Data Collection (ArkTS)

#### Overview

The app gray-scale data collection function uses the [cloud platform](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/myProject/736430079245801025/101653523124771020?appId=6917605514730637461) to select devices for targeted fault log collection and upload the collected logs to the cloud. This feature helps you diagnose issues occurring in production environments and is suitable for scenarios where detailed information about online faults is required. The device side implements fault log collection and upload.

When creating a task on the cloud platform, you can choose one of the implemented fault types. During the task's active period, if a selected device encounters the corresponding fault, the corresponding logs are collected automatically and uploaded to the cloud.

Multi-instance apps are not currently supported. If [hiRetrieval.init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiretrieval#hiretrievalinit) is called in a multi-instance app, error code 36000002 is thrown. For detailed handling steps, see the app gray-scale error code [36000002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-hiviewdfx-hiretrieval#section36000002).

#### Working Principles

#### Fault Detection

App gray-scale data collection relies on the HiAppEvent event subscription mechanism to detect faults.

When subscribing to faults with HiAppEvent (by calling [addWatcher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventaddwatcher)), the watcher name used is **HiRetrievalWatcher**. Do not use this name for event subscription in custom features to avoid conflicts.

#### Fault Log Collection

Fault log collection mainly relies on the fault collection APIs provided by the [HiDebug](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug) module. Most logs are collected within the app process.

#### How to Develop

1. Import the required modules. The following example uses **EntryAbility.ets**.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hiRetrieval } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the initialization API in the **onCreate** function to initialize the app gray-scale collection feature.
3. In the **onWindowStageCreate** function, configure **HiRetrievalConfig** and call the **participate** method to participate in the app gray-scale activity. Then, call the **run** API to enable the complete app gray-scale collection functionality.
  ```
  export default class EntryAbility extends UIAbility {
    onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
      try {
        this.context.getApplicationContext().setColorMode(ConfigurationConstant.ColorMode.COLOR_MODE_NOT_SET);
      } catch (err) {
        hilog.error(DOMAIN, 'testTag', 'Failed to set colorMode. Cause: %{public}s', JSON.stringify(err));
      }
      // Initialize the app gray-scale collection feature.
      try {
        hiRetrieval.init();
      } catch (err) {
        hilog.error(DOMAIN, 'testTag', 'hiretrieval error: %{public}s', JSON.stringify(err));
      }
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onCreate');
    }
  
    onDestroy(): void {
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onDestroy');
    }
  
    onWindowStageCreate(windowStage: window.WindowStage): void {
      // Main window is created, set main page for this ability
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
  
      windowStage.loadContent('pages/Index', (err) => {
        if (err.code) {
          hilog.error(DOMAIN, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err));
          return;
        }
        hilog.info(DOMAIN, 'testTag', 'Succeeded in loading the content.');
      });
  
      try {
        // Participate in the app gray-scale collection feature.
        let cfg: hiRetrieval.HiRetrievalConfig = {
          userType: "student",
          deviceType: "Phone",
          deviceModel: "M70",
        };
        hiRetrieval.participate(cfg);
        // Execute the app gray-scale collection task.
        hiRetrieval.run();
      } catch (err) {
        hilog.error(DOMAIN, 'testTag', 'hiretrieval error: %{public}s', JSON.stringify(err));
      }
    }
  
    onWindowStageDestroy(): void {
      // Main window is destroyed, release UI related resources
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onWindowStageDestroy');
    }
  
    onForeground(): void {
      // Ability has brought to foreground
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onForeground');
    }
  
    onBackground(): void {
      // Ability has back to background
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onBackground');
    }
  }
  ```
4. After the preceding steps are completed, the app gray-scale data collection module automatically receives gray-scale tasks delivered by the cloud platform and performs the corresponding fault log collection and upload. No additional code is required. The collected fault logs are uploaded to the cloud, where developers can access them to diagnose issues.
