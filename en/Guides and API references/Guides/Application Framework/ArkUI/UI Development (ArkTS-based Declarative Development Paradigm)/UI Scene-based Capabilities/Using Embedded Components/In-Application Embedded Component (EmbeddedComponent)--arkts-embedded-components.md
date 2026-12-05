---
title: "In-Application Embedded Component (EmbeddedComponent)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-embedded-components
fileName: arkts-embedded-components
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Scene-based Capabilities > Using Embedded Components"
updated: "2026-12-02 11:51:35"
---
# In-Application Embedded Component (EmbeddedComponent)

The **EmbeddedComponent** allows the current page to embed UI content provided by other EmbeddedUIExtensionAbility instances within the same app. These UIs run in independent processes, offering higher security and stability.

The **EmbeddedComponent** is primarily used for cross-module, cross-process embedded UI integration. Its core objective is to improve application flexibility and user experience through modular design.

Be aware of the component's usage constraints and lifecycle management to maximize its benefits in application architecture.

#### Basic Concepts

- [EmbeddedComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component)
  The **EmbeddedComponent** enables embedding UI content from another EmbeddedUIExtensionAbility within the same application. It supports modular development scenarios requiring process isolation, allowing flexible UI design by integrating specific functionalities or interfaces into another page.
- [EmbeddedUIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-embeddeduiextensionability)
  Defined and used in the provider app to implement cross-process UI embedding. By default, it can only be started by a UIAbility of the same app (starting from API version 26.0.0, cross-app startup is supported when specific permission conditions are met. For details, see Constraints - Applicable Scope), and it must be used in scenarios where multi-process permissions are enabled.

#### Constraints

- Device Requirements
  The **EmbeddedComponent** is supported only on devices that support [EmbeddedUIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-embeddeduiextensionability).
- Applicable Scope
  The **EmbeddedComponent** can only be used in a [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability), and the EmbeddedUIExtensionAbility being started must belong to the same app as the UIAbility. Starting from API version 26.0.0, if the app to which the **EmbeddedComponent** belongs has applied for the ohos.permission.SUPPORT_CROSS_APP_EMBED_FOR_OA permission (this permission can only be applied for by enterprise normal apps), and the [appIdentifier](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application#what-is-appidentifier) of that app is included in the app list supported by the EmbeddedUIExtensionAbility (that is, the appIdentifierAllowList attribute of the [extensionAbilities tag](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#extensionabilities)), the **EmbeddedComponent** is allowed to start the EmbeddedUIExtensionAbility across apps.
- Attribute Restrictions
  The **EmbeddedComponent** supports [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), with default and minimum width and height values set to 10 vp.
  The following width- and height-related attributes are not supported:
  "[constraintSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#constraintsize)", "[aspectRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-layout-constraints#aspectratio)", "[layoutWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#layoutweight)", "[flexBasis](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-flex-layout#flexbasis)", "[flexGrow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-flex-layout#flexgrow)", and "[flexShrink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-flex-layout#flexshrink)".
- Event handling
  Event information related to screen coordinates is converted based on the position, width, and height of the **EmbeddedComponent**, before being passed to the EmbeddedUIExtensionAbility for processing.
  The **EmbeddedComponent** does not support universal events such as the [click event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click). It only supports the [onTerminated](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component#onterminated) event and the [onError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component#onerror) event. Starting from API version 26.0.0, the [onDrawReady](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component#ondrawready) event is also supported.

#### Focus Behavior

Before API version 26.0.0, when the **EmbeddedComponent** gained focus, the focus within the EmbeddedUIExtensionAbility process it started was directly dispatched to the first focusable child node. Starting from API version 26.0.0,

1. If focus moves from outside to the EmbeddedUIExtensionAbility, focus is normally dispatched to the first focusable child node.
2. If focus is transferred to the EmbeddedUIExtensionAbility due to page level switching, the same rule as the UIAbility applies. When either starts a hierarchical page and that page has neither set [defaultFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#defaultfocus9) nor [actively requested focus](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#active-focus-acquisitionloss), focus remains on the root container and is not dispatched to child nodes.

#### Scenario Example

This example demonstrates the basic usage of the **EmbeddedComponent** and EmbeddedUIExtensionAbility.

**Host Page**

The add-on home page is the host page for the **EmbeddedComponent**, responsible for loading and displaying the content of the embedded UI extension capability. The following is a complete implementation example of an add-on home page.

```
import { Want } from '@kit.AbilityKit';

@Component
export struct Embedded {
  @State message: string = 'Message: ';
  private want: Want = {
    bundleName: 'com.samples.uiextensionandaccessibility',
    abilityName: 'ExampleEmbeddedAbility',
  };
  build() {
    // ...
      Row() {
        Column() {
          Text(this.message).fontSize(30)
          EmbeddedComponent(this.want, EmbeddedType.EMBEDDED_UI_EXTENSION)
            .width('100%')
            .height('90%')
            .onTerminated((info) => {
              // onTerminated is triggered when the terminateSelfWithResult button is clicked on the extension page.
              this.message = `Termination: code = ${info.code} , want = ${JSON.stringify(info.want)}`;
            })
            .onError((error) => {
              // onError is triggered on failure or exception.
              this.message = `Error: code = ${error.code}`;
            })
            .onDrawReady(() => {
              // Starting from API version 26.0.0, the onDrawReady callback is triggered when the launched EmbeddedUIExtensionAbility draws the first frame.
            })
        }
        .width('100%')
      }
      .height('100%')
      // ...
  }
}
```

In an ArkTS project, the implementation code of the EmbeddedUIExtensionAbility is typically located in the ets/extensionability directory of the project. For example, the ExampleEmbeddedAbility.ets file is located in the ./ets/extensionability/ directory.

Key considerations for implementing the host page:

- Multi-process model check
  Check whether the device has multi-process mode enabled during application startup. Provide clear error messages or guidance if it is disabled.
- Exception handling
  Use the [onError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component#onerror) event to handle errors during embedded ability loading or execution.
- Lifecycle management
  Manage the lifecycle of the **EmbeddedComponent** to ensure proper resource cleanup.
- Style configuration
  Properly configure the size and position of the **EmbeddedComponent** to display embedded UIs as expected.

**Provider Application Lifecycle Implementation**

The provider application implements embedded UI extension abilities. Below is an example lifecycle implementation:

```
import { EmbeddedUIExtensionAbility, UIExtensionContentSession, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG: string = '[ExampleEmbeddedAbility]'

export default class ExampleEmbeddedAbility extends EmbeddedUIExtensionAbility {
  onCreate() {
    hilog.info(0x0000, TAG, '%{public}s', `onCreate`);
  }

  onForeground() {
    hilog.info(0x0000, TAG, '%{public}s',  `onForeground`);
  }

  onBackground() {
    hilog.info(0x0000, TAG, '%{public}s', `onBackground`);
  }

  onDestroy() {
    hilog.info(0x0000, TAG, '%{public}s', `onDestroy`);
  }

  onSessionCreate(want: Want, session: UIExtensionContentSession) {
    hilog.info(0x0000, TAG, '%{public}s', `onSessionCreate, want: ${JSON.stringify(want)}`);
    let param: Record<string, UIExtensionContentSession> = {
      'session': session
    };
    let storage: LocalStorage = new LocalStorage(param);
    // Load the Extension.ets page content.
    session.loadContent('pages/EmbeddedComponent/Extension', storage);
  }

  onSessionDestroy(session: UIExtensionContentSession) {
    hilog.info(0x0000, TAG, '%{public}s', `onSessionDestroy`);
  }
}
```

Key implementation details:

- Lifecycle stages
  [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#oncreate) → [onForeground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#onforeground): the complete flow from EmbeddedUIExtensionAbility initialization to visibility;
  [onBackground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#onbackground) → [onForeground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#onforeground): state transition during foreground-background switching;
  [onDestroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#ondestroy): the resource cleanup point when the EmbeddedUIExtensionAbility is destroyed.
- Session management
  [onSessionCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#onsessioncreate): creates an independent storage context and loads the UI;
  [onSessionDestroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#onsessiondestroy): handles cleanup when the session ends (for example, when the user actively closes it).
- Context passing
  Implements cross-component passing of [UIExtensionContentSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession) through [LocalStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage);
  Uses the [loadContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession#loadcontent) method to bind the ArkTS page to the extension capability context.

**Entry Page**

The following is an implementation of the entry component of the provider application, which demonstrates how to use **UIExtensionContentSession** and how to exit the embedded page and return the result through a button click event. This code file needs to be declared in the **main_pages.json** configuration file.

```
import { UIExtensionContentSession } from '@kit.AbilityKit';

@Entry()
@Component
struct Extension {
  @State message: string = 'EmbeddedUIExtensionAbility Index';
  private storage: LocalStorage | undefined = this.getUIContext().getSharedLocalStorage();
  private session: UIExtensionContentSession | undefined = this.storage?.get<UIExtensionContentSession>('session');

  build() {
    Column() {
      Text(this.message)
        .fontSize(20)
        .fontWeight(FontWeight.Bold)
      Button('terminateSelfWithResult').fontSize(20).onClick(() => {
        // Call terminateSelfWithResult to exit when the button is clicked.
        this.session?.terminateSelfWithResult({
          resultCode: 1,
          want: {
            bundleName: 'com.samples.uiextensionandaccessibility',
            abilityName: 'ExampleEmbeddedAbility',
          }
        });
      })
    }.width('100%').height('100%')
  }
}
```

Key considerations for implementing the entry page:

1. Session management
  Properly obtain and use the **UIExtensionContentSession** instances to ensure communication with the host application.
2. Result return
  When returning results to the host through **terminateSelfWithResult**, specify:
  - **resultCode**: result code.
  - **want**: recipient of the result.
3. Page lifecycle
  Manage the lifecycle of the entry page to ensure proper resource cleanup.
4. Style configuration
  Properly configure page element styles to display the page as expected.

**Configuration**

To enable embedded UI extension abilities, configure the application's configuration file.

Add the **ExampleEmbeddedAbility** configuration under the **extensionAbilities** tag in the **module.json5** file:

```
{
  "name": "ExampleEmbeddedAbility",
  "srcEntry": "./ets/extensionability/ExampleEmbeddedAbility.ets",
  "type": "embeddedUI"
}
```

**Expected Results**

1. Start the application on the device that supports **EmbeddedUIExtensionAbility**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/UU5-9EegRR6jvXBnOU_6cw/en-us_image_0000002800109440.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=D966862AE9FA416112A04B34E358BAEA86464622076679DEBCD955EAA9203B1E)
2. Clicking the **terminateSelfWithResult** button hides the provider content and displays **onTerminated** information.
