---
title: "HdsNavigation (Navigation Root View Container)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavigation
fileName: ui-design-hdsnavigation
lang: en
section: "Guides and API references > API references > Application Framework > UI Design Kit > ArkTS Components"
updated: "2026-12-02 11:55:31"
---
# HdsNavigation (Navigation Root View Container)

This module provides the navigation component capability, supporting dynamic blur styles of the title bar that activate with content scrolling. For 6.0.0(20) and later, you are advised to use [bindToScrollable](#bindtoscrollable) or [bindToNestedScrollable](#bindtonestedscrollable) to bind the navigation component to a scrollable container component. This allows you to utilize the navigation component's scrolling functions to implement features like dynamic blur effects and title bar's dynamic visibility transition during content scrolling, ultimately providing a superior UI experience.

The **HdsNavigation** component is the root view container for navigation. It typically functions as the root container of pages and includes a title bar, content area, and toolbar. By default, the content area switches between the home page content (child components of **HdsNavigation**) and non-home page content (child components of [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination)) through routing.

**Since:** 5.1.0(18)

#### Modules to Import

- HdsNavigationAttribute is essential for configuring the HdsNavigation component. In version 6.0.1(21) and earlier, you must manually import HdsNavigationAttribute after importing the HdsNavigation component. Otherwise, a compilation error is reported. However, starting from version 6.0.2(22), the compilation toolchain automatically imports HdsNavigationAttribute when it detects the HdsNavigation component, so manual import is no longer necessary.
- If you manually import HdsNavigationAttribute, DevEco Studio shows it as disabled (grayed out). In version 6.0.1(21) and earlier, removing this import causes a compilation error. But from version 6.0.2(22) onward, removing it does not affect the functionality.

Version 6.0.1(21) and earlier:

```
import { HdsNavigation, HdsNavigationAttribute } from '@kit.UIDesignKit';
```

Version 6.0.2(22) and later:

```
import { HdsNavigation } from '@kit.UIDesignKit';
```

#### Child Components

Child components are supported. You are advised to use [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10) together with the [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination) attribute for page routing.

#### APIs

HdsNavigation(pathInfos?: NavPathStack, homeDestination?: HomePathInfo)

Binds a navigation stack to the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pathInfos | [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10) | No | Information about the routing stack. |
| homeDestination | [HomePathInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#homepathinfo20) | No | Home page **NavDestination** information. **Since:** 26.0.1 |

#### Attributes

In addition to [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

#### titleBar

titleBar(options?: HdsNavigationTitleBarOptions)

Sets the styles and content of the **titleBar** area (including the return icon area, title area, menu area, and background) of the **HdsNavigation** component.

When the title string is too long:

(1) If no subtitle is set, the string is scaled down and wrapped in two lines. Any content exceeding this will be truncated with an ellipsis (...);

(2) If a subtitle is set, the subtitle is scaled down and then truncated with an ellipsis (...) if it is still overlong.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [HdsNavigationTitleBarOptions](#hdsnavigationtitlebaroptions) | No | Title bar settings. |

#### titleMode

titleMode(value: HdsNavigationTitleMode)

Sets the display mode of the page title bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [HdsNavigationTitleMode](#hdsnavigationtitlemode) | Yes | Display mode of the page title bar. The default value is **HdsNavigationTitleMode.FREE**. |

#### toolbarConfiguration

toolbarConfiguration(value: Array<ToolbarItem> | CustomBuilder, options?: NavigationToolbarOptions)

The following are not allowed: modify the icon size through the **fontSize** attribute of the **SymbolGlyphModifier** object, change the animation effects through the **effectStrategy** attribute, or change the type of animation effects through the **symbolEffect** attribute.

Sets the content of the toolbar. If this attribute is not set, no toolbar is displayed.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | Array<[ToolbarItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#toolbaritem10)> \| [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | Content of the toolbar. When configured with Array<[ToolbarItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#toolbaritem10)>, the toolbar follows the rules below: - In [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationmode9) mode, this component is not recommended. It is recommended that you use the [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) component together with the [ToolBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-toolbar) component to avoid layout display issues. - Toolbar items are evenly distributed on the bottom toolbar, with text and icons evenly spaced in each content area. - The toolbar shows a maximum of five icons, with any additional icons placed into an automatically generated **More** icon. When configured with [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8), the toolbar does not follow the above rules, except for evenly distributing items at the bottom toolbar. |
| options | [NavigationToolbarOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationtoolbaroptions11) | No | Defines the toolbar options. |

#### hideToolBar

hideToolBar(hide: boolean, animated?: boolean)

Sets whether to hide the toolbar and whether to animate the visibility change.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| hide | boolean | Yes | Indicates whether to hide the toolbar. The default value is **false**. - **true**: yes - **false**: no |
| animated | boolean | No | Indicates whether to animate the visibility change. The default value is **false**. - **true**: yes - **false**: no |

#### hideTitleBar

hideTitleBar(hide: boolean, animated?: boolean)

Sets whether to hide the title bar and whether to animate the visibility change.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| hide | boolean | Yes | Indicates whether to hide the title bar. The default value is **false**. - **true**: yes - **false**: no |
| animated | boolean | No | Indicates whether to animate the visibility change. The default value is **false**. - **true**: yes - **false**: no |

#### hideBackButton

hideBackButton(value: boolean)

Sets whether to hide the back button on the title bar. The back button is available only when [titleMode](#titlemode) is set to **HdsNavigationTitleMode.MINI**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Indicates whether to hide the back button on the title bar. The default value is **false**. - **true**: yes - **false**: no |

#### navBarWidth

navBarWidth(value: Length)

Sets the width of the navigation bar. This setting takes effect only when the **HdsNavigation** component is displayed in split mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | Yes | Width of the navigation bar. The default value is **240**. The unit is vp. **undefined**: No action is taken, and the navigation bar width remains consistent with the default value. |

#### navBarPosition

navBarPosition(value: NavBarPosition)

Sets the position of the navigation bar. This setting takes effect only when the **HdsNavigation** component is displayed in split mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [NavBarPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navbarposition9) | Yes | Position of the navigation bar. The default value is **NavBarPosition.Start**. |

#### mode

mode(value: NavigationMode)

Sets the display mode of the navigation bar. Available options are **Stack**, **Split**, and **Auto**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [NavigationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationmode9) | Yes | Display mode of the navigation bar. The default value is **NavigationMode.Auto**. At the default settings, the component adapts to a single column or two columns based on the component width. |

#### divider

divider(style: NavigationDividerStyle | null)

Sets the divider style in the split-column mode of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.1.0(23)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| style | [NavigationDividerStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationdividerstyle23) \| null | Yes | Divider style of the split-column layout. If this parameter is set to **null**, the divider is hidden. |

#### hideNavBar

hideNavBar(value: boolean)

Sets whether to hide the navigation bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Indicates whether to hide the navigation bar. If this parameter is set to **false**, the navigation bar is not hidden. If this parameter is set to **true**, the navigation bar, including the title bar, content area, and toolbar, is hidden. In this case, if an **HdsNavDestination** page is in the navigation stack, it is moved to the top of the stack and displayed. Otherwise, a blank page is displayed. The default value is **false**. |

#### navDestination

navDestination(builder: NavDestinationBuilder)

Creates an HdsNavDestination component. The **builder** function is used, with the **name** and **pageInfos** parameters passed in. The builder can contain only one root node. In the builder, a parent custom component can be added for the **HdsNavDestination** component. However, no parameters or events can be set for the custom component. Otherwise, only a blank component is displayed.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| builder | [NavDestinationBuilder](#navdestinationbuilder) | Yes | Builder used to create an **HdsNavDestination** component. |

#### navBarWidthRange

navBarWidthRange(value: NavBarWidthRangeOptions)

Sets the minimum and maximum widths of the navigation bar (effective in dual-column mode).

For details about the priority rules, see the parameter description of [minContentWidth](#mincontentwidth).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [NavBarWidthRangeOptions](#navbarwidthrangeoptions) | Yes | Minimum and maximum widths of the navigation bar. |

#### minContentWidth

minContentWidth(value: Dimension)

Sets the minimum width of the navigation bar content area (effective in dual-column mode).

For details about the priority rules, see **NOTE** below.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | Yes | Minimum width of the navigation bar content area. The default value is **360**. The unit is vp. **undefined**: No action is taken, and the minimum width of the navigation bar content area remains consistent with the default value. |

1. If only **navBarWidth** is set, no divider in the **HdsNavigation** component can be dragged.
2. **navBarWidthRange** specifies the range within which the divider can be dragged. If it is not set, the default value is used. The dragging of the divider is subject to both **navBarWidthRange** and **minContentWidth**.
3. If the size of the **HdsNavigation** component decreases, it carries out the following steps in sequence: a. Scale down the content area. If **minContentWidth** is not set, the content area can be scaled down to **0**. Otherwise, the content area can be scaled down to as small as the value specified by **minContentWidth**.b. Scale down the navigation bar until its width reaches the value defined by **navBarRange**.c. Clip the displayed content.

#### ignoreLayoutSafeArea

ignoreLayoutSafeArea(types?: Array<LayoutSafeAreaType>, edges?: Array<LayoutSafeAreaEdge>)

Ignores the layout safe area by allowing the component to extend into the non-safe areas of the screen.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| types | Array <[LayoutSafeAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#layoutsafeareatype12)> | No | Types of non-safe areas to extend into. The default value is **[LayoutSafeAreaType.SYSTEM]**. |
| edges | Array <[LayoutSafeAreaEdge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#layoutsafeareaedge12)> | No | Edges for extending the safe area. The default value is **[LayoutSafeAreaEdge.TOP, LayoutSafeAreaEdge.BOTTOM]**. |

After **LayoutSafeArea** is set:

When **LayoutSafeAreaType.SYSTEM** is used, the component can extend into the non-safe areas if its boundaries overlap with them. For example, if the device's top status bar is 100 high, the component can extend into the non-safe areas only when there is an absolute vertical offset between 0 and 100.

If the component extends into the non-safe areas, events triggered within those areas (such as tap events) might be blocked by the system. This allows the system to prioritize responses to system components such as the status bar.

#### systemBarStyle

systemBarStyle(originalStyle: Optional<SystemBarStyle>, scrollEffectStyle: Optional<SystemBarStyle>)

Sets the style of the system status bar when the home page of the **HdsNavigation** component is displayed.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| originalStyle | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[SystemBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#systembarstyle12)> | Yes | Initial style of the system status bar. If the **systemBarStyle** attribute is not set, the font color of the main title bar is used. |
| scrollEffectStyle | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[SystemBarStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#systembarstyle12)> | Yes | Dynamic style of the system status bar after the final dynamic style of the **HdsNavigation** component takes effect. If the **systemBarStyle** attribute is not set, the font color of the main title bar is used. |

1. Avoid using the **systemBarStyle** attribute in conjunction with the status bar style APIs in the Window module, such as [setWindowSystemBarProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowsystembarproperties9).
2. For the HdsNavigation component that uses the [Split](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationmode9) mode, if there is no **HdsNavDestination** in the content area, the settings of the **HdsNavigation** home page will apply. Otherwise, the settings of the top **HdsNavDestination** page on the navigation stack will apply.
3. The **systemBarStyle** attribute is effective only for the main page of the main window.
4. When different styles are set for pages, the new style takes effect at the start of the page transition.
5. The status bar style set by **HdsNavigation** or **HdsNavDestination** does not apply in non-full-screen windows.

#### recoverable

recoverable(recoverable: Optional<boolean>)

Sets whether the **HdsNavigation** component is recoverable. If set to recoverable, when the app process exits unexpectedly and restarts, the **HdsNavigation** component will be automatically recreated, and the navigation stack will be restored to the state at the time of the unexpected exit.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| recoverable | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<boolean> | Yes | Indicates whether the **HdsNavigation** component is recoverable. By default, it is not recoverable. The default value is **false**. - **true**: yes - **false**: no |

1. For this API to work properly, you must first set the [id attribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#id) of the **HdsNavigation** component.
2. This API must be used together with the [recoverable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination#recoverable) API of **HdsNavDestination**.
3. Non-serializable information, such as non-serializable parameters and custom **onPop**, is discarded and cannot be restored during the recovery process.
4. If an app is terminated due to insufficient system resources after it is switched to the background, any page configured as recoverable will be automatically restored when the app is revived to the foreground. For details, see [UIAbility Backup and Restore](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-recover-guideline).

#### dynamicHideTitleBar

dynamicHideTitleBar(value: DynamicHideParams)

Sets whether to dynamically trigger the display or hiding animation of the title bar as the content area scrolls. You are advised to call this API together with [bindToScrollable](#bindtoscrollable)/[bindToNestedScrollable](#bindtonestedscrollable) to achieve a better scrolling effect.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [DynamicHideParams](#dynamichideparams) | Yes | Indicates whether to dynamically trigger the display or hiding animation of the title bar as the content area scrolls. If the title bar mode is **HdsNavigationTitleMode.MODAL**, settings made through this API do not take effect. Attributes cannot be dynamically changed during the display and hiding process. |

#### bindToScrollable

bindToScrollable(scrollers: Array<Scroller>)

Binds the navigation component and scrollable container component to achieve the function of displaying/hiding the title area, status bar, and bottom custom area, delivering a better dynamic display and hiding experience.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scrollers | Array<[Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller)> | Yes | Controller of the target scrollable container. |

#### bindToNestedScrollable

bindToNestedScrollable(scrollers: Array<NestedScrollInfo>)

Binds the navigation component and nested scrollable container component to achieve the function of displaying/hiding the title area, status bar, and bottom custom area, delivering a better dynamic display and hiding experience.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scrollers | Array<[NestedScrollInfo](#nestedscrollinfo)> | Yes | Controller of the target nested scrollable containers. |

If a navigation component is bound to multiple scrollable containers, scrolling in any of these containers triggers the display or hiding animation of the title bar. Specifically, when any scrollable container reaches either the bottom or the top,

the display animation for the title bar is triggered without delay. As such, to ensure the optimal user experience, avoid triggering scroll events of multiple scrollable containers simultaneously.

#### enableDragBar

enableDragBar(isEnabled: Optional<boolean>)

Sets whether to display a drag bar in split-column scenarios.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isEnabled | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<boolean> | Yes | Indicates whether to enable the drag bar. By default, there is no drag bar. The default value is **false**. - **true**: yes - **false**: no |

#### enableModeChangeAnimation

enableModeChangeAnimation(isEnabled: Optional<boolean>)

Sets whether to enable the animation for switching between single and double column modes for [NavigationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationmode9).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isEnabled | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<boolean> | Yes | Indicates whether to enable the animation for switching between single and double column modes. The default value is **true**. - **true**: yes - **false**: no |

#### withTheme

withTheme(value: WithThemeOptions)

Sets the [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme) capability of **HdsNavigation**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.1.0(23)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [WithThemeOptions](#withthemeoptions) | Yes | Options of the **WithTheme** component. |

#### splitPlaceholder

splitPlaceholder(placeholder: ComponentContent)

Sets a default placeholder page for the right column in the **HdsNavigation** component's split-column mode. The placeholder page is for UI display only and cannot receive focus or respond to events.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.1.0(23)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| placeholder | [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent) | Yes | Default placeholder page for the right column in the **Navigation** component's split-column mode. |

#### enableVisibilityLifecycleWithContentCover

enableVisibilityLifecycleWithContentCover(isEnabled: Optional<boolean>)

Sets whether to enable the linkage between the [onHidden](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination#onhidden) and [onShown](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination#onshown) lifecycle callbacks of the **HdsNavDestination** page and the full-modal triggering.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.1.0(23)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isEnabled | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<boolean> | Yes | Whether to enable the linkage between the **onShown** and **onHidden** lifecycle callbacks of the **HdsNavDestination** page and the full-modal triggering. The default value is **true**. - **true**: When a full-modal page is shown, the current **HdsNavDestination** page triggers **onHidden**. When the full-modal page is dismissed, the page triggers **onShown**. - **false**: The **onShown** and **onHidden** callbacks of the **HdsNavDestination** page are not triggered by the showing or dismissing of a full-modal page. |

#### Events

#### onNavBarStateChange

onNavBarStateChange(callback: Callback<boolean>)

Triggered when the navigation bar visibility status changes.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<boolean> | Yes | Callback. The value **true** indicates that the navigation bar is displayed, and **false** indicates that the navigation bar is hidden. |

#### onNavigationModeChange

onNavigationModeChange(callback: Callback<NavigationMode>)

Triggered when the **HdsNavigation** component is displayed for the first time or its display mode switches between single-column and dual-column.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[NavigationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationmode9)> | Yes | Callback. - If **NavigationMode.Split** is returned, the **HdsNavigation** component is displayed in split-column mode. - If **NavigationMode.Stack** is returned, the **HdsNavigation** component is displayed in single-column mode. |

#### onTitleModeChange

onTitleModeChange(callback: Callback<HdsNavigationTitleMode>)

Triggered when **titleMode** is set to **HdsNavigationTitleMode.FREE** and the title bar mode changes as content scrolls.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[HdsNavigationTitleMode](#hdsnavigationtitlemode)> | Yes | Callback used to return the current display mode of the title bar. |

#### customNavContentTransition

customNavContentTransition(delegate: CustomTransitionDelegate)

Defines the callback of the custom transition animation.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| delegate | [CustomTransitionDelegate](#customtransitiondelegate) | Yes | Callback of the custom transition animation. |

#### ScrollEffectType

Defines the enumeration of the title bar blur style.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Value | Description |
| --- | --- | --- |
| COMMON_BLUR | 0 | Blur style of the title bar: common type. Using this style, the background of the title bar can also be uniformly blurred with consistent intensity and sharp boundaries, emphasizing the hierarchical division between controls and content. As content slides into or out of the title bar area, the blurred background and divider line will gradually fade in or out. This style is applicable to non-immersive scenarios. |
| GRADUAL_BLUR | 1 | Blur style of the title bar: transition blur. Using this style, the background of the title bar can also be uniformly blurred with consistent intensity and sharp boundaries, emphasizing the hierarchical division between controls and content. As content scrolls, the title bar undergoes color and state changes, which linearly animate synchronously with the scrolling motion. This style is applicable to immersive text-and-image scenarios. **Since:** 6.0.0(20) |
| GRADIENT_BLUR | 2 | Blur style of the title bar: gradient blur. This blur effect gradually intensifies or lessens across the screen, featuring soft, seamless edges to create a more immersive page experience. - When [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **true**, gradient blur takes effect in a gradual mode from [originalStyle](#titlebarstyleoptions) to [scrollEffectStyle](#titlebarstyleoptions). - When [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **false**, gradient blur takes effect directly. This style is applicable to non-immersive list scenarios. **Since:** 6.0.0(20) |
| IMMERSIVE_GRADIENT_BLUR | 3 | Blur style of the title bar: immersive gradient blur. This blur effect gradually intensifies or lessens across the screen, featuring soft, seamless edges to create a more immersive page experience. - When [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **true**, gradient blur takes effect in a gradual mode from [originalStyle](#titlebarstyleoptions) to [scrollEffectStyle](#titlebarstyleoptions). - When [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **false**, gradient blur takes effect directly. This style is applicable to immersive text-and-image scenarios. **Since:** 6.1.0(23) |

#### HdsNavigationTitleMode

Defines the enumeration of the display mode for the title bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Value | Description |
| --- | --- | --- |
| FREE | 0 | The title shrinks as the content scrolls down (the subtitle fades out with its size remaining unchanged) and restores as the content scrolls up to the top. In the non-scrolling state, the height of the title bar is the same as in **FULL** mode; in the scrolling state, the minimum height of the title bar is the same as in **MINI** mode. You are advised to also call [bindToScrollable](#bindtoscrollable)/[bindToNestedScrollable](#bindtonestedscrollable) in this mode to achieve a better linkage experience. |
| FULL | 1 | The title is fixed at full mode. Default value: If there is only a main title, the title bar height is 112 vp; if there is both a main title and a subtitle, the title bar height is 138 vp. |
| MINI | 2 | The title is fixed at mini mode. The title bar height is 56 vp. |
| MODAL | 3 | The title is fixed at sheet mode. - When a first-level page only has a main title, the background height of the title area is 64 vp, with the title bar height being 56 vp and top padding being 8 vp. - When a first-level page has both a main title and subtitle, the background height of the title area is 80 vp, with the title bar height being 72 vp and top padding being 8 vp. **Since:** 6.0.0(20) |

#### DividerShowType

Defines the enumeration of the divider display type.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| OFF | 0 | The divider is always hidden. |
| ON | 1 | The divider is always visible. |
| AUTO | 2 | The divider is visible or hidden with the scrolling motion of the content area. |

#### TextStyleMode

Defines the enumeration of the text icon mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| NORMAL | 200 | Common text mode. This mode indicates a capsule button, with a corner radius specified by **sys.float.corner_radius_level10**. |
| SINGLE_CHARACTER | 201 | Single-character mode. Circle button. |

#### BottomBuilderShowType

Defines the enumeration of the display type for the **bottomBuilder**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| DIRECTLY_SHOW | 0 | The **bottomBuilder** is directly displayed. |
| OVERDRAG_SHOW | 1 | The **bottomBuilder** is displayed upon over-scrolling. |

#### HideMode

Defines the enumeration of the dynamic display/hiding mode for the title bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| SCROLL_UP_TO | 0 | The title bar is hidden on downward scroll to a fixed position and displayed on upward scroll to a fixed position. |
| SCROLL_UP | 1 | The title bar is hidden on any downward scroll and displayed on any upward scroll. This mode takes effect only in continuous scrolling scenarios but not for scrolling triggered by a scrollable component API. |
| SCROLL_DOWN | 2 | The title bar is displayed on any downward scroll and hidden on any upward scroll. This setting takes effect only when the title bar mode is **HdsNavigationTitleMode.MINI** or **HdsNavDestinationTitleMode.MINI**. This mode takes effect only in continuous scrolling scenarios but not for scrolling triggered by a scrollable component API. |
| SCROLL_UP_TO_BLEND_SCROLL_UP | 3 | The title bar is displayed in hybrid mode. The **bottomBuilder** uses the **SCROLL_UP_TO** mode, and the title bar uses the **SCROLL_UP** mode. |

#### IconStyleMode

Defines the enumeration of the image icon mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| SMALL | 100 | Small image icon mode. The default icon size is 18 x 18 vp. |
| NORMAL | 101 | Common-size image icon mode. The default icon size is 24 x 24 vp. |
| LARGE | 102 | Large image icon mode. The default icon size is 40 x 40 vp. |

#### BlurStrategy

Defines the enumeration of the blur effect.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| ENABLE | 0 | The blur effect is enabled. |
| DISABLE | 1 | The blur effect is disabled. |
| ADAPTIVE | 2 | The blur effect policy is adjusted based on the system policy. Three distinct system style policy ranks are supported: exquisite, gentle, and smooth. Blur effects can take effect only for the exquisite rank. The system style policy is configured by each device manufacturer based on device performance, with the exquisite rank executed by default if not configured. |

#### TitleSize

Title font size.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.1.0(23)

| Name | Value | Description |
| --- | --- | --- |
| TITLE_S | 0 | Small size. |
| TITLE_ML | 1 | Medium-large size. |

#### NavDestinationBuilder

type NavDestinationBuilder = (name: string, pageInfos: Object) => void

Constructs the **HdsNavDestination** component based on **name** and **pageInfos**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| name | string | Yes | Name of the created **HdsNavDestination** page. |
| pageInfos | Object | Yes | Parameters of the **HdsNavDestination** page. |

#### CustomTransitionDelegate

type CustomTransitionDelegate = (from: NavContentInfo, to: NavContentInfo, operation: NavigationOperation) => NavigationAnimatedTransition | undefined

Callback of the custom transition animation.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| from | [NavContentInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navcontentinfo11) | Yes | Destination page to exit. |
| to | [NavContentInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navcontentinfo11) | Yes | Destination page to enter. |
| operation | [NavigationOperation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationoperation11) | Yes | Transition type. |

**Returns**

| Type | Description |
| --- | --- |
| [NavigationAnimatedTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigationanimatedtransition11) \| undefined | Custom transition animation agreement. **undefined**: The default transition effect is executed. |

#### IconType

type IconType = ResourceStr | SymbolGlyphModifier | PixelMap

Defines the image resource type supported by a single icon-type menu item on the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Type | Description |
| --- | --- |
| [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | String. |
| [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#custom-modifier) | Symbol resource type. |
| [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Image pixel type. **Since:** 6.0.0(20) |

#### HdsNavigationMenuItemOptions

type HdsNavigationMenuItemOptions = HdsNavigationBadgeIconOptions

Defines the menu items of the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Type | Description |
| --- | --- |
| [HdsNavigationBadgeIconOptions](#hdsnavigationbadgeiconoptions) | Icon settings, including the reminder badge. |

#### HdsNavigationBackButtonItemOptions

type HdsNavigationBackButtonItemOptions = HdsNavigationIconOptions

Defines the back button settings of the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Type | Description |
| --- | --- |
| [HdsNavigationIconOptions](#hdsnavigationiconoptions) | Icon settings. |

#### BuilderType

type BuilderType = ComponentContent | BuilderOptions

Custom node type.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Full

**Since:** 26.0.0

| Type | Description |
| --- | --- |
| [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent) | Encapsulation type of the component content. |
| [BuilderOptions](#builderoptions) | Custom builder function type. |

#### HdsNavigationBackgroundStyle

Defines the title bar background style of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| backgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of the title bar. When the blur style is **COMMON_BLUR** or **GRADUAL_BLUR**, the background is transparent by default. When the blur style is **GRADIENT_BLUR** or **IMMERSIVE_GRADIENT_BLUR**, linear gradient takes effect for the background. The rules for the background color to take effect and the default values vary depending on the following scenarios: 1. When the blur style is **GRADIENT_BLUR**: - When [ScrollEffectOptions](#scrolleffectoptions)**.enableScrollEffect** is set to **false**, the default value of **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.originalStyle** is **#99000000**, and **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.scrollEffectStyle** does not take effect. - When [ScrollEffectOptions](#scrolleffectoptions)**.enableScrollEffect** is set to **true**, the default value of **backgroundColor** in **TitleBarStyleOptions.originalStyle** is transparent and cannot be customized. The default value of **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.scrollEffectStyle** is **#99000000**. Since API version 6.1.0(23), the following background color rules and default values are added: 2. When the blur style is **GRADIENT_BLUR** and the [TitleBarStyleOptions](#titlebarstyleoptions)**.systemMaterialEffect** attribute is configured: - When [ScrollEffectOptions](#scrolleffectoptions)**.enableScrollEffect** is set to **false**, the default value of **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.originalStyle** is **$r('sys.color.comp_background_gray')**. - When [ScrollEffectOptions](#scrolleffectoptions)**.enableScrollEffect** is set to **true**, the default value of **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.originalStyle** is transparent, and the default value of **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.scrollEffectStyle** is **$r('sys.color.comp_background_gray')**. Since API version 26.0.0, **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.originalStyle** can be customized. 3. When the blur style is **IMMERSIVE_GRADIENT_BLUR**: - When [ScrollEffectOptions](#scrolleffectoptions)**.enableScrollEffect** is set to **false**: If the [TitleBarStyleOptions](#titlebarstyleoptions)**.systemMaterialEffect** attribute is not configured, the default value of **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.originalStyle** is **#99000000** and cannot be customized. If the [TitleBarStyleOptions](#titlebarstyleoptions)**.systemMaterialEffect** attribute has been configured, the default value of **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.originalStyle** is **$r('sys.color.comp_background_gray')**. - When [ScrollEffectOptions](#scrolleffectoptions)**.enableScrollEffect** is set to **true**, the default value of **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.scrollEffectStyle** is **$r('sys.color.comp_background_gray')**, and the default value of **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.originalStyle** is transparent. Since API version 26.0.0, if the [TitleBarStyleOptions](#titlebarstyleoptions)**.systemMaterialEffect** attribute has been configured, **backgroundColor** in [TitleBarStyleOptions](#titlebarstyleoptions)**.originalStyle** can be customized. |
| maskExtraHeight | number | No | Yes | Additional height that the blur overlay extends beyond the title bar. This setting takes effect only for the **GRADIENT_BLUR** blur type. The unit is vp. The default value is **32**. The unit is vp. **Since:** 6.0.0(20) |
| blurRadius | number | No | Yes | Blur radius of the title bar. This parameter takes effect only when the blur style is **GRADIENT_BLUR** or **IMMERSIVE_GRADIENT_BLUR**. The value ranges from 0.0 to 128.0. If the value is out of the range, the default value is used. Default value: - When this parameter is used as an attribute in [TitleBarStyleOptions](#titlebarstyleoptions).originalStyle: if [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **true**, the default value is **0.0**; if [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **false** and **systemMaterialEffect** is not set, the default value is **16.0**; if [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **false** and **systemMaterialEffect** is set, the default value is **12.0**. - When this parameter is used as an attribute in [TitleBarStyleOptions](#titlebarstyleoptions).scrollEffectStyle, it takes effect only when [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **true**. If **systemMaterialEffect** is not set, the default value of this parameter is **16.0**. If **systemMaterialEffect** is set, the default value is **12.0**. **Since:** 6.1.0(23) |

#### HdsNavigationTitleStyle

Defines the title style for the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| mainTitleColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Main title color of the title bar. Default value: - When the **COMMON_BLUR** blur type is used, the default color of the main title is **$r('sys.color.font_primary')**. - When the **GRADUAL_BLUR** blur type is used, the default color of the main title is **$r('sys.color.font_on_primary')** before the dynamic style takes effect and is **$r('sys.color.font_primary')** after the dynamic style takes effect. - When the **GRADIENT_BLUR** blur type is used and [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **false**, the default color of the main title is **$r('sys.color.font_on_primary')**. - When the **GRADIENT_BLUR** blur type is used and [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **true**, the default color of the main title is **$r('sys.color.font_primary')** before the dynamic style takes effect and is **$r('sys.color.font_on_primary')** after the dynamic style takes effect. |
| subTitleColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Subtitle color of the title bar. Default value: - When the **COMMON_BLUR** blur type is used, the default color of the subtitle is **$r('sys.color.font_secondary')**. - When the **GRADUAL_BLUR** blur type is used, the default color of the subtitle is **$r('sys.color.font_on_secondary')** before the dynamic style takes effect and is **$r('sys.color.font_secondary')** after the dynamic style takes effect. - When the **GRADIENT_BLUR** blur type is used and [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **false**, the default color of the subtitle is **$r('sys.color.font_on_secondary')**. - When the **GRADIENT_BLUR** blur type is used and [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **true**, the default color of the subtitle is **$r('sys.color.font_secondary')** before the dynamic style takes effect and is **$r('sys.color.font_on_secondary')** after the dynamic style takes effect. |
| mainTitleShadowColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Main title shadow color of the title bar, which takes effect only when **systemMaterialEffect** is set. The default value is **$r('sys.color.comp_background_gary')**. **Since:** 6.1.0(23) |
| subTitleShadowColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Subtitle shadow color of the title bar, which takes effect only when **systemMaterialEffect** is set. The default value is **$r('sys.color.comp_background_gary')**. **Since:** 6.1.0(23) |

#### HdsNavigationIconItemStyle

Defines the icon style for the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| backgroundColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of an icon on the title bar. Default value: - When the **COMMON_BLUR** blur type is used, the default background color of an icon is **$r('sys.color.comp_background_tertiary')**. - When the **GRADUAL_BLUR** blur type is used, the default background color of an icon is transparent and the darkening and brightening style also takes effect. - When the **GRADIENT_BLUR** blur type is used and [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **false**, the default background color of an icon is transparent and the darkening and brightening style also takes effect. - When the **GRADIENT_BLUR** blur type is used and [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **true**, the default background color of an icon is **$r('sys.color.comp_background_tertiary')** before the dynamic style takes effect and is transparent after the dynamic style takes effect, with the brightening and darkening style enabled. |
| iconColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of an icon on the title bar. This setting takes effect when the icon mode is set to [IconStyleMode](#iconstylemode). Default value: - When the **COMMON_BLUR** blur type is used, the default color of an icon is **$r('sys.color.icon_primary')**. - When the **GRADUAL_BLUR** blur type is used, the default color of an icon is **$r('sys.color.icon_on_primary')** before the dynamic style takes effect and is **$r('sys.color.icon_primary')** after the dynamic style takes effect. - When the **GRADIENT_BLUR** blur type is used and [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **false**, the default color of an icon is **$r('sys.color.icon_on_primary')**. - When the **GRADIENT_BLUR** blur type is used and [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **true**, the default color of an icon is **$r('sys.color.icon_primary')** before the dynamic style takes effect and is **$r('sys.color.icon_on_primary')** after the dynamic style takes effect. |
| textColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Font color of an icon on the title bar. This setting takes effect when the icon mode is set to [TextStyleMode](#textstylemode). Default value: - When the **COMMON_BLUR** blur type is used, the default font color of an icon is **$r('sys.color.font_primary')**. - When the **GRADUAL_BLUR** blur type is used, the default font color of an icon is **$r('sys.color.font_on_primary')** before the dynamic style takes effect and is **$r('sys.color.font_primary')** after the dynamic style takes effect. - When the **GRADIENT_BLUR** blur type is used and [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **false**, the default font color of an icon is **$r('sys.color.font_on_primary')**. - When the **GRADIENT_BLUR** blur type is used and [ScrollEffectOptions](#scrolleffectoptions).enableScrollEffect is set to **true**, the default font color of an icon is **$r('sys.color.font_primary')** before the dynamic style takes effect and is **$r('sys.color.font_on_primary')** after the dynamic style takes effect. **Since:** 6.0.0(20) |

#### HdsNavigationDividerStyle

Defines the divider style for the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dividerColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of the divider on the title bar. The default value is **$r('sys.color.comp_divider')**. |

#### HdsTitleBarContentStyle

Defines the content area style for the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| titleStyle | [HdsNavigationTitleStyle](#hdsnavigationtitlestyle) | No | Yes | Title style of the title bar content area. |
| menuStyle | [HdsNavigationIconItemStyle](#hdsnavigationiconitemstyle) | No | Yes | Menu bar style of the title bar content area. |
| backIconStyle | [HdsNavigationIconItemStyle](#hdsnavigationiconitemstyle) | No | Yes | Back button icon style of the title bar content area. |
| subIconStyle | [HdsNavigationIconItemStyle](#hdsnavigationiconitemstyle) | No | Yes | Sub-icon style of the title bar content area. **Since:** 6.0.0(20) |
| dividerStyle | [HdsNavigationDividerStyle](#hdsnavigationdividerstyle) | No | Yes | Divider style of the title bar content area. **Since:** 6.0.0(20) |

#### HdsNavigationTitleBarStyle

Defines the title bar style of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| backgroundStyle | [HdsNavigationBackgroundStyle](#hdsnavigationbackgroundstyle) | No | Yes | Title bar background style of the **HdsNavigation** component. |
| contentStyle | [HdsTitleBarContentStyle](#hdstitlebarcontentstyle) | No | Yes | Content area style for the title bar of the **HdsNavigation** component. |

#### ScrollEffectOptions

Defines the dynamic blur style settings for the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| enableScrollEffect | boolean | No | Yes | Indicates whether the blur styles of the title dynamically take effect based on the total scrolling distance of the content area. The default value is **true**. - **true**: The total scrolling offset of the content area linearly transits from **blurEffectiveStartOffset** to **blurEffectiveEndOffset**, while the title bar style linearly transits from [originalStyle](#titlebarstyleoptions) to [scrollEffectStyle](#titlebarstyleoptions). - **false**: The title bar blur style does not change dynamically with the scrolling of the content area. Only [originalStyle](#titlebarstyleoptions) is applied. |
| scrollEffectType | [ScrollEffectType](#scrolleffecttype) | No | Yes | Blur style type of the title bar. The default value is **ScrollEffectType.COMMON_BLUR**. |
| enableRefreshOffsetChange | boolean | No | Yes | Indicates whether to respond to the scrolling of the **Refresh** component in the content area. The default value is **true**. - **true**: The title bar style changes dynamically with the scrolling of the **Refresh** component in the content area. - **false**: The title bar style does not change dynamically with the scrolling of the **Refresh** component in the content area. **Since:** 6.1.0(23) |
| blurEffectiveStartOffset | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Start position for the linear transition of the dynamic style. When the total scrolling offset of the content area exceeds this value, the title bar style transits from [originalStyle](#titlebarstyleoptions) to [scrollEffectStyle](#titlebarstyleoptions) linearly. Value range: [0, +∞) The default value is **LengthMetric.vp(0)**. If the value is out of the range, the default value is used. |
| blurEffectiveEndOffset | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | End position for the linear transition of the dynamic style. When the total scrolling offset of the content area exceeds this value, the dynamic style transition of the title bar ends, and the title bar style is fixed at [scrollEffectStyle](#titlebarstyleoptions). Value range: [0, +∞) If the value is less than that of **blurEffectiveStartOffset**, the default value is used. Default value: - If the title bar blur style type is **ScrollEffectType.COMMON_BLUR**, the default value is **LengthMetric.vp(8)**. - If the title bar blur style type is **ScrollEffectType.GRADIENT_BLUR**, the default value is **LengthMetric.vp(8)**. **Since:** 6.0.0(20) - If the title bar blur style type is **ScrollEffectType.GRADUAL_BLUR**, the default value is **LengthMetric.vp(56)**. **Since:** 6.0.0(20) - If the title bar blur style type is **ScrollEffectType.IMMERSIVE_GRADIENT_BLUR**, the default value is **LengthMetric.vp(56)**. **Since:** 6.1.0(23) |

#### TitleBarStyleOptions

Defines the style settings for the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| scrollEffectOpts | [ScrollEffectOptions](#scrolleffectoptions) | No | Yes | Dynamic blur style settings for the title bar. |
| originalStyle | [HdsNavigationTitleBarStyle](#hdsnavigationtitlebarstyle) | No | Yes | Initial blur style of the title bar. |
| scrollEffectStyle | [HdsNavigationTitleBarStyle](#hdsnavigationtitlebarstyle) | No | Yes | End blur style of the title bar that takes effect when the content area scrolls. If the blur effect settings do not match the blur type, the default style settings corresponding to the current blur type take effect. |
| blurStrategy | [BlurStrategy](#blurstrategy) | No | Yes | Effective strategy for the blur type of the title bar. The default value is **BlurStrategy.ADAPTIVE**. **Since:** 6.0.0(20) |
| thermoCtrl | boolean | No | Yes | Indicates whether the effective strategy of the component style is managed based on [ThermalLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-thermal#thermallevel). The default value is **false**. - **true**: The component style takes effect based on the thermal management level. When a component is created, if the value of **ThermalLevel** is greater than the value corresponding to **OVERHEATED**, the component blur effect is disabled. - **false**: The component style does not take effect based on the thermal management level. **Since:** 6.1.0(23) |
| systemMaterialEffect | [SystemMaterialParams](#systemmaterialparams) | No | Yes | Immersive light style of the title bar. **Since:** 6.1.0(23) |

#### HdsNavigationBadgeOptions

Defines the message reminder badge settings of the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| count | number | No | Yes | Message quantity displayed on the reminder badge. If the number is greater than 99, **99+** is displayed. Value range: -2147483648 to 2147483647 If the value is out of the range, **4294967296** is added or subtracted so that the value is within the range. If the value is not an integer, it is rounded off to the nearest integer. The default value is **–1**. If this parameter is set to a value less than or equal to 0, no reminder badge is displayed. |
| value | string | No | Yes | Text string of the badge content. - If both **value** and **count** are set, the setting of **value** is displayed preferentially. - If this parameter is not set, the reminder display is subject to the setting of **count**. - If this parameter is set to an empty string, the reminder badge displays as a small red dot. |
| accessibilityText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text of the message reminder badge on the title bar. If a component does not contain text information, it will not be announced by the screen reader when selected. In this case, the screen reader user cannot know which component is selected. To solve this problem, you can set accessibility text for components without text information. When such a component is selected, the screen reader announces the specified accessibility text, informing the user which component is selected. The default value is **""**. **Since:** 6.0.0(20) |

#### HdsNavigationIconOptions

Defines icon settings for the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| icon | [IconType](#icontype) | No | Yes | Image resource type supported by a single menu item of the icon type on the title bar. If this parameter is not set, a blank icon is displayed. |
| label | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Text of an icon-type menu item. The default value is **""**. |
| isEnabled | boolean | No | Yes | Indicates whether to enable the function. The default value is **true**. - **true**: yes - **false**: no |
| action | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | No | Yes | Callback triggered when the toolbar item is selected. |
| componentId | string | No | Yes | Unique ID you assigned to a component. The default value is **""**. **Since:** 6.0.0(20) |
| type | [IconStyleMode](#iconstylemode) \| [TextStyleMode](#textstylemode) | No | Yes | Icon type of the title bar. If the icon type is set to **TextStyleMode.NORMAL**, the icon does not support the **badge** attribute. The default value is **IconStyleMode.NORMAL**. **Since:** 6.0.0(20) |

#### HdsNavigationBadgeIconOptions

Defines the settings of icon-type menu items with a reminder badge for the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| content | [HdsNavigationIconOptions](#hdsnavigationiconoptions) | No | Yes | Icon settings. |
| badge | [HdsNavigationBadgeOptions](#hdsnavigationbadgeoptions) | No | Yes | Badge settings. |

#### HdsNavigationMenuContentOptions

Defines the content settings of the menu area for the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| value | Array<[HdsNavigationMenuItemOptions](#hdsnavigationmenuitemoptions)> | No | Yes | Icon settings of the menu bar. |
| maxCount | number | No | Yes | Maximum number of icons that can be displayed on the menu bar. By default, a maximum of three icons can be displayed. Other icons will be added to the **More** option that is automatically generated. |
| multiWindowEntryInAPPMenu | [MultiWindowEntryInAPPMenuParams](#multiwindowentryinappmenuparams) | No | Yes | Menu bar settings for the in-app multi-window effect. **NOTE** This capability is applicable only when the current device and its screen state support the multitask view. Currently, the following device types support the multitask view: - Bi-fold phones in unfolded state - Tri-fold phones in dual-screen mode or triple-screen mode (in landscape mode) - Tablets in landscape mode For other device types or states, this component will not respond to any taps. **Since:** 6.0.0(20) |

#### MultiWindowEntryInAPPMenuParams

Defines the in-app multi-window settings of the menu area for the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | No | No | Parameters for starting multiple windows. The requirements are as follows: - The **abilityName**, **moduleName**, and **bundleName** fields are mandatory. - App restrictions: All the specified fields (including **abilityName**, **moduleName**, and **bundleName**) must belong to the current app. - Cross-app restrictions: The multi-windows function does not support cross-app capabilities. |

#### HdsNavigationTitle

Defines title resource configuration for the title bar of the **HdsNavigation** component. When the title string is too long:

(1) If no subtitle is set, the string is scaled down, wrapped in two lines, and then clipped if the text is still overlong.

(2) If a subtitle is set, the subtitle is scaled down and then clipped with an ellipsis (...) if the text is still overlong.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| mainTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Main title of the title bar. |
| subTitle | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Subtitle of the title bar. If this parameter is not set, no subtitle is displayed. |
| subTitleBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Custom area of the subtitle. When configuring the subtitle, the layout starts from the end of the subtitle. This setting takes effect only when the title bar mode is set to **HdsNavigationTitleMode.MODAL** or **HdsNavDestinationTitleMode.MODAL**. **Since:** 6.0.0(20) |
| subTitleComponent | [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent) | No | Yes | Custom area of the subtitle. When configuring the subtitle, the layout starts from the end of the subtitle. This setting takes effect only when the title bar mode is set to **HdsNavigationTitleMode.MODAL** or **HdsNavDestinationTitleMode.MODAL**. If both **subTitleBuilder** and **subTitleComponent** are set, only **subTitleComponent** takes effect. **Since:** 6.0.1(21) |
| mainTitleId | string | No | Yes | ID of the component to which the main title belongs. The default value is **""**. **Since:** 6.0.0(20) |
| subTitleId | string | No | Yes | ID of the component to which the subtitle belongs. The default value is **""**. **Since:** 6.0.0(20) |
| mainTitleAccessibilityText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text of the main title. **Since:** 6.1.0(23) |
| subTitleAccessibilityText | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Accessibility text of the subtitle. **Since:** 6.1.0(23) |
| mainTitleSize | [TitleSize](#titlesize) | No | Yes | Font size of the main title. This setting takes effect only when the title bar mode is set to **HdsNavigationTitleMode.MINI** or **HdsNavDestinationTitleMode.MINI**. **Since:** 6.1.0(23) |

#### BottomBuilderParams

Defines the custom area settings at the bottom of the title bar for the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| builder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | No | Content in the custom area at the bottom of the title bar. |
| builderComponent | [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent) | No | Yes | Content in the custom area at the bottom of the title bar. If both **builder** and **builderComponent** are set, only **builderComponent** takes effect. **Since:** 6.0.1(21) |
| builderContent | [BuilderType](#buildertype) | No | Yes | Content in the custom area at the bottom of the title bar. If both the **builder** and **builderContent** attributes are configured, the **builderContent** attribute takes effect. If both the **builderComponent** and **builderContent** attributes are configured, the **builderComponent** attribute takes effect. **Since:** 26.0.0 |
| height | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Height of the custom area at the bottom of the title bar. The value cannot be a percentage. The default value is 56 vp. |
| showType | [BottomBuilderShowType](#bottombuildershowtype) | No | Yes | Display type of the custom area at the bottom of the title bar. This parameter takes effect only when **HideMode** is set to **HideMode.SCROLL_UP_TO**. The default value is **BottomBuilderShowType.DIRECTLY_SHOW**. |

#### HdsNavigationDividerParams

Defines the title bar divider parameter for the **HdsNavigation** component. The parameter cannot be changed dynamically.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| showType | [DividerShowType](#dividershowtype) | No | Yes | Display type of the divider on the title bar. The default value is **DividerShowType.AUTO**. |

#### TitleBarContentOptions

Defines content area settings for the title bar of the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | [HdsNavigationTitle](#hdsnavigationtitle) | No | Yes | Title content of the title bar. |
| menu | [HdsNavigationMenuContentOptions](#hdsnavigationmenucontentoptions) | No | Yes | Menu content of the title bar. |
| backIcon | [HdsNavigationBackButtonItemOptions](#hdsnavigationbackbuttonitemoptions) | No | Yes | Content of the back button on the title bar. |
| stackBuilder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Custom area at the top of the title bar. **Since:** 6.0.0(20) |
| stackBuilderComponent | [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent) | No | Yes | Custom area at the top of the title bar. If both **stackBuilder** and **stackBuilderComponent** are set, only **stackBuilderComponent** takes effect. **Since:** 6.0.1(21) |
| stackBuilderContent | [BuilderType](#buildertype) | No | Yes | Custom area at the top of the title bar. If both **stackBuilder** and **stackBuilderContent** are set, only **stackBuilderContent** takes effect. If both **stackBuilderComponent** and **stackBuilderContent** are set, only **stackBuilderComponent** takes effect. **Since:** 26.0.0 |
| bottomBuilder | [BottomBuilderParams](#bottombuilderparams) | No | Yes | Custom area at the bottom of the title bar. **Since:** 6.0.0(20) |
| divider | [HdsNavigationDividerParams](#hdsnavigationdividerparams) | No | Yes | Divider settings of the title bar. **Since:** 6.0.0(20) |
| subIcon | [HdsNavigationBadgeIconOptions](#hdsnavigationbadgeiconoptions) | No | Yes | Sub-icon content of the title bar. **Since:** 6.0.0(20) |

#### PaddingOptions

Defines the padding settings of the title bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| start | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Padding at the start of the title bar. Default value: 16 vp for pages with a width less than 600 vp; 32 vp for pages with a width greater than or equal to 840 vp; 24 vp for other page widths. |
| end | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Padding at the end of the title bar. Default value: 16 vp for pages with a width less than 600 vp; 32 vp for pages with a width greater than or equal to 800 vp; 24 vp for other page widths. |

#### NavBarWidthRangeOptions

Defines the maximum and minimum widths of the navigation bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| minWidth | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Minimum width of the navigation bar. The default value is 240 vp. |
| maxWidth | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Maximum width of the navigation bar. The default value is 40% of the component width, in vp. If this value is greater than 432, 432 vp is used. |

#### HdsNavigationTitleBarOptions

Defines the title bar settings for the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| padding | [PaddingOptions](#paddingoptions) | No | Yes | Padding settings of the title bar. |
| style | [TitleBarStyleOptions](#titlebarstyleoptions) | No | Yes | Style settings of the title bar. |
| content | [TitleBarContentOptions](#titlebarcontentoptions) | No | Yes | Content area settings of the title bar. |
| enableHoverMode | boolean | No | Yes | Indicates whether to enable the hover mode. The usage restrictions of this mode are as follows: 1. The mode can take effect only when the **HdsNavigation** component is in full screen. 2. If the title bar mode is **HdsNavigationTitleMode.FREE**, settings made through this API do not take effect. The default value is **false**. - **true**: yes - **false**: no **Since:** 6.0.0(20) |
| avoidLayoutSafeArea | boolean | No | Yes | Indicates whether the title bar needs to avoid the safe area. The default value is **false**. - **true**: yes - **false**: no **Since:** 6.0.0(20) |
| enableComponentSafeArea | boolean | No | Yes | Indicates whether to configure the title bar as a [component-level safe area](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#safeareapadding14). The default value is **false**. - **true**: yes - **false**: no **Since:** 6.0.0(20) |

#### DynamicHideParams

Defines the dynamic display/hide mode of the title bar for the **HdsNavigation** component.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| hideTitleArea | boolean | No | Yes | Indicates whether to hide the title area. The default value is **false**. - **true**: yes - **false**: no |
| hideBottomBuilder | boolean | No | Yes | Indicates whether to hide the custom area at the bottom of the title bar. The default value is **false**. - **true**: yes - **false**: no |
| hideStatusBar | boolean | No | Yes | Indicates whether to hide the status bar area. Hiding the status bar area can take effect only when the title area is hidden. The default value is **false**. - **true**: yes - **false**: no |
| mode | [HideMode](#hidemode) | No | Yes | Dynamic hiding mode of the title bar. The default value is **HideMode.SCROLL_UP_TO**. |
| hideOffset | number | No | Yes | Scrolling distance at which the title bar starts to hide. This parameter takes effect only when **HideMode** is set to **SCROLL_UP_TO**. The default value is **0**. The unit is vp. |
| hideRatio | number | No | Yes | Ratio of the content area scrolling distance to title bar hide distance. The value range is [1.0,3.0]. For every 1 vp the content area scrolls, the title bar hides by 1/**hideRatio** vp. If the value is out of the range, the default value is used. The default value is **2.0**. |

#### NestedScrollInfo

Defines the information about the nested scrollable containers.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| parent | [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) | No | No | Controller of the target scrollable container. |
| child | [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) | No | No | Controller of the scrollable container nested within the target scrollable container. This scrollable container is a child component of the target scrollable container. |

#### WithThemeOptions

[WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme) configuration of the title bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 6.1.0(23)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| enableThemeColorMode | boolean | No | Yes | Indicates whether to support the custom color mode configuration in the **WithTheme** scope. The default value is **false**. - **true**: The custom color mode configuration in the **WithTheme** scope is supported. - **false**: The custom color mode configuration in the **WithTheme** scope is not supported. |

#### SystemMaterialParams

Defines material effect parameters.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Device behavior differences:** This API is supported on phones and tablets. Before calling this API on a PC/2-in-1 device, call [getSystemMaterialTypes()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsmaterial#getsystemmaterialtypes) to query the material capabilities supported by the current device.

**Since:** 6.1.0(23)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| materialType | [hdsMaterial.MaterialType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsmaterial#materialtype) | No | Yes | Material type. Default value: **hdsMaterial.MaterialType.NONE** |
| materialLevel | [hdsMaterial.MaterialLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsmaterial#materiallevel) | No | Yes | Material level. Default value: **hdsMaterial.MaterialLevel.ADAPTIVE** **NOTE** **The default value ADAPTIVE is recommended.** In this mode, the system dynamically adjusts the material effect of the component based on the computing power of the current device, achieving the optimal balance between performance and display effect. **If the system adaptation capability is not used,** call the [getSystemMaterialTypes()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsmaterial#getsystemmaterialtypes) API to query the material capabilities supported by the current device, and then select the corresponding material effect enumeration based on the query result. 1. If the query result indicates that the current device supports the **IMMERSIVE** material type, you can use the **EXQUISITE** or **GENTLE** effect. 2. If the query result indicates that the current device does not support the **IMMERSIVE** material type, you are advised to use the **SMOOTH** effect to reduce stuttering and heat risks and ensure user experience. **Detailed usage guide:** For details, please refer to [HDS Component Guide to Using Immersive Light Materials](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-design-hds-component-material#using-custom-immersive-light-effects). |

#### BuilderOptions

Constructs the configuration of the custom component in the navigation title bar.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.UIDesign.HDSComponent.Core

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| builder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Custom component. |
| updated | boolean | No | Yes | Indicates whether to update the custom component node. The default value is **true**. - **true**: The custom component node needs to be updated. - **false**: The custom component node is not updated. The original node is retained and no new node is mounted. |

#### Example

#### Setting the Dynamic Blur Style

In the following code, the **titleBar** attribute is used to customize the dynamic blur style of the title bar when it scrolls with the content area.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, please refer to the "Modules to Import" section of the HdsNavigation reference document.
import { HdsNavigation, HdsNavigationAttribute, ScrollEffectType, HdsNavigationTitleMode } from '@kit.UIDesignKit';
import { LengthMetrics } from '@kit.ArkUI';

const TITLE_BAR_HEIGHT_FREE: number = 138;

@Entry
@Component
struct Index {
  @Provide('pageInfos') pageInfos: NavPathStack = new NavPathStack();
  scroller: Scroller = new Scroller();
  @State blankHeight: number = TITLE_BAR_HEIGHT_FREE;
  @State isHideBackButton: boolean = false;
  @State titleMode: HdsNavigationTitleMode = HdsNavigationTitleMode.FREE;
  @State subTitle: string = 'Sub';

  build() {
    HdsNavigation(this.pageInfos) {
      Column() {
        Stack() {
          Scroll(this.scroller) {
            Column() {
              Blank().height(this.blankHeight)
              Image($r('app.media.scenery')).width('100%') // scenery is a custom resource. You need to replace it with your local resource.
            }
          }.edgeEffect(EdgeEffect.Spring).scrollBar(BarState.Off)
        }
      }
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
          mainTitle: 'Main',
          subTitle: this.subTitle
        },
        menu: {
          value: [{
            content: {
              label: 'menu1',
              icon: $r('sys.symbol.ohos_wifi'),
              isEnabled: true,
              action: () => {
                console.info('HdsNavigation menu1');
              }
            }
          }, {
            content: {
              label: 'menu2',
              icon: $r('sys.symbol.plus'),
              isEnabled: true,
            }
          }, {
            content: {
              label: 'menu3',
              icon: $r('sys.symbol.lock')
            }
          }, {
            content: {
              label: 'menu4',
              icon: $r('sys.symbol.trunk')
            }
          }]
        },
        backIcon: {
          label: 'backButton',
          icon: $r('sys.symbol.trunk'),
          isEnabled: true
        }
      }
    })
    .systemBarStyle({ statusBarContentColor: '#0A59F7' }, { statusBarContentColor: '#C7C7CD' })
    .titleMode(this.titleMode)
    .hideBackButton(this.isHideBackButton)
    .hideTitleBar(false)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/gImHOviaQ2KL3ItM2bVnRQ/en-us_image_0000002800111984.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=42FB50D5513148F04CE8E897F61B24A8160E8D3BFF7554159E6AB070AB96C48B)

#### Setting the Menu Message Reminder

You can add a message reminder badge to the upper right corner of a menu item by configuring the **badge** attribute in menu item settings of the title bar.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, please refer to the "Modules to Import" section of the HdsNavigation reference document.
import { HdsNavigation, HdsNavigationAttribute } from '@kit.UIDesignKit';

const TITLE_BAR_HEIGHT_FREE: number = 138;

@Entry
@Component
struct Index {
  @Provide('pageInfos') pageInfos: NavPathStack = new NavPathStack();
  @State blankHeight: number = TITLE_BAR_HEIGHT_FREE;
  @State subTitle: string = 'Sub';

  build() {
    HdsNavigation(this.pageInfos) {
      Column() {
        Stack() {
          Column() {
            Blank().height(this.blankHeight)
            Image($r('app.media.background1')) // background1 is a custom resource. You need to replace it with your local resource.
              .width('100%')
          }
        }
      }
    }
    .titleBar({
      content: {
        title: {
          mainTitle: 'Main',
          subTitle: this.subTitle
        },
        menu: {
          value: [{
            content: {
              label: 'menu1',
              icon: $r('sys.symbol.plus'),
              isEnabled: true
            },
            badge: {
              count: 1
            }
          }, {
            content: {
              label: 'menu2',
              icon: $r('sys.symbol.trunk'),
              isEnabled: true
            },
            badge: {
              count: 100
            }
          }]
        }
      }
    })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/e9Jn-2luQgGFOeoQu7GYiA/en-us_image_0000002828551873.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F761F6C6D9D25AB67DC1806053D8D95E19F64E67D65BDF1314178F32943E5DC)

#### Configuring the Custom Area

You can set the **stackBuilder** and **bottomBuilder** attributes under **titleBar** to configure the custom area of the title bar.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, please refer to the "Modules to Import" section of the HdsNavigation reference document.
import { HdsNavigation, HdsNavigationAttribute, ScrollEffectType } from '@kit.UIDesignKit';
import { LengthMetrics } from '@kit.ArkUI';

const TITLE_BAR_HEIGHT_FREE: number = 138;
const BOTTOM_BUILDER_HEIGHT: number = 56;

@Entry
@Component
struct Index {
  scroller: Scroller = new Scroller();
  @State blankHeight: number = TITLE_BAR_HEIGHT_FREE + BOTTOM_BUILDER_HEIGHT;

  @Builder
  stackBuilder() {
    Column() {
      Button('HdsNavigation')
    }
    .height(56)
    .justifyContent(FlexAlign.Center)
  }

  @Builder
  bottomBuilder() {
    Column() {
      Search()
    }
    .width('100%')
    .height(56)
  }

  build() {
    Column() {
      HdsNavigation() {
        Scroll(this.scroller) {
          Column() {
            Blank().height(this.blankHeight).width('100%')
            Image($r('app.media.scenery')).width('100%') // scenery is a custom resource. You need to replace it with your local resource.
          }
        }.edgeEffect(EdgeEffect.Spring).scrollBar(BarState.Off)
      }
      .titleBar({
        style: {
          scrollEffectOpts: {
            enableScrollEffect: true,
            scrollEffectType: ScrollEffectType.GRADIENT_BLUR,
            blurEffectiveStartOffset: LengthMetrics.vp(0),
            blurEffectiveEndOffset: LengthMetrics.vp(20)
          },
          scrollEffectStyle: {
            backgroundStyle: { maskExtraHeight: 56.0 }
          }
        },
        content: {
          title: {
            mainTitle: 'MainTitle',
            subTitle: 'SubTitle'
          },
          stackBuilder: (): void => this.stackBuilder(),
          bottomBuilder: { builder: (): void => this.bottomBuilder() },
          menu: {
            value: [{
              content: {
                label: 'menu1',
                icon: $r('sys.symbol.plus')
              },
            }, {
              content: {
                label: 'menu2',
                icon: $r('sys.symbol.lock')
              }
            }]
          }
        }
      })
      .bindToScrollable([this.scroller])
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/rqKZImP0Raa5oNTG_hs-qQ/en-us_image_0000002828671809.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8BA1A75F715083E2943599F5E5418836766370F18E8680C5F9AA741111AFA93)

#### Dynamically Displaying and Hiding the Title Bar

You can set the **dynamicHideTitleBar** attribute to dynamically display or hide the title bar as the content area scrolls.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, please refer to the "Modules to Import" section of the HdsNavigation reference document.
import { HdsNavigation, HdsNavigationAttribute, HideMode } from '@kit.UIDesignKit';

const TITLE_BAR_HEIGHT_FREE: number = 138;
const BOTTOM_BUILDER_HEIGHT: number = 56;

@Entry
@Component
struct Index {
  scroller: Scroller = new Scroller();
  @State blankHeight: number = TITLE_BAR_HEIGHT_FREE + BOTTOM_BUILDER_HEIGHT;

  @Builder
  bottomBuilder() {
    Column() {
      Search()
    }
    .width('100%')
    .height(56)
  }

  build() {
    Column() {
      HdsNavigation() {
        Scroll(this.scroller) {
          Column() {
            Blank().height(this.blankHeight).width('100%')
            Image($r('app.media.scenery')).width('100%') // scenery is a custom resource. You need to replace it with your local resource.
          }
        }.edgeEffect(EdgeEffect.Spring).scrollBar(BarState.Off)
      }
      .titleBar({
        content: {
          title: {
            mainTitle: 'MainTitle',
            subTitle: 'SubTitle'
          },
          bottomBuilder: { builder: (): void => this.bottomBuilder() },
          menu: {
            value: [{
              content: {
                label: 'menu1',
                icon: $r('sys.symbol.plus')
              }
            }]
          }
        }
      })
      .bindToScrollable([this.scroller])
      .dynamicHideTitleBar({
        hideTitleArea: true,
        hideBottomBuilder: true,
        hideStatusBar: false,
        mode: HideMode.SCROLL_UP_TO
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/b1GTBbULSpe4Jc3EMpdzEg/en-us_image_0000002800271922.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA2EC6C576F8B8A707CDDA272A73B62935C9D14F58268038F7AE0F72C4BE71BA)

#### Setting the Icon Style for the Title Bar

You can set the **type** attribute in [HdsNavigationIconOptions](#hdsnavigationiconoptions) to configure the icon type as text or image.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, please refer to the "Modules to Import" section of the HdsNavigation reference document.
import {
  HdsNavigation,
  HdsNavigationAttribute,
  HdsNavigationTitleMode,
  IconStyleMode,
  TextStyleMode,
  DividerShowType
} from '@kit.UIDesignKit';

const TITLE_BAR_HEIGHT_MINI: number = 56;

@Entry
@Component
struct Index {
  scroller: Scroller = new Scroller();
  @State blankHeight: number = TITLE_BAR_HEIGHT_MINI;

  build() {
    Column() {
      HdsNavigation() {
        Scroll(this.scroller) {
          Column() {
            Blank().height(this.blankHeight).width('100%')
            Image($r('app.media.background1')).width('100%')
          }
        }.edgeEffect(EdgeEffect.Spring).scrollBar(BarState.Off)
      }
      .titleMode(HdsNavigationTitleMode.MINI)
      .titleBar({
        content: {
          title: {
            mainTitle: 'Main',
            subTitle: 'Sub'
          },
          menu: {
            value: [{
              content: {
                label: 'CAPSULE',
                type: TextStyleMode.NORMAL
              }
            }, {
              content: {
                label: '5',
                type: TextStyleMode.SINGLE_CHARACTER
              }
            }, {
              content: {
                label: 'smallIcon',
                icon: $r('sys.symbol.plus'),
                type: IconStyleMode.LARGE
              }
            }]
          },
          subIcon: {
            content: {
              label: 'headIcon',
              icon: $r('sys.symbol.lock'),
              type: IconStyleMode.SMALL
            }
          },
          divider: { showType: DividerShowType.ON }
        }
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/_zhYjdlNSyOPlGN3qH_CLw/en-us_image_0000002800111986.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=4691D84E745449385D325A3A843CF7B351FF464E0E29ABDD63F5B3C61F7A6253)

#### Title Bar Sheet Style

You can use **titleMode** to set the sheet style for the title bar. In this mode, you can use **subTitleBuilder** to customize the content on the right side of **subTitle**. In the sheet style, if the icon type is set to **IconStyleMode.SMALL** and no icon resource is passed, a close icon is displayed by default.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, please refer to the "Modules to Import" section of the HdsNavigation reference document.
import { HdsNavigation, HdsNavigationAttribute, HdsNavigationTitleMode, IconStyleMode } from '@kit.UIDesignKit';

const TITLE_BAR_HEIGHT_MODAL: number = 80;

@Entry
@Component
struct SheetTransitionExample {
  @State isShow: boolean = false;
  @State blankHeight: number = TITLE_BAR_HEIGHT_MODAL;
  scroller: Scroller = new Scroller();

  @Builder
  subTitleBuilder() {
    Text('click to share')
      .fontColor(Color.Blue)
      .maxFontScale(1)
      .lineHeight(`${14 * 1.49}vp`)
      .fontSize(14)
      .onClick(() => {
        console.info('click to share');
      })
  }

  // Create content to be displayed in sheet style.
  @Builder
  myBuilder() {
    Column() {
      HdsNavigation() {
        Scroll(this.scroller) {
          Column() {
            Blank().height(this.blankHeight).width('100%')
            Image($r('app.media.background1')) // background1 is a custom resource. You need to replace it with your local resource.
              .width('100%')
          }
        }.edgeEffect(EdgeEffect.Spring).scrollBar(BarState.Off)
      }
      .titleMode(HdsNavigationTitleMode.MODAL) // Configure the display mode of the HdsNavigation component as the sheet style.
      .titleBar({
        content: {
          title: {
            mainTitle: 'MainTitle',
            subTitle: 'SubTitle',
            subTitleBuilder: (): void => this.subTitleBuilder() // Customize the subtitle area.
          },
          menu: {
            value: [{
              content: {
                label: 'modal_cancel',
                isEnabled: true,
                type: IconStyleMode.SMALL,
                action: () => {
                  console.info('model cancel');
                }
              }
            }]
          },
          subIcon: {
            content: {
              label: 'leftIcon',
              icon: $r('sys.symbol.ohos_wifi'),
              isEnabled: true
            }
          }
        }
      })
    }
  }

  build() {
    Column() {
      Button('transition modal')
        .onClick(() => {
          this.isShow = true;
        })
        .fontSize(20)
        .margin(10)
        .bindSheet($$this.isShow, this.myBuilder(), { showClose: false }) // Bind the sheet page.
    }
    .justifyContent(FlexAlign.Center)
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/0fDSmhYdSGy2ZZFDoPCR2Q/en-us_image_0000002828551875.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=C02D074D9C859F86AFBEC21AF094B5747C31092B223DB0D0700EBB1C9AABEA3A)

#### Binding a Custom Menu to an Icon

You can set the **componentId** attribute under [HdsNavigationIconOptions](#hdsnavigationiconoptions) and then call the [promptAction.openMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#openmenu18) method to set the **Id** attribute in [TargetInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-i#targetinfo18) to the value of **componentId**, so that a custom menu can be displayed from a specific icon.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, please refer to the "Modules to Import" section of the HdsNavigation reference document.
import { HdsNavigation, HdsNavigationAttribute, HdsNavigationTitleMode } from '@kit.UIDesignKit';
import { ComponentContent, LengthMetrics, Prompt } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';

const TITLE_BAR_HEIGHT_FULL: number = 138;

@Builder
function menuComponent() {
  Menu() {
    MenuItem({ content: 'copy' }).onClick(() => {
      Prompt.showToast({ message: 'on click' });
    })
    MenuItem({ content: 'paste' }).enabled(false)
  }
  .width(224).menuItemDivider({ strokeWidth: LengthMetrics.px(1), color: $r('sys.color.comp_divider') })
}

@Entry
@Component
struct Index {
  scroller: Scroller = new Scroller();
  @State blankHeight: number = TITLE_BAR_HEIGHT_FULL;
  private targetId: string = 'bindMenu';

  build() {
    Column() {
      HdsNavigation() {
        Scroll(this.scroller) {
          Column() {
            Blank().height(this.blankHeight).width('100%')
            Image($r('app.media.background1'))
              .width('100%')
          }
        }.edgeEffect(EdgeEffect.Spring).scrollBar(BarState.Off)
      }
      .titleMode(HdsNavigationTitleMode.FULL)
      .titleBar({
        content: {
          title: {
            mainTitle: 'MainTitle',
            subTitle: 'SubTitle'
          },
          menu: {
            value: [{
              content: {
                label: 'menu1',
                icon: $r('sys.symbol.plus'),
                isEnabled: true,
                componentId: this.targetId,
                action: () => {
                  let uiContext = this.getUIContext();
                  let promptAction = uiContext.getPromptAction();
                  let contentNode = new ComponentContent(uiContext, wrapBuilder(menuComponent));
                  try {
                    promptAction.openMenu(
                      contentNode,
                      { id: this.targetId },
                      { backgroundColor: Color.Yellow })
                      .then(() => {
                        console.info('openMenu success');
                      })
                      .catch((err: BusinessError) => {
                        console.error(`openMenu error code is ${err.code}, message is ${err.message}`);
                      })
                  } catch (error) {
                    let message = (error as BusinessError).message;
                    let code = (error as BusinessError).code;
                    console.error(`openMenu args error code is ${code}, message is ${message}`);
                  }
                }
              }
            }, {
              content: {
                label: 'menu2',
                icon: $r('sys.symbol.ohos_wifi')
              }
            }]
          }
        }
      })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/k6hahtUmThW_G2KZUV6cpg/en-us_image_0000002828671811.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6C82AF045D38DA8A0FEAEB7EAC2519606A81B86EC1CB7AE8AE2B717EC6EF68E)

#### Configuring the In-App Multi-Window Icon

Create a level-1 navigation component. Then set the **multiWindowEntryInAPPMenu** attribute under **menu** in **titleBar** to configure the in-app multi-window icon.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, please refer to the "Modules to Import" section of the HdsNavigation reference document.
import { HdsNavigation, HdsNavigationAttribute, HdsNavigationMenuContentOptions } from '@kit.UIDesignKit';
import { Want } from '@kit.AbilityKit';

@Entry
@Component
struct MultiWindowEntryInAPPTest {
  private want: Want = {
    // Replace the values of bundleName, moduleName, and abilityName with those of your app to start the UIAbility in the app.
    bundleName: "com.example.myapplication",
    moduleName: "entry",
    abilityName: "FuncAbility",
  }
  @State menuContent: HdsNavigationMenuContentOptions = {
    multiWindowEntryInAPPMenu: {
      want: this.want,
    },
    maxCount: 3,
    value: [
      { content: { label: 'menu1', icon: $r('sys.symbol.search_things'), } },
      { content: { label: 'menu2', icon: $r('sys.symbol.plus'), } }
    ]
  }

  build() {
    HdsNavigation() {
      Stack() {
        Text("Page1")
      }.alignContent(Alignment.Center)
      .width("100%")
      .height("100%")
    }
    .hideToolBar(false)
    .navBarWidth('100%')
    .titleBar({
      content: {
        title: {
          mainTitle: "Index"
        },
        menu: this.menuContent
      }
    })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/vWPSr61wRfOOn6g6G-UiLQ/en-us_image_0000002800271924.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7282814D4700A8B6D9FFE547E9AD4883BEE3A8612B9A281FEBDCA867076F5DE)

#### Setting the Split-Column Mode of HdsNavigation

This example demonstrates how to display the default placeholder page on the right side when **HdsNavigation** is in split-column mode.

```
// Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, please refer to the "Modules to Import" section of the HdsNavigation reference document.
import { HdsNavigation, HdsNavigationAttribute, HdsNavigationTitleMode } from '@kit.UIDesignKit';
import { ComponentContent } from '@kit.ArkUI';

@Builder
function placeholderPage() {
  Column() {
    Text('Split-column mode placeholder page')
      .fontSize(28)
      .fontWeight(700)
      .margin({ top: 200 })
  }.width('100%')
  .height('100%')
}

@Entry
@Component
struct Index {
  scroller: Scroller = new Scroller();
  placeholder = new ComponentContent(this.getUIContext(), wrapBuilder(placeholderPage));
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];

  build() {
    HdsNavigation() {
      List({ space: 12, initialIndex: 0, scroller: this.scroller }) {
        ForEach(this.arr, (item: number) => {
          ListItem() {
            Text('' + item)
              .width('90%')
              .height(72)
              .backgroundColor('#FFFFFF')
              .borderRadius(24)
              .fontSize(16)
              .fontWeight(500)
              .textAlign(TextAlign.Center)
          }
        }, (item: number) => item.toString())
      }
      .height(324)
      .width('100%')
      .margin({ top: 12, left: '10%' })
    }
    .mode(NavigationMode.Split) // Set the HdsNavigation mode to Split.
    .splitPlaceholder(this.placeholder)
    .titleMode(HdsNavigationTitleMode.MINI)
    .titleBar({
      enableComponentSafeArea: true,
      content: {
        title: {
          mainTitle: 'Main',
          subTitle: 'Sub'
        }
      }
    })
    .bindToScrollable([this.scroller])
    .divider({ startMargin: 20, endMargin: 20, color: Color.Red }) // The divider attribute is added since 6.1.0(23).
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/i9uMtYxcSUGAv0GXd6Wdmg/en-us_image_0000002800111988.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F22A280254D7DC75A72F3B7415395AA865809142ED576488518C122A9FA7054)

#### Setting the Immersive Style of the Title Bar

This example demonstrates how to configure immersive blur and material effects of **HdsNavigation**.

**Example**

```
// Starting from version 6.0.2(22), you do not need to manually import HdsNavigationAttribute. For details, please refer to the "Modules to Import" section of the HdsNavigation reference document.
import {
  hdsMaterial,
  HdsNavigation,
  HdsNavigationAttribute,
  HdsNavigationTitleMode,
  ScrollEffectType
} from '@kit.UIDesignKit';
import { promptAction } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  private scrollerForScroll: Scroller = new Scroller();
  @State materialLevel: hdsMaterial.MaterialLevel = hdsMaterial.MaterialLevel.ADAPTIVE;
  @State materialType: hdsMaterial.MaterialType = hdsMaterial.MaterialType.IMMERSIVE;

  aboutToAppear(): void {
    // In this example, the material type supported by the system is hdsMaterial.MaterialType.IMMERSIVE.
    try {
      let materialTypes: Array<hdsMaterial.MaterialType> = hdsMaterial.getSystemMaterialTypes();
      console.info(`getSystemMaterialTypes successed, types: ${materialTypes}`);
    } catch (err) {
      let message = (err as BusinessError).message;
      let code = (err as BusinessError).code;
      console.error(`getSystemMaterialTypes failed, code: ${code}, message: ${message}`);
    }
  }

  build() {
    HdsNavigation() {
      Scroll(this.scrollerForScroll) {
        Column() {
          // Replace 'app.media.demo_img' with the required resource file.
          Image($r('app.media.demo_img'))
            .width('100%')
          Text(`Current material level: ${this.materialLevel}`).fontSize(20).fontWeight(FontWeight.Bold)
          Text(`Current material type: ${this.materialType}`).fontSize(20).fontWeight(FontWeight.Bold)
          Button('Set materialType to None').onClick(() => {
            // No material effect.
            this.materialType = hdsMaterial.MaterialType.NONE;
          }).margin({ top: 2 })
        }.height('100%')
      }.edgeEffect(EdgeEffect.Spring).height('100%')
    }
    .titleBar({
      content: {
        title: {
          mainTitle: 'Main Title'
        },
        menu: {
          value: [{
            content: {
              icon: $r('sys.symbol.search_things'),
              label: 'search',
              action: () => {
                try {
                  promptAction.openToast({ message: 'on click' })
                    .then(() => {
                      console.info('openToast success');
                    })
                    .catch((err: BusinessError) => {
                      console.error(`openToast error code is ${err.code}, message is ${err.message}`);
                    })
                } catch (error) {
                  let message = (error as BusinessError).message;
                  let code = (error as BusinessError).code;
                  console.error(`openToast args error code is ${code}, message is ${message}`);
                }
              }
            }
          }]
        }
      },
      style: {
        scrollEffectOpts: {
          // Since 6.1.0(23), the IMMERSIVE_GRADIENT_BLUR type is added, which enables the title text and icon style to transit linearly from white to black.
          scrollEffectType: ScrollEffectType.IMMERSIVE_GRADIENT_BLUR
        },
        // Since 6.1.0(23), material-related attributes are supported.
        // It is recommended that this attribute be used together with ScrollEffectType.IMMERSIVE_GRADIENT_BLUR (recommended for immersive text-and-image scenarios) or ScrollEffectType.GRADIENT_BLUR (recommended for non-immersive list scenarios).
        systemMaterialEffect: {
          materialType: this.materialType,
          materialLevel: this.materialLevel
        }
      }
    })
    .bindToScrollable([this.scrollerForScroll])
    .hideBackButton(true)
    .titleMode(HdsNavigationTitleMode.MINI)
    .ignoreLayoutSafeArea([LayoutSafeAreaType.SYSTEM], [LayoutSafeAreaEdge.TOP, LayoutSafeAreaEdge.BOTTOM])
  }
}
```

**Final Effect**

The effect of executing the preceding code is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/m5S0MdiNR1KEN5FSTIjYqA/en-us_image_0000002828551877.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8563A15F886A0FF8BA91AD8F140AF41A215CB0D0E959EFC46BEA16DE9471444)

#### Obtaining the Stack Using onReady

This example demonstrates the following:

1. [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10) can be used to perform route stack operations without being declared as a state variable.
2. [HdsNavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination) can obtain the corresponding **NavPathInfo** and [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10) through the [onReady](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsnavdestination#onready) event.

**Example**

```
import {
  HdsNavDestination,
  HdsNavigation,
  HdsNavigationAttribute,
  HdsNavDestinationAttribute,
  HdsNavigationTitleMode
} from '@kit.UIDesignKit';

class PageParam {
  constructor(num_: number) {
    this.num = num_;
  }

  num: number = 0;
}

@Builder
export function PageOneBuilder(name: string, param: Object) {
  PageOne();
}

@Component
struct PageOne {
  private stack: NavPathStack | null = null;
  private name: string = '';
  private paramNum: number = 0;

  build() {
    HdsNavDestination() {
      Column() {
        Text('NavPathInfo: name: ' + this.name + ', paramNum: ' + this.paramNum)
        Button('pushPath', { stateEffect: true, type: ButtonType.Capsule })
          .width('80%')
          .height(40)
          .margin(20)
          .onClick(() => {
            if (this.stack) {
              let p = new PageParam(this.paramNum + 1);
              this.stack.pushPath({ name: 'pageOne', param: p });
            }
          })
        Button('pop', { stateEffect: true, type: ButtonType.Capsule })
          .width('80%')
          .height(40)
          .margin(20)
          .onClick(() => {
            this.stack?.pop();
          })
      }
      .width('100%')
      .height('100%')
    }
    .titleBar({
      enableComponentSafeArea: true,
      content: {
        title: {
          mainTitle: 'PageOne'
        }
      }
    })
    .onReady((ctx: NavDestinationContext) => {
      // The passed NavPathInfo and the owning NavPathStack objects can be obtained for NavDestination.
      try {
        this.name = ctx?.pathInfo?.name;
        this.paramNum = (ctx?.pathInfo?.param as PageParam)?.num;
        this.stack = ctx.pathStack;
      } catch (e) {
        console.error(`testTag onReady catch exception: ${JSON.stringify(e)}`);
      }
    })
  }
}

@Entry
@Component
struct NavigationExample2 {
  private stack: NavPathStack = new NavPathStack();

  build() {
    HdsNavigation(this.stack) {
      Stack({ alignContent: Alignment.Center }) {
        Button('pushPath', { stateEffect: true, type: ButtonType.Capsule })
          .width('80%')
          .height(40)
          .margin(20)
          .onClick(() => {
            let p = new PageParam(1);
            this.stack.pushPath({ name: 'pageOne', param: p });
          })
      }
      .width('100%')
      .height('100%')
    }
    .width('100%')
    .height('100%')
    .titleBar({
      content: {
        title: {
          mainTitle: 'Main Title'
        }
      }
    })
    .titleMode(HdsNavigationTitleMode.MINI)
    .hideBackButton(true)
  }
}
```

In the **module.json5** configuration file under the **src/main** directory, set **"routerMap"** to **"$profile:router_map"** in the **module** field and add the **router_map.json** file to the **src/main/resources/base/profile** directory. The following is an example of **router_map.json**:

```
{
  "routerMap": [
    {
      "name": "pageOne",
      "pageSourceFile": "src/main/ets/pages/Index.ets",
      "buildFunction": "PageOneBuilder",
      "data": {
        "description": "this is pageOne"
      }
    }
  ]
}
```

**Final Effect**

Run the preceding code. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/ptl6BVswQw6vDHTGt0xEjA/en-us_image_0000002828671813.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=113A13426CA073070EC277A4537260222D565DCB3DB0FE25ABACE88B7F96D8B8)
