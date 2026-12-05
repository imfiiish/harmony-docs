---
title: "Service Updates Authorization Code Button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/scenario-fusion-button-atomic-getservicecode
fileName: scenario-fusion-button-atomic-getservicecode
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Scenario Fusion > Scenario-specific Buttons"
updated: "2026-11-19 02:50:26"
---
# Service Updates Authorization Code Button

#### Use Cases

The service updates authorization code button is supported since version 6.0.0 (20).

The service updates authorization code button enables retrieval of a system-generated dynamic authorization code, which can be used to push service updates. In your atomic service, you need to set **OpenType** of the scenario-specific button component to **REQUEST_SUBSCRIBE_MESSAGE** on the page. After a user taps the button, the authorization code can be obtained through the **onRequestSubscribeMessage** callback.

- This button is available only for atomic services. For other scenarios, error code [10004](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion#section10004-system-internal-error) or [10008](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scenario-fusion#section10008-caller-not-an-atomic-service) will be returned.
- An authorization code obtained through the service updates authorization code button is unique within the service process. You must use this code to update a user's service status later.
- The platform will perform checks on the button component, including whether it misleads users into tapping or obtains the code through a button unrelated to the service updates scenario.

#### Prerequisites

- For details, please refer to [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-preparations).
- [Apply for the permission on the service updates message capability](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-timeline#section592010820304).
- The service updates scenario in your atomic service supports obtaining an authorization code using the service updates authorization code button at the frontend.

#### Constraints

The service updates authorization code button is available on phones and tablets, and newly supports PCs/2-in-1 devices from version 6.1.0(23) onwards.

#### Display Effect

A user taps the **Get service updates by authorization code** button to obtain an authorization code.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/_JtBRg2yTUyT84PoBPLzXA/en-us_image_0000002816266871.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFDA3DB11094E9F7A18D0272F03B935C93F8B42123E83066795C9268F12FD340)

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
    build() {
      Row() {
        Column() {
          // Build an instance of the FunctionalButton component.
          FunctionalButton({
            params: {
              // OpenType.REQUEST_SUBSCRIBE_MESSAGE indicates that the button is used to obtain an authorization code for service updates.
              openType: functionalButtonComponentManager.OpenType.REQUEST_SUBSCRIBE_MESSAGE,
              label: 'Get service updates by authorization code',
              // The subSceneId parameter is mandatory to obtain a service updates authorization code.
              subSceneId: '',
              // Adjust the button style.
              styleOption: {
                styleConfig: new functionalButtonComponentManager.ButtonConfig()
                  .fontSize(20)
              }
            },
            // When OpenType is set to REQUEST_SUBSCRIBE_MESSAGE, the callback must be onRequestSubscribeMessage.
            controller: new functionalButtonComponentManager.FunctionalButtonController()
              .onRequestSubscribeMessage((err, data) => {
                if (err) {
                  // Error processing.
                  hilog.error(0x0000, 'testTag', 'Failed to request subscribe message, error: %{public}d %{public}s', err.code, err.message);
                  return;
                }
                // Success processing.
                hilog.info(0x0000, 'testTag', 'succeeded in requesting subscribe message');
                // Process the service updates code.
                let code = data.code;
              })
          })
        }.width('100%')
        .padding({ left: 16, right: 16 })
      }.height('100%')
    }
  }
  ```
  - Set **openType** to **functionalButtonComponentManager.OpenType.REQUEST_SUBSCRIBE_MESSAGE** to specify the purpose of the button as to obtain an authorization code for service updates.
  - The **subSceneId** parameter is mandatory in the service updates authorization code scenario. For details, see [Service Updates Scenario Templates](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-timeline#section442012142311).
  - Set **controller** to **new functionalButtonComponentManager.FunctionalButtonController().onRequestSubscribeMessage**.
  - You can use the custom **Modifier** to set the button style. For details, please refer to the [example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#example-1-using-a-custom-modifier-to-set-the-style-for-a-scenario-specific-button).
  For details about other parameters, please refer to [FunctionalButton (Button Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbutton).
