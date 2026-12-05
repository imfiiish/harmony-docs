---
title: "Focus Control"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus
fileName: ts-universal-attributes-focus
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Interaction Attributes"
updated: "2026-12-02 11:59:26"
---
# Focus Control

Focus control manages the focus capability and focus movement behavior of components. It supports setting whether a component can gain focus, the default focus, focus on touch, focus box style, focus group and focus priority, Tab key and arrow key focus navigation order, focus stay rules, as well as actively requesting focus and customizing focus navigation logic through APIs. It is suitable for non-touch interaction scenarios such as keyboards and remote controls, helping improve focus navigation efficiency on complex pages.

- The initial APIs of this module are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- Custom components do not have the focus capability. Setting [focusable](#focusable), [enabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-enable#enabled), and other attributes to false, or setting the [visibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-visibility#visibility) attribute to Hidden or None, does not affect the focus capability of their child components.
- A component actively obtaining focus is not controlled by the window focus.
- For focus development, see [Implementing Focus Support](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event).

#### focusable

focusable(value: boolean): T

Sets whether the component is focusable.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether the current component can gain focus. The value **true** means the component can gain focus, and the value **false** means the opposite. **NOTE** Components with default interaction logic, such as [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) and [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), are focusable by default, while components such as [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) and [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) are not focusable by default. In the non-focusable state, the [focus event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event) cannot be triggered. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### tabIndex9+

tabIndex(index: number): T

Sets the Tab key focus navigation capability of the component. When **tabIndex** is not set for the component, focus movement follows the preset focus movement rules by default.

- tabIndex only customizes Tab key navigation. For arrow key navigation customization, use nextFocus.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Index for the Tab key focus navigation order of the component. If there are components with **tabIndex** greater than 0, Tab key focus navigation traverses only the components with **tabIndex** greater than 0, in ascending order of **tabIndex** values and cyclically. If there is no component with **tabIndex** greater than 0, components with **tabIndex** equal to 0 are traversed according to the preset focus navigation rules of the components. The [UiExtension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-uiextension) component does not adapt to **tabIndex**. Using **tabIndex** in a [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts) that contains a [UiExtension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-uiextension) component causes focus navigation disorder. - **tabIndex** greater than 0: indicates that the element is focusable and can be accessed through Tab key focus navigation. - **tabIndex** equal to 0: indicates that the element is focusable and can be accessed through Tab key focus navigation when no node with **tabIndex** greater than 0 exists in the hierarchical page. - **tabIndex** less than 0 (usually **tabIndex** equal to -1): indicates that the element is focusable but cannot be accessed through Tab key focus navigation. **NOTE** **tabIndex** and **focusScopeId** cannot be used together; otherwise, the focus navigation result may not meet expectations. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### defaultFocus9+

defaultFocus(value: boolean): T

Sets whether the current component is the default focus on the current [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts). When **defaultFocus** is not set, the component is not the default focus of the current hierarchical page by default. Difference from [groupDefaultFocus](#groupdefaultfocus9): **defaultFocus** takes effect within the hierarchical page scope, while **groupDefaultFocus** takes effect within the container focus scope. The two can be used simultaneously but take effect in different scopes.

Pages that can set the default focus refer to container components that support page routing or pop-up types, such as **Page**, **NavDestination**, **NavBar**, **PopUp**, and **Dialog**.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether the current component is the default focus on the current [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts). This takes effect only when the [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts) is entered for the first time after initial creation. **NOTE** The value **true** indicates that the component is the default focus, and **false** indicates that it is not. If no component in the [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts) has **defaultFocus(true)** set, before API version 11, the default focus of the [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts) is the first focusable non-container component on the current [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts); from API version 11 onward, the default focus of the [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts) is the root container of the [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts). If multiple components in a [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts) have **defaultFocus(true)** set, the first component found by depth-first traversal of the component tree is used as the default focus. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### groupDefaultFocus9+

groupDefaultFocus(value: boolean): T

Specifies whether to set the component as the default focus of the container. If **groupDefaultFocus** is not set, the component will not receive focus by default when its container is focused.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether the current component is the default focus when the container where it resides gains focus. This takes effect only when the container node is created and gains focus for the first time. The value **true** means that the current component is the default focus when the container where it resides gains focus, and **false** means the opposite. **NOTE** This attribute must be used together with [tabIndex](#tabindex9). Setting **groupDefaultFocus** alone does not take effect. When a container has **tabIndex** set and a child component inside the container or the container itself has **groupDefaultFocus**(**true**) set, the focus is automatically transferred to the specified component when the container gains focus through the Tab key for the first time. If multiple components inside the container (including the container itself) have **groupDefaultFocus**(**true**) set, the first component found through depth-first traversal of the component tree is used as the final result. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### focusOnTouch9+

focusOnTouch(value: boolean): T

Sets whether the component is focusable on touch. If **focusOnTouch** is not set, the component is not focusable on touch by default.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether the current component supports the tap-to-focus capability. **true** indicates that the component supports tap-to-focus, and **false** indicates the opposite. **NOTE** The component can gain focus only when it is tappable and focusable. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### focusBox12+

focusBox(style: FocusBoxStyle): T

Sets the system focus box style for the component.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| style | [FocusBoxStyle](#focusboxstyle12) | Yes | System focus box style of the current component. **NOTE** Only affects components that display the system focus box during focus navigation. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### focusControl9+

Focus control module, used to actively request focus for a specified component through APIs. It is suitable for scenarios where focus transfer needs to be actively controlled in code.

Directly using **focusControl** may lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). It is recommended that you use **getUIContext()** to obtain a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance, and use [getFocusController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getfocuscontroller12) to obtain the **focusControl** bound to the instance.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### requestFocus9+

requestFocus(value: string): boolean

Global API that transfers focus to the component specified by the parameter during the next frame rendering.

For scenarios requiring immediate focus changes, it is recommended that you use the focus synchronization transfer API [requestFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#requestfocus12) in **FocusController**.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | string | Yes | String bound to the target component using **key(value: string)** or **id(value: string)**. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns whether focus transfer is successfully requested for the target component. If the target component pointed to by the parameter exists, is mounted to the component tree, and is focusable, **true** is returned. Otherwise, **false** is returned. |

The following components support focus control: [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea), [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button), [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text), [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image), [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid). Currently, the running effect of the focus event can be displayed only on a real device.

#### FocusBoxStyle12+

Sets the system focus box style for the component.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| margin | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Distance between the focus box and the component edge. A positive value indicates the outside, and a negative value indicates the inside. Percentages are not supported. If not set, the default focus box margin **2.0vp** is used. |
| strokeColor | [ColorMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | No | Yes | Focus box color. If not set, the default focus box color **#FF007DFF** is used. |
| strokeWidth | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Focus box width. Negative values and percentages are not supported. If not set, the default focus box width **2.0vp** is used. |

#### focusScopePriority12+

focusScopePriority(scopeId: string, priority?: FocusPriority): T

Sets the focus priority of this component in a specified container. It must be used together with [focusScopeId](#focusscopeid12).

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scopeId | string | Yes | ID of the container component in which the focus priority set for the current component takes effect. **NOTE** 1. The current component must be inside the container identified by **scopeId**, or its owning container must be inside the container identified by **scopeId**. 2. A component cannot be set with multiple priorities repeatedly. Repeated setting may cause the container to select an unexpected priority component when gaining focus. 3. A container component with **focusScopeId** set cannot be set with a priority; otherwise, the set priority does not take effect. |
| priority | [FocusPriority](#focuspriority12) | No | Focus priority. **NOTE** If **priority** is not set, the AUTO priority is used by default. Impact of priority on focus navigation and the focused component: 1. When the container gains focus as a whole (switching of [hierarchical pages](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts)/focus switching to a focus group/**requestFocus** called by a container component), if a component with the **PREVIOUS** priority exists in the container, that component gains focus; otherwise, the component that last gained focus in the container gains focus. 2. When the container does not gain focus as a whole (focus navigation using the Tab key or arrow keys in a non-focus-group scenario), if the container gains focus for the first time, the component with the highest priority in the container gains focus; if the container does not gain focus for the first time, focus navigation follows the preset focus navigation algorithm of the container without considering priority. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### FocusPriority12+

Sets the focus priority of the component.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| AUTO | 0 | Default priority, that is, the focus priority assigned by default. |
| PRIOR | 2000 | Priority for a container to gain focus first when it gains focus for the first time. The priority is higher than **AUTO**. |
| PREVIOUS | 3000 | Priority of a previously focused node in the container. This level is higher than **PRIOR**. |

#### KeyProcessingMode15+

Sets the mode for processing key events.

**Atomic service API**: This API can be used in atomic services since API version 15.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| FOCUS_NAVIGATION | 0 | Default value. When the current component does not consume the key, the Tab/arrow keys prioritize focus navigation within the current container. |
| ANCESTOR_EVENT | 1 | When the current component does not consume the key, the Tab/arrow keys prioritize bubbling the event to the parent component. |

#### focusScopeId12+

focusScopeId(id: string, isGroup?: boolean): T

Assigns an ID to this container component and specifies whether the container is a focus group.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | ID of the current container component. **Note:** Within a single [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts), the ID must be globally unique. If IDs are duplicated, the later-set ID does not take effect, the later-set component cannot become the focus scope or focus group corresponding to that ID, and the focus priority set for that ID inside it does not take effect either. |
| isGroup | boolean | No | Whether the current container component is a focus group. The value **true** means that the container component is a focus group, and **false** means that it is not. The default value is **false**. **Note:** Focus groups cannot be nested. When nested, the inner focus group does not take effect independently, and focus navigation mainly follows the rules of the outer focus group. The same component cannot have both **focusScopeId** and **tabIndex** set. Mixing them does not throw an exception, but Tab key focus navigation is affected by the **tabIndex** rule. When **tabIndex** is greater than 0, the focus group may be selected by the Tab key and cannot jump out as expected. The purpose of configuring a focus group is to enable the container and the elements inside it to navigate focus according to the focus group rules. The focus group navigation rules are as follows: 1. Within a focus group container, focus can be navigated only by using the arrow keys. The Tab key moves focus out of the focus group container. 2. When focus is switched from outside the focus group container to inside it by using the arrow keys, if there is a component with the priority **PREVIOUS** inside the focus group container, that component gains focus; otherwise, the component that last gained focus inside the focus group container gains focus. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### focusScopeId14+

focusScopeId(id: string, isGroup?: boolean, arrowStepOut?: boolean): T

Sets the ID of the current container component and whether it is a focus group. The new parameter arrowStepOut sets whether the arrow keys can be used to navigate focus out of the current focus group.

**Atomic service API**: This API can be used in atomic services since API version 14.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | ID of the current container component. **NOTE** Within a single [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts), the ID must be globally unique. If IDs are duplicated, the ID set later does not take effect, the component set later cannot become the focus scope or focus group corresponding to that ID, and the focus priority set for that ID inside it does not take effect either. |
| isGroup | boolean | No | Whether the current container component is a focus group. The value **true** indicates that the container component is a focus group, and **false** indicates that it is not. The default value is **false**. **NOTE** Focus groups cannot be nested. When nested, the inner focus group does not take effect independently, and focus navigation mainly follows the rules of the outer focus group. The same component cannot have both **focusScopeId** and **tabIndex** set. Mixing them does not throw an exception, but Tab key focus navigation is affected by the **tabIndex** rule. When **tabIndex** is greater than 0, the focus group may be selected by the Tab key and cannot jump out as expected. The purpose of configuring a focus group is to enable the container and the elements inside it to navigate focus according to the focus group rules. The focus group navigation rules are as follows: 1. Within a focus group container, focus can be navigated only by using the arrow keys. The Tab key moves focus out of the focus group container. 2. When focus is switched from outside the focus group container to inside it by using the arrow keys, if a component with the priority **PREVIOUS** exists in the focus group container, that component gains focus; otherwise, the component that last gained focus in the focus group container gains focus. |
| arrowStepOut | boolean | No | Whether the focus can be moved out of the current focus group using arrow keys. **true**: The focus can be moved out of the current focus group using arrow keys. **false**: The focus cannot be moved out of the current focus group using arrow keys. The default value is **true**. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### tabStop14+

tabStop(isTabStop: boolean): T

Sets the **tabStop** of the current container component, which determines whether the focus stays at the current container during focus traversal. When not set, **tabStop** defaults to **false**, and the focus does not stay at the current container due to **tabStop** during focus traversal.

**Atomic service API**: This API can be used in atomic services since API version 14.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isTabStop | boolean | Yes | Whether the current container component is a focus-stay container. The value **true** means that the current container component is a focus-stay container, and **false** means the opposite. **NOTE** 1. To configure **tabStop**, ensure that the component is a container component with focusable child components. By default, a container component cannot directly gain focus. 2. When focus is requested through [requestFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#requestfocus12), if the component is a container component with **tabStop** configured, the focus can stay on the container component. If the target container component does not have **tabStop** configured, the target component can still gain focus even if there is a component with **tabStop** configured on the entire focus chain. 3. Containers with **tabStop** configured cannot be nested more than two levels. **tabStop** focus navigation rules: 1. When navigating focus with the Tab key and arrow keys, the focus stays on the component with **tabStop** configured. If the focus stays inside a container with **tabStop** configured, it can navigate to the next focusable component inside the container. If the focus stays outside a container with **tabStop** configured, it can navigate to the next focusable component outside the container. 2. When the focus stays on **tabStop**, pressing Enter navigates the focus to the first focusable component inside, pressing ESC returns the focus to the previous component with **tabStop** configured that does not exceed the root container of the current [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts), and pressing the spacebar triggers the **onClick** event of the container. 3. Configuring **tabStop** on the root container is not recommended. If the root container has **tabStop** configured, after the focus is cleared to the root container through [clearFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#clearfocus12), pressing Enter navigates the focus back to the last focused component inside, and after the focus is cleared to the root container through the ESC key, pressing Enter navigates the focus to the first focusable component inside. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

**Describe the keys during focus navigation and the focused component**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/wv6eNwkDQ9yt8c005lNLrg/en-us_image_0000002800270916.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=E04679DD570CE0D843E912079252C97B44E6F4853E841B40FFF4F3128621FBB8)

If the current focus stays on **button2**, pressing the **Tab** key navigates the focus to **Column3**, and pressing the **Tab** key again cycles the focus back to **button1**.

#### nextFocus18+

nextFocus(nextStep: Optional<FocusMovement>): T

Sets the custom focus navigation logic of the component, suitable for scenarios where the focus flow needs to be precisely controlled.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| nextStep | Optional<[FocusMovement](#focusmovement18)> | Yes | Custom focus navigation rule for the current component. **NOTE** The default value resets **nextStep** to empty. If no custom focus navigation rule is set, or if the target component specified in the custom focus navigation rule does not exist, the default focus navigation rule is still used for focus navigation. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### FocusMovement18+

Sets the target component for focus navigation corresponding to the key. If not set, the default focus navigation rules are followed.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| forward | string | No | Yes | Navigates focus to the component [id](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#id) by pressing the **Tab** key. The default value resets **forward** to empty. |
| backward | string | No | Yes | Navigates focus to the component id by pressing **Shift** + **Tab**. The default value resets **backward** to empty. |
| up | string | No | Yes | Navigates focus to the component id by pressing the Up arrow key. The default value resets **up** to empty. |
| down | string | No | Yes | Navigates focus to the component id by pressing the Down arrow key. The default value resets **down** to empty. |
| left | string | No | Yes | Navigates focus to the component id by pressing the Left arrow key. The default value resets **left** to empty. |
| right | string | No | Yes | Navigates focus to the component id by pressing the Right arrow key. The default value resets **right** to empty. |

#### Example

#### Example 1: Setting Focus and Focus Traversal Effects for Components

This example shows how to use [defaultFocus](#defaultfocus9), [groupDefaultFocus](#groupdefaultfocus9), and [focusOnTouch](#focusontouch9). **defaultFocus** sets the bound component as the initial focus after the [hierarchical page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event#basic-concepts) is created. **groupDefaultFocus** sets the bound component as the initial focus after the container with the specified **tabIndex** is created. **focusOnTouch** sets the bound component to obtain focus upon being clicked.

```
// focusTest.ets
@Entry
@Component
struct FocusableExample {
  @State inputValue: string = '';

  build() {
    Scroll() {
      Row({ space: 20 }) {
        Column({ space: 20 }) {
          Column({ space: 5 }) {
            Button('Group1')
              .width(165)
              .height(40)
              .fontColor(Color.White)
              .focusOnTouch(true) // The button is focusable on touch.
            Row({ space: 5 }) {
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
                .focusOnTouch(true) // The button is focusable on touch.
            }

            Row({ space: 5 }) {
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
            }
          }.borderWidth(2).borderColor(Color.Red).borderStyle(BorderStyle.Dashed)
          .tabIndex(1) // This Column component is the first component to gain focus when navigating with the Tab key.
          Column({ space: 5 }) {
            Button('Group2')
              .width(165)
              .height(40)
              .fontColor(Color.White)
            Row({ space: 5 }) {
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
                .groupDefaultFocus(true) // The button obtains focus when its upper-level column is in focus.
            }

            Row({ space: 5 }) {
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
            }
          }.borderWidth(2).borderColor(Color.Green).borderStyle(BorderStyle.Dashed)
          .tabIndex(2) // This Column component is the second component to gain focus when navigating with the Tab key.
        }

        Column({ space: 5 }) {
          TextInput({ placeholder: 'input', text: this.inputValue })
            .onChange((value: string) => {
              this.inputValue = value;
            })
            .width(156)
            .defaultFocus(true) // The TextInput component is the initial default focus of the hierarchical page.
          Button('Group3')
            .width(165)
            .height(40)
            .fontColor(Color.White)
          Row({ space: 5 }) {
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
          }

          Button()
            .width(165)
            .height(40)
            .fontColor(Color.White)
          Row({ space: 5 }) {
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
          }

          Button()
            .width(165)
            .height(40)
            .fontColor(Color.White)
          Row({ space: 5 }) {
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
          }
        }.borderWidth(2).borderColor(Color.Orange).borderStyle(BorderStyle.Dashed)
        .tabIndex(3) // This Column component is the third component to gain focus when navigating with the Tab key.
      }.alignItems(VerticalAlign.Top)
    }
  }
}
```

Diagrams:

On first-time access, the focus is on the **TextInput** component bound to **defaultFocus**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/10sL8EuyQ02wvAIXZeNPVw/en-us_image_0000002800110978.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=712DD1900C6BDDA084CA99CA5A7175A4B199D6025F66D533E6C227014665DA28)

When the **Tab** key is pressed for the first time, the focus switches to the container with **tabIndex(1)**, and automatically navigates to the first focusable component inside it:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/pKzb-I3xTPe6y5gQjw-78w/en-us_image_0000002828550869.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=82B14D4CF79AB869CCF8431CD80E93366F2CD766B403A5504E1258BCE0098F83)

When the **Tab** key is pressed for the second time, the focus switches to the container with **tabIndex(2)**, and automatically navigates to the component bound to **groupDefaultFocus** inside it:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/iTrdaRWIRH-HUDnk4Bk1zg/en-us_image_0000002828670801.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=41838FAE42BD8A02DFB6A224F4022AF7D0FE74BC8CB4ED5904DBD5E4FD675216)

When the **Tab** key is pressed for the third time, the focus switches to the container with **tabIndex(3)**, and automatically navigates to the component configured with **defaultFocus** inside it:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/cwvk0dIzQ1ePSw0_jD-Plw/en-us_image_0000002800270918.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=E85DEDB755EC393CE6E108497B9582678E25A510A3DA204F9F64D90970A89EEC)

Tap the component bound to **focusOnTouch**, the component itself gains focus, the focus box is cleared, and after pressing the **Tab** key again, the focus box is displayed:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/MJLlOwk3TpySDW7uTWPG4Q/en-us_image_0000002800110980.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=11D3AEC472F4550ECA295DA205C67CB0FF442A5283E1D1764AD2BA1A5DD4A4AD)

#### Example 2: Setting Focus on a Specific Component

This example demonstrates how to set focus on a specific component using [focusControl.requestFocus](#requestfocus9).

```
// requestFocus.ets
@Entry
@Component
struct RequestFocusExample {
  @State idList: string[] = ['A', 'B', 'C', 'D', 'E', 'F', 'LastPageId'];
  @State selectId: string = 'LastPageId';

  build() {
    Column({ space: 20 }) {
      Row({ space: 5 }) {
        Button('id: ' + this.idList[0] + ' focusable(false)')
          .width(180)
          .height(70)
          .fontColor(Color.White)
          .id(this.idList[0])
          .focusable(false)
        Button('id: ' + this.idList[1])
          .width(180).height(70).fontColor(Color.White)
          .id(this.idList[1])
      }

      Row({ space: 5 }) {
        Button('id: ' + this.idList[2])
          .width(180).height(70).fontColor(Color.White)
          .id(this.idList[2])
        Button('id: ' + this.idList[3])
          .width(180).height(70).fontColor(Color.White)
          .id(this.idList[3])
      }

      Row({ space: 5 }) {
        Button('id: ' + this.idList[4])
          .width(180).height(70).fontColor(Color.White)
          .id(this.idList[4])
        Button('id: ' + this.idList[5])
          .width(180).height(70).fontColor(Color.White)
          .id(this.idList[5])
      }

      Row({ space: 5 }) {
        Select([{ value: this.idList[0] },
          { value: this.idList[1] },
          { value: this.idList[2] },
          { value: this.idList[3] },
          { value: this.idList[4] },
          { value: this.idList[5] },
          { value: this.idList[6] }])
          .value(this.selectId)
          .onSelect((index: number) => {
            this.selectId = this.idList[index];
          })
        Button('RequestFocus')
          .width(180).height(70).fontColor(Color.White)
          .onClick(() => {
            // You are advised to use this.getUIContext().getFocusController().requestFocus().
            let res = focusControl.requestFocus(this.selectId); // Make the component selected by this.selectId gain focus.
            if (res) {
              this.getUIContext().getPromptAction().showToast({ message: 'Request success' })
            } else {
              this.getUIContext().getPromptAction().showToast({ message: 'Request failed' })
            }
          })
      }
    }.width('100%').margin({ top: 20 })
  }
}
```

Diagrams:

Press the **Tab** key to activate the focus state display.

Below shows how the UI behaves when you request focus for a component that does not exist.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/OqNJJI8HT4SkxnPCmLbWLQ/en-us_image_0000002828550871.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=54D55A2CCAE76E176C15F4D7D42DA052A7F5341459528EE6DDBFDDCE5934086F)

Below shows how the UI behaves when you request focus for a component that is not focusable.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/3gHOgypnRYasZDZJ6ngAzw/en-us_image_0000002828670803.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E51E76DCD9328ADF9CBE9308D68D57FE2D12AD4995CA2D7C00DF8A335B4F1EB)

Below shows how the UI behaves when you request focus for a focusable component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/hiOUEvffTWe2HX5DU-FXew/en-us_image_0000002800270920.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=05A1C09A7632C7803224EA3066CFD95AF521A75BA240A6BD2C79392151BEB740)

#### Example 3: Customizing the Focus Box Style

This example shows how to change the focus box style of a component by configuring [focusBox](#focusbox12).

```
import { ColorMetrics, LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct FocusBoxExample {
  build() {
    Column({ space: 30 }) {
      Button('small black focus box')
        .focusBox({
          margin: new LengthMetrics(0),
          strokeColor: ColorMetrics.rgba(0, 0, 0),
        })
      Button('large red focus box')
        .focusBox({
          margin: LengthMetrics.px(20),
          strokeColor: ColorMetrics.rgba(255, 0, 0),
          strokeWidth: LengthMetrics.px(10)
        })
    }
    .alignItems(HorizontalAlign.Center)
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/k_m6kIGxSDWhNTciB9yOiw/en-us_image_0000002800110982.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=62243BD9C6D00B8CA8194B2E2DC42C4C657B77266FF7A592092A298E6E27C894)

#### Example 4: Setting Focus Group Traversal

This example demonstrates how to set a component as the initial focus when its container gains focus by configuring [focusScopePriority](#focusscopepriority12). Configuring [focusScopeId](#focusscopeid12) allows the bound container component to become a focus group.

```
// focusTest.ets
@Entry
@Component
struct FocusableExample {
  @State inputValue: string = '';

  build() {
    Scroll() {
      Row({ space: 20 }) {
        Column({ space: 20 }) { // Labeled as Column1.
          Column({ space: 5 }) {
            Button('Group1')
              .width(165)
              .height(40)
              .fontColor(Color.White)
            Row({ space: 5 }) {
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
            }

            Row({ space: 5 }) {
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
            }
          }.borderWidth(2).borderColor(Color.Red).borderStyle(BorderStyle.Dashed)

          Column({ space: 5 }) {
            Button('Group2')
              .width(165)
              .height(40)
              .fontColor(Color.White)
            Row({ space: 5 }) {
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
                .focusScopePriority('ColumnScope1', FocusPriority.PRIOR) // Focus when Column1 first gains focus.
            }

            Row({ space: 5 }) {
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
              Button()
                .width(80)
                .height(40)
                .fontColor(Color.White)
            }
          }.borderWidth(2).borderColor(Color.Green).borderStyle(BorderStyle.Dashed)
        }
        .focusScopeId('ColumnScope1')

        Column({ space: 5 }) { // Labeled as Column2.
          TextInput({ placeholder: 'input', text: this.inputValue })
            .onChange((value: string) => {
              this.inputValue = value
            })
            .width(156)
          Button('Group3')
            .width(165)
            .height(40)
            .fontColor(Color.White)
          Row({ space: 5 }) {
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
          }

          Button()
            .width(165)
            .height(40)
            .fontColor(Color.White)
            .focusScopePriority('ColumnScope2', FocusPriority.PREVIOUS) // Focus when Column2 gains focus.
          Row({ space: 5 }) {
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
          }

          Button()
            .width(165)
            .height(40)
            .fontColor(Color.White)
          Row({ space: 5 }) {
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
            Button()
              .width(80)
              .height(40)
              .fontColor(Color.White)
          }
        }.borderWidth(2).borderColor(Color.Orange).borderStyle(BorderStyle.Dashed)
        .focusScopeId('ColumnScope2', true) // Column2 is a focus group.
      }.alignItems(VerticalAlign.Top)
    }
  }
}
```

Diagrams:

When the **Tab** key is pressed for the first time, the focus transfers to the component bound to **focusScopePriority** in container 1.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/UFuBjRCCQY2h24l3xKme8w/en-us_image_0000002828550873.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=138CB90FCEC4F3DB5C0F08EB745372857D1BA8D0894E63BB895D266D2EC0C4D1)

Continue pressing the **Tab** key, and the focus transfers to the next component in container 1.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/KPo87H1CSKyT3liSQNW6Ng/en-us_image_0000002828670805.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F72B418E9C7E6AD81900CB6B646AFA96E0E631A49D01F0333967D7B2EFCAE81)

Press the **Tab** key again, and the focus transfers to the next component in container 1.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/JCJ-yhfISwWGBqMe7BnXcA/en-us_image_0000002800270922.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCF37C33488CCDBB37D7118917AFEA0BF00B568D2F174275F69C3E18E72AF31D)

Continue pressing the **Tab** key, and the focus transfers to the component configured with **focusScopePriority** in container 2.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/_e84IKtjTWeUWkkQbdSuAQ/en-us_image_0000002800110984.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3BD05695C69A562FD4850160D33302CCFC0768DAC78E6623573AED2093827B8)

Continue pressing the **Tab** key, and the focus transfers to the component named **Group1** in container 1.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/RXptDBWdQvGNGfuEhpa_Tw/en-us_image_0000002828550875.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B3D1708FAD375AEDEF7358E893E4AB099EEBF904A782EE6FE4280343FBCD23C)

#### Example 5: Setting Tab Focus Stay

This example implements Tab key focus stay on a component by configuring [tabStop](#tabstop14).

```
import { ColorMetrics, LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct TabStop {
  build() {
    Column({ space: 20 }) {
      Column({ space: 20 }) {
        Column({ space: 20 }) {
          Row({ space: 5 }) {
            Button('button 1')
              .width(200).height(70).fontColor(Color.White)
              .focusBox({
                margin: LengthMetrics.px(20),
                strokeColor: ColorMetrics.rgba(23, 169, 141),
                strokeWidth: LengthMetrics.px(10)
              })
          }

          Row({ space: 5 }) {
            Button('button 2')
              .width(200).height(70).fontColor(Color.White)
              .focusBox({
                margin: LengthMetrics.px(20),
                strokeColor: ColorMetrics.rgba(23, 169, 141),
                strokeWidth: LengthMetrics.px(10)
              })
          }
        }.width('80%').margin({ top: 30 }).borderColor(Color.Black)
      }.width('95%').margin({ top: 60 }).borderColor(Color.Black)

      Column({ space: 20 }) {
        Column({ space: 20 }) {
          Row({ space: 5 }) {
            Button('button 3')
              .width(200)
              .height('70%')
              .fontColor(Color.White)
              .focusBox({
                margin: LengthMetrics.px(20),
                strokeColor: ColorMetrics.rgba(23, 169, 141),
                strokeWidth: LengthMetrics.px(10)
              })
              .margin({ top: 15 })
          }
        }
        .width('80%')
        .height(120)
        .borderColor(Color.Black)
        .margin({ top: 10 })
        .tabStop(true)
        .focusBox({
          margin: LengthMetrics.px(20),
          strokeColor: ColorMetrics.rgba(23, 169, 141),
          strokeWidth: LengthMetrics.px(10)
        })
        .borderWidth(1)
      }.width('95%').margin({ top: 50 }).borderColor(Color.Black)
    }
  }
}
```

Diagrams:

Press the **Tab** key twice consecutively, and the focus transfers to **button2**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/67UTGxYuQ-qVKSFEVdOhEQ/en-us_image_0000002828670807.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=751A7F80843FDC41ACE29257220945FCD41CC4B0FE979E24091AF790EE2126B3)

Then press the **Tab** key, and the focus transfers to the component configured with **tabStop**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/bZFQzqATQNSEKmWV-LhEtQ/en-us_image_0000002800270924.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=569B542FF1AD5FA404F9B95440D1E2A7185FE5E41D2CAA57792F064F69BF69E2)

Pressing **Enter** moves the focus to **button3**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/r6jao2AYT_-DhYV9VTJAhQ/en-us_image_0000002800110986.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DAB322E19BDD0B099A055B5E009C2EF5F0F6070C3CC81CAAA88F25E7BE1B177)

Pressing **ESC** again moves the focus to the component configured with **tabStop**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/K-hB8yAYTwq9rGpCHxiIHA/en-us_image_0000002800270924.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=88470E6F8824563532BCCB0EF7BA8290DBB95956C41AE0B63AFE097EC7A8B8EB)

Press the **Tab** key again, and the focus cycles back to button1.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/G3w5sLZ8S4CtJRcxRj1qXA/en-us_image_0000002828550877.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=736A86ADA01E52D65DC14C0155DA5E94BAD3E6974181BD779D8BD01971C2E353)

#### Example 6: Setting Custom Focus Movement

This example demonstrates how to implement custom focus movement logic using the [nextFocus](#nextfocus18) API, available since API version 18.

If [nextFocus](#nextfocus18) is not configured, the default focus navigation order when pressing the Tab key is: M->A->B->C. After [nextFocus](#nextfocus18) is configured, the focus navigation order changes to: M->D->F->B.

```
class MyButtonModifier implements AttributeModifier<ButtonAttribute> {
  applyNormalAttribute(instance: ButtonAttribute): void {
    instance.id('M');
    instance.nextFocus({ forward: 'D', up: 'C', down: 'D' });
  }
}

@Entry
@Component
struct Index {
  @State modifier: MyButtonModifier = new MyButtonModifier();
  @State idList: string[] = ['A', 'B', 'C', 'D', 'E', 'F'];

  build() {
    Column({ space: 10 }) {
      Row({ space: 10 }) {
        Button('id: M')
          .attributeModifier(this.modifier)
        Button('id: ' + this.idList[0])
          .id(this.idList[0])
          .nextFocus({
            forward: 'C',
            backward: 'M',
            up: 'E',
            right: 'F',
            down: 'B',
            left: 'D'
          });
        Button('id: ' + this.idList[1])
          .id(this.idList[1])
      }

      Column({ space: 10 }) {
        Button('id: ' + this.idList[2])
          .id(this.idList[2]);
        Button('id: ' + this.idList[3])
          .id(this.idList[3])
          .nextFocus({ forward: 'F' });
      }

      Row({ space: 10 }) {
        Button('id: ' + this.idList[4])
          .id(this.idList[4]);
        Button('id: ' + this.idList[5])
          .id(this.idList[5])
          .nextFocus({ forward: 'B' });
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/GpKHOhuQQTKCUYHcPPg8bw/en-us_image_0000002828670809.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=68071290F6F551A33A806E3EDB158BCC9A49B1130FC064EB665F6D4DF839E55C)
