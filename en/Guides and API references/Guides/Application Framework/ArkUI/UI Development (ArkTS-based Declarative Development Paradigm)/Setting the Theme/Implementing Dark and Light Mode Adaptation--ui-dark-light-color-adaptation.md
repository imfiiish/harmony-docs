---
title: "Implementing Dark and Light Mode Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-dark-light-color-adaptation
fileName: ui-dark-light-color-adaptation
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Setting the Theme"
updated: "2026-12-02 11:50:12"
---
# Implementing Dark and Light Mode Adaptation

#### Overview

To enhance user experience, applications should adapt to the system's dark and light modes. There are two primary scenarios for implementing this adaptation:

[Following the system's color mode](#following-the-systems-color-mode)

[Setting the color mode independently](#setting-the-color-mode-independently)

#### Following the System's Color Mode

1. Color Adaptation
  - Custom Resource Implementation
    Create a **dark** folder under the **resources** directory and add a **color.json** file to define dark mode color resources. For details, see [Resource Categories and Access](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access).
    Figure 1 Structure of the resources directory
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/rK79FU7PQw-a43MUGNiuGg/en-us_image_0000002800109410.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=3280E13B8ADD40024E1950107D197DECD69706359587EB1B0754037FE5E9E23B)
    The following is the example configuration:
    **base/element/color.json** file:
    ```
    {
      "color": [
        {
          "name": "app_title_color",
          "value": "#000000"
        }
      ]
    }
    ```
    **dark/element/color.json** file:
    ```
    {
      "color": [
        {
          "name": "app_title_color",
          "value": "#FFFFFF"
        }
      ]
    }
    ```
  - System Resource Implementation
    You can use [system-provided resources](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access#system-resources), which automatically adapt to different configurations including the device type and dark or light mode. The same resource ID can have different values under these configurations. This means you don't need to create separate color resources for dark and light modes. Instead, you can reference system resources to maintain a consistent look. For example, to set your application's text color, simply use:
    ```
    Text('Use system-defined colors')
      .fontColor($r('sys.color.ohos_id_color_text_primary'))
    ```
2. Image Resource Adaptation
  To adapt images to dark and light modes, use resource qualifier directories. Specifically, place images with the same name in the **dark/media** directory. Reference these images using the [$r](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-resource#r) syntax based on their **key** values. The system will automatically load the appropriate image based on the current mode.
  For SVG icons, use the [fillColor](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-graphics-display#displaying-vector-images) attribute with system resources to dynamically adjust their appearance for dark and light modes, eliminating the need for separate image sets.
  ```
  Image($r('app.media.pic_svg'))
    .width(50)
    .fillColor($r('sys.color.ohos_id_color_text_primary'))
  ```
3. Web Component Adaptation
  The **Web** component supports dark color mode configuration. For details, see [Setting the Dark Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-set-dark-mode).
4. Custom node adaptation
  Custom nodes **BuilderNode** and **ComponentContent** require manual propagation of system environment change events to trigger complete node updates. For implementation details, see [updateConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#updateconfiguration12).
  ```
  // Record the created custom node object.
  const builderNodeMap: BuilderNode<[Params]>[] = [];
  
  class MyFrameCallback extends FrameCallback {
    onFrame() {
      updateColorMode();
    }
  }
  
  function updateColorMode() {
    builderNodeMap.forEach((value, index) => {
      // Notify the BuilderNode of the environment changes to trigger switching between light and dark modes.
      value.updateConfiguration();
    })
  }
  // ...
    aboutToAppear(): void {
      // ...
          this.getUIContext()?.postFrameCallback(new MyFrameCallback());
      // ...
    }
  ```
5. Listening for Color Mode Switching Events
  Applications can listen for system color mode changes and perform custom logic, such as initializing resources of other types. When an application uses [setColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#setcolormode18) to manually set the color mode, it will not receive the **onConfigurationUpdate** callback. Except for this case, this listener remains effective regardless of whether the application follows the system's color mode changes.
  a. Obtain the current color mode of the application during the [onCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#oncreate) lifecycle of AbilityStage and save it to [AppStorage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management#appstorage).
  ```
  onCreate(): void {
    // ...
    AppStorage.setOrCreate('currentColorMode', this.context.config.colorMode);
  }
  ```
  b. Obtain the latest color mode in the [onConfigurationUpdate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#onconfigurationupdate) lifecycle of AbilityStage and update it to AppStorage.
  ```
  onConfigurationUpdate(newConfig: Configuration): void {
    AppStorage.setOrCreate('currentColorMode', newConfig.colorMode);
    hilog.info(0x0000, 'testTag', 'the newConfig.colorMode is %{public}s', JSON.stringify(AppStorage.get('currentColorMode')) ?? '');
  }
  ```
  c. In the page, use [@StorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage#storageprop) + [@Watch](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-watch) to obtain the current latest color and listen for changes in the device's dark mode.
  ```
  @StorageProp('currentColorMode') @Watch('onColorModeChange') currentMode: number =
    ConfigurationConstant.ColorMode.COLOR_MODE_LIGHT;
  ```
  d. Update the state variable in the [aboutToAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear) initialization function based on the current color mode.
  ```
  aboutToAppear(): void {
    // ...
    if (this.currentMode == ConfigurationConstant.ColorMode.COLOR_MODE_LIGHT) {
      // Resource initialization logic for light mode
      // ...
    } else {
      // Resource initialization logic for dark mode
      // ...
    }
  }
  ```
  e. Implement the same logic in the @Watch callback function.
  ```
  onColorModeChange(): void {
    if (this.currentMode == ConfigurationConstant.ColorMode.COLOR_MODE_LIGHT) {
      // Resource initialization logic for light mode
    // ···
    } else {
      // Resource initialization logic for dark mode
    // ···
    }
  }
  ```
6. Partial Adaptation
  Using [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme), you can set three [color modes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-blur-style#themecolormode): follow the system, light mode, and dark mode.
  Within the scope of [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme), the style resource values of components are read from the corresponding dark/light mode system and application resources based on the specified mode. This indicates that, within the scope of WithTheme, the color scheme of components is adjusted according to the specified dark/light mode. For details, see [Setting the Color Mode for Application Pages](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/theme-skinning#setting-the-color-mode-for-application-pages).

#### Setting the Color Mode Independently

By default, applications follow the system's color mode. When configured this way, the application's color mode becomes fixed and no longer follows system changes.

If an application is not specifically adapted for dark mode, directly following the system settings may cause display issues in dark mode. As a workaround, this method can be used to lock the application in light mode.

```
onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
  try {
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onCreate');
    this.context.getApplicationContext().setColorMode(ConfigurationConstant.ColorMode.COLOR_MODE_LIGHT);
  } catch (err) {
    hilog.error(DOMAIN, 'testTag', 'Failed to set colorMode. Cause: %{public}s', JSON.stringify(err));
  }
  hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onCreate');
}
```

#### System Rules for Determining the Application Color Mode

1. If the application calls the **setColorMode** API, its effect takes precedence.
2. If the application does not call the **setColorMode** API:
  - If there are dark resources in the **dark** directory of the application project, system components automatically switch to dark mode.
  - If no dark resources are available, system components maintain light color appearances in dark mode.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/_Je5OLbkQ_6P1kSQMsmC2w/en-us_image_0000002828549307.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=24432756500591029EE4DBEF5EF51BE05DFFDB5ECBE91506249699CC91CED0D4)

If your application is built using system components or colors and needs to synchronize with the system's color mode, refer to the following example to modify your code and ensure proper application behavior.

```
onCreate(): void {
  try {
    this.context.getApplicationContext().setColorMode(ConfigurationConstant.ColorMode.COLOR_MODE_NOT_SET);
  } catch (e) {
    hilog.error(DOMAIN, 'EntryAbility', `setColorMode failed, error: ${JSON.stringify(e)}`);
  }
  // ...
}
```

#### Recommendations and Precautions

- Recommended Approach
  Use the AbilityStage listener callback [onConfigurationUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#onconfigurationupdate) or Ability listener callback [onConfigurationUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-ability#abilityonconfigurationupdate) to proactively listen for system code mode changes. Execute specific service logic by binding state variables when color mode changes.
- Not Recommended Approach
  Avoid adapting to color mode changes through function return values in attribute settings that rely on re-executing attribute setting code during the color mode switching process. Incorrect usage:
  ```
  getResource() : string {
    // Obtain the system color mode.
    if (colorMode == "dark") {
      return "#FF000000"
    } else {
      return "#FFFFFFFF"
    }
  }
  // ... other code ...
  build() {
    // ... other code ...
    Button.backgroundColor(this.getResource())
    // ... other code ...
  }
  ```
  The approach described in the preceding example relies on re-executing attribute setting code during the mode switching process. As the system evolves and performance optimizations are implemented, there is no guarantee that all attribute code will be re-executed. In most hot update scenarios, re-executing all page construction and attribute setting code is clearly redundant and inefficient.

#### Optimizing Color Mode Switching Overhead

By default, color mode switching requires a full redraw, including resetting attributes for all components. The performance overhead increases linearly with application UI complexity.

Starting from API version 20, the system provides an optimized color mode switching mechanism. You can enable this capability by adding the [metadata](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#metadata) configuration item to reduce overhead during mode transitions.

When configuring **metadata**, ensure that color mode switching is not implemented through function return values in attribute settings.

Starting from API version 26.0.0, the four advanced components — [HdsNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation), [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination), [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs), and [HdsListItemCard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdslistitemcard) — support high‑performance light‑dark theme switching. Prior to API version 26.0.0, these four advanced components had not been adapted. For their color‑related properties, you needed to use the [listener callbacks provided by AbilityStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#onconfigurationupdate) or [those proviced by Ability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-ability#abilityonconfigurationupdate) to handle theme changes.

1. Enable color mode switching optimization through **metadata**.
  To reduce color mode switching overhead, add the **metadata** field to the **module.json5** file and ensure proper adaptation of component attributes:
  ```
  "metadata": [
    {
      "name": "configColorModeChangePerformanceInArkUI",
      "value": "true"
    }
  ]
  ```
2. Ensure proper adaptation of your application's custom behavior.
  After enabling color mode switching optimization, frontend code and attribute settings are not re-executed during mode switching. Only essential attributes are updated and redrawn. If your application relies on function-based attribute settings to handle mode changes, this adaptation approach will no longer work. You must implement proper adaptation before enabling the optimization. For detailed guidance, see [Recommendations and Precautions](#recommendations-and-precautions). Below are three typical adaptation scenarios:

- Returning different resource values based on the current color mode
  After enabling the optimization, you can actively listen for system color mode changes using either the AbilityStage's callback [onConfigurationUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#onconfigurationupdate) or the Ability's callback [onConfigurationUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-ability#abilityonconfigurationupdate), and update the text color accordingly. Example:
  ```
  // EntryAbility.ets
  import { Configuration, UIAbility } from '@kit.AbilityKit';
  
  export default class EntryAbility extends UIAbility {
  
    onConfigurationUpdate(newConfig: Configuration): void {
      AppStorage.setOrCreate('colorMode', newConfig.colorMode);
    }
  }
  ```
  ```
  // Index.ets
  import { ConfigurationConstant } from '@kit.AbilityKit';
  
  @Entry
  @Component
  struct MainPage {
    @StorageLink('colorMode') @Watch('colorModeChange') colorMode: ConfigurationConstant.ColorMode = ConfigurationConstant.ColorMode.COLOR_MODE_NOT_SET;
    @State textColor: Resource = $r("app.color.color_light");
  
    colorModeChange() {
      if (this.colorMode === ConfigurationConstant.ColorMode.COLOR_MODE_LIGHT) {
        this.textColor = $r("app.color.color_light")
      } else {
        this.textColor = $r("app.color.color_night")
      }
    }
  
    build() {
      Column() {
        Text('fontColor')
          .fontColor(this.textColor)
      }
    }
  }
  ```
- Returning different resource values based on a custom theme mode
  fter enabling the optimization, you need to bind both the text content and the text color of the **Text** component to state variables. When a color mode switch event occurs, update the component attributes through those state variables. Example:
  ```
  // ResourceTheme.ets
  export enum ThemeMode {
    mode1 = 0,
    mode2
  }
  
  export class ResourceTheme {
    fontColor: ResourceColor = this.getColor();
    themeMode: ThemeMode = ThemeMode.mode1;
  
    setThemeMode(mode: ThemeMode) {
      this.themeMode = mode
    }
    getThemeMode(): ThemeMode {
      return this.themeMode
    }
    getColor(): ResourceColor {
      if (this.themeMode === ThemeMode.mode1) {
        return $r("app.color.color_light")
      } else {
        return $r("app.color.color_night")
      }
    }
  }
  ```
  ```
  // Index.ets
  import { ConfigurationConstant } from '@kit.AbilityKit';
  import { ResourceTheme, ThemeMode } from './ResourceTheme';
  
  @Entry
  @Component
  struct MainPage {
    @StorageLink('colorMode') @Watch('colorModeChange') colorMode: ConfigurationConstant.ColorMode = ConfigurationConstant.ColorMode.COLOR_MODE_NOT_SET;
    resourceTheme = new ResourceTheme();
    @State textColor: ResourceColor = this.resourceTheme.getColor();
    @State textContent: string = this.resourceTheme.getThemeMode().toString();
  
    colorModeChange() {
      if (this.colorMode === ConfigurationConstant.ColorMode.COLOR_MODE_LIGHT) {
        this.resourceTheme.setThemeMode(ThemeMode.mode1)
      } else {
        this.resourceTheme.setThemeMode(ThemeMode.mode2)
      }
      this.textContent = this.resourceTheme.getThemeMode().toString()
      this.textColor = this.resourceTheme.getColor()
    }
  
    build() {
      Column() {
        Text('ThemeMode is ' + this.textContent)
          .fontColor(this.textColor)
      }
    }
  }
  ```
- Returning different resource values based on a member variable's value
  After enabling the optimization, you need to bind the text color attribute to a state variable. During a color mode switch, update the state variable via a callback so that attribute changes are applied on the next mode switch. Example:
  ```
  // Index.ets
  import { ConfigurationConstant } from '@kit.AbilityKit';
  
  @Entry
  @Component
  struct MainPage {
    mode: number = 0;
    @StorageLink('colorMode') @Watch('colorModeChange') colorMode: ConfigurationConstant.ColorMode = ConfigurationConstant.ColorMode.COLOR_MODE_NOT_SET;
    @State textColor: Resource = $r("app.color.color_light");
  
    colorModeChange() {
      if (this.mode % 2 === 0) {
        this.textColor = $r("app.color.color_light")
      } else {
        this.textColor = $r("app.color.color_night")
      }
    }
  
    build() {
      Column() {
        Button('change mode')
          .onClick((event: ClickEvent) => {
            this.mode++
          })
        Text('fontColor')
          .fontColor(this.textColor)
      }
    }
  }
  ```

#### Using Color Inversion for Quick Dark Mode Adaptation

Starting from API version 20, for applications with a large existing codebase that have already partially adapted to dark mode via [resource configuration](#following-the-systems-color-mode) or [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme) approaches, you can use the system's built‑in color inversion capability to quickly achieve full dark‑mode adaptation.

While offering less granular control compared to resource configuration and theme modes, color inversion significantly reduces adaptation effort and prevents application package size growth from extensive resource definitions. This method provides visually acceptable results in most scenarios.

- The color inversion capability requires enabled color mode switching overhead optimization.
- In cross-process scenarios, if you want to use the color inversion capability, both the UIExtensionAbility and the host of the corresponding UIExtensionAbility need to be adapted simultaneously. For details about the APIs related to the UIExtensionAbility host, see @ohos.arkui.uiExtension (uiExtension).

1. Implement color inversion.
  The ArkUI framework introduces the [OH_ArkUI_SetForceDarkConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#oh_arkui_setforcedarkconfig) API in API version 20. This feature automatically applies color inversion based on your custom algorithms during color mode switching. The inversion only affects color attributes set with non-resource values; when colors are defined via $r references, resource file configurations take precedence.
  This capability proves particularly useful when applications require multiple color attribute configurations but lack comprehensive dark mode resource definitions.
  - Before calling **OH_ArkUI_SetForceDarkConfig**, ensure that [OH_ArkUI_QueryModuleInterfaceByName(ARKUI_NATIVE_NODE, "ArkUI_NativeNodeAPI_1")](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-h#oh_arkui_querymoduleinterfacebyname) is loaded.
  - The **OH_ArkUI_SetForceDarkConfig** API must be called in the UI thread before node creation. **After a page is created, dynamically modifying the application's color inversion capability status via this API is not supported.**
  - The **OH_ArkUI_SetForceDarkConfig** API takes effect only at the process level. Different instances cannot use different color inversion algorithms.
  - The **OH_ArkUI_SetForceDarkConfig** API supports only C API implementation. This design avoids significant cross-language call overhead during frequent color mode transitions.
  - If a component has an invalid color value or **undefined** configured, the color inversion capability will not take effect.
  This example demonstrates the fundamental usage of the **OH_ArkUI_SetForceDarkConfig** API. Configure a custom color inversion algorithm based on actual scenarios to display appropriate color values during color mode transitions.
  ```
  OH_ArkUI_SetForceDarkConfig(nullptr, true, ArkUI_NodeType::ARKUI_NODE_UNDEFINED, nullptr); // Apply the default system color inversion algorithm to all components.
  ```
  ```
  // Use the color inversion capability when creating components on the ArkTS side.
  // By default, the default color inversion algorithm is applied to all components. Text colors invert during theme switching.
  build() {
    // ... other code ...
    Text("Test color inversion algorithm")
      .fontColor(Color.Black)
    // ... other code ...
  }
  ```
  The **OH_ArkUI_SetForceDarkConfig** API supports various configuration modes.
  ```
  // Custom color inversion algorithm function.
  uint32_t colorInvertFunc(uint32_t color) {
    return ~color;
  }
  OH_ArkUI_SetForceDarkConfig(nullptr, true, ArkUI_NodeType::ARKUI_NODE_UNDEFINED, colorInvertFunc); // Apply the custom inversion algorithm to all components.
  ```
  ```
  OH_ArkUI_SetForceDarkConfig(nullptr, false, ArkUI_NodeType::ARKUI_NODE_UNDEFINED, nullptr); // Disable color inversion for all components. The original system logic is used.
  ```
  ```
  OH_ArkUI_SetForceDarkConfig(nullptr, true, ArkUI_NodeType::ARKUI_NODE_TEXT, nullptr); // Apply the default inversion algorithm only to text components.
  ```
  ```
  // Custom color inversion algorithm function.
  uint32_t colorInvertFunc(uint32_t color) {
    return ~color;
  }
  OH_ArkUI_SetForceDarkConfig(nullptr, true, ArkUI_NodeType::ARKUI_NODE_TEXT, colorInvertFunc); // Apply the custom inversion algorithm only to text components.
  ```
  - Global disabling of inversion cannot coexist with component‑specific inversion.
  - Global enabling of inversion cannot coexist with component‑specific disabling.
2. Understand the following color inversion priority order that the system follows when applying color treatments:
  a. Dark mode color resources
  b. Component-specific inversion algorithms
  c. Global inversion algorithms
3. Implement the inversion escape mechanism.
  Starting from API version 21, you can use the [allowForceDark](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-allow-force-dark#allowforcedark) attribute as an escape mechanism to disable automatic color inversion for specific components, preserving their original appearance during theme transitions.
