---
title: "HdsNavDestination (Navigation Child Page Container)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination
fileName: ui-design-hdsnavdestination
lang: en
section: "Guides and API references > API references > Application Framework > UI Design Kit > ArkTS Components"
updated: "2026-12-02 11:55:33"
---
# HdsNavDestination (Navigation Child Page Container)

As the root container of the child page, **HdsNavDestination** is used to display the content area of the [HdsNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation) component. By default, it supports dynamic blur styles of the title bar that activate with content scrolling. For 6.0.0(20) and later, you are advised to use [bindToScrollable](#bindtoscrollable) or [bindToNestedScrollable](#bindtonestedscrollable) to bind the navigation component to a scrollable container component. This allows you to utilize the navigation component's scrolling functions to implement features like dynamic blur effects and title bar's dynamic visibility transition during content scrolling, ultimately providing a superior UI experience.

**Since:** 5.1.0(18)

- You are advised to use the HdsNavDestination component in conjunction with the HdsNavigation component, and the HdsNavDestination component will act as the root node for the navigation destination page. When used alone, it can only function as a standard container component and does not possess any routing-related attributes or capabilities.
- If the lifecycle of an intermediate page in the routing stack changes, the lifecycle callbacks (onWillShow, onShown, onHidden, onWillDisappear) of the top HdsNavDestination in the stack both before and after the navigation will be triggered last in the sequence.
- The zIndex attribute cannot be added to HdsNavDestination. Otherwise, the system-defined order will be overwritten, which may cause display exceptions.

#### Modules to Import

- HdsNavDestinationAttribute is essential for configuring the HdsNavDestination component. In version 6.0.1(21) and earlier, you must manually import HdsNavDestinationAttribute after importing the HdsNavDestination component. Otherwise, a compilation error is reported. However, starting from version 6.0.2(22), the compilation toolchain automatically imports HdsNavDestinationAttribute when it detects the HdsNavDestination component, so manual import is no longer necessary.
- If you manually import HdsNavDestinationAttribute, DevEco Studio shows it as disabled (grayed out). In version 6.0.1(21) and earlier, removing this import causes a compilation error. But from version 6.0.2(22) onward, removing it does not affect the functionality.

Version 6.0.1(21) and earlier:

```
import { HdsNavDestination, HdsNavDestinationAttribute } from '@kit.UIDesignKit';
```

Version 6.0.2(22) and later:

```
import { HdsNavDestination } from '@kit.UIDesignKit';
```

#### Child Components

- Child component types: system and custom components, including rendering control types ([if/else](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-ifelse), [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach), and [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach)).
- Number of child components: multiple.

#### APIs

HdsNavDestination()

Creates a root container for child pages of the [HdsNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation) component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

#### Attributes

[Universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are supported.

Avoid setting layout-related attributes such as the position and size. They may result in display issues on the page.

#### titleBar

titleBar(options?: HdsNavigationTitleBarOptions)

Sets the style and content of the **titleBar** area (including the return icon area, title area, menu area, and background) of the **HdsNavDestination** component.

When the title string is too long: (1) If no subtitle is set, the string is scaled down and wrapped in two lines. Any content exceeding this will be truncated with an ellipsis (...). (2) If a subtitle is set, the title string is scaled down and then clipped with an ellipsis (...).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [HdsNavigationTitleBarOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#hdsnavigationtitlebaroptions) | No | Title bar settings. |

#### hideTitleBar

hideTitleBar(hide: boolean, animated?: boolean)

Sets whether to hide the title bar and whether to animate the visibility change.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| hide | boolean | Yes | Indicates whether to hide the title bar. The default value is **false**. - **true**: yes - **false**: no |
| animated | boolean | No | Indicates whether to animate the visibility change. The default value is **false**. - **true**: yes - **false**: no |

#### hideBackButton

hideBackButton(value: boolean)

Sets whether to hide the back button on the title bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Indicates whether to hide the back button on the title bar. The default value is **false**. - **true**: yes - **false**: no |

#### mode

mode(value: NavDestinationMode)

Sets the type of the **HdsNavDestination** component. Its value cannot be changed dynamically.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [NavDestinationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#navdestinationmode11) | Yes | **HdsNavDestination** component type. The default value is **NavDestinationMode.STANDARD**. |

#### toolbarConfiguration

toolbarConfiguration(toolbarParam: Array<ToolbarItem> | CustomBuilder, options?: NavigationToolbarOptions)

Sets the content of the toolbar. If this API is not called, the toolbar remains hidden.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| toolbarParam | Array<[ToolbarItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#toolbaritem10)> \| [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | Content of the toolbar. When configured with Array<[ToolbarItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#toolbaritem10)>, the toolbar follows the rules below: - In [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationmode9) mode, this component is not recommended. It is recommended that you use the [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) component together with the [ToolBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-toolbar) component to avoid layout display issues. - Toolbar items are evenly distributed on the bottom toolbar, with text and icons evenly spaced in each content area. - If any item contains overlong text and there are fewer than five items, the toolbar will increase the item width to accommodate the text until the toolbar spans the screen width, reduce the text size progressively, wrap the text into two lines and truncate the exceeding text. - The toolbar shows a maximum of five icons, with any additional icons placed into an automatically generated **More** icon. When configured with [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8), the toolbar does not follow the above rules, except for evenly distributing items at the bottom toolbar. |
| options | [NavigationToolbarOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationtoolbaroptions11) | No | Toolbar options. |

The following are not allowed: modify the icon size through the **fontSize** attribute of the **SymbolGlyphModifier** object, change the animation effects through the **effectStrategy** attribute, or change the type of animation effects through the **symbolEffect** attribute.

#### hideToolBar

hideToolBar(hide: boolean, animated?: boolean)

Sets whether to hide the toolbar and whether to animate the visibility change.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| hide | boolean | Yes | Indicates whether to hide the toolbar. The default value is **false**. - **true**: yes - **false**: no |
| animated | boolean | No | Indicates whether to animate the visibility change. The default value is **false**. - **true**: yes - **false**: no |

#### ignoreLayoutSafeArea

ignoreLayoutSafeArea(types?: Array<LayoutSafeAreaType>, edges?: Array<LayoutSafeAreaEdge>)

Ignores the layout safe area by allowing the component to extend into the non-safe areas of the screen.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| types | Array <[LayoutSafeAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#layoutsafeareatype12)> | No | Types of non-safe areas to extend into. The default value is **[LayoutSafeAreaType.SYSTEM]**. |
| edges | Array <[LayoutSafeAreaEdge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#layoutsafeareaedge12)> | No | Edges for extending the safe area. The default value is **[LayoutSafeAreaEdge.TOP, LayoutSafeAreaEdge.BOTTOM]**. |

After **LayoutSafeArea** is set:

When **LayoutSafeAreaType.SYSTEM** is used, the component can extend into the non-safe areas if its boundaries overlap with them.

For example, if the device's top status bar is 100 high, the component can extend into the non-safe areas only when there is an absolute vertical offset between 0 and 100.

If the component extends into the non-safe areas, events triggered within those areas (such as tap events) might be blocked by the system. This allows the system to prioritize responses to system components such as the status bar.

#### systemBarStyle

systemBarStyle(originalStyle: Optional<SystemBarStyle>, scrollEffectStyle: Optional<SystemBarStyle>)

Sets the style of the system status bar when the home page of the **HdsNavDestination** component is displayed. If the **systemBarStyle** attribute is not used together with the **HdsNavigation** component, it may not take effect. Ensure that the **HdsNavigation** component is correctly configured before using this attribute.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| originalStyle | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[SystemBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#systembarstyle12)> | Yes | Initial style of the system status bar. If the **systemBarStyle** attribute is not set, the font color of the main title bar is used. |
| scrollEffectStyle | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[SystemBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#systembarstyle12)> | Yes | Dynamic style of the system status bar after the dynamic style of the **HdsNavDestination** component takes effect. If the **systemBarStyle** attribute is not set, the font color of the main title bar is used. |

NOTE

1. The setting takes effect only when the **HdsNavigation** component is used as the root node of the **HdsNavDestination** component.
2. For other restrictions, please refer to the description of the [systemBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#systembarstyle) attribute of the **HdsNavigation** component.

#### recoverable

recoverable(recoverable: Optional<boolean>)

Sets whether the **HdsNavDestination** component is recoverable. If set to recoverable, when the app process exits unexpectedly and restarts, the **HdsNavDestination** component will be automatically recreated. To use this feature, ensure that the **recoverable** attribute is set for the **HdsNavigation** component associated with the **HdsNavDestination** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| recoverable | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<boolean> | Yes | Indicates whether the **HdsNavDestination** component is recoverable. By default, it is not recoverable. The default value is **false**. - **true**: yes - **false**: no |

#### dynamicHideTitleBar

dynamicHideTitleBar(value: DynamicHideParams)

Sets whether to dynamically trigger the display or hiding animation of the title bar as the content area scrolls. You are advised to call this API together with [bindToScrollable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#bindtoscrollable)/[bindToNestedScrollable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#bindtonestedscrollable) to achieve a better scrolling effect.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [DynamicHideParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#dynamichideparams) | Yes | Indicates whether to dynamically trigger the display or hiding animation of the title bar as the content area scrolls. If yes, the title bar mode cannot be dynamically switched. If the title bar mode is **HdsNavDestinationTitleMode.MODAL**, settings made through this API do not take effect. Attributes cannot be dynamically changed during the display and hiding process. |

#### bindToScrollable

bindToScrollable(scrollers: Array<Scroller>)

Binds the navigation component and scrollable container component to achieve the function of displaying/hiding the title area, status bar, and bottom custom area, delivering a better dynamic display and hiding experience.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scrollers | Array<[Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller)> | Yes | Controller of the target parent scrollable container. |

#### bindToNestedScrollable

bindToNestedScrollable(scrollers: Array<NestedScrollInfo>)

Binds the navigation component and nested scrollable container component to achieve the function of displaying/hiding the title area, status bar, and bottom custom area, delivering a better dynamic display and hiding experience.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scrollers | Array<[NestedScrollInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#nestedscrollinfo)> | Yes | Controller of the target nested scrollable containers. |

If a navigation component is bound to multiple scrollable containers, scrolling in any of these containers triggers the display or hiding animation of the title bar. Specifically, when any scrollable container reaches either the bottom or the top, the display animation for the title bar is triggered without delay.

As such, to ensure the optimal user experience, avoid triggering scroll events of multiple scrollable containers simultaneously.

#### systemTransition

systemTransition(type: NavigationSystemTransitionType)

Sets the system transition animation of the **HdsNavDestination** component. System transition animations for the title bar and content area can be configured separately.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | [NavigationSystemTransitionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#navigationsystemtransitiontype14) | Yes | Type of the system transition animation. The default value is **NavigationSystemTransitionType.DEFAULT**. |

#### customTransition

customTransition(delegate: NavDestinationTransitionDelegate)

Sets a custom transition animation for the **HdsNavDestination** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| delegate | [NavDestinationTransitionDelegate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#navdestinationtransitiondelegate15) | Yes | Delegation function for custom animations of the **HdsNavDestination** component. |

#### titleMode

titleMode(value: HdsNavDestinationTitleMode)

Sets the display mode of the page title bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [HdsNavDestinationTitleMode](#hdsnavdestinationtitlemode) | Yes | Display mode of the page title bar. The default value is **HdsNavDestinationTitleMode.MINI**. |

#### withTheme

withTheme(value: WithThemeOptions)

Sets the [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme) capability of **HdsNavDestination**. When using this function, ensure that the [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme) attribute configured for the **HdsNavDestination** component is the same as that configured for the corresponding [HdsNavigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation) component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.1.0(23)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [WithThemeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#withthemeoptions) | Yes | Options of the **WithTheme** component. |

#### Events

#### onShown

onShown(callback: Callback<void>)

Triggered when an **HdsNavDestination** page is displayed.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | Yes | Triggered when an **HdsNavDestination** page is displayed. |

#### onShown

onShown(callback: Callback<VisibilityChangeReason>)

Triggered when an **HdsNavDestination** page is displayed. [VisibilityChangeReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#visibilitychangereason21) is used to describe the trigger reason.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.1.0(23)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[VisibilityChangeReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#visibilitychangereason21)> | Yes | Triggered when an **HdsNavDestination** page is displayed. The callback provides the input parameter **VisibilityChangeReason** to describe the reason why **onShown** is triggered. |

#### onHidden

onHidden(callback: Callback<void>)

Triggered when an **HdsNavDestination** page is hidden.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | Yes | Triggered when an **HdsNavDestination** page is hidden. |

#### onHidden

onHidden(callback: Callback<VisibilityChangeReason>)

Triggered when an **HdsNavDestination** page is hidden. [VisibilityChangeReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#visibilitychangereason21) is used to describe the trigger reason.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.1.0(23)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[VisibilityChangeReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#visibilitychangereason21)> | Yes | Triggered when an **HdsNavDestination** page is hidden. The callback provides the input parameter **VisibilityChangeReason** to describe the reason why **onHidden** is triggered. |

#### onReady

onReady(callback: Callback<NavDestinationContext>)

Triggered when the **HdsNavDestination** component is about to build a child component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[NavDestinationContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#navdestinationcontext11)> | Yes | Triggered when the **HdsNavDestination** component is about to build a child component. |

#### onWillAppear

onWillAppear(callback: Callback<void>)

Triggered when the **HdsNavDestination** component is about to be mounted. The page stack can be modified in the callback and the modification takes effect in the current frame.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | Yes | Triggered when the **HdsNavDestination** component is about to be mounted. |

#### onWillDisappear

onWillDisappear(callback: Callback<void>)

Triggered when the **HdsNavDestination** component is about to be unmounted (or when the transition animation, if any, is about to start).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | Yes | Triggered when the **HdsNavDestination** component is about to be unmounted (or when the transition animation, if any, is about to start). |

#### onWillShow

onWillShow(callback: Callback<void>)

Triggered when the **HdsNavDestination** component is about to be displayed.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | Yes | Triggered when the **HdsNavDestination** component is about to be displayed. |

#### onWillHide

onWillHide(callback: Callback<void>)

Triggered when the **HdsNavDestination** component is about to be hidden.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | Yes | Triggered when the **HdsNavDestination** component is about to be hidden. |

#### onBackPressed

onBackPressed(callback: Callback<void, boolean>)

Takes effect when the page stack bound to the **HdsNavigation** component contains content. This callback is triggered when the back button is tapped.

The value **true** indicates that the back button logic is overridden, and **false** indicates that the previous page is displayed. You are advised not to set the back button custom event and the **onBackPressed** callback simultaneously.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void, boolean> | Yes | Triggered when the back button is tapped and the page stack bound to the **HdsNavigation** component contains content. |

#### onActive

onActive(callback: Optional<Callback<NavDestinationActiveReason>>)

Triggered when the **HdsNavDestination** component becomes active (on top of the stack and operable, with no special components blocking it).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.1(21)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[NavDestinationActiveReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#navdestinationactivereason17)>> | Yes | Reason why the **HdsNavDestination** component switches from inactive to active. |

#### onInactive

onInactive(callback: Optional<Callback<NavDestinationActiveReason>>)

Triggered when the **HdsNavDestination** component becomes inactive (not on top of the stack and inoperable, or on top but blocked by special components).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.1(21)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[NavDestinationActiveReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#navdestinationactivereason17)>> | Yes | Reason why the **HdsNavDestination** component switches from active to inactive. |

#### onResult

onResult(callback: Optional<Callback<ESObject>>)

Triggered when the **HdsNavDestination** component returns.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<ESObject>> | Yes | Page return callback. The **result** parameter passed by the [pop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pop11), [popToName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#poptoname11), or [popToIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#poptoindex11) API is returned. If this parameter is not passed, **undefined** is returned. |

#### onNewParam

onNewParam(callback: Optional<Callback<ESObject>>)

Triggered when the **HdsNavDestination** page previously in the stack is moved to the top of the stack through [launchMode.MOVE_TO_TOP_SINGLETON](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#launchmode12) or [launchMode.POP_TO_SINGLETON](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#launchmode12).

This callback will not be triggered by [replacePath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#replacepath12) or [replaceDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#replacedestination18).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<ESObject>> | Yes | Triggered when **onNewParam** is called. The callback returns the data passed to the target page during route redirection. |

#### HdsNavDestinationTitleMode

Defines the enumeration of the display mode for the title bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| MINI | 100 | The title is fixed at mini mode. The title bar height is 56 vp. |
| MODAL | 101 | The title is fixed at sheet mode. The background height is 64 vp, the title bar height is 56 vp, and the top padding height is 8 vp. |

#### Example

In the following code, the **titleBar** attribute is used to customize the dynamic blur style of the title bar when it scrolls with the content area.

```
import { HdsNavDestination, HdsNavDestinationAttribute, ScrollEffectType } from '@kit.UIDesignKit';
import { LengthMetrics } from '@kit.ArkUI';

const TITLE_BAR_HEIGHT_MINI: number = 56;

@Entry
@Component
struct PageOne {
  scroller: Scroller = new Scroller();

  build() {
    HdsNavDestination() {
      Scroll(this.scroller) {
        Column() {
          Blank().height(TITLE_BAR_HEIGHT_MINI)
          Image($r('app.media.scenery')).width('100%') // scenery is a custom resource. You need to replace it with your local resource.
        }
      }.edgeEffect(EdgeEffect.Spring).scrollBar(BarState.Off)
    }
    .titleBar({
      padding: {
        start: LengthMetrics.vp(2),
        end: LengthMetrics.vp(2)
      },
      style: {
        scrollEffectOpts: {
          enableScrollEffect: true,
          scrollEffectType: ScrollEffectType.COMMON_BLUR,
          blurEffectiveStartOffset: LengthMetrics.vp(0),
          blurEffectiveEndOffset: LengthMetrics.vp(20)
        },
        originalStyle: {
          backgroundStyle: {
            backgroundColor: $r('sys.color.ohos_id_color_background')
          },
          contentStyle: {
            titleStyle: { mainTitleColor: $r('sys.color.font_primary'), subTitleColor: $r('sys.color.font_secondary') },
            menuStyle: {
              backgroundColor: $r('sys.color.comp_background_tertiary'),
              iconColor: $r('sys.color.icon_primary')
            },
            backIconStyle: {
              backgroundColor: $r('sys.color.comp_background_tertiary'),
              iconColor: $r('sys.color.icon_primary')
            }
          }
        },
        scrollEffectStyle: {
          backgroundStyle: {
            backgroundColor: $r('sys.color.ohos_id_color_background_transparent')
          },
          contentStyle: {
            titleStyle: { mainTitleColor: $r('sys.color.font_primary'), subTitleColor: $r('sys.color.font_secondary') },
            menuStyle: {
              backgroundColor: $r('sys.color.comp_background_tertiary'),
              iconColor: $r('sys.color.icon_primary')
            },
            backIconStyle: {
              backgroundColor: $r('sys.color.comp_background_tertiary'),
              iconColor: $r('sys.color.icon_primary')
            }
          }
        }
      },
      content: {
        title: {
          mainTitle: 'PageOne',
        },
        menu: {
          value: [{
            content: {
              label: 'menu1',
              icon: 'resources/base/media/startIcon.png',
              isEnabled: true,
              action: () => {
                console.info('HdsNavDestination menu1');
              }
            }
          }, {
            content: {
              label: 'menu2',
              icon: 'resources/base/media/startIcon.png',
              isEnabled: true,
              action: () => {
                console.info('HdsNavDestination menu2');
              }
            }
          }]
        }
      }
    })
    .bindToScrollable([this.scroller])
    .systemBarStyle({ statusBarContentColor: '#0A59F7' }, { statusBarContentColor: '#C7C7CD' })
    .hideBackButton(false)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/udSIwag0TMyhhnUnZFqNDQ/en-us_image_0000002800271926.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=C57F8387CCFE7AFFB085E677B2BAD37E27FA614C75DFF4F9009200EA21E96374)

For more examples, please refer to [Example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation#example) of **HdsNavigation**.
