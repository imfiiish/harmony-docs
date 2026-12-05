---
title: "Environment: Querying the Device Environment"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-environment
fileName: arkts-environment
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm State Management > State Management V1 > Application State Management"
updated: "2026-12-02 11:52:35"
---
# Environment: Querying the Device Environment

You may want your application to behave differently based on the device environment where the application is running, for example, switching to dark mode or a specific language. In this case, you need the **Environment** API for device environment query.

The **Environment** API is a singleton object created by the ArkUI framework at application startup, providing [AppStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage) with immutable primitive-type properties reflecting the application's runtime state.

The **Environment** API enables reading system environment variables and writing their values to AppStorage. You must access these values through AppStorage. For details, see [Environment Built-in Parameters](#environment-built-in-parameters).

Before reading this topic, you are advised to read [AppStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage).

#### Environment Built-in Parameters

| Key | Data Type | Description |
| --- | --- | --- |
| accessibilityEnabled | string | Whether to enable the accessibility screen reader. 'true' means enabled, and 'false' means disabled. |
| colorMode | [ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-environment-variables#colormode) | Color mode type. - **ColorMode.LIGHT**: light color. - **ColorMode.DARK**: dark color. |
| fontScale | number | Font scale. To enable the font scale to change with the system, set the [configuration](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file#configuration) tag. The default value follows the default system settings. |
| fontWeightScale | number | Font weight scale. The value range of **fontWeightScale** may vary on different systems or device models. The default value follows the default system parameter. |
| layoutDirection | [LayoutDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-environment-variables#layoutdirection) | Layout direction. **LayoutDirection.LTR**: from left to right. **LayoutDirection.RTL**: from right to left. |
| languageCode | string | System language code. The value must be in lowercase, for example, **zh**. The default value follows the default system settings. |

#### Constraints

**Environment** can be called only when [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) is specified. You call this API inside [runScopedTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#runscopedtask) to make context explicit. If the call is not made in a location where the UI context is explicit, no device environment data can be obtained.

```
import { UIAbility } from '@kit.AbilityKit';
import { window } from '@kit.ArkUI';

export default class EntryAbility extends UIAbility {
  onWindowStageCreate(windowStage: window.WindowStage) {
    windowStage.loadContent('pages/Index');
    let mainWindow = windowStage.getMainWindow();
    mainWindow.then(mainWindowInstance => {
      let uiContext = mainWindowInstance.getUIContext();
      // Call Environment in UIContext.runScopedTask to clarify the context.
      uiContext.runScopedTask(() => {
        Environment.envProp('languageCode', 'en');
      });
    });
  }
}
```

#### Use Scenarios

#### Accessing Environment Parameters from the UI

- Use Environment.[envProp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management#envprop10) to store device environment variables in AppStorage.
  ```
  // Store languageCode to AppStorage. The default value is en.
  Environment.envProp('languageCode', 'en');
  ```
- Obtain the value of languageCode in a custom component through [@StorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage#storageprop).
  ```
  @StorageProp('languageCode') lang: string = 'en';
  ```

The chain of updates is as follows: Environment > AppStorage > Component.

The application cannot modify environment variables. Therefore, @StorageProp is used to obtain them. In this way, even if environment variables are modified in the component, the modification is not synchronized back to AppStorage, affecting the result of obtaining the environment variables in other components.

```
// Store languageCode to AppStorage.
Environment.envProp('languageCode', 'en');

@Entry
@Component
struct UiEnvironment {
  @StorageProp('languageCode') languageCode: string = 'en';

  build() {
    Row() {
      Column() {
        // Obtain the current device language code.
        Text(this.languageCode)
          .fontSize(20)
          .margin(10)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/rRODztTZT0aQuVWx2yM-sQ/en-us_image_0000002800268760.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=1650DC0201C9FAF6C912FE88F1EF1D2E2DED35E3DF53D13AE875D9E3B2233CA2)

#### Using Environment in Application Logic

```
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN = 0x0001;
const TAG = 'environmentalProject';

// Store languageCode to AppStorage.
Environment.envProp('languageCode', 'en');
// Obtain the one-way bound languageCode variable from AppStorage.
const lang: SubscribedAbstractProperty<string> = AppStorage.prop('languageCode');

if (lang.get() === 'en') {
  // Replace $r('app.string.AppliedLogic_Hello') with the actual resource file. In this example, the value in the resource file is 'Hello!'.
  hilog.info(DOMAIN, TAG, `${$r('app.string.AppliedLogic_Hello')}`);
} else {
  hilog.info(DOMAIN, TAG, 'Hello!');
}
```
