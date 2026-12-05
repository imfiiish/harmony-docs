---
title: "HdsListItemCard"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdslistitemcard
fileName: ui-design-hdslistitemcard
lang: en
section: "Guides and API references > API references > Application Framework > UI Design Kit > ArkTS Components"
updated: "2026-12-02 11:55:52"
---
# HdsListItemCard

This module provides the **HdsListItemCard** component to enhance the visual experience and unify component styles for list items. Apps can use the **HdsListItemCard** component to achieve consistent system list styles across multiple devices.

**Since:** 6.0.0(20)

#### Modules to Import

```
import { HdsListItemCard } from '@kit.UIDesignKit';
```

#### APIs

HdsListItemCard(options: HdsListItemCardOptions)

Sets the list item options of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Abnormal device behavior:** The styles implemented by this API are inconsistent with the UX specifications for TVs. For example, a focused and hovered component cannot be enlarged, the background color of the focused component does not change, and the text default color within a button is different. This API can work properly for other device types.

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [HdsListItemCardOptions](#hdslistitemcardoptions) | Yes | List item options of the HdsListItemCard component. |

#### Attributes

Currently, only [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are supported.

**Note:**

1. This general attribute is intended for the HdsListItemCard component. You cannot set the attributes of the left, middle, and right elements in the component using this attribute.
2. For the existing list item attributes in HdsListItemCardOptions, such as cardWidth, cardHeight, cardBackgroundColor, onClick, enable, and cardId, you are advised to use HdsListItemCardOptions for property settings, instead of using common attributes. Otherwise, the attributes may be confused or fail to take effect.
3. You are advised not to use common attributes such as padding, margin, borderWidth, borderColor, and scale. These attributes may conflict with the built-in attributes of the HdsListItemCard component, resulting in abnormal layout or failure to take effect.

#### PrefixItem

Defines the **PrefixItem** class, which is used to configure elements in area A (on the left side of the list) of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### PrefixImage

**PrefixImage** inherits from the parent class [PrefixItem](#prefixitem) and represents the **Image** element in area A (on the left side of the list). The image size cannot be changed for wearables and is fixed at 46 x 46 vp.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [ImageClickOptions](#imageclickoptions) | No | Yes | Options of the **Image** element in area A (on the left side of the list). |

#### constructor

constructor(options?: ImageClickOptions)

Constructor for **PrefixImage**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ImageClickOptions](#imageclickoptions) | No | Options of the **Image** element in area A (on the left side of the list). |

#### PrefixIcon

**PrefixIcon** inherits from the parent class [PrefixItem](#prefixitem) and represents the icon element in area A (on the left side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attribute

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [PrefixIconOptions](#prefixiconoptions) | No | Yes | Options of the **Icon** element in area A (on the left side of the list). |

#### constructor

constructor(options?: PrefixIconOptions)

Constructor for **PrefixIcon**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [PrefixIconOptions](#prefixiconoptions) | No | Options of the **Icon** element in area A (on the left side of the list). |

#### PrefixBadge

**PrefixBadge** inherits from the parent class [PrefixItem](#prefixitem) and represents the **Badge** element in area A (on the left side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attribute

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [BadgeOptions](#badgeoptions) | No | Yes | Options of the **Badge** element in area A (on the left side of the list). |

#### constructor

constructor(options?: BadgeOptions)

Constructor for **PrefixBadge**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [BadgeOptions](#badgeoptions) | No | Options of the **Badge** element in area A (on the left side of the list). |

#### PrefixSwitch

**PrefixSwitch** inherits from the parent class [PrefixItem](#prefixitem) and represents the **Switch** element in area A (on the left side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [CheckOptions](#checkoptions) | No | Yes | Options of the **Switch** element in area A (on the left side of the list). |

#### constructor

constructor(options?: CheckOptions)

Constructor for **PrefixSwitch**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [CheckOptions](#checkoptions) | No | Options of the **Switch** element in area A (on the left side of the list). |

#### PrefixToggleButton

**PrefixToggleButton** inherits from the parent class [PrefixItem](#prefixitem) and represents the **ToggleButton** element in area A (on the left side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [ToggleButtonOptions](#togglebuttonoptions) | No | Yes | Options of the **ToggleButton** element in area A (on the left side of the list). |

#### constructor

constructor(options?: ToggleButtonOptions)

Constructor for **PrefixToggleButton**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ToggleButtonOptions](#togglebuttonoptions) | No | Options of the **ToggleButton** element in area A (on the left side of the list). |

#### PrefixButton

**PrefixButton** inherits from the parent class [PrefixItem](#prefixitem) and represents the **Button** element in area A (on the left side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [ButtonOptions](#buttonoptions) | No | Yes | Options of the **Button** element in area A (on the left side of the list). |

#### constructor

constructor(options?: ButtonOptions)

Constructor for **PrefixButton**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ButtonOptions](#buttonoptions) | No | Options of the **Button** element in area A (on the left side of the list). |

#### PrefixCustomBuilder

**PrefixCustomBuilder** inherits from the parent class [PrefixItem](#prefixitem) and represents the custom content in area A (on the left side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| customBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Custom content in area A (on the left side of the list). |

#### constructor

constructor(customBuilder?: CustomBuilder)

Constructor for **PrefixCustomBuilder**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| customBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Custom content in area A (on the left side of the list). |

#### SuffixItem

Defines the **SuffixItem** class, which is used to configure elements in area C (on the right side of the list) of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### SuffixText

**SuffixText** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Text** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attribute

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [TextOptions](#textoptions) | No | Yes | Options of the **Text** element in area C (on the right side of the list). |

#### constructor

constructor(options?: TextOptions)

Constructor for **SuffixText**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [TextOptions](#textoptions) | No | Options of the **Text** element in area C (on the right side of the list). |

#### SuffixImage

**SuffixImage** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Image** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [ImageClickOptions](#imageclickoptions) | No | Yes | Options of the **Image** element in area C (on the right side of the list). |

#### constructor

constructor(options?: ImageClickOptions)

Constructor for **SuffixImage**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ImageClickOptions](#imageclickoptions) | No | Options of the **Image** element in area C (on the right side of the list). |

#### SuffixLoadingProgress

**SuffixLoadingProgress** inherits from the parent class [SuffixItem](#suffixitem) and represents the **LoadingProgress** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [ColorOptions](#coloroptions) | No | Yes | Options of the **LoadingProgress** element in area C (on the right side of the list). |

#### constructor

constructor(options?: ColorOptions)

Constructor for **SuffixLoadingProgress**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ColorOptions](#coloroptions) | No | Options of the **LoadingProgress** element in area C (on the right side of the list). |

#### SuffixRadio

**SuffixRadio** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Radio** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [CheckOptions](#checkoptions) | No | Yes | Options of the **Radio** element in area C (on the right side of the list). |

#### constructor

constructor(options?: CheckOptions)

Constructor for **SuffixRadio**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [CheckOptions](#checkoptions) | No | Options of the **Radio** element in area C (on the right side of the list). |

#### SuffixCheckbox

**SuffixCheckbox** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Checkbox** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [CheckOptions](#checkoptions) | No | Yes | Options of the **Checkbox** element in area C (on the right side of the list). |

#### constructor

constructor(options?: CheckOptions)

Constructor for **SuffixCheckbox**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [CheckOptions](#checkoptions) | No | Options of the **Checkbox** element in area C (on the right side of the list). |

#### SuffixSwitch

**SuffixSwitch** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Switch** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [CheckOptions](#checkoptions) | No | Yes | Options of the **Switch** element in area C (on the right side of the list). |

#### constructor

constructor(options?: CheckOptions)

Constructor for **SuffixSwitch**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [CheckOptions](#checkoptions) | No | Options of the **Switch** element in area C (on the right side of the list). |

#### SuffixArrow

**SuffixArrow** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Arrow** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [ColorOptions](#coloroptions) | No | Yes | Options of the **Arrow** element in area C (on the right side of the list). |

#### constructor

constructor(options?: ColorOptions)

Constructor for **SuffixArrow**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ColorOptions](#coloroptions) | No | Options of the **Arrow** element in area C (on the right side of the list). |

#### SuffixBadge

**SuffixBadge** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Badge** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Properties

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [BadgeOptions](#badgeoptions) | No | Yes | Options of the **Badge** element in area C (on the right side of the list). |

#### constructor

constructor(options?: BadgeOptions)

Constructor for **SuffixBadge**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [BadgeOptions](#badgeoptions) | No | Options of the **Badge** element in area C (on the right side of the list). |

#### SuffixButton

**SuffixButton** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Button** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Properties

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [ButtonOptions](#buttonoptions) | No | Yes | Options of the **Button** element in area C (on the right side of the list). |

#### constructor

constructor(options?: ButtonOptions)

Constructor for **SuffixButton**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ButtonOptions](#buttonoptions) | No | Options of the **Button** element in area C (on the right side of the list). |

#### SuffixIcon

**SuffixIcon** inherits from the parent class [SuffixItem](#suffixitem) and represents the single **Icon** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attribute

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [SuffixIconOptions](#suffixiconoptions) | No | Yes | Options of the single **Icon** element in area C (on the right side of the list). |

#### constructor

constructor(options?: SuffixIconOptions)

Constructor for **SuffixIcon**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [SuffixIconOptions](#suffixiconoptions) | No | Options of the single **Icon** element in area C (on the right side of the list). |

#### SuffixSubIcon

**SuffixSubIcon** inherits from the parent class [SuffixItem](#suffixitem) and represents the two **Icon** elements in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attribute

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [SuffixIconOptions](#suffixiconoptions) | No | Yes | Options of the first nearest **Icon** element in area C (on the right side of the list). |
| subOptions | [SuffixIconOptions](#suffixiconoptions) | No | Yes | Options of the second nearest **Icon** element in area C (on the right side of the list). |

#### constructor

constructor(options?: SuffixIconOptions, subOptions?: SuffixIconOptions)

Constructor for **SuffixSubIcon**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [SuffixIconOptions](#suffixiconoptions) | No | Options of the first nearest **Icon** element in area C (on the right side of the list). |
| subOptions | [SuffixIconOptions](#suffixiconoptions) | No | Options of the second nearest **Icon** element in area C (on the right side of the list). |

#### SuffixSelect

**SuffixSelect** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Select** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [SelectStyle](#selectstyle) | No | Yes | Options of the **Select** element in area C (on the right side of the list). |

#### constructor

constructor(options?: SelectStyle)

Constructor for **SuffixSelect**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [SelectStyle](#selectstyle) | No | Options of the **Select** element in area C (on the right side of the list). |

#### SuffixToggleButton

**SuffixToggleButton** inherits from the parent class [SuffixItem](#suffixitem) and represents the **ToggleButton** element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [ToggleButtonOptions](#togglebuttonoptions) | No | Yes | Options of the **ToggleButton** element in area C (on the right side of the list). |

#### constructor

constructor(options?: ToggleButtonOptions)

Constructor for **SuffixToggleButton**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ToggleButtonOptions](#togglebuttonoptions) | No | Options of the **ToggleButton** element in area C (on the right side of the list). |

#### SuffixBadgeAndArrow

**SuffixBadgeAndArrow** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Badge-Arrow** combined element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| badgeOptions | [BadgeOptions](#badgeoptions) | No | Yes | Options of **Badge** in the **Badge-Arrow** combined element in area C (on the right side of the list). |
| arrowOptions | [ColorOptions](#coloroptions) | No | Yes | Options of **Arrow** in the **Badge-Arrow** combined element in area C (on the right side of the list). |

#### constructor

constructor(badgeOptions?: BadgeOptions, arrowOptions?: ColorOptions)

Constructor for **SuffixBadgeAndArrow**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| badgeOptions | [BadgeOptions](#badgeoptions) | No | Options of **Badge** in the **Badge-Arrow** combined element in area C (on the right side of the list). |
| arrowOptions | [ColorOptions](#coloroptions) | No | Options of **Arrow** in the **Badge-Arrow** combined element in area C (on the right side of the list). |

#### SuffixTextAndArrow

**SuffixTextAndArrow** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Text-Arrow** combined element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| textOptions | [TextOptions](#textoptions) | No | Yes | Options of **Text** in the **Text-Arrow** combined element in area C (on the right side of the list). |
| arrowOptions | [ColorOptions](#coloroptions) | No | Yes | Options of **Arrow** in the **Text-Arrow** combined element in area C (on the right side of the list). |

#### constructor

constructor(textOptions?: TextOptions, arrowOptions?: ColorOptions)

Constructor for **SuffixTextAndArrow**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| textOptions | [TextOptions](#textoptions) | No | Options of **Text** in the **Text-Arrow** combined element in area C (on the right side of the list). |
| arrowOptions | [ColorOptions](#coloroptions) | No | Options of **Arrow** in the **Text-Arrow** combined element in area C (on the right side of the list). |

#### SuffixArrowIconText

**SuffixArrowIconText** inherits from the parent class [SuffixItem](#suffixitem) and represents the **Arrow-Text-Arrow** combined element in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| options | [SuffixArrowIconTextOptions](#suffixarrowicontextoptions) | No | Yes | Options of the **Text-Arrow-Icon** combined element in area C (on the right side of the list). |

#### constructor

constructor(options?: SuffixArrowIconTextOptions)

Constructor for **SuffixArrowIconText**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [SuffixArrowIconTextOptions](#suffixarrowicontextoptions) | No | Options of the **Text-Arrow-Icon** combined element in area C (on the right side of the list). |

#### SuffixCustomBuilder

**SuffixCustomBuilder** inherits from the parent class [SuffixItem](#suffixitem) and represents the custom content in area C (on the right side of the list).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### Attributes

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| customBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Custom content in area C (on the right side of the list). |

#### constructor

constructor(customBuilder?: CustomBuilder)

Constructor for **SuffixCustomBuilder**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| customBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Custom content in area C (on the right side of the list). |

#### HdsListItemCardOptions

Sets the element options of an **HdsListItemCard** list item.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Abnormal device behavior:** The styles implemented by this API are inconsistent with the UX specifications for TVs. For example, a focused and hovered component cannot be enlarged, the background color of the focused component does not change, and the text default color within a button is different. This API can work properly for other device types.

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| prefixItem | [PrefixItem](#prefixitem) | No | Yes | Elements in area A (on the left side) of an **HdsListItemCard** list item. |
| textItem | [TextItemOptions](#textitemoptions) | No | Yes | Elements in area B (in the middle) of an **HdsListItemCard** list item. |
| suffixItem | [SuffixItem](#suffixitem) | No | Yes | Elements in area C (on the right side) of an **HdsListItemCard** list item. |
| onClick | [OnClickCallback](#onclickcallback) | No | Yes | Triggered when an **HdsListItemCard** list item is tapped. |
| cardHeight | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Height of the HdsListItemCard list item. Currently, this attribute cannot be set using [Percentage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#percentage10). |
| cardWidth | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Width of the HdsListItemCard list item. Currently, this attribute cannot be set using [Percentage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#percentage10). |
| cardBackgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of an **HdsListItemCard** list item. |
| cardBorderRadius | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Border radius of an **HdsListItemCard** list item. |
| cardPrefixMargin | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Distance between an **HdsListItemCard** list item and the left screen edge. |
| cardSuffixMargin | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Distance between an **HdsListItemCard** list item and the right screen edge. |
| hoverBorderRadius | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Border radius of an **HdsListItemCard** list item in floating state. |
| enable | boolean | No | Yes | Indicates whether an **HdsListItemCard** list item is enabled. **true**: yes **false**: no The default value is **true**. |
| cardId | string | No | Yes | ID of an **HdsListItemCard** list item. |
| accessibilityOptions | [AccessibilityOptions](#accessibilityoptions) | No | Yes | Accessibility options of an **HdsListItemCard** list item. |

**Note:**

In 6.1.0(23) and later versions, if both of the following conditions are met, the focus will be broadcasted in group mode by default:

1. The accessibilityOptions and onClick events are not defined on the HdsListItemCard.
2. Only one clickable event is available in area A (left) and area C (right) of the list item.

This function is implemented by modifying the values of isGroup, stateControllerId, and actionControllerId in accessibilityOptions. The value of isGroup is changed to true, and the values of stateControllerId and actionControllerId are changed to the IDs of the clickable child components.

#### TextItemOptions

Sets options for elements in area B (in the middle) of an **HdsListItemCard** list item.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| primaryText | [TextOptions](#textoptions) | No | Yes | Title in area B (in the middle of the list). |
| primaryPrefixSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | First nearest symbol icon on the left of the title. |
| primarySuffixSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | First nearest symbol icon on the right of the title. |
| primaryPrefixSubSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | Second nearest symbol icon on the left of the title. This icon is displayed only when the first nearest icon on the left exists. |
| primarySuffixSubSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | Second nearest symbol icon on the right of the title. This icon is displayed only when the first nearest icon on the right exists. |
| secondaryText | [TextOptions](#textoptions) | No | Yes | Subtitle in area B (in the middle of the list). |
| secondaryPrefixSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | First nearest symbol icon on the left of the subtitle. |
| secondarySuffixSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | First nearest symbol icon on the right of the subtitle. |
| secondaryPrefixSubSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | Second nearest symbol icon on the left of the subtitle. This icon is displayed only when the first nearest icon on the left exists. |
| secondarySuffixSubSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | Second nearest symbol icon on the right of the subtitle. This icon is displayed only when the first nearest icon on the right exists. |
| description | [TextOptions](#textoptions) | No | Yes | Element description in area B (in the middle of the list). |
| descriptionPrefixSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | First nearest symbol icon on the left of the description. |
| descriptionSuffixSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | First nearest symbol icon on the right of the description. |
| descriptionPrefixSubSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | Second nearest symbol icon on the left of the description. This icon is displayed only when the first nearest icon on the left exists. |
| descriptionSuffixSubSymbol | [TextSymbolGlyphOptions](#textsymbolglyphoptions) | No | Yes | Second nearest symbol icon on the right of the description. This icon is displayed only when the first nearest icon on the right exists. |
| accessibilityOptions | [AccessibilityOptions](#accessibilityoptions) | No | Yes | Accessibility options of an element in area B (in the middle of the list). **Since:** 6.1.0(23) |
| customBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Custom content in area B (in the middle of the list). |

**Note:**

The priority of **customBuilder** in **TextItemOptions** is higher than that of other APIs.

#### AccessibilityOptions

Accessibility options of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| accessibilityText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text of a list. If a component does not contain text information, it will not be announced by the screen reader when selected. In this case, the screen reader user cannot know which component is selected. To solve this problem, you can set accessibility text for components without text information. When such a component is selected, the screen reader announces the specified accessibility text, informing the user which component is selected. The default value is **""**. |
| accessibilityDescription | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility description of a list. You can provide comprehensive text explanations to help users understand the operation they are about to perform and its potential consequences, especially when these cannot be inferred from the component's attributes and accessibility text alone. If a component contains both text information and the accessible description, the text is announced first and then the accessible description, when the component is selected. Default value: For a **Switch** element, the default value is "Double-tap to enable/close"; for a **Checkbox** element, the default value is "Double-tap to select/deselect"; for other elements, the default value is "Double-tap to activate". |
| accessibilityLevel | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility level, which specifies whether this component can be recognized by accessibility services. The options are as follows: **"auto"**: This option is treated as "yes" by the system for this component. **"yes"**: The component can be recognized by accessibility services. **"no"**: The component cannot be recognized by accessibility services. **"no-hide-descendants"**: Neither the component nor its child components can be recognized by accessibility services. Default value: **"auto"** |
| accessibilityGroup | [AccessibilityGroupOptions](#accessibilitygroupoptions) | No | Yes | Sets whether components respond to accessibility actions as a group. When accessibility grouping is enabled, the component and all its child components are treated as a single selectable unit, and the accessibility service will no longer focus on the individual child components. **Since:** 6.1.0(23) |
| accessibilityChecked | boolean | No | Yes | Whether the accessibility node is selected. This parameter is used in the case of multiple selections, indicating whether the component is selected. only affects component state announcements in screen reading scenarios. **true**: The component is selected. **false**: The component is not selected. **undefined**: The component determines its own selected state. Default value: **undefined** **Since:** 6.1.0(23) |
| accessibilitySelected | boolean | No | Yes | Sets whether the accessibility node is selected. This attribute is used in the case of single-choice. It indicates whether the component is selected. only affects component state announcements in screen reading scenarios. **true**: The component is selected. **false**: The component is not selected. **undefined**: The component determines its own selected state. Default value: **undefined** **Since:** 6.1.0(23) |
| accessibilityRole | [AccessibilityRoleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilityroletype18) | No | Yes | Sets the component type of an accessibility node. Each component type has a specific reading mode. You can change the component type based on the application requirements to control the reading mode and content of the component in accessibility mode. If this attribute is not set, the component type of the node is used by default. **Since:** 6.1.0(23) |
| onAccessibilityActionIntercept | [AccessibilityActionInterceptCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-accessibility-event#accessibilityactioninterceptcallback20) | No | Yes | Registers the onAccessibilityActionIntercept callback. This callback is invoked before an accessibility control operation is triggered. The registered party determines whether to intercept the accessibility operation. The callback cannot be triggered even if the component does not support the click operation. **Since:** 6.1.0(23) |

**Note:**

The accessibilityChecked attribute indicates that the component is in multi-choice mode, and the accessibilitySelected attribute indicates that the component is in single-choice mode. A component cannot have two selection modes at the same time. Otherwise, accessibility status conflicts will occur, and assistive apps such as ScreenReader will fail to correctly identify the selection status. For example, if you use the accessibilityChecked attribute to set the component to the multiple-choice mode (true or false), ensure that the accessibilitySelected attribute is not set or the value of the accessibilitySelected attribute is reset to undefined. The opposite is also true.

#### AccessibilityGroupOptions

Accessibility group capability options of HdsListItemCard.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.1.0(23)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isGroup | boolean | No | Yes | Sets whether to enable accessibility grouping. true: The component and all its child components are considered as a whole selectable component. The accessibility service will no longer follow the content of the child components, but instead, it will combine the text and accessibility information of the child components and send them to the accessibility service. false: Accessibility grouping is disabled. The default value is **false**. |
| groupControllerOptions | [AccessibilityGroupControllerOptions](#accessibilitygroupcontrolleroptions) | No | Yes | Other attributes related to accessibility grouping, which are used to further control the content to be read. For example, accessibilityPreferred can be used to determine whether to prioritize the concatenation of accessibility text for reading, and stateController and actionController can be used to specify specific child components for aggregated reading. |

#### AccessibilityGroupControllerOptions

Accessibility options of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Start version**: 6.1.0(23)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isAccessibilityPreferred | boolean | No | Yes | If **accessibilityPreferred** is set to **true**, the accessibility text of this child node is prioritized during depth-first traversal of each child node. If **accessibilityText** is empty, the component's **Text** is used. The concatenated text is set for the parent node whose **accessibilityText** and **text** are both empty. If **accessibilityPreferred** is set to **false**, this feature is disabled. The default value is **false**. |
| stateControllerRoleType | [AccessibilityRoleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilityroletype18) | No | Yes | Type of the target child component. After accessibility aggregation is performed on the container component configured with [AccessibilityGroupOptions](#accessibilitygroupoptions), the selection status and status broadcast text of the child component of the specified type are used as the status and broadcast text of the aggregated component. This aggregates state announcements during screen reading and eliminates the need to focus on child components individually. **NOTE** If multiple child components of the same type exist in the grouped component, the first matching child component found under the grouped component in the component tree acts as the controller component. Specific types in cross-process embedded components are not supported, such as widgets and **EmbededUiextension**. Default value: no specified component |
| stateControllerId | string | No | Yes | Specifies a child component with a specific [unique ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#id). After accessibility aggregation is performed on the container component configured with [AccessibilityGroupOptions](#accessibilitygroupoptions), the selection status and status broadcast text of the child component with the specified ID are used as the status and broadcast text of the aggregated component. This aggregates state announcements during screen reading and eliminates the need to focus on child components individually. **NOTE** If multiple child components of the same type exist in the grouped component, the first matching child component found under the grouped component in the component tree acts as the controller component. If this API is configured together with **stateControllerRoleType**, the component with a matching ID is prioritized. Specific types in cross-process embedded components are not supported, such as widgets and **EmbededUiextension**. Default value: no specified component |
| actionControllerRoleType | [AccessibilityRoleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-accessibility#accessibilityroletype18) | No | Yes | Type of the target child component. After accessibility aggregation is performed on a container component configured with [AccessibilityGroupOptions](#accessibilitygroupoptions), if an accessibility control operation is triggered, the operation will be forwarded to the child component of the specified type. This aggregates click events during screen reading and eliminates the need to focus on child components individually. **NOTE** If multiple child components of the same type exist in the grouped component, the first matching child component found under the grouped component in the component tree acts as the controller component. Currently, only accessibility click actions are supported. Specific types in cross-process embedded components are not supported, such as widgets and **EmbededUiextension**. Default value: no specified component |
| actionControllerId | string | No | Yes | Specifies a child component with a specified unique [https://developer.huawei.com/consumer/en/doc/harmonyos-references/ts-universal-attributes-component-id#id](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#id). After accessibility aggregation is performed on a container component configured with [AccessibilityGroupOptions](#accessibilitygroupoptions), if an accessibility control operation is triggered, the operation will be forwarded to the child component with the specified ID. This aggregates click events during screen reading and eliminates the need to focus on child components individually. **NOTE** If multiple child components of the same type exist in the grouped component, the first matching child component found under the grouped component in the component tree acts as the controller component. Currently, only accessibility click actions are supported. If this API is configured together with **actionControllerRoleType**, the component with a matching ID is prioritized. Specific types in cross-process embedded components are not supported, such as widgets and **EmbededUiextension**. Default value: no specified component |

#### ImageOptions

Sets style options of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| image | [ImageType](#imagetype) | No | Yes | Image resource type. |
| modifier | [ImageModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Image style modifier. |

#### ImageClickOptions

Sets style options for a tappable **Image** element of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| image | [ImageType](#imagetype) | No | Yes | Image resource type. |
| modifier | [ImageModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Image style modifier. |
| onClick | [OnClickCallback](#onclickcallback) | No | Yes | Image tap callback. |
| enable | boolean | No | Yes | Indicates whether to enable the **Image** element. **true**: yes **false**: no The default value is **true**. |
| accessibilityOptions | [AccessibilityOptions](#accessibilityoptions) | No | Yes | Accessibility options of an **Image** element. |

#### SymbolGlyphOptions

Sets style options for a **Symbol** element of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| symbol | [SymbolType](#symboltype) | No | Yes | Symbol resource type. |

#### TextSymbolGlyphOptions

Sets style options for a **Symbol** element on the left and right sides of the text in area B (in the middle of the list) of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| symbol | [SymbolType](#symboltype) | No | Yes | Symbol resource type on the left and right sides of the text in area B (in the middle of the list). |
| onClick | [OnClickCallback](#onclickcallback) | No | Yes | Tap callback of the **Symbol** element on the left and right sides of the text in area B (in the middle of the list). |
| enable | boolean | No | Yes | Indicates whether to enable the **Symbol** element on the left and right sides of the text in area B (in the middle of the list). **true**: yes **false**: no The default value is **true**. |
| accessibilityOptions | [AccessibilityOptions](#accessibilityoptions) | No | Yes | Accessibility options of the **Symbol** element on the left and right sides of the text in area B (in the middle of the list). |

#### PrefixIconOptions

Sets icon style options in area A (on the left side of the list) of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| iconSize | [IconSize](#iconsize) | No | Yes | Style of the **Icon** element in area A (on the left side of the list). Default value: [IconSize](#iconsize).SYSTEM_ICON. |
| iconValue | [PrefixIconType](#prefixicontype) | No | Yes | Icon resource type in area A (on the left side of the list). |

#### BadgeOptions

Sets style options for a **Badge** element of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| badgeValue | number | No | Yes | Message quantity displayed on the reminder badge. If the number is greater than 99, **99+** is displayed. The default value is **–1**. If this parameter is set to a value less than 0, no reminder badge is displayed. |
| badgeColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Badge background color. Default value if a message reminder badge is displayed: **$r('sys.color.warning')** Default value if a message reminder badge is not displayed: **$r('sys.color.comp_background_emphasize')** |
| textColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Number color on the badge. Default value: **$r('sys.color.font_on_primary')**. |
| badgeId | string | No | Yes | Badge ID. |

#### CheckOptions

Sets style options for a **Select** element of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isCheck | boolean | No | Yes | Indicates whether a **Select** element is initially in selected state. **true**: yes **false**: no The default value is **false**. |
| selectColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of a **Select** element after it is selected. |
| onChange | [OnChangeCallback](#onchangecallback) | No | Yes | **onChange** callback of a **Select** element. |
| onClick | [OnClickCallback](#onclickcallback) | No | Yes | Tap event callback of a **Select** element. |
| enable | boolean | No | Yes | Indicates whether to enable a **Select** element. **true**: yes **false**: no The default value is **true**. |
| checkId | string | No | Yes | ID of a **Select** element. |
| accessibilityOptions | [AccessibilityOptions](#accessibilityoptions) | No | Yes | Accessibility options of a **Select** element. |
| radioStyle | [HdsRadioStyle](#hdsradiostyle) | No | Yes | Sets the radio button style. This parameter is valid only for radio buttons. **Since:** 26.0.0 |

#### ToggleButtonOptions

Sets style options for a **ToggleButton** element of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isCheck | boolean | No | Yes | Indicates whether a **ToggleButton** element is initially selected. **true**: yes **false**: no The default value is **false**. |
| iconValue | [SymbolType](#symboltype) | No | Yes | Symbol resource of an icon in a **ToggleButton** element. |
| selectColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of a **ToggleButton** element after it is selected. Default value: **'#00000000'** |
| onChange | [OnChangeCallback](#onchangecallback) | No | Yes | **onChange** callback of a **ToggleButton** element. |
| enable | boolean | No | Yes | Indicates whether to enable a **ToggleButton** element. **true**: yes **false**: no The default value is **true**. |
| toggleButtonId | string | No | Yes | ID of a **ToggleButton** element. |
| accessibilityOptions | [AccessibilityOptions](#accessibilityoptions) | No | Yes | Accessibility options of a **ToggleButton** element. |

#### TextOptions

Sets style options for a **Text** element of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| text | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Text resource type. |
| modifier | [TextModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | No | Yes | Text style modifier. |

#### ColorOptions

Sets style options for a **Color** element of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| color | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | New color of a specified element. |
| componentId | string | No | Yes | ID of the element for which the color is changed. |

#### ButtonOptions

Sets style options for a **Button** element of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Abnormal device behavior:** The styles implemented by this API are inconsistent with the UX specifications for TVs. For example, a focused and hovered component cannot be enlarged, the background color of the focused component does not change, and the text default color within a button is different. This API can work properly for other device types.

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| text | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Text on a **Button** element. |
| textColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Font color on a **Button** element. The default value is **$r('sys.color.font_primary')** for TVs and **$r('sys.color.font_emphasize')** for other device types. |
| onClick | [OnClickCallback](#onclickcallback) | No | Yes | Button tap callback. |
| enable | boolean | No | Yes | Indicates whether to enable a **Button** element. **true**: yes **false**: no The default value is **true**. |
| buttonId | string | No | Yes | Button ID. |
| accessibilityOptions | [AccessibilityOptions](#accessibilityoptions) | No | Yes | Accessibility options of a **Button** element. |

#### SuffixIconOptions

Sets style options for an **Icon** element in area C (on the right side of the list) of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| iconValue | [PrefixIconType](#prefixicontype) | No | Yes | Icon resource in area C (on the right side of the list). |
| onClick | [OnClickCallback](#onclickcallback) | No | Yes | Icon tap callback in area C (on the right side of the list). |
| enable | boolean | No | Yes | Indicates whether to enable an **Icon** element in area C (on the right side of the list). **true**: yes **false**: no The default value is **true**. |
| accessibilityOptions | [AccessibilityOptions](#accessibilityoptions) | No | Yes | Accessibility options of an icon in area C (on the right side of the list). |

#### SuffixArrowIconTextOptions

Sets style options for an arrow-text combined element in area C (on the right side of the list) of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| startArrow | [SuffixArrowIconOptions](#suffixarrowiconoptions) | No | Yes | Options of the start arrow in area C (on the right side of the list). |
| text | [TextOptions](#textoptions) | No | Yes | Options of the text in area C (on the right side of the list). |
| endArrow | [SuffixArrowIconOptions](#suffixarrowiconoptions) | No | Yes | Options of the end arrow in area C (on the right side of the list). |

#### SuffixArrowIconOptions

Sets style options for an arrow icon in area C (on the right side of the list) of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| arrowColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of an arrow icon in area C (on the right side of the list). |
| onClick | [OnClickCallback](#onclickcallback) | No | Yes | Arrow tap callback in area C (on the right side of the list). |
| arrowId | string | No | Yes | ID of an arrow icon in area C (on the right side of the list). |
| enable | boolean | No | Yes | Indicates whether to enable an arrow icon in area C (on the right side of the list). **true**: yes **false**: no The default value is **true**. |
| accessibilityOptions | [AccessibilityOptions](#accessibilityoptions) | No | Yes | Accessibility options of an arrow icon in area C (on the right side of the list). |

#### SelectStyle

Sets style options for a drop-down button of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| value | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Text of the drop-down button. |
| valueColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Font color of a drop-down button. Default value: **$r('sys.color.font_secondary')** |
| arrowColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of the drop-down button arrow. Default value: **$r('sys.color.icon_secondary')** |
| optionValues | Array<[ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr)> | No | No | Options of an item in the drop-down list box. |
| optionSymbol | Array<[SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier)> | No | No | Symbol icon of the drop-down menu option. |
| onSelect | [OnSelectCallback](#onselectcallback) | No | Yes | Called when an item in the drop-down list box is selected. |
| showDefaultSelectedIcon | boolean | No | Yes | Whether to display the default selection icon. true: **yes** false: **no** The default value is **false**. |
| enable | boolean | No | Yes | Indicates whether to enable a drop-down button. **true**: yes **false**: no The default value is **true**. |
| selectId | string | No | Yes | ID of a drop-down button. |
| accessibilityOptions | [AccessibilityOptions](#accessibilityoptions) | No | Yes | Accessibility options of a drop-down button. |
| selected | number | No | Yes | Index of the initial selected option in the drop-down list. The index of the first option is **0**. If the selected attribute is not set or set to an abnormal value, the default value is -1, and the menu item is not selected. The default value is **–1**. **Since:** 6.1.0(23) |

#### HdsRadioStyle

Style options of the radio button in HdsListItemCard.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| indicatorType | [HdsRadioIndicatorType](#hdsradioindicatortype) | No | Yes | Selected style of the radio button. Default value: HdsIndicatorType.TICK. |

#### SymbolType

type SymbolType= ResourceStr | SymbolGlyphModifier

Defines the symbol icon resource types supported for the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Returns**

| Type | Description |
| --- | --- |
| [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | String. |
| [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | SymbolGlyph style modifier. |

#### PrefixIconType

type PrefixIconType= ImageOptions | SymbolGlyphOptions

Defines icon resource types supported in area A (on the left side of the list) of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Returns**

| Type | Description |
| --- | --- |
| [ImageOptions](#accessibilitygroupoptions) | Image type. |
| [SymbolGlyphOptions](#symbolglyphoptions) | SymbolGlyph type. |

#### ImageType

type ImageType = ResourceStr | image.PixelMap

Defines the image resource types supported for the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Returns**

| Type | Description |
| --- | --- |
| [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | String. |
| image.[PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | PixelMap type. |

#### IconSize

Enumerates the sizes supported for a **PrefixIcon**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| SMALL_ICON | 1 | Icon type in area A (on the left side of the list): small icon with a size of 16 x 16 vp (28 x 28 vp on wearables specifically). |
| SYSTEM_ICON | 2 | Icon type in area A (on the left side of the list): system icon with a size of 24 x 24 vp (32 x 32 vp on wearables specifically). |

**Note:**

All the left, middle, and right sides described above are in LTR mode.

#### HdsRadioIndicatorType

Enumerates the selected styles of the radio button.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| TICK | 0 | Default tick icon. That is, the default selected style of [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio). |
| CHECK_MARK | 100 | The selected style is $r('sys.symbol.checkmark') icon. The default icon color is $r('sys.color.icon_primary'). |

#### OnClickCallback

type OnClickCallback = () => void

Tap event callback of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

#### OnChangeCallback

type OnChangeCallback = (isOn: boolean) => void

**onChange** event callback of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isOn | boolean | Yes | Selected state of a **Switch**/**CheckBox**/**Radio**/**ToggleButton** element of the **HdsListItemCard** component. **true**: The target changes from unselected to selected. **false**: The target changes from selected to unselected. |

#### OnSelectCallback

type OnSelectCallback = (index: number, text: string) => void

**onSelect** event callback of the **HdsListItemCard** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 6.0.0(20)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Index of the selected item. The value is greater than or equal to 0. |
| text | string | Yes | Value of the selected item. There is no requirement on the number of digits. |

#### HdsListItemCardModifier

Dynamically sets the attributes and style of the HdsListItemCard component. This method extends [HdsListItemCardAttribute](#attributes).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.1.0(23)

#### applyNormalAttribute

applyNormalAttribute?(instance: HdsListItemCardAttribute): void

Applies the style of a component in the normal state.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.1.0(23)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| instance | [HdsListItemCardAttribute](#attributes) | Yes | Dynamically sets the attributes of the HdsListItemCard component. |

#### Example

The following example illustrates the configuration of a simple list with items:

```
import {
  HdsListItemCard,
  IconSize,
  PrefixImage,
  PrefixIcon,
  SuffixIcon,
  SuffixSwitch,
  SuffixBadgeAndArrow
} from '@kit.UIDesignKit';
import { ImageModifier, TextModifier } from '@kit.ArkUI';

@Entry
@Component
struct HdsListItemCardExample {
  private scroller: ListScroller = new ListScroller();

  build() {
    Column() {
      List({ space: 5, scroller: this.scroller }) {
        ListItem() {
          HdsListItemCard({
            prefixItem: new PrefixIcon({
              iconSize: IconSize.SYSTEM_ICON,
              iconValue: {
                image: $r('app.media.startIcon')
              }
            }),
            textItem: {
              primaryText: {
                text: 'Primary Text'
              },
              secondaryText: {
                text: 'Secondary Text'
              },
              description: {
                text: 'Description Text'
              }
            },
            suffixItem: new SuffixIcon({
              iconValue: {
                symbol: $r('sys.symbol.circle_dashed')
              },
              onClick: () => {
                console.info('onclick icon');
              }
            }),
            onClick: () => {
              console.info('onclick hdslistitem');
            }
          })
        }

        ListItem() {
          HdsListItemCard({
            prefixItem: new PrefixImage({
              image: $r('app.media.startIcon'),
              modifier: new ImageModifier().width(70).height(70).borderRadius(20)
            }),
            textItem: {
              primaryText: {
                text: 'Primary Text'
              },
              secondaryText: {
                text: 'Secondary Text'
              },
              description: {
                text: 'Description Text'
              }
            },
            suffixItem: new SuffixSwitch({
              isCheck: false,
              selectColor: Color.Orange,
              onChange: (num: boolean) => {
                if (num) {
                  console.info('switch is true');
                } else {
                  console.info('switch is false');
                }
              }
            })
          })
        }

        ListItem() {
          HdsListItemCard({
            prefixItem: new PrefixIcon({
              iconSize: IconSize.SYSTEM_ICON,
              iconValue: {
                symbol: $r('sys.symbol.ohos_trash')
              }
            }),
            textItem: {
              primaryText: {
                text: 'Primary Text',
                modifier: new TextModifier().fontColor(Color.Pink)
              }
            },
            suffixItem: new SuffixBadgeAndArrow({
              badgeValue: 9,
              badgeColor: Color.Orange,
              textColor: Color.Blue
            }, {
              color: Color.Orange
            })
          })
        }
      }
      .width('100%')
      .height('100%')
      .margin(10)
    }.backgroundColor(0x1a0a59f7).height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/mLkuTPLLS1Oj9vIJg8cigg/en-us_image_0000002800111996.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=E84CDAD555658709B73D4A4B5439FF2846D6D124010D7CB9C8659E8B494CB0D1)
