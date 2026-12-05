---
title: "Avatar Selection Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-chooseavatar
fileName: scenario-fusion-button-chooseavatar
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario-specific Buttons"
updated: "2026-12-02 11:48:47"
---
# Avatar Selection Button

#### Use Cases

You can call the avatar selection component to promptly show the avatar selection page for a user, so the user can select an avatar such as the one associated with their HUAWEI ID.

Run the sample code and tap the avatar selection button. The selection page is displayed for you. For details, please refer to [Obtaining the Avatar and Nickname](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-avatar-nickname).

#### Prerequisites

For app development, please refer to [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-avatar-nickname#prerequisites).

For atomic service development, please refer to [Prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-avatar-nickname-button#prerequisites).

#### Development Procedure

1. Import the Scenario Fusion Kit module and related common modules.
  ```
  import { FunctionalButton, functionalButtonComponentManager } from '@kit.ScenarioFusionKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Declare FunctionalButton in the container, set **openType** for the button, and configure the callback.
  ```
  @Entry
  @Component
  struct Index {
    // Add the account.png file to the /resources/base/media/ directory. Otherwise, an error message will be displayed, indicating that the file cannot be found.
    @State url: ResourceStr = $r('app.media.account');
  
    build() {
      Column() {
        // Build an instance of the FunctionalButton component.
        FunctionalButton({
          params: {
            // OpenType.CHOOSE_AVATAR indicates that the button is used to select an avatar.
            openType: functionalButtonComponentManager.OpenType.CHOOSE_AVATAR,
            label: '',
            // Adjust the button style.
            styleOption: {
              styleConfig: new functionalButtonComponentManager.ButtonConfig()
                .type(ButtonType.Normal)
                .backgroundImage(this.url)
                .backgroundImageSize(ImageSize.Cover)
                .width(80)
                .height(80)
                .backgroundColor('#E5E5E5')
            }
          },
          // When OpenType is set to CHOOSE_AVATAR, the callback must be onChooseAvatar.
          controller: new functionalButtonComponentManager.FunctionalButtonController().onChooseAvatar((err, data) => {
            if (err) {
              // Error processing.
              hilog.error(0x0000, 'testTag', 'Failed to choose avatar, error: %{public}d %{public}s', err.code, err.message);
              return;
            }
            // Success processing.
            hilog.info(0x0000, 'testTag', 'succeeded in choosing avatar');
            this.url = data.avatarUri!;
          })
        })
      }
      .padding({ top: 200 })
      .height('100%')
      .width('100%')
    }
  }
  ```
  **Note:**
  - Set **openType** to **functionalButtonComponentManager.OpenType.CHOOSE_AVATAR** to specify the purpose of the button as to select an avatar.
  - Set **controller** to **new functionalButtonComponentManager.FunctionalButtonController().onChooseAvatar**.
  - If the call is successful, you can obtain the address of the selected avatar from **avatarUri** in the callback.
  - You can use the custom **Modifier** to set the button style. For details, please refer to the [example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#example-1-using-a-custom-modifier-to-set-the-style-for-a-scenario-specific-button).
  For details about other parameters, please refer to [FunctionalButton (Button Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton).
