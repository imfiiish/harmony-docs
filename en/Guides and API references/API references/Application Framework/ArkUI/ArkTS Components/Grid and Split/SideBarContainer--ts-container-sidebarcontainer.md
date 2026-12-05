---
title: "SideBarContainer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer
fileName: ts-container-sidebarcontainer
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Grid and Split"
updated: "2026-12-02 11:57:12"
---
# SideBarContainer

Provides a container that allows the sidebar to be shown and hidden. The sidebar and content area are defined by child components, with the first child component representing the sidebar and the second representing the content area. It supports sidebar navigation layout scenarios, where the sidebar can be shown or hidden through a control button or gesture, improving app navigation efficiency.

The APIs of this module are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

Supported

- Allowed child component types: built-in and custom components, excluding rendering control types (if/else, ForEach, and LazyForEach).
- This component must contain two child components.
- If there are three or more child components, only the first and second child components are displayed. If there is only one child component, the sidebar is displayed, and the content area is blank.
- The focus navigation is performed in the content area and then in the sidebar of the SideBarContainer component.

#### APIs

SideBarContainer( type?: SideBarContainerType )

Creates a sidebar container.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | [SideBarContainerType](#sidebarcontainertype) | No | Display type of the sidebar. Default value: **SideBarContainerType.Embed** |

#### SideBarContainerType

Enumerates the sidebar types of the container.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Embed | 0 | The sidebar is embedded within the component and displayed side by side with the content area. This mode applies to scenarios where the sidebar and content area need to be displayed simultaneously. When the overall container size remains unchanged, displaying the sidebar shrinks the content area, and hiding the sidebar enlarges the content area. When the component size is less than [minContentWidth](#mincontentwidth10) + [minSideBarWidth](#minsidebarwidth) and **showSideBar** is not set, the sidebar is automatically hidden. When the **showSideBar** attribute is set, the value set by the **showSideBar** attribute prevails. When **minSideBarWidth** or **minContentWidth** is not set, the default value of the corresponding API is used for calculation. After the component is auto-hidden, if the sidebar is invoked by clicking the control button, the sidebar floats over the content area. **Atomic service API:** This API can be used in atomic services since API version 11. |
| Overlay | 1 | The sidebar floats over the content area and does not affect the size of the content area. This mode applies to scenarios where the sidebar needs to be displayed temporarily. When the component size is less than **minContentWidth**, the content area is displayed in a truncated manner. **Atomic service API:** This API can be used in atomic services since API version 11. |
| AUTO10+ | 2 | When the component size is greater than or equal to **minSideBarWidth** + **minContentWidth**, the Embed mode is adopted for display. When the component size is less than **minSideBarWidth** + **minContentWidth**, the Overlay mode is adopted for display. This mode applies to scenarios that require responsive layout or multi-device adaptation. When **minSideBarWidth** or **minContentWidth** is not set, the default value of the unset API is used for calculation. If the calculated value is less than 600 vp, 600 vp is used as the boundary value for mode switching. **Atomic service API:** This API can be used in atomic services since API version 11. **Model restriction:** This API can only be used in the stage model. |
| DISPLACE | 3 | The sidebar and the content area are displayed in parallel, and the overflow part of the content area is moved outside the component. When the sidebar is expanded, the content area is displayed with a gray overlay (color: #33000000) and events are disabled. You can tap the content area to collapse the sidebar. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

#### showSideBar

showSideBar(value: boolean)

Sets whether to display the sidebar. Setting this attribute triggers the show/hide animation of the sidebar.

When the showSideBar attribute is not set, the sidebar is displayed automatically based on the component size: when the size is less than **minSideBarWidth** + **minContentWidth**, the sidebar is not displayed by default; when the size is greater than or equal to minSideBarWidth + minContentWidth, the sidebar is displayed by default.

Since API version 10, this attribute supports two-way binding through [$$](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-two-way-sync).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether to display the sidebar. **true**: The sidebar is displayed. **false**: The sidebar is not displayed. Default value: **true** |

#### controlButton

controlButton(value: ButtonStyle)

Sets the attributes of the sidebar control button. The control button is used to switch the sidebar between the shown and hidden states.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ButtonStyle](#buttonstyle) | Yes | Attributes of the sidebar control button, used to configure the position, size, and icon of the control button. |

#### showControlButton

showControlButton(value: boolean)

Sets whether to show the control button. The control button is used to control the switch of the **showSideBar** attribute. Clicking it can display or hide the sidebar.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether to display the sidebar control button. **true**: The sidebar control button is displayed. **false**: The sidebar control button is not displayed. Default value: **true** |

The sidebar display or hiding animation is triggered when the sidebar is displayed or hidden by clicking the sidebar control button.

#### sideBarWidth

sideBarWidth(value: number)

Sets the width of the sidebar. If a value less than 0 is set, the default value is used. The value is subject to the **minSideBarWidth** and **maxSideBarWidth** constraints. If it is not within the valid range, the closest boundary value is used.

Since API version 18, this attribute supports two-way binding through [!!](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-binding).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Width of the sidebar. Default value: **240vp** Unit: vp Value range: [0, +∞) If the value is abnormal, the default value is used. **NOTE** The default value is **200vp** for API versions earlier than 10, and **240vp** for API version 10 and later. |

#### sideBarWidth9+

sideBarWidth(value: Length)

Sets the width of the sidebar. If a value less than 0 is set, the default value is used. The value is subject to the **minSideBarWidth** and **maxSideBarWidth** constraints. If it is not within the valid range, the closest boundary value is used. Compared with [sideBarWidth](#sidebarwidth), the **value** parameter additionally supports percentage strings and other [pixel units](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units).

Since API version 18, this attribute supports two-way binding through [!!](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-binding).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | Yes | Width of the sidebar. Default value: **240vp** Unit: vp Value range: [0, +∞) If the value is abnormal, the default value is used. **Note:** The default value is **200vp** for API version 9, and **240vp** for API version 10 and later. |

#### minSideBarWidth

minSideBarWidth(value: number)

Sets the minimum width of the sidebar. If a value less than 0 is set, the default value is used. The value cannot exceed the width of the sidebar container. If the specified value exceeds the sidebar container width, the container width is used instead.

**minSideBarWidth**, whether it is specified or kept at the default value, takes precedence over **minWidth** of the sidebar child components.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Minimum width of the sidebar. Default value: **200vp** for API version 9 and earlier, and **240vp** for API version 10. Unit: vp Value range: [0, +∞) If the value is abnormal, the default value is used. |

#### minSideBarWidth9+

minSideBarWidth(value: Length)

Sets the minimum width of the sidebar. If a value less than 0 is set, the default value is used. The value cannot exceed the width of the sidebar container. If the specified value exceeds the sidebar container width, the container width is used instead. Compared to [minSideBarWidth](#minsidebarwidth), this API supports percentage strings and other [pixel units](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) for the **value** parameter.

**minSideBarWidth**, whether it is specified or kept at the default value, takes precedence over **minWidth** of the sidebar child components.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | Yes | Minimum width of the sidebar. Default value: **200vp** for API version 9 and earlier, and **240vp** for API version 10. Unit: vp Value range: [0, +∞) If the value is abnormal, the default value is used. |

#### maxSideBarWidth

maxSideBarWidth(value: number)

Sets the maximum width of the sidebar. If a value less than 0 is set, the default value is used. The value cannot exceed the width of the sidebar container. If the specified value exceeds the sidebar container width, the container width is used instead.

**maxSideBarWidth**, whether it is specified or kept at the default value, takes precedence over **maxWidth** of the sidebar child components.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Sets the maximum width of the sidebar. Default value: **280vp** Unit: vp Value range: [0, +∞) If the value is abnormal, the default value is used. The value cannot exceed the width of the sidebar container itself. If it does, the width of the sidebar container itself is used. |

#### maxSideBarWidth9+

maxSideBarWidth(value: Length)

Sets the maximum width of the sidebar. If a value less than 0 is set, the default value is used. The value cannot exceed the width of the sidebar container. If the specified value exceeds the sidebar container width, the container width is used instead. Compared with [maxSideBarWidth](#maxsidebarwidth), this API supports percentage strings and other [pixel units](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) for the **value** parameter.

**maxSideBarWidth**, whether it is specified or kept at the default value, takes precedence over **maxWidth** of the sidebar child components.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | Yes | Maximum width of the sidebar. Default value: **280vp** Unit: vp Value range: [0, +∞) If the value is abnormal, the default value is used. The value cannot exceed the width of the sidebar container itself. If it exceeds, the sidebar container itself is used. |

#### autoHide9+

autoHide(value: boolean)

Sets whether to automatically hide the sidebar when it is dragged to be smaller than the minimum width. The value is subject to the **minSideBarWidth** attribute method. If the **minSideBarWidth** attribute method is not set, the default value is used. After the sidebar is automatically hidden, the **showSideBar** attribute value is synchronously updated to **false**, and the **onChange** event is triggered.

Determines whether to automatically hide the sidebar during dragging. When the sidebar is dragged to be smaller than the minimum width, it must be dragged beyond the boundary by a certain distance (the specific distance is determined by the system implementation) to trigger automatic hiding, which provides a damping effect to avoid accidental operations.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether to automatically hide the sidebar when it is dragged to be smaller than the minimum width. **true**: The sidebar is automatically hidden. **false**: The sidebar is not automatically hidden. Default value: **true** |

#### sideBarPosition9+

sideBarPosition(value: SideBarPosition)

Sets the position of the sidebar.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [SideBarPosition](#sidebarposition9) | Yes | Position of the sidebar. Default value: **SideBarPosition.Start** |

#### divider10+

divider(value: DividerStyle | null)

Sets the divider style.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [DividerStyle](#dividerstyle10) \| null | Yes | Style of the divider. The default value is **DividerStyle**: display the divider. - **null** or **undefined**: the divider style keeps the default value and does not change. **NOTE** For API version 11 and earlier versions, null means the divider is not displayed. |

#### minContentWidth10+

minContentWidth(value: Dimension)

Sets the minimum content area width of the sidebar container.

If this attribute is set to a value less than 0, the default value **360vp** will be used. If this attribute is not set, the width of the content area can shrink to 0.

In Embed mode, when the component size is increased, only the content area is enlarged;

when the component size is decreased, the content area is shrunk until its width reaches the value defined by **minContentWidth**; if the component size is further decreased, while respecting the **minContentWidth** settings, the sidebar is shrunk

until its width reaches the value defined by **minSideBarWidth**; if the component size is further decreased, then:

- If autoHide is set to false, while retaining the minSideBarWidth and minContentWidth settings, the content area has its content clipped.
- If autoHide is set to true, the sidebar is hidden first, and then the content area is shrunk. After its width reaches the value defined by minContentWidth, the content area has its content clipped.

**minContentWidth** takes precedence over the [maxSideBarWidth](#maxsidebarwidth) and **sideBarWidth** attributes of the sidebar. If **minContentWidth** is not set, **minSideBarWidth** and **maxSideBarWidth** take precedence over its default value.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | Yes | Minimum width that the **SideBarContainer** component content area can display. Default value: **360vp** Value range: [0, +∞) When set to less than 0, the default value is used. |

#### showSideBarWithGesture

showSideBarWithGesture(value: boolean)

Sets whether the sidebar can be displayed or hidden by swiping. If this API is not called, the sidebar cannot be displayed or hidden by swiping.

- The swipe gesture takes effect on the sidebar and content area (excluding the divider). When the swiping distance reaches 100 vp, the sidebar is displayed or hidden. The maximum swiping distance is equal to the width of the sidebar.
- When the sidebar is on the left of the container:
  - You can swipe right to expand the sidebar when it is hidden.
  - You can swipe left to close the sidebar when it is displayed.
- When the sidebar is on the right of the container:
  - You can swipe left to expand the sidebar when it is hidden.
  - You can swipe right to close the sidebar when it is displayed.

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether to support showing or hiding the sidebar through gesture swiping. **true**: gesture swiping is supported. **false**: gesture swiping is not supported. Default value: false |

#### ButtonStyle

Describes the style of the sidebar control button.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| left | number | No | Yes | Distance between the sidebar control button and the left edge of the container. Default value: **16vp** Unit: vp Value range: [0, +∞) If the value is abnormal, the default value is used. |
| top | number | No | Yes | Spacing between the sidebar control button and the top of the container. Default value: **48vp** Unit: vp Value range: [0, +∞). If the value is abnormal, the default value is used. |
| width | number | No | Yes | Width of the sidebar control button. Default value: API version 9 and earlier versions: **32vp** API version 10 and later versions: **24vp** Unit: vp Value range: [0, +∞). If the value is abnormal, the default value is used. |
| height | number | No | Yes | Height of the sidebar control button. Default value: API version 9 and earlier versions: **32vp** API version 10 and later versions: **24vp** Unit: vp Value range: [0, +∞). If the value is abnormal, the default value is used. |
| icons | [ButtonIconOptions18+](#buttoniconoptions18) | No | Yes | Icons of the sidebar control button. If the resource fails to be obtained or this attribute is not set, the default icon is used. |

#### ButtonIconOptions18+

Describes the icons of the sidebar control button.

To standardize anonymous object definitions, the element definitions here have been revised in API version 18. While historical version information is preserved for anonymous objects, there may be cases where the outer element's @since version number is higher than inner elements'. This does not affect interface usability.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| shown8+ | string \| [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | No | Icon of the control button when the sidebar is displayed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| hidden8+ | string \| [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | No | Icon of the control button when the sidebar is hidden. **Atomic service API**: This API can be used in atomic services since API version 11. |
| switching8+ | string \| [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Icon of the control button when the sidebar is switching between the shown and hidden states. **Atomic service API**: This API can be used in atomic services since API version 11. |

#### SideBarPosition9+

Enumerates the positions of the sidebar.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Start | 0 | The sidebar is on the left side of the container. |
| End | 1 | The sidebar is on the right side of the container. |

#### DividerStyle10+

Sets the divider style.

When [width](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#width) and [height](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#height) are set for the sidebar child component, neither takes effect.

When [width](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#width) and [height](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#height) are set for the sidebar content area, neither takes effect. By default, the content area occupies the remaining space of the SideBarContainer.

When the [showSideBar](#showsidebar) attribute is not set, the sidebar is displayed automatically based on the component size:

- Smaller than [minSideBarWidth](#minsidebarwidth) + [minContentWidth](#mincontentwidth10): the sidebar is not displayed by default.
- Greater than or equal to **minSideBarWidth** + **minContentWidth**: the sidebar is displayed by default.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| strokeWidth | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | No | Width of the divider. Default value: **1vp** Unit: vp Value range: [0, +∞) The default value is used when an abnormal value is set. **NOTE** The width of the divider does not support percentage settings. It has a lower priority than the [common attribute height](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#height). If the width exceeds the size set by the common attribute, it is clipped according to the common attribute. On some devices, the divider may not be displayed due to 1-pixel rounding in hardware. 2 px is recommended. |
| color | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Color of the divider. Default value: **#000000**, 3%, black. |
| startMargin | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Distance between the divider and the top of the sidebar. Default value: **0** Unit: vp Value range: [0, +∞). If the value is abnormal, the default value is used. |
| endMargin | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Distance between the divider and the bottom of the sidebar. Default value: **0** Unit: vp Value range: [0, +∞). If the value is abnormal, the default value is used. |

#### Events

In addition to the [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events), the following events are supported.

#### onChange

onChange(callback: (value: boolean) => void)

Triggered when the status of the sidebar switches between shown and hidden.

This event is triggered when any of the following conditions is met:

1. The value of the showSideBar attribute changes.
2. The adaptation of the showSideBar attribute changes.
3. autoHide is triggered upon divider dragging.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | **true**: The sidebar is shown. **false**: The sidebar is hidden. |

#### Example

This example demonstrates how to use the **SideBarContainer** component and implement the page layout.

```
// xxx.ets
@Entry
@Component
struct SideBarContainerExample {
  // $r('app.media.icon') needs to be replaced with the image resource file required by the developer.
  normalIcon: Resource = $r('app.media.icon');
  selectedIcon: Resource = $r('app.media.icon');
  @State menuItems: number[] = [1, 2, 3];
  @State selectedItemId: number = 1;

  build() {
    SideBarContainer(SideBarContainerType.Embed) {
      Column() {
        ForEach(this.menuItems, (item: number) => {
          Column({ space: 5 }) {
            Image(this.selectedItemId === item ? this.selectedIcon : this.normalIcon).width(64).height(64)
            Text('Index0' + item)
              .fontSize(25)
              .fontColor(this.selectedItemId === item ? '#0A59F7' : '#999')
              .fontFamily('source-sans-pro,cursive,sans-serif')
          }
          .onClick(() => {
            this.selectedItemId = item;
          })
        }, (item: number) => item.toString())
      }.width('100%')
      .justifyContent(FlexAlign.SpaceEvenly)
      .backgroundColor('#19000000')

      Column() {
        Text('SideBarContainer content text1').fontSize(25)
        Text('SideBarContainer content text2').fontSize(25)
      }
      .margin({ top: 50, left: 20, right: 30 })
    }
    .controlButton({
      icons: {
        // Replace $r('app.media.drawer') with the image resource file you use.
        hidden: $r('app.media.drawer'),
        shown: $r('app.media.drawer'),
        switching: $r('app.media.drawer')
      }
    })
    .sideBarWidth(150)
    .minSideBarWidth(50)
    .maxSideBarWidth(300)
    .minContentWidth(0)
    .onChange((value: boolean) => {
      console.info('status:' + value);
    })
    .divider({ strokeWidth: '1vp', color: Color.Gray, startMargin: '4vp', endMargin: '4vp' })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/kRz2j1qHSBa2ld9IyXq2cQ/en-us_image_0000002800111058.png?HW-CC-KV=V1&HW-CC-Date=20261205T130526Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F825B7DA467E84FCD404A7AF745A22C7ACCDF0D112F4CBA45DEB0130DC398A5)
