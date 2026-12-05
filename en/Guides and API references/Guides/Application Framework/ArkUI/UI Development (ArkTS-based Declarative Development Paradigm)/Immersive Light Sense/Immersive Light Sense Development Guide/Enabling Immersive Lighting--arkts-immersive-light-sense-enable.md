---
title: "Enabling Immersive Lighting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-enable
fileName: arkts-immersive-light-sense-enable
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Immersive Light Sense > Immersive Light Sense Development Guide"
updated: "2026-12-02 11:51:24"
---
# Enabling Immersive Lighting

Immersive lighting can be enabled at application or component level, which you can select as needed. After immersive lighting is enabled, it consumes a large amount of GPU resources. For specific adaptation guidance, see [Power Consumption Optimization for Immersive Lighting](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-constraints). For other common issues after enablement, see [FAQs About Immersive Lighting](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-faq).

- To enable immersive light effect, ensure that the targetSdkVersion of the app is 26.0.0 or later. If your app needs to enable immersive light and be compatible with versions earlier than 26.0.0, see ArkTS API Compatibility Check.
- After immersive light sense is enabled:
  - The immersive light sense effect of the specified dialog components (AlertDialog, ActionSheet, CustomDialog, CalendarPickerDialog, DatePickerDialog, TimePickerDialog, TextPickerDialog, SelectionMenu, AlphabetIndexer dialog, and the text menu triggered by long press or double-tap after setting copyOption for Text) takes effect on the entire page.
  - The immersive light sense effect of the specified dialog APIs (PromptAction, ArkUI_NativeDialog, @ohos.promptAction (Dialog), Popup Control, Tips Control, Menu Control, and Semi-modal Transition) takes effect on the entire page.
  - The immersive light sense effect of Slider, Toggle, and Select takes effect on the entire page.
  - Other components take effect only in the title bar of Navigation/NavDestination or in the bottom TabBar with barPosition set to BarPosition.End in horizontal Tabs. Setting the immersive light sense effect in other areas does not take effect.
- For personalized configurations such as immersive system material color inversion, material color assignment, interactive deformation and light sense interactive feedback, and shadow switch, see Immersive System Material Visual Effects.

#### Comparison of Immersive Light Sense Enabling Methods

The following table compares the different enabling methods:

| Enabling Method | Supported Components | Description |
| --- | --- | --- |
| App-level | For the component list, see [MaterialState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate). | Supports enabling in the following two ways: 1. Configure uniformly through [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) to enable or globally disable immersive light sense in batches for components that support it. For details about how to enable it, see the content below the table. 2. When this field is not configured in module.json5, the default mode applies. If your app is upgraded from an API version earlier than 26.0.0 to API version 26.0.0 or later, immersive light sense is enabled for components by default without any configuration when it is not explicitly set. |
| Component-Level Enabling | For the component list and the setting method of each component, see [Component Adaptation to Immersive Light Sense](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-component-adaptation) | Supports enablement in the following three ways: 1. Set through the universal attribute [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial). 2. For dialog components, set through the systemMaterial field in the options parameter, for example, [ShowToastOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#showtoastoptions) of Toast and [CustomDialogControllerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontrolleroptions) of custom dialogs. 3. Set through component-specific APIs, for example, [menuSystemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#menusystemmaterial) of the Select drop-down menu and [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationtitleoptions11) of the Navigation title bar. |

App-level enabling uniformly sets the immersive light sense switch of the app through the configuration file. In [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file), set the name field of the [metadata](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#metadata) parameter to "ohos.arkui.UIMaterial.state". Immersive light sense is enabled when the value field is default or enable, and disabled when the field is disable. This configuration takes effect only in modules of the entry type.

The following example shows how to configure the enable mode in [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file):

```
{
  "module": {
    "name": "entry",
    "type": "entry",
    // ...
    "metadata": [{
      "name": "ohos.arkui.UIMaterial.state",
      "value": "enable"
    }],
    // ...
  }
}
```

You can call [uiMaterial.getMaterialInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#uimaterialgetmaterialinfo) to obtain the current immersive system material configuration state [MaterialState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) of the app. [DEFAULT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate), [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate), and [DISABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) in MaterialState correspond to the three value values default, enable, and disable in the module.json5 configuration file, respectively.

- Component-level enablement has a higher priority than application-level enablement. Developers can directly override the component effect enabled by the application-level switch through the component's immersive system material API, but not vice versa.

#### Disabling Immersive Light Sensing

There are several ways to disable immersive light sensing:

1. Component-level disable: Set the component-level [uiMaterial.Material.empty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#empty). Both app-level enablement and component-level enablement methods can be disabled through this operation.
2. Application-level disabling: Set the application-level switch to disable, which globally disables immersive lighting. In this case, the immersive lighting effects enabled at both the application level and the component level do not take effect.

In addition, the immersive system materials of some components are controlled by multiple independent APIs. Taking **Select** as an example, the immersive system material of its drop-down button is set via [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial), while the immersive system material of its drop-down menu is set via an independent [menuSystemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#menusystemmaterial) API. These two are independent of each other and can be enabled or disabled separately.

[uiMaterial.Material.empty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#empty) and setting the systemMaterial attribute to undefined have different meanings: undefined means restoring to the component's default immersive light sense effect, while uiMaterial.Material.empty disables the immersive light sense effect. Therefore, to disable immersive light sense for a component that has it enabled by default, use uiMaterial.Material.empty.
