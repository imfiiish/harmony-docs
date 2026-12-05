---
title: "@ohos.arkui.uiMaterial (System Material)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial
fileName: arkts-apis-uimaterial
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:58:27"
---
# @ohos.arkui.uiMaterial (System Material)

This module provides APIs for system materials. Different system materials correspond to different UI effects, including the [background color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), [border color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), [border width](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow), and [material filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#materialfilter23) effects. The system material currently provided is the immersive material type [ImmersiveMaterial](#immersivematerial). For its device compatibility and computing power performance, see the description of [ImmersiveMaterial](#immersivematerial).

For the development guide, see [Immersive Light Sense](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-overview).

**Since**: 26.0.0

#### Modules to Import

```
import { uiMaterial } from '@kit.ArkUI';
```

#### ImmersiveMaterial

Immersive material class, which inherits from [Material](#material).

When **ImmersiveMaterial** is set on a component:

- The immersive light sense effect of the specified dialog box components (AlertDialog, ActionSheet, CustomDialog, CalendarPickerDialog, DatePickerDialog, TimePickerDialog, TextPickerDialog, SelectionMenu, the AlphabetIndexer dialog box, and the text menu triggered by long press or double-tap after copyOption is set for Text) can take effect on the entire page.
- The immersive light sense effect of the specified dialog box APIs (PromptAction, ArkUI_NativeDialog, @ohos.promptAction (Prompt), Popup Control, Tooltip Control, Menu Control, and Sheet Transition) can take effect on the entire page.
- The immersive light sense effect of Slider, Toggle, and Select can take effect on the entire page.
- For other components, the effect takes effect only in the Navigation/NavDestination title bar or in the bottom TabBar whose barPosition is set to BarPosition.End in a horizontal Tabs. Setting the immersive light sense effect in other areas does not take effect.

The immersive material has level-based performance depending on whether the device supports the immersive material and on the device computing power:

- Determining supported devices: You can use uiMaterial.isImmersiveMaterialSupported to determine whether the device supports the immersive material. On devices that do not support the immersive material, the immersive material can be set but has no effect.
- Obtaining the computing power: On devices that support the immersive material, you can use uiMaterial.getGlobalMaterialLevel to obtain the material level of the device.
- High- and medium-computing devices: The material effect is implemented through the material layer filter attribute materialFilter and the shadow attribute shadow. After the systemMaterial attribute takes effect, the previously set background color attribute backgroundColor is restored to transparent, and the previously set border width attribute borderWidth is restored to no border.
- Low-computing devices: The material effect is implemented through the background color attribute backgroundColor, border color attribute borderColor, border width attribute borderWidth, and shadow attribute shadow.
- Impact of system settings: The effect of the same material is affected by the immersive light sense effect configuration item in the system settings application. Under immersive light sense effect configurations of different strengths, the parameters and effects of the material differ.

#### constructor

constructor(options?: ImmersiveOptions)

Constructor of **ImmersiveMaterial**. The created **ImmersiveMaterial** object must be set on a component through the universal attribute [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial) to take effect. For its device compatibility and computing power performance, see the description of [ImmersiveMaterial](#immersivematerial).

**Since**: 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| options | [ImmersiveOptions](#immersiveoptions) | No | System material configuration options, including the material style, material layer coloring, and so on. The default values are the default values of the parameters in the ImmersiveOptions API, that is, {style:uiMaterial.ImmersiveStyle.REGULAR, materialColor:undefined, colorInvert:false, applyShadow:true, interactive:false, lightEffect:undefined}. |

#### Material

Base class of the system material object.

**Since**: 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Widget capability:** Since API version 26.0.0, this API can be used in ArkTS widgets.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### empty

static get empty(): Material

Returns an empty material object, which is used to individually disable the immersive system material effect of a component. It is used as uiMaterial.Material.empty.

You can set systemMaterial(uiMaterial.Material.empty) to individually disable the immersive system material effect of a component. If a component does not support the component-level immersive system material API, the material effect cannot be disabled through this API.

**Since**: 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Returns**

| [Material](#material) | Returns an empty material object, indicating no material effect. |

#### MaterialType

Enumerates system material types.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| IMMERSIVE | 2 | Immersive material type. It is used only by the **type** attribute of the [MaterialInfo](#materialinfo) API to identify the current material type and does not map to underlying features. The actual material effect is implemented by the [ImmersiveMaterial](#immersivematerial) class. |

#### MaterialState

Enumerates the material enabling states, indicating the states of the application-level immersive system material configuration.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | 0 | Default state. The immersive system material is enabled by default for the [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-base-dialog-overview), [Toast](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-toast), and [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer) components if the background color, blur, and shadow are not set for the components. The immersive system material is enabled by default for the text menu triggered by long-pressing or double-tapping after [copyOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#copyoption9) is set in the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component. For other components, whether the immersive system material is enabled is set by the application. |
| ENABLE | 1 | Enable state. The [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-base-dialog-overview), [Toast](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-toast), [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer), [ChipGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipgroup), [ChipGroupV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipgroupv2), [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip), [ChipV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipv2), [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select), [Menu Control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu), [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle), [SegmentButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton), [SegmentButtonV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2), [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider), [SelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-selectionmenu), [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation), and [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination) components enable the immersive system material by default. After [copyOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#copyoption9) is set for [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text), the text menu triggered by a long press or double-tap enables the immersive system material by default. When [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barfloatingstyle) is set for [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs) and the floating style takes effect, the tab bar enables the immersive system material by default. In this mode, the immersive system material style takes precedence over the background color, blur, shadow, and border styles set on the component itself. For other components, you need to set it proactively. |
| DISABLE | 2 | Disable state. The immersive system material cannot be enabled for any component. Even if you set the immersive system material parameters for a component, the settings will not take effect. |

#### MaterialInfo

Provides material configuration information, including the material enabling state and material type.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| state | [MaterialState](#materialstate) | No | No | Material enable state configuration, which determines the enabling state of the immersive system material for the current application. Different states affect whether the immersive system material effect is enabled by default for components. For details, see the [MaterialState](#materialstate) enum description. |
| type | [MaterialType](#materialtype) | No | No | System material type identifier, which indicates the material type corresponding to the current configuration. You do not need to and cannot set it through the configuration file. This value is used only for type identification and is not mapped to any underlying function. |

#### uiMaterial.getMaterialInfo

getMaterialInfo(): MaterialInfo

Obtains the material configuration information of the current application. When you need to determine whether to enable or disable the immersive system material effect of a component based on the material enabling state, you can call this method to obtain the configuration information. The returned configuration information comes from the metadata configured in [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file). Only the metadata configured in a module of the entry type takes effect.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [MaterialInfo](#materialinfo) | Material configuration information of this application, including the material enabling state and material type. |

#### ImmersiveStyle

Enumerates immersive material styles. Different material styles correspond to different material parameters, mainly including the blur degree and highlight effect of the material. You can select an appropriate material style based on the UI scenario: ULTRA_THIN or THIN is recommended for floating buttons and lightweight prompts, REGULAR is recommended for regular content areas and cards, and THICK or ULTRA_THICK is recommended for scenarios that require emphasizing hierarchy or occluding the background.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| ULTRA_THIN | 0 | Ultra-thin style, which provides a very strong transparent effect. |
| THIN | 1 | Thin style, which provides a strong transparent effect. |
| REGULAR | 2 | Regular style. The material layer has a regular thickness with moderate transparency and blur effects. |
| THICK | 3 | Thick style. The material layer is thick with a stronger blur effect. |
| ULTRA_THICK | 4 | Ultra-thick style. The material layer is ultra-thick with a very strong blur effect. |

#### MaterialLevel

Enumerates the material levels, which indicate the computing power level of a device. You can call [uiMaterial.getGlobalMaterialLevel](#uimaterialgetglobalmateriallevel) to obtain the material level of the current device.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| EXQUISITE | 0 | Material level of a high computing power device. |
| GENTLE | 1 | Material level of a medium computing power device. |
| SMOOTH | 2 | Material level of a low computing power device. |

#### uiMaterial.getGlobalMaterialLevel

getGlobalMaterialLevel(): MaterialLevel

Obtains the global material level, which is related to the computing power of the device. This configuration item is defined by the device and cannot be modified.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Returns**

| Type | Description |
| --- | --- |
| [MaterialLevel](#materiallevel) | Material level of the device. |

#### uiMaterial.isImmersiveMaterialSupported

isImmersiveMaterialSupported(): boolean

Determines whether the current device supports the immersive system material [ImmersiveMaterial](#immersivematerial). This configuration item is defined by the device and cannot be modified.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Returns**

| Type | Description |
| --- | --- |
| boolean | Whether the current device supports ImmersiveMaterial. The value **true** indicates that the current device supports ImmersiveMaterial, and **false** indicates the opposite. |

#### LightEffectOptions

Configuration of the light-sensing interaction feedback of the immersive material. The light-sensing interaction feedback refers to the visual effect in which the material surface presents dynamic light changes when a component is touched by the user. It is used to customize the color of the response light.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| color | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Custom color of the interaction response light. After this parameter is set, the interaction response light uses this color as the display color, replacing the default white light effect. Default value: **Color.White** |

#### ImmersiveOptions

Immersive material parameters.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| style | [ImmersiveStyle](#immersivestyle) | No | Yes | Material style. Different styles correspond to different material parameters and affect the thickness of the material. **Note:** This parameter takes effect on the display effect only on high- and medium-computing-power devices that support immersive material. Default value: uiMaterial.ImmersiveStyle.REGULAR |
| materialColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color assigned to the material layer. The effective mode varies with the computing power: - High- and medium-computing-power devices: if this parameter is not set or is undefined, no additional solid color effect is blended; if this parameter is set to a valid color value, it blends an additional solid color effect into the material layer filter. If the color is fully opaque, it blocks the material layer filter effect. - Low-computing-power devices: if this parameter is not set or is undefined, the background color effect that comes with the material takes effect; if this parameter is set to a valid color value, it is used as the value of the [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor) attribute. **Note:** This parameter takes effect on the display effect of computing power devices of all levels that support immersive material. Default value: **undefined** |
| colorInvert | boolean | No | Yes | Whether the subtree of the node on which the material object is set automatically adapts its colors to the inverse of the material background color. If the value is **false**, auto color inversion is not performed. If the value is **true**, auto color inversion is performed only when the material style meets the color inversion conditions defined by the system. The specific usage restrictions are as follows: - Auto color inversion takes effect only on high- and medium-computing-power devices. Setting **colorInvert** on low-computing-power devices does not produce any visual difference. - Auto color inversion is related to the strength configuration of the system immersive light sensing. The thinner the immersive system material and the stronger the immersive light sensing, the more likely the color inversion requirement is met. - The auto color inversion capability does not trigger auto color inversion when hard-coded color values (such as **Color.White** and **'#FFFFFFFF'**) are used. It takes effect only when special resources (see Table 1 below) are set for the following attribute APIs: [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#fontcolor) of the **Text** component, [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#fontcolor) of the **Button** component, [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#fontcolor) of the **SymbolGlyph** component, [fillColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#fillcolor) of the **Image** component, [placeholderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#placeholdercolor) and [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#fontcolor10) of the **Search** component, the icon color in [searchIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#searchicon10), the icon color in [cancelButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#cancelbutton10), the caret color in [caretStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#caretstyle10), the button color in [searchButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#searchbutton), [tabBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#tabbar) of the **TabContent** component using [BottomTabBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#bottomtabbarstyle9), [fillColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip#iconcommonoptions) of the [prefixIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip#iconcommonoptions) and **suffixIcon** attributes and [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip#labeloptions) of the [label](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip#labeloptions) attribute of the **Chip** component, [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipgroup#chipitemstyle) of [itemStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chipgroup#chipitemstyle) of the **ChipGroup** component, [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#fontcolor) and [placeholderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#placeholdercolor) of the **TextArea** component, [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#fontcolor) and [placeholderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#placeholdercolor) of the **TextInput** component, [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton#properties-1) and [selectedFontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton#properties-1) of the **SegmentButton** component, [itemFontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2), [itemSelectedFontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2), [itemIconFillColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2), [itemSelectedIconFillColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2), [itemSymbolFontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2), and [itemSelectedSymbolFontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2#tabsegmentbuttonv2) of the **SegmentButtonV2** component, and [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#fontcolor) of the **Swiper** component. Default value: **false** |
| applyShadow | boolean | No | Yes | Whether to add a shadow effect to the material. When this parameter is true, the shadow effect in the material takes effect fixedly and takes precedence over the [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) universal attribute. When this parameter is false, the shadow universal attribute takes effect and the shadow effect of the material does not take effect. **Note:** This parameter takes effect on the display effect on computing power devices of all levels that support immersive material. Default value: true |
| interactive | boolean | No | Yes | Whether to enable the interactive deformation effect. The interactive deformation effect refers to the visual feedback effect in which a component deforms during user interaction. When this parameter is true, the interactive deformation effect is enabled. When this parameter is false, the interactive deformation effect is disabled. **Note:** This parameter takes effect on the display effect on computing power devices of all levels that support immersive material. Default value: false |
| lightEffect | [LightEffectOptions](#lighteffectoptions) \| null | No | Yes | Parameters of the light-sensing interaction feedback effect. When a **LightEffectOptions** object is passed in, the light-sensing interaction feedback is enabled; when **null** is passed in, the light-sensing interaction feedback effect is explicitly disabled; when nothing is passed in, the default value is **undefined**, which depends on whether the component has an interactive light-sensing effect by default. **Note:** This parameter takes effect on the display effect only on high- and medium-computing-power devices that support immersive material. Default value: **undefined**, following the default effect of the component. |

**Table 1** Light and dark color values corresponding to special resource values

| Special resource value | Light | Dark |
| --- | --- | --- |
| $r('sys.color.brand') | #FF0A59F7 | #FF317AF7 |
| $r('sys.color.brand_font') | #FF0A59F7 | #FF5291FF |
| $r('sys.color.warning') | #FFE84026 | #FFD94838 |
| $r('sys.color.font_on_primary') | #FFFFFFFF | #FFFFFFFF |
| $r('sys.color.font_primary') | #E5000000 | #E5FFFFFF |
| $r('sys.color.font_secondary') | #99000000 | #99FFFFFF |
| $r('sys.color.font_tertiary') | #66000000 | #66FFFFFF |
| $r('sys.color.font_fourth') | #33000000 | #33FFFFFF |
| $r('sys.color.font_emphasize') | #FF0A59F7 | #FF5291FF |
| $r('sys.color.icon_primary') | #E5000000 | #E5FFFFFF |
| $r('sys.color.icon_secondary') | #99000000 | #99FFFFFF |
| $r('sys.color.icon_tertiary') | #66000000 | #66FFFFFF |
| $r('sys.color.icon_fourth') | #33000000 | #33FFFFFF |
| $r('sys.color.icon_emphasize') | #FF0A59F7 | #FF5291FF |
| $r('sys.color.icon_sub_emphasize') | #660A59F7 | #665291FF |
| $r('sys.color.comp_background_primary_contrary') | #FFFFFFFF | #FFE5E5E5 |
| $r('sys.color.comp_background_primary_contrary_secondary') | #FFFFFFFF | #FF666666 |
| $r('sys.color.comp_background_secondary') | #19000000 | #19FFFFFF |
| $r('sys.color.comp_background_tertiary') | #0C000000 | #19FFFFFF |
| $r('sys.color.comp_background_emphasize') | #FF0A59F7 | #FF317AF7 |
| $r('sys.color.comp_emphasize_secondary') | #330A59F7 | #33317AF7 |
| $r('sys.color.comp_emphasize_tertiary') | #190A59F7 | #19317AF7 |
| $r('sys.color.comp_divider') | #33000000 | #33FFFFFF |
| $r('sys.color.interactive_hover') | #0C000000 | #19FFFFFF |
| $r('sys.color.interactive_focus') | #FF0A59F7 | #FF317AF7 |
| $r('sys.color.interactive_pressed') | #19000000 | #26FFFFFF |

#### Example

#### Example 1: Configuring the Immersive System Material

This example shows how to set the [ImmersiveMaterial](#immersivematerial) object to a component through [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial).

Since API version 26.0.0, the **ImmersiveMaterial** object and **systemMaterial** attribute are added.

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct SystemMaterialPage {
  @State currentStyle: uiMaterial.ImmersiveStyle = uiMaterial.ImmersiveStyle.ULTRA_THIN;
  private styles: uiMaterial.ImmersiveStyle[] = [
    uiMaterial.ImmersiveStyle.ULTRA_THIN,
    uiMaterial.ImmersiveStyle.THIN,
    uiMaterial.ImmersiveStyle.REGULAR,
    uiMaterial.ImmersiveStyle.THICK,
    uiMaterial.ImmersiveStyle.ULTRA_THICK,
  ];

  build() {
    Column() {
      Tabs({ barPosition: BarPosition.End }) {
        TabContent() {
          // Replace $r('app.media.invert') with the image resource file required.
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'ULTRA_THIN')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )

        TabContent() {
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'THIN')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )

        TabContent() {
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'REGULAR')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )

        TabContent() {
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'THICK')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )

        TabContent() {
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
            .objectFit(ImageFit.Cover)
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'ULTRA_THICK')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )
      }
      .animationDuration(400)
      .barFloatingStyle({
        systemMaterial: new uiMaterial.ImmersiveMaterial({
          style: this.currentStyle,
        }),
        maskColor: Color.Transparent,
      })
      .barOverlap(true)
      .onChange((index: number) => {
        this.currentStyle = this.styles[index];
      })
      .barWidth(500)
      .height('100%')
    }
    .width('100%')
    .height('100%')
  }
}
```

On low-computing-power devices that support immersive material:

ULTRA_THIN style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/IjxMN8B5SsOjZIpBx5T8bA/en-us_image_0000002800270790.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=465E5969766B33E21E5F2516334E91839CD1F754E881FFA66BADCA34E3CB32DD)

THIN style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/UbG3lyhHQLqKp8Bj2aLYzw/en-us_image_0000002800110854.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=F39612576C942AB4FBD241D9F0F7FBB5C72D265A5ECA699AE27CC5CDB4C34B85)

REGULAR style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/xhT2r71fTTizIiMg-rp4hw/en-us_image_0000002828550745.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A147E508BE1C622BFE52248E1225CC1E3EC1B807618CC6662B86F7775DAB984)

THICK style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/yx_Dk4pfSc60PyF_9ZqjRg/en-us_image_0000002828670677.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=08354762CC48CF13CC4C8B0D43647BC1C93D60B453E35843A635769B74A23402)

ULTRA_THICK style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/JcCL-i8AQ-uBDWvpQUiJcw/en-us_image_0000002800270792.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=421BD29B5FD3F78B5625231CD7A02F4D13337E8162764421516FAC856661C015)

On a medium computing power device that supports immersive material:

ULTRA_THIN style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/5hbQAzfnRYyCHzPZELAkjw/en-us_image_0000002800110856.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=B91834B34753C1B9A8CEACF986190F9F97290236BA356793F2EF7E4EDA36B51E)

THIN style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/Coxz8cZOTimZUdrdHJ2lCg/en-us_image_0000002828550747.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B2AEBB7085379743804B575D649C7F263D79729014B75D055878322C1342755)

REGULAR style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/9r7Opfv0TT2QsVjYKyXGjg/en-us_image_0000002828670679.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=43F35489A9449C255B98A6EF109557D9A9FEF228613C552D15280BA50DF477B1)

THICK style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/aCcf7uCeSDqr1QmHYVXvkQ/en-us_image_0000002800270794.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5BC16E29CA5611267912C19D32D9730FACEA1636C6CF8BCF191B34F4CF4B3F9)

ULTRA_THICK style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/XX4AujfaTyCYp4Dd85-oUg/en-us_image_0000002800110858.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=676731DF2B58DB78CB87C48C039B32CCA61075F17D9DD5CCDACF4B368F76DB88)

On high computing power devices that support immersive material:

ULTRA_THIN style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/xbfIyNnWTTmW9DFbpyfLpQ/en-us_image_0000002828550749.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD32DCD5E604001F317AD11C998B618F8ACAF3715F56562F45D2768DAC7B8B77)

THIN style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/S4sfysz8Ra-5Sdb_x_iIFA/en-us_image_0000002828670681.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=93E622B1479B958B406737C53F585E230EE8C2D7A8F4728C72B2A86C2FA8366C)

REGULAR style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/r_XK3KgsSrSz-l_ICN0JFw/en-us_image_0000002800270796.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=673326E96149ED1BB386AADEADDABD94C6A76FD539FFB908AC9DE3D06B64EABE)

THICK style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/uNiuHaH8RtOTKAcnAGDLVA/en-us_image_0000002800110860.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA31916D60A23AB9BB58F2404F2ECF0B723CF636772D84D8EDCA404BF00B4C7E)

ULTRA_THICK style:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/jA4F4ejTSySrJwjgf_46VA/en-us_image_0000002828550751.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DC90E4E4B73A70EDD7187CD3ACC1BEED8F4D77227330B44F8E22EEDEC5BEC48)

#### Example 2: Obtaining Material Configuration Information and Using an Empty Material to Disable the Immersive System Material

This example shows how to use [uiMaterial.getMaterialInfo](#uimaterialgetmaterialinfo) to obtain the material configuration information of this application and use [empty](#empty) to disable the immersive system material effect for a specific component based on the set state.

Since API version 26.0.0, the **uiMaterial.getMaterialInfo** and **empty** APIs are added.

Configure the toggle information in the [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) file. Note that the configuration takes effect only in the module of the entry type.

```
{
  "module": {
    // ···
    "type": "entry", // Note that the configuration takes effect only in the module of the entry type.
    // ···
    "metadata": [{
      "name": "ohos.arkui.UIMaterial.state",
      "value": "enable"
    }],
    // ···
  }
}
```

Then write the sample code as follows.

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct MaterialInfoPage {
  // Obtain the material configuration.
  private info: uiMaterial.MaterialInfo = uiMaterial.getMaterialInfo();

  build() {
    Column() {
      Column({ space: 20 }) {
        Column() {
          Text(`MaterialState: ${this.info.state}`)
            .fontSize(16)
          Text(`MaterialType: ${this.info.type}`)
            .fontSize(16)
        }
        .backgroundColor(Color.White)
        .padding(15)

        // Determine the component behavior based on the state.
        if (this.info.state === uiMaterial.MaterialState.ENABLE) {
          // The Toggle component enables the immersive system material by default.
          Toggle({ type: ToggleType.Switch })
            .width(100)
            .height(50)
          // Separately disable the immersive system material of the Toggle component.
          Toggle({ type: ToggleType.Switch })
            .width(100)
            .height(50)
            .systemMaterial(uiMaterial.Material.empty)
        }
      }
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center)
      // $r('app.media.img') needs to be replaced with the image resource file required by the developer.
      .backgroundImage($r('app.media.img'))

    }.width('100%').height('100%')
  }
}
```

The following shows the effect on a high computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/Gx5ghNVFTRGPm0fud0xekQ/en-us_image_0000002828670683.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1BFBE24C369DBAC762DB4012A3AD596126DC012CC4CAD3653812ABC615EBAB6)

On a medium computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/jTV3-lELSr2KXA_Tev1QGA/en-us_image_0000002800270798.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F84ACE41CE6A1DA00C1BA19452944BEAD531B04B6EE2EF38BE70C9A4831DA6C)

On a low computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/J56f1R0kQLmwc3imqomRSA/en-us_image_0000002800110862.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=1793774F95B8D501BE1548A248E7468A1EAFD5B71B2E8F1C72DFC527446E5A9E)

#### Example 3: Setting an Interactive Deformation Effect for the Component Material

This example shows how to use the **interactive** API in [ImmersiveOptions](#immersiveoptions) to implement an interactive deformation effect for a component.

Since API version 26.0.0, the **interactive** API is added.

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  build() {
    Column() {
      Tabs({ barPosition: BarPosition.End }) {
        TabContent() {
          // Replace $r('app.media.invert') with the image resource file required.
          Image($r('app.media.invert'))
            .width('100%')
            .height('100%')
        }.tabBar(new BottomTabBarStyle($r('sys.media.ohos_icon_mask_svg'), 'tab1')
          .labelStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
          .iconStyle({ selectedColor: $r('sys.color.brand'), unselectedColor: $r('sys.color.font_primary') })
        )
      }
      .barFloatingStyle({
        systemMaterial: new uiMaterial.ImmersiveMaterial({
          style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
          // Enable the interactive deformation effect.
          interactive: true,
        }),
        maskColor: Color.Transparent,
      })
      .barOverlap(true)
      .height('100%')
    }
    .width('100%')
    .height('100%')
  }
}
```

On a high computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/8B3PbBpoT8aKqPr3OkYJ0A/en-us_image_0000002828550753.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA933D2ECE14B1E4AE6D9745F2D6DD7208ADCF1B8E4463C21EF5F8683047441E)

On a medium computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/is2i2bevT7SVHZnXqUtRWQ/en-us_image_0000002828670685.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EAD66F42C533246E6373AD19B1309018F16DBF662B9B6DFCFA8A8B7F9DD22AF)

On a low computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/g9ZewZMFQjCac54ZhpAATQ/en-us_image_0000002800270800.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=C88B119032A34D8A6AC16EDD50B3860B753FDC7946FC0D5A915475ACFF9E7E4F)

#### Example 4: Setting a Light Sensing Interaction Feedback Effect for the Component Material

This example shows how to use the **lightEffect** API in [ImmersiveOptions](#immersiveoptions) to implement a light sensing interaction feedback effect for a component.

Since API version 26.0.0, the **lightEffect** API is added.

```
// xxx.ets
import { uiMaterial } from '@kit.ArkUI';

@Styles
function systemMaterialStyle() {
  .margin(5)
  .width(70)
  .height(70)
  .borderRadius(50)
}

@Entry
@Component
struct NavigationTitleMaterialDemo {
  @State myMaterial: uiMaterial.ImmersiveMaterial = new uiMaterial.ImmersiveMaterial({
    style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
    interactive: true,
    lightEffect: {},
  });
  @State titleHeight: number = 100;

  @Builder
  CustomMenuBuilder() {
    Stack() {
      Row() {
        Text('Title')
          .fontSize(30)
          .fontColor(Color.White)
          .margin({ right: 50 })

        Column() {
        }
        .systemMaterialStyle()
        .systemMaterial(this.myMaterial)

        Column() {
        }
        .systemMaterialStyle()
        .systemMaterial(this.myMaterial)

        Column() {
        }
        .systemMaterialStyle()
        .systemMaterial(this.myMaterial)
      }
      .justifyContent(FlexAlign.End)
    }
    .width('100%')
    .height(this.titleHeight)
  }

  build() {
    Stack() {
      // Replace $r('app.media.invert') with the image resource file required by the developer.
      Image($r('app.media.invert'))
      Navigation() {
        // Page content.
      }
      .title({ builder: this.CustomMenuBuilder(), height: this.titleHeight })
    }
    .width('100%')
    .height('100%')
  }
}
```

On a high computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/034jzPxrRfWPiL1tkLsG7w/en-us_image_0000002800110864.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=A59A3E5F03E9BBFF1000CC9CC2F44F8158EE0C2D63942EE7D0CC54498471CBD3)

On a medium computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/ei7SY6F7RZ-9EM_f8mEEeQ/en-us_image_0000002828550755.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1C57E680A8BECD9A390D09F58C93A5DB2A54A905294F00996F4EAD07C1943FB)

On a low computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/pveZw1IwTcSNWKims6bo9A/en-us_image_0000002828670687.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DB8FAE3F764C16BB8E6F8F56800EE3B78A2F7A6FDCBC9DCD458DAF17B35D4A0)

#### Example 5 (Querying the Material Level and Whether Immersive Material Is Supported)

This example describes how to obtain the material level of the device through [getGlobalMaterialLevel](#uimaterialgetglobalmateriallevel) and determine whether the device supports immersive material through [isImmersiveMaterialSupported](#uimaterialisimmersivematerialsupported), and then decide whether to set immersive material for a component. With this adaptation approach, an application can reuse the same code on different devices that support and do not support immersive material. On devices that do not support immersive material, the application automatically degrades to the normal style, eliminating the need to write different code for different devices.

Since API version 26.0.0, the getGlobalMaterialLevel and isImmersiveMaterialSupported methods are added.

```
// xxx.ets
import { uiMaterial } from '@kit.ArkUI';

@Styles
function systemMaterialStyle() {
  .margin(5)
  .width(70)
  .height(70)
  .borderRadius(50)
}

@Entry
@Component
struct NavigationTitleMaterialDemo {
  private materialLevel: uiMaterial.MaterialLevel = uiMaterial.getGlobalMaterialLevel(); // The material level is determined by the device and does not change after the application runs.
  private isSupported: boolean = uiMaterial.isImmersiveMaterialSupported(); // Whether immersive material is supported is determined by the device and does not change after the application runs.
  @State titleHeight: number = 100;

  @Builder
  CustomMenuBuilder() {
    Stack() {
      Row() {
        Text('Title')
          .fontSize(30)
          .fontColor(Color.White)
          .margin({ right: 50 })

        Column() {
        }
        .systemMaterialStyle()
        .backgroundColor(this.isSupported ? Color.Transparent :
          '#f2f1f3f5') // Write the background color before systemMaterial. On low-computing-power devices that support immersive material, the background color effect contained in the immersive material takes effect eventually.
        // On devices that support immersive material, set a transparent background color and immersive material, and the immersive material set later takes effect. On devices that do not support immersive material, set the background color '#f2f1f3f5' and undefined with no material effect, and the background color attribute '#f2f1f3f5' takes effect.
        .systemMaterial(this.isSupported ? new uiMaterial.ImmersiveMaterial({
          style: uiMaterial.ImmersiveStyle.REGULAR,
        }) : undefined)

        Column() {
        }
        .systemMaterialStyle()
        .backgroundColor(this.isSupported ? Color.Transparent :
          $r('sys.color.comp_background_emphasize')) // Write the background color before systemMaterial. On low-computing-power devices that support immersive material, the background color effect contained in the immersive material takes effect eventually.
        // On devices that support immersive material, set a transparent background color and immersive material with tinting, and the immersive material with tinting set later takes effect. On devices that do not support immersive material, set the background color of the resource value and undefined with no material effect, and the background color attribute of the resource value takes effect.
        .systemMaterial(this.isSupported ? new uiMaterial.ImmersiveMaterial({
          style: uiMaterial.ImmersiveStyle.REGULAR,
          materialColor: $r('sys.color.comp_background_emphasize'),
        }) : undefined)

        Column() {
        }
        .systemMaterialStyle()
        .backgroundColor($r('sys.color.comp_background_emphasize')) // Write the background color before systemMaterial. On low-computing-power devices that support immersive material, the background color effect contained in the immersive material takes effect eventually.
        // On devices that support immersive material, if the device has high or medium computing power, the immersive material set later clears the background color effect to a transparent color and uses the material effect. If the device has low computing power, the background color effect contained in the immersive material set later overrides the effect of the backgroundColor attribute, and the material color is used.
        // On devices that do not support immersive material, setting systemMaterial has no effect, and the background color attribute of the resource value takes effect.
        .systemMaterial(new uiMaterial.ImmersiveMaterial({
          style: uiMaterial.ImmersiveStyle.REGULAR,
          materialColor: $r('sys.color.comp_background_emphasize')
        }))
      }
      .justifyContent(FlexAlign.End)
    }
    .backgroundColor('#99000000')
    .width('100%')
    .height(this.titleHeight)
  }

  build() {
    Stack() {
      // Replace $r('app.media.invert') with the image resource file required.
      Image($r('app.media.invert'))

      Navigation() {
        Column() {
          Text(`MaterialLevel: ${this.materialLevel}`)
            .fontSize(16)

          Text(`IsImmersiveMaterialSupported: ${this.isSupported}`)
            .fontSize(16)
        }
        .backgroundColor(Color.White)
        .margin({ top: 100 })
        .padding(15)
      }
      .title({ builder: this.CustomMenuBuilder(), height: this.titleHeight })
    }
    .width('100%')
    .height('100%')
  }
}
```

On a high computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/ZTbnWMyGTZGOmK4WL3ijpw/en-us_image_0000002800270802.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BB706EDD2AE98A22755A0C47341AE4602E11873D39482728696C29804C31FCC)

On a medium computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/XBPDd0YkSnujJfRIkHHmXQ/en-us_image_0000002800110866.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F710D675AFD9CBB04C2113DF8336711C2FEF27498A05657C4D5BEDB37BA27C3)

On a low computing power device that supports immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/Y8eu5Ol6TrWOZhsWiQnYOw/en-us_image_0000002828550757.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=446CEAF14A70ED23DCE882CDE2345C963CF7F72B6870AD53D3544BED85A92AD1)

On a device that does not support immersive material:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/dXJG_HEmSVKEXwzybDnSpw/en-us_image_0000002828670689.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130522Z&HW-CC-Expire=31536000000&HW-CC-Sign=C105D492E384E0E9A7648947E4C37C8249803093F50EA671EAD5B118C0E57C26)
