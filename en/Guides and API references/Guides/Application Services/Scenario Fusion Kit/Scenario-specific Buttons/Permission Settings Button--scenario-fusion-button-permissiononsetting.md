---
title: "Permission Settings Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-permissiononsetting
fileName: scenario-fusion-button-permissiononsetting
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario-specific Buttons"
updated: "2026-12-02 11:49:19"
---
# Permission Settings Button

#### Use Cases

You can call the permission settings button component to show the permission settings pop-up for users to grant permissions if they previously rejected the authorization when prompted the first time.

Run the sample code, and tap **Request user authorization** and then tap **Deny** in the displayed pop-up. Then you can tap **Permission settings** to display the authorization pop-up to ask for authorization again.

#### Constraints

The permission settings button is supported on phones, tablets, and PCs/2-in-1 devices. Support for TVs is available starting from 5.1.0(18), and for cars starting from 26.0.1.

Only UIAbility/UIExtensionAbility is supported.

Before calling this API, call [requestPermissionsFromUser](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9) first. If the user has granted the permissions required when the permission settings pop-up is displayed the first time, calling this API will not display the authorization pop-up.

#### Prerequisites

- When the [requestPermissionsFromUser](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9) API is called, the user rejects authorization in the permission settings pop-up.
- For details, please refer to [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-preparations).

#### Development Procedure

1. Import the Scenario Fusion Kit module and related common modules.
  ```
  import { FunctionalButton, functionalButtonComponentManager } from '@kit.ScenarioFusionKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { abilityAccessCtrl, common, PermissionRequestResult } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Declare FunctionalButton in the container, set **openType** for the button, and configure the callback.
  ```
  @Entry
  @Component
  struct Index {
    build() {
      Row() {
        Column({ space: 3 }) {
          // Call the Button API of requestPermissionsFromUser.
          Button('Request user authorization')
            .fontSize(20)
            .onClick(() => {
              let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
              let context: Context = this.getUIContext().getHostContext() as common.UIAbilityContext;
              try {
                // Add the ohos.permission.READ_CALENDAR and ohos.permission.WRITE_CALENDAR permissions to the module.json5 file.
                atManager.requestPermissionsFromUser(context,
                  ['ohos.permission.READ_CALENDAR', 'ohos.permission.WRITE_CALENDAR'],
                  (err: BusinessError, data: PermissionRequestResult) => {
                    if (err) {
                      hilog.error(0x0000, 'testTag', 'failed in requesting Permissions from user : %{public}d %{public}s',
                        err.code, err.message);
                    } else {
                      hilog.info(0x0000, 'testTag', 'data permissions: %{public}s', data.permissions?.join(','));
                      hilog.info(0x0000, 'testTag', 'data authResults: %{public}s', data.authResults?.join(','));
                      hilog.info(0x0000, 'testTag', 'data dialogShownResults: %{public}s', data.dialogShownResults?.join(','));
                    }
                  });
              } catch (err) {
                hilog.error(0x0000, 'testTag', 'error: %{public}d %{public}s', err.code, err.message);
              }
            })
  
          // Build an instance of the FunctionalButton component.
          FunctionalButton({
            params: {
              // OpenType.PERMISSION_SETTING indicates that the button is used to set permissions.
              openType: functionalButtonComponentManager.OpenType.PERMISSION_SETTING,
              label: 'Permission settings',
              permissionListParam: ['ohos.permission.READ_CALENDAR', 'ohos.permission.WRITE_CALENDAR'],
              // Adjust the button style.
              styleOption: {
                styleConfig: new functionalButtonComponentManager.ButtonConfig()
                  .fontSize(20)
              }
            },
            // When OpenType is set to PERMISSION_SETTING, the callback must be onPermissionSetting.
            controller: new functionalButtonComponentManager.FunctionalButtonController().onPermissionSetting((err,
              data) => {
              if (err) {
                // Error processing.
                hilog.error(0x0000, 'testTag', 'Failed to set permission, error: %{public}d %{public}s', err.code, err.message);
                return;
              }
              // Success processing.
              hilog.info(0x0000, 'testTag', 'succeeded in setting permission ');
              let result = data.permissionResult;
              result.forEach(res => {
                hilog.info(0x0000, 'testTag', 'data: %{public}s', String(res));
              });
            })
          })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
  - Set **openType** to **functionalButtonComponentManager.OpenType.PERMISSION_SETTING** to specify the purpose of the button as to set the permission.
  - Set **controller** to **new functionalButtonComponentManager.FunctionalButtonController().onPermissionSetting**.
  - You can use the custom **Modifier** to set the button style. For details, please refer to the [example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#example-1-using-a-custom-modifier-to-set-the-style-for-a-scenario-specific-button).
    For details about other parameters, please refer to [FunctionalButton (Button Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton).
