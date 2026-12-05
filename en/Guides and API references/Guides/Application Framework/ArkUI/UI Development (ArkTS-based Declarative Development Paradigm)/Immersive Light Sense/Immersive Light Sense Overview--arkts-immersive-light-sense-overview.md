---
title: "Immersive Light Sense Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-overview
fileName: arkts-immersive-light-sense-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Immersive Light Sense"
updated: "2026-12-02 11:50:11"
---
# Immersive Light Sense Overview

Starting from API version 26.0.0, ArkUI introduces Immersive Light Sense.

Immersive Light Sense is a set of experiences provided by ArkUI that spans from the "visual layer" to the "perception layer". It combines light-and-shadow materials with interactive animation effects to help applications establish a clear visual hierarchy and maintain a harmonious and consistent look across different devices. For example, when a user expands a menu, the deformation-based pop-up breaks the rigid regular boundary, and the Edge Light Flow outlines the panel contour, turning the menu pop-up operation into an immersive experience.

Immersive Light Sense consists of two capabilities: [Immersive System Material](#immersive-system-material) and [Immersive Spatial Animation](#immersive-spatial-animation). The former gives components a light and translucent quality and establishes a clear visual hierarchy above the content, while the latter adds lively and natural dynamic expressions to the pop-up process of dialogs and menus.

Immersive Light Sense adaptively adjusts the degree of expression of the immersive system material and immersive spatial animation based on the device computing power and the Immersive Light Sense effect set by the user in the system. The computing power level is defined by the device and is fixed, and can be queried through the material level API ([uiMaterial.getGlobalMaterialLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial)For details about the immersive light effect under different settings in the system, see [User Experience and Personalization](https://developer.huawei.com/consumer/en/doc/design-guides/immersivelight-0000002612101053#section11153104616255).. The Immersive System Material also automatically switches its effect with the system light/dark mode, ensuring that applications present the best effect in different usage environments.

#### Key Technologies

#### Immersive System Material

The immersive system material gives components a light and translucent quality: multiple layers of effects, including material filters, refraction, highlights, and shadows, are overlaid so that the underlying content naturally permeates through the material layer, delivering a premium visual presentation far beyond a solid-color background. You only need to [Enable Immersive Light Sense](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-enable), and the visual effects of the component, such as its background, border, and shadow, are then uniformly managed by the immersive system material, which automatically adapts to the light/dark color mode and the device's computing power.

The immersive system material provides five styles, ranging from ultra-thin to ultra-thickFor details about the comparison effect of different styles, see [Design and Development](https://developer.huawei.com/consumer/en/doc/design-guides/immersivelight-0000002612101053#section91711926192713).. After Immersive Light Sense is enabled, the default styles of different components vary.

| Style | Description | Applicable Scenarios |
| --- | --- | --- |
| ULTRA_THIN | Ultra-thin style, with a highly transparent material layer. | Highly transparent backgrounds, such as floating toolbars. |
| THIN | Thin style, with a fairly transparent material layer. | Scenarios with strong transparency, such as search boxes. |
| REGULAR | Regular style, with a normal material layer thickness. | General scenarios. |
| THICK | Thick style, with a strong blur effect. | Scenarios with a strongly blurred background, such as menus. |
| ULTRA_THICK | Ultra-thick style, with a very strong blur effect. | Scenarios with a fully blurred background, such as dialogs. |

In addition, the immersive system material also supports personalized configurations such as automatic color inversion, material tinting, interactive deformation, point light sources, and shadow toggles. For details, please refer to [Immersive System Material Visual Effects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-common-capability).

#### Immersive Spatial Animation

Immersive spatial animation condenses the behavior of light into three mutually complementary animation types, as shown in the following table. It adapts automatically based on the device's computing power and the immersive light sense effect you configure in the system, so no additional adaptation is required.

| Animation Type | Description | Supported Components |
| --- | --- | --- |
| Nonlinear Deformation | Achieves dynamic transformation of light and shadow forms, breaking regular boundaries to create soft and natural spatial transitions. | AlertDialog. For specific examples, please refer to [Example 9: Setting the Immersive Light Effect of the Dialog Box](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box). CustomDialog. For specific examples, please refer to [Example 14: Setting the System Material of a Dialog box](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#example-14-setting-the-immersive-light-effect-of-a-dialog). ActionSheet. For specific examples, please refer to [Example 9: Setting the Immersive Light Effect of the Dialog Box](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-action-sheet). Menu Control. For specific examples, please refer to [Example 24: Setting the Immersive Light Effect of a Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu). |
| Edge Light Flow | Light flow shapes visual focus and hierarchical order, guiding the user's line of sight along the direction of light flow. | AlertDialog. For specific examples, please refer to [Example 9 (Immersive Light Sense Effect of Settings Dialog)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#example-9-setting-the-immersive-light-effect-of-the-dialog-box). CustomDialog. For specific examples, please refer to [Example 14 (Immersive Light Sense Effect of Settings Dialog)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#example-14-setting-the-immersive-light-effect-of-a-dialog). ActionSheet. For specific examples, please refer to [Example 9: Setting the Immersive Light Effect of the Dialog Box](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-action-sheet). Menu Control. For specific examples, please refer to [Example 24: Setting the Immersive Light Effect of a Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu). |
| Particle Animation | Particles carry concrete expression of information, conveying information changes through particle light points. | Slider. For specific examples, please refer to [Example 10: Setting the Immersive Light Effect for the Slider)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider). |

#### Constraints

For the effective scope of Immersive Light Sense, please refer to [Enable Immersive Light Sense](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-enable).

After Immersive Light Sense is enabled,

- The Immersive Light Sense effect of the specified dialog components (AlertDialog, ActionSheet, CustomDialog, CalendarPickerDialog, DatePickerDialog, TimePickerDialog, TextPickerDialog, SelectionMenu, the AlphabetIndexer dialog, and the text menu triggered by long press or double tap after setting copyOption on Text) can take effect on the full page.
- The Immersive Light Sense effect of the specified dialog APIs (PromptAction, ArkUI_NativeDialog, @ohos.promptAction (Dialog), Popup Control, Tips Control, Menu Control, and Sheet Transition) can take effect on the full page.
- The Immersive Light Sense effect of Slider, Toggle, and Select can take effect on the full page.
- Other components take effect only in the Navigation/NavDestination title bar or in the bottom TabBar of horizontal Tabs where barPosition is BarPosition.End. Setting the Immersive Light Sense effect in other areas does not take effect.

#### Relationship with Other Kits

[UI Design Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-introduction) also provides the immersive light capability, but its application scope is different from that of ArkUI.

- UI Design Kit: The immersive light capability is supported for the HDS navigation and HDS bottom tab components. You can set the immersive light effect through **systemMaterialEffect** of [TitleBarStyleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#titlebarstyleoptions) or [HdsTabsFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#hdstabsfloatingstyle). For details, see [Immersive Lighting](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-component-material) in [UI Design Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-introduction).
- ArkUI: For details about the effective scope of immersive light, see [Enabling Immersive Lighting](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-enable).

You can choose the method based on your actual needs. If your application uses the HDS navigation and bottom tab components, you can quickly enable immersive light through the UI Design Kit. If you need to add immersive light effects to more components or dialog components, use the ArkUI immersive light capability described in this document.
