---
title: "HdsTabs (Bottom Tabs)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs
fileName: ui-design-hdstabs
lang: en
section: "Guides and API references > API references > Application Framework > UI Design Kit > ArkTS Components"
updated: "2026-12-02 11:55:50"
---
# HdsTabs (Bottom Tabs)

This module provides the divider style, blur style, and half-screen center-aligned sidebar style of the **Tabs** container component.

The **HdsTabs** component is the root view container, which is generally used as the root container of pages. The **HdsTabs** component consists of the content area and tab bar. By default, the content on the first tab is displayed in the content area. Users can swipe or tap tabs to switch the content.

**Since:** 6.0.0(20)

#### Modules to Import

- HdsTabsAttribute is essential for configuring the HdsTabs component. In version 6.0.1(21) and earlier, you must manually import HdsTabsAttribute after importing the HdsTabs component. Otherwise, a compilation error is reported. However, starting from version 6.0.2(22), the compilation toolchain automatically imports HdsTabsAttribute when it detects the HdsTabs component, so manual import is no longer necessary.
- If you manually import HdsTabsAttribute, DevEco Studio shows it as disabled (grayed out). In version 6.0.1(21) and earlier, removing this import causes a compilation error. But from version 6.0.2(22) onward, removing it does not affect the functionality.

Version 6.0.1(21) and earlier:

```
import { HdsTabs, HdsTabsAttribute, HdsTabsController, bleedIconStyle, CustomTabBuilder } from '@kit.UIDesignKit';
```

Version 6.0.2(22) and later:

```
import { HdsTabs, HdsTabsController, bleedIconStyle, CustomTabBuilder } from '@kit.UIDesignKit';
```

#### Child Components

The child component is [TabContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent).

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

#### APIs

HdsTabs(options?: HdsTabsOptions)

Creates an **HdsTabs** container.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [HdsTabsOptions](#hdstabsoptions) | No | Parameters of the **HdsTabs** component. |

#### HdsTabsOptions

Defines parameters of the **HdsTabs** component and inherits from [TabsOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabsoptions15).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| controller | [HdsTabsController](#hdstabscontroller) | No | Yes | **HdsTabs** controller. The default value is **undefined**. |

#### HdsTabsController

Controller of the **HdsTabs** component, which is used to control switching of tabs and inherits [TabsController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabscontroller). One **HdsTabsController** cannot control multiple **HdsTabs** components.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

#### bindScroller

bindScroller(value: number, scroller: Scroller, parentScroller?: Scroller): void

Binds the scrollable component of the content area to the **HdsTabs** controller.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Index of a tab. The index starts from 0. |
| scroller | [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) | Yes | Controller of the scrollable component. |
| parentScroller | [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) | No | Parent controller of the scrollable component. |

#### unbindScroller

unbindScroller(scroller: Scroller): void

Unbinds the scrollable component of the content area from the **HdsTabs** controller.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scroller | [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) | Yes | Controller of the scrollable component. |

#### applyMiniBarStyle

applyMiniBarStyle(style: HdsBarStyle): void

The HdsTabs controller updates the style of the [mini bar](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-bar-floating#mini-bar) and plays an animation.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| style | [HdsBarStyle](#hdsbarstyle) | Yes | Mini bar style. |

#### applyHideAnimation

applyHideAnimation(mode: HdsAnimationMode): void

The HdsTabs controller calls the hiding animation of the tab bar and [mini bar](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-bar-floating#mini-bar).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mode | [HdsAnimationMode](#hdsanimationmode) | Yes | Animation mode. |

#### applyShowAnimation

applyShowAnimation(mode: HdsAnimationMode): void

The HdsTabs controller calls the display animation of the tab bar and [mini bar](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-bar-floating#mini-bar).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mode | [HdsAnimationMode](#hdsanimationmode) | Yes | Animation mode. |

#### Attributes

In addition to [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

#### vertical

vertical(value: boolean)

Sets whether to use vertical tabs.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Indicates whether to use vertical tabs. - **true**: yes - **false**: no (horizontal tabs used) The default value is **false**. If set to have an **auto** height, horizontal tabs auto-adapt the height to child components, which is calculated as follows: Tab bar height + Divider width + Tab content height + Top and bottom paddings + Top and bottom border widths. If set to have an **auto** width, vertical tabs auto-adapt the width to child components, which is calculated as follows: Tab bar width + Divider width + Tab content width + Left and right paddings + Left and right border widths. To avoid animation jitter when switching between tabs, maintain a consistent size for child components on each tab. |

#### barPosition

barPosition(value: BarPosition)

Sets the position of the **Tabs** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [BarPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barposition) | Yes | Position of the **Tabs** component. Default value: **BarPosition.Start** |

#### scrollable

scrollable(value: boolean)

Sets whether the tabs can be switched via swipe gestures.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Indicates whether the tabs can be switched via swipe gestures. **true**: The tabs can be switched by swiping. **false**: The page cannot be switched by swiping. The default value is **true**. |

#### barWidth

barWidth(value: Length)

Sets the width of the tab bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | Yes | Width of the tab bar, in vp. If the specified value is less than 0 or greater than the width of the **Tabs** component, the default value is used. Default value: - If the **vertical** attribute is set to **false**, the default value is the width of the **HdsTabs** component. - If the **vertical** attribute is set to **true**, the default value is 96 vp. |

#### barHeight

barHeight(value: Length)

Sets the height of the tab bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | Yes | Height of the tab bar. The unit is vp. If this parameter is set to **'auto'**, which takes effect only when tabs are arranged horizontally, the tab bar adapts to the height of its child components. If the specified value is less than 0 or greater than the height of the **Tabs** component, the default value is used. Default value: - If the **vertical** attribute is set to **false**, the default value is 48 vp. - If the **vertical** attribute is set to **true**, the default value is the height of the **HdsTabs** component. - If the **HdsTabs** component is set to the floating style (#barfloatingstyle), the default value is 56 vp. |

#### animationDuration

animationDuration(value: number)

Sets the animation duration for tab switching initiated by tapping a specific tab or by calling the **changeIndex** API of **HdsTabsController**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Time required to complete the tab switching animation, which is initiated by tapping a specific tab or by calling the **changeIndex** API of **TabsController**. Default value: - If this parameter is set to an invalid value or not set when a tab bar with **BottomTabBarStyle** set exists, the default value is **0**. - If no tab bar is set with **BottomTabBarStyle**, the default value is **300**. Unit: ms. Value range: [0, +∞) |

#### barOverlap

barOverlap(value: boolean)

Sets whether the tab bar overlaps the **TabContent** component with a blurred background effect.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Indicates whether the tab bar overlaps the **TabContent** component with a blurred background effect. **true**: The tab bar overlaps the **TabContent** component with a blurred background effect, and the default blur style of the tab bar is set to **'BlurStyle.COMPONENT_THICK'**. **false**: The style does not take effect. The default value is **false**. |

#### barBackgroundColor

barBackgroundColor(value: ResourceColor)

Sets the background color of the tab bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | Yes | Background color of the tab bar. Default value: **Color.Transparent** |

#### barBackgroundBlurStyle

barBackgroundBlurStyle(style: BlurStyle, options?: BackgroundBlurStyleOptions)

Defines the blur style to apply between the background and content of the tab bar. It encapsulates various blur radius, overlay color, overlay opacity, saturation, and brightness options through enum values.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| style | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | Yes | Background blur style. |
| options | [BackgroundBlurStyleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyleoptions10) | No | Background blur options. |

#### barBackgroundEffect

barBackgroundEffect(options: BackgroundEffectOptions)

Sets the background effect of the tab bar, including the blur radius, brightness, saturation, and color.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [BackgroundEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffectoptions11) | Yes | Background effect of the tab bar, including the blur radius, brightness, saturation, and color. |

#### barMode

barMode(value: HdsBarMode, options?: ScrollableBarModeOptions)

Sets the tab bar layout mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [HdsBarMode](#hdsbarmode) | Yes | The width of each tab bar is determined by the actual layout. When this parameter is set to **BarMode.Scrollable**, the tabs are scrollable in the following case: In horizontal layout, the total width exceeds the tab bar width; in vertical layout, the total height exceeds the tab bar height. When this parameter is set to **HALF_SCREEN_FIXED**, the total height of all tabs is one fourth of the height of the **HdsTabs** component and the tabs are in the middle of a half screen. **NOTE**: Prerequisites for using **HALF_SCREEN_FIXED**: 1. The tab bar is placed at the sidebar of the container and **vertical** is set to **true**. 2. The tab bar uses **BottomTabBarStyle**. |
| options | [ScrollableBarModeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#scrollablebarmodeoptions10) | No | Layout style of the tab bar in scrollable mode. **NOTE**: This parameter takes effect only when tabs are arranged horizontally (**vertical** set to **false**). |

#### divider

divider(value: Optional<HdsDividerStyle>)

Sets the divider between the **TabBar** and **TabContent** components.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[HdsDividerStyle](#hdsdividerstyle)> | Yes | Divider style. By default, the divider displays/hides with scrolling motion. **mode**: divider mode, including always visible, always hidden, and visible/hidden with scrolling motion (when the content area extends beyond the tab bar). **style**: divider style |

1. To use this setting, ensure that the tab bar is placed at the bottom of the container by setting **barPosition** to **BarPosition.End** and **vertical** to **false**.
2. The effect of displaying/hiding the divider with scrolling motion is available only to components that use common APIs for scrolling. For other types of components, you need to implement this functionality by yourself.
3. To support the effect of display/hiding with scrolling motion, bind the corresponding list scrolling controller to the **HdsTabs** controller.

#### barBackgroundStyle

barBackgroundStyle(backgroundStyle: Optional<HdsTabsBackgroundStyle>)

Sets the blur style to gradient blur.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| backgroundStyle | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[HdsTabsBackgroundStyle](#hdstabsbackgroundstyle)> | Yes | Color and height of the blur effect. Default value: **#CCFFFFFF** in light mode and **#CC000000** in dark mode The height of the gradient blur is equal to the height of the **TabBar** component plus 32 vp. |

1. To use this setting, ensure that the tab bar is placed at the bottom of the container by setting **barPosition** to **BarPosition.End** and **vertical** to **false**.
2. The **TabBar** is overlaid on top of **TabContent** by setting **barOverlap** to **true**.
3. The default value of **barBackgroundBlurStyle** for **TabBar** is changed to **BlurStyle.NONE**.

#### blurStrategy

blurStrategy(value: BlurStrategy)

Sets the effective strategy for the blur type of the tab bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [BlurStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#blurstrategy) | Yes | Effective strategy for the blur type of the tab bar. The default value is **BlurStrategy.ADAPTIVE**. |

#### cachedMaxCount

cachedMaxCount(count: number, mode: TabsCacheMode)

Sets the maximum number of child components to cache and the caching mode. If this attribute is not set, all child components are cached by default and are not released after being cached.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| count | number | Yes | Maximum number of child components to cache. If the value is out of the range, the unnecessary child components are automatically released. The value must be greater than or equal to 0. |
| mode | [TabsCacheMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#tabscachemode19) | Yes | Caching mode for child components. Default value: **TabsCacheMode.CACHE_BOTH_SIDE** |

#### barFloatingStyle

barFloatingStyle(barFloatingStyle?: Optional<HdsTabsFloatingStyle>)

Sets the tab bar to the floating style.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| barFloatingStyle | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[HdsTabsFloatingStyle](#hdstabsfloatingstyle)> | No | Floating style to be set for the tab. |

#### HdsTabsFloatingStyle

Sets the floating style attributes of the tab bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| barWidth | [HdsBarWidthRangeOptions](#hdsbarwidthrangeoptions) | No | Yes | Width of the tab bar. Default value: If the number of tabs is less than or equal to 3 and the width of **HdsTabs** is less than 600 vp, the width of the tab bar is 76 vp \× number of tabs + 8 vp. If the width of **HdsTabs** is greater than or equal to 600 vp, the width of the tab bar is 80 vp \× number of tabs + 8 vp. If the number of tabs is greater than or equal to 4, the maximum width of the tab bar cannot exceed 328 vp. |
| barSideMargin | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Left and right margins of the tab bar and **HdsTabs**. The percentage unit is not supported. Default value: When the width of **HdsTabs** is less than 600 vp, the default margin is 16 vp. When the width of **HdsTabs** ranges from 600 vp to 840 vp, the default margin is 24 vp. When the width of **HdsTabs** is greater than 840 vp, the default margin is 32 vp. |
| barBottomMargin | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Distance between the tab bar and the bottom of **HdsTabs**. The percentage unit is not supported. Default value: **0vp** (The tab bar is 0 vp away from the bottom of **HdsTabs** by default.) |
| gradientMask | [HdsTabsBackgroundStyle](#hdstabsbackgroundstyle) | No | Yes | Style of the mask layer of the background, which can be used to set the height and color of the mask layer. Default value: **#CCF1F3F5** in light mode and **#99000000** in dark mode The mask height is equal to the default height of the tab bar plus 16 vp. **NOTE**: The mask height cannot be set to 0. |
| miniBar | [HdsTabsMiniBar](#hdstabsminibar) | No | Yes | Attribute of the mini bar. Default value: **undefined**, indicating that there is no mini bar. |
| adaptToHandedness | boolean | No | Yes | Indicates whether to enable handedness adaptation. **true**: yes **false**: no The default value is **false**. **NOTE**: The handedness adaptation capability depends on the underlying hardware. Some historical devices do not support this capability. |
| lightColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Lighting color of the tab bar. Default value: **#33E5E5E5** in dark mode and **#33fffffff** in light mode |
| barOpacity | number | No | Yes | Opacity of the tab bar. The value **1** indicates opaque, and the value **0** indicates fully transparent. The value range is [0, 1]. Default value: **1** |
| thermoCtrl | boolean | No | Yes | Indicates whether to enable temperature control. **true**: yes **false**: no The default value is **false**. |
| systemMaterialEffect | [SystemMaterialParams](#systemmaterialparams) | No | Yes | Material parameter. Default value: **undefined**, indicating no new material. |
| barBackgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of the mini bar and tab bar. **Since:** 26.0.1 |

#### HdsBarWidthRangeOptions

Sets the tiered width of the tab bar or [mini bar](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-bar-floating#mini-bar).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| smallWidth | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | When the width of **HdsTabs** is less than 440 vp, the width of the tab bar or mini bar cannot be set in percentage. Default value: If the number of tabs is less than or equal to 3 and the width of **HdsTabs** is less than 600 vp, the width of the tab bar is 76 vp \× number of tabs + 8 vp. If the number of tabs is greater than or equal to 4, the maximum width of the tab bar cannot exceed 328 vp. The maximum width of the mini bar cannot exceed 328 vp. |
| mediumWidth | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | When the width of **HdsTabs** is between 440 vp and 600 vp, or the width is between 600 vp and 840 vp and the aspect ratio is less than 0.8, the width of the tab bar or mini bar cannot be set in percentage. Default value: If the number of tabs is less than or equal to 3 and the width of **HdsTabs** is less than 600 vp, the width of the tab bar is 76 vp \× number of tabs + 8 vp. If the width of **HdsTabs** is greater than 600 vp, the width of the tab bar is 80 vp \× number of tabs + 8 vp. If the number of tabs is greater than or equal to 4, the maximum width of the tab bar cannot exceed 328 vp. The maximum width of the mini bar cannot exceed 328 vp. |
| largeWidth | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | When the width of **HdsTabs** is greater than 840 vp or the width is between 600 vp and 840 vp and the aspect ratio is greater than 0.8, the width of the tab bar or mini bar cannot be set in percentage. Default value: If the number of tabs is less than or equal to 3, the width of the tab bar is 80 vp \× number of tabs + 8 vp. If the number of tabs is greater than or equal to 4, the maximum width of the tab bar cannot exceed 328 vp. The maximum width of the mini bar cannot exceed 328 vp. |

#### HdsTabsMiniBar

Sets the attributes of the mini bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| miniBarBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8)\|[ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent) | No | No | Custom content area of the mini bar. |
| miniBarWidth | [HdsBarWidthRangeOptions](#hdsbarwidthrangeoptions) | No | Yes | Tiered widths applied upon expanding the mini bar. The maximum width cannot exceed 328 vp. |
| miniBarStyle | [HdsBarStyle](#hdsbarstyle) | No | Yes | Style of the mini bar. This parameter is valid only when the width of **HdsTabs** is less than 600 vp. When a mini bar is created for the first time, it is collapsed by default. If the width of **HdsTabs** is greater than 600 vp, it is expanded. |
| onBarStyleChange | [BarStyleChangeCallback](#barstylechangecallback) | No | Yes | Callback for updating the tab bar or mini bar style. |
| onMiniBarAnimationStart | [MiniBarAnimationStartCallback](#minibaranimationstartcallback) | No | Yes | Callback for starting the animation of expanding or collapsing the mini bar. |
| onMiniBarAnimationEnd | [MiniBarAnimationEndCallback](#minibaranimationendcallback) | No | Yes | Callback for ending the animation of expanding or collapsing the mini bar. |
| onTabBarAnimationStart | [TabBarAnimationStartCallback](#tabbaranimationstartcallback) | No | Yes | Callback for starting the animation of expanding or collapsing the tab bar. |
| enableMiniBarBackground | boolean | No | Yes | Background of the mini bar. **true**: The mini bar follows the background of the tab bar. **false**: The background of the mini bar is transparent. The default value is **true**. |
| enableMiniBarClip | boolean | No | Yes | Indicates whether the mini bar clips the **miniBarBuilder** content. **true**: yes **false**: no The default value is **true**. |
| barLayoutMode | [HdsBarLayoutMode](#hdsbarlayoutmode) | No | Yes | Layout mode of the mini bar and tab bar. - If this parameter is not set, the mini bar and tab bar are displayed in left-right layout by default. - If this parameter is set to **HORIZONTAL**, the mini bar and tab bar are displayed in horizontal left-right layout. - If this parameter is set to **VERTICAL**, the mini bar and tab bar are displayed in vertical top-down layout. **Since:** 6.1.1(24) |

When the mini bar and tab bar are displayed in left-right layout:

- If the width of the HdsTabs component is less than 440 vp and the mini bar is expanded while the tab bar is collapsed, or the mini bar is collapsed while the tab bar is expanded, the tab bar and mini bar are displayed in the middle of the bottom.
- If the width of the HdsTabs component ranges from 440 vp to 600 vp, and the mini bar is expanded and the tab bar is collapsed or the mini bar is collapsed and the tab bar is expanded, the expanded tab bar or mini bar is displayed in the middle of the bottom.
- If the width of the HdsTabs component is greater than 600 vp and the tab bar and mini bar are expanded at the same time, the tab bar and mini bar are displayed in the middle of the bottom.

#### SystemMaterialParams

Defines material effect parameters.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs but can be called on phones and tablets. Before calling this API on a PC/2-in-1 device, call [getSystemMaterialTypes()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsmaterial#getsystemmaterialtypes) to query the material capabilities supported by the current device.

**Since:** 6.1.0(23)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| materialType | [hdsMaterial.MaterialType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsmaterial#materialtype) | No | Yes | Material type. Default value: **hdsMaterial.MaterialType.NONE** |
| materialLevel | [hdsMaterial.MaterialLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsmaterial#materiallevel) | No | Yes | Material level. Default value: **hdsMaterial.MaterialLevel.ADAPTIVE** **NOTE** **The default value ADAPTIVE is recommended.** In this mode, the system dynamically adjusts the material effect of the component based on the computing power of the current device, achieving the optimal balance between performance and display effect. **If the system adaptation capability is not used,** call the [getSystemMaterialTypes()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsmaterial#getsystemmaterialtypes) API to query the material capabilities supported by the current device, and then select the corresponding material effect enumeration based on the query result. 1. If the query result indicates that the current device supports the **IMMERSIVE** material type, you can use the **EXQUISITE** or **GENTLE** effect. 2. If the query result indicates that the current device does not support the **IMMERSIVE** material type, you are advised to use the **SMOOTH** effect to reduce stuttering and heat risks and ensure user experience. **Detailed usage guide:** For details, please refer to [HDS Component Guide to Using Immersive Light Materials](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-component-material#using-custom-immersive-light-effects). |

#### HdsAnimationMode

Displays the hidden animation mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

| Name | Value | Description |
| --- | --- | --- |
| SCROLL_ANIMATION | 0 | Scrolling animation. |
| CLICK_ANIMATION | 1 | Tap animation. |

#### HdsBarStyle

Enumerates the styles of the tab bar and [mini bar](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-bar-floating#mini-bar).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

| Name | Value | Description |
| --- | --- | --- |
| COLLAPSE | 0 | Collapsed style. |
| EXPAND | 1 | Expanded style. |

#### HdsBarLayoutMode

Enumerates the layout modes of the mini bar and tab bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.1(24)

| Name | Value | Description |
| --- | --- | --- |
| HORIZONTAL | 0 | Horizontal layout: The mini bar and tab bar are arranged horizontally. |
| VERTICAL | 1 | Vertical layout: The mini bar and tab bar are arranged vertically. |

#### HdsTabsBarChangeMode

Enumerates the update modes of the tab bar and [mini bar](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-bar-floating#mini-bar).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

| Name | Value | Description |
| --- | --- | --- |
| NORMAL | 0 | Normal mode. The screen size update triggers the update of the style and width of the mini bar and tab bar. |
| USER_CLICK | 1 | User tap mode. The user taps the collapsed mini bar or tab bar to trigger the update of the style and width. |
| APP_TRIGGER | 2 | App trigger mode. The app triggers the style update through the controller. |

#### BarStyleChangeCallback

type BarStyleChangeCallback = (miniBarStyle: HdsBarStyle, tabBarStyle: HdsBarStyle, miniBarWidth: number, tabBarWidth: number, mode: HdsTabsBarChangeMode) => void

Callback triggered when the style of the [mini bar](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-bar-floating#mini-bar) or tab bar is updated.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| miniBarStyle | [HdsBarStyle](#hdsbarstyle) | Yes | Mini bar style. |
| tabBarStyle | [HdsBarStyle](#hdsbarstyle) | Yes | Tab bar style. |
| miniBarWidth | number | Yes | Width of the mini bar, in vp. |
| tabBarWidth | number | Yes | Width of the tab bar, in vp. |
| mode | [HdsTabsBarChangeMode](#hdstabsbarchangemode) | Yes | Style update type. |

#### MiniBarAnimationStartCallback

type MiniBarAnimationStartCallback = (style: HdsBarStyle, width: number) => void

Called when the [mini bar](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-bar-floating#mini-bar) starts to collapse or expand.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| style | [HdsBarStyle](#hdsbarstyle) | Yes | Status of the mini bar when the animation starts. |
| width | number | Yes | Width of the mini bar when the animation ends, in vp. |

#### MiniBarAnimationEndCallback

type MiniBarAnimationEndCallback = (style: HdsBarStyle) => void

Called when the [mini bar](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-tabs-bar-floating#mini-bar) animation ends.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| style | [HdsBarStyle](#hdsbarstyle) | Yes | Status of the mini bar when the animation ends. |

#### TabBarAnimationStartCallback

type TabBarAnimationStartCallback = (style: HdsBarStyle, width: number) => void

Called when the animation of collapsing or expanding the bottom tab bar starts.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| style | [HdsBarStyle](#hdsbarstyle) | Yes | Status of the tab bar when the animation starts. |
| width | number | Yes | Width of the tab bar when the animation ends, in vp. |

#### HdsDividerStyle

Sets the tab bar divider.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| mode | [DividerMode](#dividermode) | No | No | Display mode of the tab bar divider. The default value is **DividerMode.FOLLOW_SCROLL**. |
| style | [DividerStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#dividerstyle10) | No | Yes | Tab bar divider style. Default value: {strokeWidth: '1px', color: '#33000000'}. |

#### HdsTabsBackgroundStyle

Tab background style.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| maskColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Tab background color. |
| maskHeight | number | No | Yes | Tab background height. |

#### Events

#### onChange

onChange(event: Callback<number>)

Triggered when tabs at the bottom are switched.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<number> | Yes | Triggered when tabs at the bottom are switched, which will be used to obtain the tab subscript after switching. |

#### onAnimationStart

onAnimationStart(handler: OnTabsAnimationStartCallback)

Triggered when the switching animation starts. When [animationDuration](#animationduration) is set to **0**, the animation is disabled and this callback is not triggered.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [OnTabsAnimationStartCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#ontabsanimationstartcallback18) | Yes | Triggered when the switching animation starts. |

#### onContentWillChange

onContentWillChange(handler: OnTabsContentWillChangeCallback)

Triggered when a new page is about to be displayed.

This event is triggered when any of the following occurs:

1. The user swipes through **TabContent** to switch to a new page.
2. The **TabsController.changeIndex** API is called to switch to a new page.
3. When the **index** attribute is changed to switch to a new page.
4. The user taps a tab on the tab bar to switch to a new page.
5. The user presses the left or right arrow key on the keyboard to switch to a new page while the tab bar has focus.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [OnTabsContentWillChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#ontabscontentwillchangecallback18) | Yes | Handler triggered when a new tab page is about to be displayed. |

#### onTabBarClick

onTabBarClick(event: Callback<number>)

Callback triggered when a tab is tapped.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

Parameters

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<number> | Yes | Index of the tab that is tapped. The index starts from **0**. |

#### onSelected

onSelected(event: Callback<number>)

Triggered when tabs at the bottom are switched.

This event is triggered when any of the following occurs:

1. The page switching animation starts when the user lifts their finger after swiping, and the swipe meets the threshold for page turning.
2. The changeIndex API is called through TabsController, and the animation starts.
3. The index attribute value of the state variable is dynamically modified.
4. A tab is tapped.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<number> | Yes | Index of the currently selected element. |

#### onUnselected

onUnselected(event: Callback<number>)

Triggered when the selected element changes. The index of the element that is about to be hidden is returned.

This event is triggered when any of the following occurs:

1. The page switching animation starts when the user lifts their finger after swiping, and the swipe meets the threshold for page turning.
2. The changeIndex API is called through TabsController, and the animation starts.
3. The index attribute value of the state variable is dynamically modified.
4. A tab is tapped.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<number> | Yes | Index of the element that is about to be hidden. |

#### ExtendBarMode

Enumerates layout modes of the tab bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| HALF_SCREEN_FIXED | 100 | Half-screen, center-aligned tab bar layout. |

#### DividerMode

Enumerates display modes of the tab bar divider.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| VISIBLE | 0 | Display mode of the tab bar divider: always visible. |
| NONE | 1 | Display mode of the tab bar divider: always hidden. |
| FOLLOW_SCROLL | 2 | Display mode of the tab bar divider: visible/hidden with scrolling motion. |

#### HdsBarMode

type HdsBarMode= ExtendBarMode | BarMode

Sets the layout mode and extension mode of the tab bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

| Type | Description |
| --- | --- |
| [ExtendBarMode](#extendbarmode) | Extension mode of the tab bar. |
| [BarMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#barmode) | Layout mode of the tab bar. |

#### bleedIconStyle

bleedIconStyle(builder: CustomTabBuilder): void

Customizes the tab icon bleed style for the **TabsContent** component.

**Decorator:** @Builder

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| builder | [CustomTabBuilder](#customtabbuilder) | Yes | Bleed style of a custom component. |

#### CustomTabBuilder

type CustomTabBuilder= () => void

Defines a custom component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSPattern.Standard

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.0.0(20)

#### HdsTabsModifier

Dynamically sets the attributes and style of the **HdsTabs** component, which is inherited from [HdsTabsAttribute](#attributes).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

#### applyNormalAttribute

applyNormalAttribute?(instance: HdsTabsAttribute): void

Applies the style of a component in normal state.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| instance | [HdsTabsAttribute](#attributes) | Yes | Dynamically sets the attributes of the **HdsTabs** component. |

#### Example

#### Displaying/Hiding the Tab Bar Divider

You can set the tab bar divider style to support display modes, including always visible, always hidden, and visible/hidden with scrolling motion.

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsTabsAttribute. For details, refer to the "Modules to Import" section of the HdsTabs reference document.
import {
  HdsTabs, HdsTabsAttribute, HdsTabsController, DividerMode
} from '@kit.UIDesignKit';

@Entry
@Component
struct Index {
  private controller: HdsTabsController = new HdsTabsController();
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8];
  @State mode: DividerMode = DividerMode.FOLLOW_SCROLL;
  listScroller0: ListScroller = new ListScroller();
  listScroller1: ListScroller = new ListScroller();

  aboutToAppear(): void {
    this.controller.bindScroller(0, this.listScroller0);
    this.controller.bindScroller(1, this.listScroller1);
  }

  aboutToDisappear(): void {
    this.controller.unbindScroller(this.listScroller0);
    this.controller.unbindScroller(this.listScroller1);
  }

  build() {
    Column() {
      Column() {
        Row() {
          Text('Show divider:')
            .width('25%')
          Button('Visible')
            .onClick(() => {
              this.mode = DividerMode.VISIBLE; // Set the divider to be always visible.
            })
          Button('None')
            .onClick(() => {
              this.mode = DividerMode.NONE; // Set the divider to be always hidden.
            })
          Button('Follow Scroll')
            .onClick(() => {
              this.mode = DividerMode.FOLLOW_SCROLL; // Set the divider to be always visible/hidden with scrolling motion.
            })
        }
      }
      .justifyContent(FlexAlign.Center)
      .width('100%')
      .height('10%')

      HdsTabs({ controller: this.controller }) {
        TabContent() {
          this.ContentBuilder(this.listScroller0)
        }
        .tabBar({ icon: $r('app.media.startIcon'), text: 'Tab 1' })

        TabContent() {
          this.ContentBuilder(this.listScroller1)
        }
        .tabBar({ icon: $r('app.media.startIcon'), text: 'Tab 2' })
      }
      .barOverlap(true)
      .barPosition(BarPosition.End)
      .vertical(false)
      .divider({
        mode: this.mode,
        style: {
          color: Color.Black,
          strokeWidth: 1,
          startMargin: 0,
          endMargin: 0
        }
      })
      .width('100%')
      .height('90%')
    }
  }

  @Builder
  ContentBuilder(listScroller: Scroller) {
    List({ scroller: listScroller }) {
      ForEach(this.arr, (item: number) => {
        ListItem() {
          Text("item" + item)
            .height(96)
            .width('100%')
            .backgroundColor(item % 2 === 0 ? Color.Pink : Color.Yellow)
            .textAlign(TextAlign.Center)
        }
      }, (item: string) => item)
    }
    .width('100%')
    .height('100%')
  }
}
```

**Table 1** Effect

| Always Visible | Always Hidden | Visible/Hidden with Scrolling Motion |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/g4xYG7usQjC4eurfMC-74g/en-us_image_0000002800111992.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=216077A626625975F20EC43BD967947428FDD59F3DA6985532FE07991F62AA96) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/otelqQixSGec6f7CSAcJ2Q/en-us_image_0000002828551881.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=D549D4C3716C4AB712424983A41E6A242F492D17FD47E6A6F39EE7BD0AD01FE8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/985L7mVATTmNyt9cUxIxnA/en-us_image_0000002828671817.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=31E21DFCEBE2A3654E8EE86FEAF9E49BDBE6ADB64014FF14CED24C6D475FB1AE) |

#### Supporting Gradient Blur

Set **barBackgroundStyle** for the **HdsTabs** component to customize the color and height of the blur to implement gradient blur.

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsTabsAttribute. For details, refer to the "Modules to Import" section of the HdsTabs reference document.
import { HdsTabs, HdsTabsAttribute, HdsTabsController } from '@kit.UIDesignKit';

@Entry
@Component
struct Index {
  private controller: HdsTabsController = new HdsTabsController();

  build() {
    Column() {
      HdsTabs({ controller: this.controller }) {
        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.White)
        }
        .tabBar({ icon: $r('app.media.startIcon'), text: 'Tab 1' })

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.White)
        }
        .tabBar({ icon: $r('app.media.startIcon'), text: 'Tab 2' })
      }
      .barOverlap(true)
      .barPosition(BarPosition.End)
      .vertical(false)
      .barBackgroundStyle({
        maskColor: Color.Orange,
        maskHeight: 80
      })
    }
  }
}
```

Display effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/YvSc5BbDQc20NhVARofAFA/en-us_image_0000002800271930.png?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=766B61F2CDB8313F75ACA731B1330253FC9EFE88C75E1F33A1688FA0E7B5109C)

#### Supporting the Bleed Style

You can set the tab bar style for the **TabContent** child component of the **HdsTabs** component to implement the bleed style.

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsTabsAttribute. For details, refer to the "Modules to Import" section of the HdsTabs reference document.
import { HdsTabs, HdsTabsAttribute, bleedIconStyle } from '@kit.UIDesignKit';

@Entry
@Component
struct Index {
  build() {
    Column() {
      HdsTabs() {
        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Yellow)
        }
        .tabBar(bleedIconStyle(() => {
          this.tabBuilder()
        }))

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Blue)
        }
        .tabBar(this.tabBuilder())
      }
      .vertical(false)
      .barPosition(BarPosition.End)
    }
  }

  @Builder
  tabBuilder() {
    Column() {
      Image($r('app.media.startIcon'))
        .width(48)
        .height(48)
        .borderRadius(24)
    }
  }
}
```

Display effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/PbQp4B4wTEyaCJcr1pr2PA/en-us_image_0000002800111994.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=00896A84BDE1646706F3B686782076185C488F8E7B25DC302277EB8B26D4BA98)

#### Supporting Half-Screen-based Center Alignment

You can set **barMode** to **ExtendBarMode.HALF_SCREEN_FIXED** for the **HdsTabs** component, and configure that the total height of all tabs is one fourth of the height of the **HdsTabs** component and the tabs are in the middle of a half screen.

**Device behavior differences:** This API has no effect on TVs, but works properly on other devices.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsTabsAttribute. For details, refer to the "Modules to Import" section of the HdsTabs reference document.
import { HdsTabs, HdsTabsAttribute, ExtendBarMode } from '@kit.UIDesignKit';

@Entry
@Component
struct Index {
  @State isVertical: boolean = true;

  build() {
    Column() {
      HdsTabs({ barPosition: BarPosition.End }) {
        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Yellow)
        }
        .tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), 'Yellow'))

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Blue)
        }
        .tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), 'Blue'))

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Pink)
        }
        .tabBar(new BottomTabBarStyle($r('sys.media.ohos_app_icon'), 'Pink'))
      }
      .vertical(this.isVertical)
      .barMode(ExtendBarMode.HALF_SCREEN_FIXED)
      .width('100%')
      .height('100%')
    }
  }
}
```

Display effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/S5MwRYFlSlCevNbvxFDKAg/en-us_image_0000002828551883.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9A1A3ABD5E986C58C54F0869A96EE1104D27104A22559631F4643C41495BB00)

#### Floating Tab Bar Style

You can set **barFloatingStyle** of the **HdsTabs** component, and set **barOverlap** to **true**, **vertical** to **false**, and **barPosition** to **BarPosition.End** to implement the floating style of the tab bar. If you set **miniBar** in **barFloatingStyle**, a mini bar can be implemented.

```
import { HdsTabs, HdsTabsAttribute, HdsTabsController, hdsMaterial } from '@kit.UIDesignKit';

@Entry
@Component
struct Index {
  // Initialize the HdsTabs controller.
  private controller: HdsTabsController = new HdsTabsController();

  @Builder
  miniBarBuilder() {
    Row() {
      Column() {
        Image($r('app.media.alarm_stop'))
          .width(40)
          .height(40)
          .borderRadius(40)
      }.width(48).height(48).justifyContent(FlexAlign.Center).margin({left: 4, right: 4})

      Text('Hello')

      Column() {
        Image($r('sys.media.ohos_ic_public_pause'))
          .width(40)
          .height(40)
          .borderRadius(40)
      }.width(48).height(48).justifyContent(FlexAlign.Center)
    }
  }

  build() {
    Column() {
      HdsTabs({ controller: this.controller }) {
        TabContent() {
          Scroll() {
            Column(){
              Image($r('app.media.ocean'))
              Image($r('app.media.desert'))
              Image($r('app.media.mountain'))
              Image($r('app.media.sunset'))
            }
          }
        }
        .tabBar(new BottomTabBarStyle($r('sys.media.ohos_ic_public_clock'), 'Green'))

        TabContent() {
          Image($r('app.media.ocean'))
        }
        .tabBar(new BottomTabBarStyle($r('sys.media.wifi_router_fill'), 'Blue'))

        TabContent() {
          Image($r('app.media.ocean'))
        }
        .tabBar(new BottomTabBarStyle($r('sys.media.ohos_ic_public_clock'), 'Yellow'))
      }
      // Set barOverlap to true, vertical to false, and barPosition to BarPosition.End.
      .barOverlap(true)
      .barPosition(BarPosition.End)
      .vertical(false)
      // Set the tab bar floating style.
      .barFloatingStyle({
        barWidth: { smallWidth: 200, mediumWidth: 300, largeWidth: 400 },
        barBottomMargin: 28,
        gradientMask: { maskColor: '#66F1F3F5', maskHeight: 92 },
        systemMaterialEffect: {
          materialType: hdsMaterial.MaterialType.IMMERSIVE,
          materialLevel: hdsMaterial.MaterialLevel.ADAPTIVE
        },
        // Set the mini bar. If the mini bar is not set, only the tab bar is available.
        miniBar: {
          miniBarBuilder: () => this.miniBarBuilder()
        }
      })
    }
  }
}
```

Display effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/vBmNj33_SWGJpW3GIL32Og/en-us_image_0000002828671819.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C9D3EA866CF8E209521A63BA3600A2786460B44A757C424C1469B9AD8780466)
