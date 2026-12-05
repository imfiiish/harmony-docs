---
title: "Adapting Components to Immersive Lighting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-component-adaptation
fileName: arkts-immersive-light-sense-component-adaptation
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Immersive Light Sense > Immersive Light Sense Development Guide"
updated: "2026-12-02 11:51:33"
---
# Adapting Components to Immersive Lighting

This document categorizes components into four major scenarios: navigation components, popup components, button and selection components, and other components. It systematically describes how each component enables immersive lighting through the app-level switch and component-level configuration, covering the visual effects, setting methods, and adaptation points of immersive lighting, to help developers quickly complete component adaptation for immersive lighting.

#### Navigation Components

Navigation components include the Navigation title bar, bottom tab, and index bar. They are auxiliary elements for page navigation and content positioning, usually fixed at the top or bottom of a page. Immersive lighting gives navigation components a translucent floating quality, allowing the navigation bar to present a light layered effect above scrolling content. The underlying content naturally shows through the material layer, establishing a visual hierarchy between the navigation area and the content. Navigation components typically use a thinner material style (ULTRA_THIN or THIN) to keep the background translucent while avoiding excessive occlusion of content.

#### Navigation Title Bar

The Navigation title bar supports enabling immersive lighting through application-level enablement and component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, immersive lighting is enabled by default for the Navigation title bar, and the immersive system material style defaults to ULTRA_THIN. In non-ENABLE mode, immersive lighting does not take effect.

Component-level enablement: The Navigation title bar supports setting the immersive lighting effect through the systemMaterial field in [NavigationTitleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationtitleoptions11).

- It is recommended to limit immersive lighting to prominent local areas such as the top title bar, and control the usage area and number of layers. For details, see Power Consumption Optimization for Immersive Lighting.
- The scope where immersive lighting takes effect on the title bar is: the back key and non-custom Menu.
- When systemMaterial is undefined, if the MaterialState switch is configured as DEFAULT, the title bar has no material effect; if it is configured as ENABLE, the title bar takes effect with the system default immersive material effect.
- When setting immersive lighting, it is recommended to use barStyle as STACK so that the Navigation content area extends to the title bar area, achieving the best immersive lighting experience.

For the effect of enabling immersive lighting on the component, see [Example 20: Setting systemMaterial to Enable the Material Effect for the Title Bar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#example-20-setting-systemmaterial-to-enable-the-material-effect-for-the-title-bar).

#### Bottom Tab (Tabs)

The bottom tab supports enabling immersive lighting through application-level enablement and component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, the bottom tab does not enable immersive lighting by default. When the [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barfloatingstyle) attribute is set and the floating style of the bottom tab takes effect, the bottom tab enables immersive lighting by default, and the immersive system material style defaults to THIN.

Component-level enablement: The bottom tab supports setting the immersive lighting effect of the TabBar backplane through the systemMaterial field of [FloatingTabBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#floatingtabbarstyle) in the [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barfloatingstyle) attribute.

- The floating style takes effect only when barOverlap is true, vertical is false, and barPosition is BarPosition.End. All three conditions must be met simultaneously; otherwise, the systemMaterial setting does not take effect.
- After the floating material is set, it is not recommended to set the background color or background blur for the TabBar through barBackgroundColor or barBackgroundBlurStyle, to avoid obscuring the material effect.
- TabContent does not support setting immersive lighting.

For the effect of enabling immersive lighting for the component, see [Example 24 Setting the TabBar Floating Style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#example-24-setting-the-tabbar-floating-style).

#### AlphabetIndexer

The AlphabetIndexer prompt popup supports enabling immersive lighting through application-level enablement and component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, immersive lighting is enabled by default for the AlphabetIndexer prompt popup, and the immersive system material style defaults to THICK.

Component-level enablement: When neither the [popupBackground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer#popupbackground) nor the [popupBackgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer#popupbackgroundblurstyle12) parameter of AlphabetIndexer is actively set (or the parameter value is passed as undefined), immersive lighting is enabled by default for the prompt popup, and the default material style is THICK.

- On high-computing-power and medium-computing-power devices, the immersive lighting THICK style is displayed by default. On low-computing-power devices, the immersive lighting effect is not displayed, and a white background is shown instead.
- The popupBackground and popupBackgroundBlurStyle attributes are mutually exclusive with the immersive lighting capability. After popupBackground or popupBackgroundBlurStyle is actively set, no immersive lighting effect is generated.

For the effect of enabling immersive lighting for the component, see [Example 4: Setting the Immersive Lighting Effect of the Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer).

#### Popup Components

Popup components include Toast, Popup, Tips, Menu, and Dialog (including AlertDialog, CustomDialog, and various PickerDialog types). These components are floating-layer elements that establish a visual hierarchy above the content. The immersive system material gives the popup background a light and translucent texture, allowing the underlying content to naturally show through the material layer. Combined with multi-layer effects such as refraction, highlights, and shadows, it establishes a clear visual hierarchy for the popup above the content. The immersive spatial motion adds dynamic expressions such as deformation and flowing light to the popup and menu emergence process, making the emergence process lively and natural. Popup components typically use thicker material styles (THICK or ULTRA_THICK) to achieve a stronger background blur effect, ensuring clear visual separation between the popup content and the background content. After immersive lighting is enabled, custom style attributes such as the actively set background color and background blur do not take effect.

#### Using Toasts (Toast)

Toast supports enabling immersive lighting through application-level and component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, immersive lighting is enabled by default for Toast, and the immersive system material style defaults to THICK.

Component-level enablement: Toast supports setting the immersive lighting effect through the systemMaterial field in [ShowToastOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#showtoastoptions). If custom style attributes such as the background color and background blur are not actively set and the systemMaterial field is not set, the immersive system material style ImmersiveStyle of the popup defaults to ImmersiveStyle.THICK.

For the effect of enabling immersive lighting for the component, see [showToast](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#showtoast).

#### Popup and Tips

Popup and Tips support enabling immersive lighting through component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, the popup does not enable immersive lighting by default.

Component-level enablement: The popup supports setting the immersive lighting effect through the systemMaterial field in [PopupOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#popupoptions); the floating tip is set through the systemMaterial field in [TipsOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-tips#tipsoptions).

For the effect of enabling immersive lighting on the component, see [Example 9: Setting the System Material Effect of a Popup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#example-9-setting-the-system-material-effect-of-a-popup) and [Example 3: Setting the Immersive Light-Sensing Visual Effect of a Floating Bubble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-tips#example-3-setting-the-system-material-effect-of-a-tooltip).

#### Menu

The menu supports enabling immersive lighting through application-level enablement and component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, immersive lighting is enabled by default for the menu, and the immersive system material style takes the default value THICK.

Component-level enablement: The menu supports setting the immersive lighting effect through the systemMaterial field in [ContextMenuOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#contextmenuoptions10).

For the effect of enabling immersive lighting for the component, see [Example 24: Setting the System Material of a Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#example-24-setting-the-system-material-of-a-menu).

#### Dialog

The dialog box supports enabling immersive lighting through application-level and component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, immersive lighting is enabled by default for the dialog box, and the immersive system material style defaults to ULTRA_THICK.

Component-level enablement: The dialog box supports setting the immersive lighting effect through the systemMaterial field in the dialog box options parameter, such as [CustomDialogControllerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontrolleroptions), [AlertDialogParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#alertdialogparam), and [ActionSheetOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-action-sheet#actionsheetoptions). If no custom style attributes such as background color or background blur are set and the systemMaterial field is not set, the immersive system material style ImmersiveStyle of the dialog box defaults to ImmersiveStyle.ULTRA_THICK.

- Enabling the immersive lighting effect on a large-area dialog box brings more animation rendering overhead, so it is not recommended. For details, see the size recommendations in Controlling Dialog Size.
- The popup opened by the CalendarPicker component currently does not support enabling the immersive lighting effect. The immersive lighting effect set through universal attributes is reflected on the CalendarPicker component itself.
- The immersive lighting effect of the CalendarPickerDialog, DatePickerDialog, TextPickerDialog, and TimePickerDialog components is the same as that of CustomDialog.

For the effect of enabling immersive lighting on the component, see [Example 9: Setting the Immersive Light Effect of the Dialog Box](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box#example-9-setting-the-immersive-light-effect-of-the-dialog-box), [Example 9: Setting the Immersive Light Effect of the Dialog Box](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#example-14-setting-the-immersive-light-effect-of-a-dialog), and [Example 9: Setting the Immersive Light Effect of the Dialog Box](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-action-sheet#example-9-setting-the-immersive-light-effect-of-the-dialog-box).

#### Half-modal (bindSheet)

The bindSheet half-modal transition supports enabling immersive lighting only through component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, the bindSheet half-modal transition does not enable immersive lighting by default.

Component-level enablement: bindSheet supports setting the immersive lighting effect through the systemMaterial field in [SheetOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheetoptions). The default value of systemMaterial is undefined, which means there is no default immersive lighting effect; it takes effect only after being explicitly set. After systemMaterial is set, the affected attributes such as background color [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), border color [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), border width [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), and shadow [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) no longer take effect, and it is not recommended to use them together with the preceding attributes.

For the effect of enabling immersive lighting for the component, see [Example 10: Setting the System Material for a Half-Modal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#example-10-setting-the-system-material-of-a-sheet).

#### Button and Selection Components

Button and selection components include Button, Select, Toggle, Slider, ChipGroup/ChipGroupV2, and SegmentButton/SegmentButtonV2. They are interactive elements embedded in the content flow through which users make selections and perform operations. Immersive lighting provides selection components with delicate interactive feedback and a transparent visual texture: immersive system material typically uses a thinner material style (ULTRA_THIN or THIN). While keeping the component background transparent, it uses the interactive deformation (interactive) and light sensing interaction feedback (lightEffect) in [ImmersiveOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) to provide lively visual feedback for operations such as pressing and touching, replacing the component's default pressed state and hover state effects.

#### Button

The button supports enabling immersive lighting through component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, the button does not enable immersive lighting by default.

Component-level enablement: The button supports setting the immersive lighting effect for the [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) component through the [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial) attribute.

- The immersive lighting effect of this component takes effect only in the Navigation/NavDestination title bar or in the bottom TabBar of horizontal Tabs where barPosition is BarPosition.End. Setting the immersive lighting effect in other areas does not take effect.
- When the material style is THIN or ULTRA_THIN, fontColor uses the system-predefined reversible color resource and can automatically reverse color along with the material.
- When immersive lighting enables the light sensing interaction feedback effect (lightEffect), the default pressed-state and hover-state visual feedback of the button is no longer displayed and is replaced by the light sensing interaction feedback effect of the material.
- When immersive lighting is configured but color-related attributes such as buttonStyle and backgroundColor are not set, and the material color is not set, the material style of the Button theme color takes effect by default.

For the effect of enabling immersive lighting for the component, see [Example 9: Setting the Immersive Light Effect for a Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#example-9-setting-the-immersive-light-effect-for-a-button).

#### Dropdown Button (Select)

The dropdown button supports enabling immersive lighting through application-level enablement and component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, the dropdown button and the dropdown menu enable immersive lighting by default. The immersive system material style of the dropdown button defaults to ULTRA_THIN, and interactive deformation ([interactive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions)) and light sensing interaction feedback ([lightEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions)) are enabled by default. The immersive system material style of the dropdown menu defaults to THICK.

Component-level enablement: The dropdown button supports setting the immersive lighting effect through the [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial) attribute. The dropdown menu sets the immersive lighting effect through the independent [menuSystemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#menusystemmaterial) API.

- The immersive lighting of the drop-down button and the dropdown menu is independent of each other and can be enabled or disabled separately. To disable immersive lighting separately, set uiMaterial.Material.empty instead of setting systemMaterial to undefined.
- When the immersive lighting of the dropdown button enables the light sensing interaction feedback effect (lightEffect), the default pressed-state and hover-state visual feedback of the dropdown button is no longer displayed and is replaced by the light sensing interaction feedback effect of the material.

For the effect of enabling immersive lighting for the component, see [Example 11: Setting the Immersive Light Effect for the Select Component and Drop-Down Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#example-11-setting-system-material-for-the-select-component-and-drop-down-menu).

#### Toggle

Toggle supports enabling immersive lighting through application-level enablement and component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, Toggle has immersive lighting enabled by default.

Component-level enablement: Toggle supports setting the immersive lighting effect through the [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial) attribute.

- The immersive lighting effect varies with different ToggleType values:
  - ToggleType.Checkbox: This type is not yet adapted to the immersive lighting effect, so no immersive lighting effect is produced after setting.
  - ToggleType.Switch: The material parameters passed in serve only as a switch marker for enabling immersive lighting and do not affect the actual visual effect. The component's internal preset visual parameters are used, mainly affecting the slider size, slider style, shadow, and so on. The material effect varies with the device's computing power tier.
  - ToggleType.Button: The effect is the same as that of setting immersive lighting on the Button component, mainly affecting visual attributes such as background color, border, and shadow.

For the effect of enabling immersive lighting on the component, see [Example 4: Implementing the Immersive Light Effect for the Toggle Component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle).

#### Slider

The slider supports enabling immersive lighting through application-level enablement and component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, immersive lighting is enabled by default for the slider.

Component-level enablement: The slider supports setting the immersive lighting effect through the [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial) attribute.

- The material parameter passed in serves only as a switch marker for enabling immersive lighting and does not affect the actual visual effect. The component uses its internal preset visual parameters, which mainly affect the slider size, slider style, and shadow. When undefined is passed in, immersive lighting does not take effect, and the original Slider style is restored.
- The interactive feedback effect of immersive lighting takes effect only when the slider block shape is SliderBlockType.DEFAULT and SliderStyle is not NONE.

For the effect of enabling immersive lighting for the component, see [Example 10: Setting the Immersive Light Effect for the Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider).

#### Sub Tab (ChipGroup/ChipGroupV2)

The sub tab supports enabling immersive lighting through application-level enablement and component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, immersive lighting is enabled by default for the sub tab, and the immersive system material style defaults to ULTRA_THIN.

Component-level enablement: The sub tab supports setting the immersive lighting effect through the backgroundSystemMaterial, selectedBackgroundSystemMaterial (selected state), and iconBackgroundSystemMaterial (icon) fields of [ChipGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipgroup) and [ChipGroupV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipgroupv2).

- The immersive lighting effect of this component takes effect only in the Navigation/NavDestination title bar or in the bottom TabBar of horizontal Tabs where barPosition is BarPosition.End. Setting the immersive lighting effect in other areas does not take effect.
- When the text and icon colors need to be automatically inverted along with the material, use the system-predefined invertible color resources (such as $r('sys.color.font_primary')). Hard-coded color values do not trigger automatic color inversion. For details, see Setting Color Inversion for Immersive System Material.

For the effect of enabling immersive lighting for the component, see [Example 6: Setting System Material Style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipgroup#example-6-setting-system-material-style) and [Example 7: Setting the System Material Style for the Selected State of a Component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipgroup#example-7-setting-the-system-material-style-for-the-selected-state-of-a-component).

#### Segmented Button (SegmentButton/SegmentButtonV2)

The segmented button supports enabling immersive lighting through application-level enablement and component-level enablement.

Application-level enablement: When the app-level switch is in [ENABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, immersive lighting is enabled by default for the segmented button, and the immersive system material style defaults to THIN.

Component-level enablement: [SegmentButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton) supports setting the immersive lighting effect through the backgroundSystemMaterial field in SegmentButtonOptions; [SegmentButtonV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2) sets it through the backgroundSystemMaterial field in the options parameter of each type of segmented button.

- The immersive lighting effect of this component takes effect only in the Navigation/NavDestination title bar or in the bottom TabBar of horizontal Tabs where barPosition is BarPosition.End. Setting the immersive lighting effect in other areas does not take effect.
- The capsule-type multi-select segmented button of SegmentButton (where type of SegmentButtonOptions is "capsule" and multiply of SegmentButtonOptions is true) does not support backgroundSystemMaterial, and the setting does not take effect. MultiCapsuleSegmentButtonV2 does not support immersive lighting.
- After immersive lighting is enabled for the segmented button, the selected item background supports following finger dragging; otherwise, it does not support following finger dragging.
- When automatic color inversion is set, that is, when colorInvert is true, if fontColor and selectedFontColor in SegmentButton, or itemFontColor, itemSelectedFontColor, itemIconFillColor, and itemSelectedIconFillColor in SegmentButtonV2, use system resources that support color inversion, the colors are automatically adapted to the inverted color of the material background color.

For the effect of enabling immersive lighting for the component, see [Example 8: Setting the Background Material](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton#example-8-setting-the-background-material) and [Example 6: Setting the Background Material](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#example-6-setting-the-background-material).

#### Other Components

Other components all support the universal attribute [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial) to set the immersive system material, and the effect follows the effective rules of the universal attribute, for example, [layout containers](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-overview) and [scroll containers](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-list-grid-development-overview). The effective area is the Navigation/NavDestination title bar, or the bottom TabBar whose barPosition is BarPosition.End in a horizontal Tabs. For common issues after enablement, see [Immersive Lighting FAQs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-faq).
