---
title: "FolderStack"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-folderstack
fileName: ts-container-folderstack
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > System Preset UI Component Library"
updated: "2026-12-02 11:58:31"
---
# FolderStack

**FolderStack** is inherited from the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) (stack layout) control and adds the[Semi-Folded State of Foldable Screens](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-folded-hover) capability. By setting child component IDs in the upperItems array of the [FolderStackOptions](#folderstackoptions18) configuration item, the corresponding child components automatically avoid the foldable screen crease area and are moved to the upper half-screen. **FolderStack** is suitable for hover status scenarios on dual-foldable devices, such as video playback and video conferencing applications, implementing a layout in which the video is automatically moved to the upper half-screen and the control panel is retained in the lower half-screen. This component resolves the adaptation issues of dual-foldable devices, improving user experience and simplifying the layout adaptation work for developers.

- This component is supported since API version 11. Newly added APIs in later versions are marked with a superscript to indicate their starting version.
- The APIs of this module can only be used in the stage model.
- The hover status capability of this component is designed for and takes effect only on dual-fold devices. The fold status of the device can be determined through [FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#foldstatus11).
- When the parent component of this component is an [if/else: conditional rendering](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-ifelse) node, the foldable screen hover capability becomes invalid.

#### Child Components

Multiple child components are supported.

#### APIs

FolderStack(options?: FolderStackOptions)

Defines a foldable screen hover layout container that extends [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack). It implements the foldable screen hover capability through the **upperItems** configuration. When the device is in hover status, the specified child components automatically move to the upper screen, while other components are stacked on the lower screen.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FolderStackOptions](#folderstackoptions18) | No | Configuration options of **FolderStack**, used to set the child components that need to be moved to the upper half screen in hover status. When the foldable screen hover capability is needed, specify child component IDs through the **upperItems** array. If not passed, **FolderStack** is used as a regular **Stack** component without the hover capability enabled, and **upperItems** defaults to an empty array. |

#### FolderStackOptions18+

Defines a configuration object for the **FolderStack** hover status, which describes the information about child components that need to be moved to the upper screen in hover status.

To standardize anonymous object definitions, the element definitions here have been revised in API version 18. While historical version information is preserved for anonymous objects, there may be cases where the outer element's @since version number is higher than inner elements'. This does not affect interface usability.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| upperItems11+ | Array<string> | No | Yes | Array of IDs of child components that will be moved to the upper half-screen in hover status. Default value: **[]** When hover is triggered, the child components in the **upperItems** array automatically avoid the foldable screen crease area and move to the upper half-screen, while other components are stacked in the lower half-screen area. **Atomic service API:** This API can be used in atomic services since API version 12. |

#### Attributes

Setting the **offset** and **margin** attributes may cause the upper and lower screens to obscure the fold crease area. This is not recommended.

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

#### alignContent

alignContent(value: Alignment)

Sets the alignment of child components in the container. After this attribute is set, child components are arranged in the container according to the specified alignment. When both this attribute and [align](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#align) are set, whichever is set last takes effect.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Alignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#alignment) | Yes | Alignment of the child component in the container. The value can be **TopStart**, **Top**, **TopEnd**, **Start**, **Center**, **End**, **BottomStart**, **Bottom**, or **BottomEnd**. Default value: **Alignment.Center** If an illegal value is set, the default value is used. |

#### enableAnimation

enableAnimation(value: boolean)

Sets whether to use the default animation effect. After this attribute is set, the default hover animation effect of **FolderStack** is enabled or disabled.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether to use the default animation effect. Default value: **true**, which means the default animation effect is used; **false** means the default animation effect is not used. If an illegal value is set, the default value is used. |

#### autoHalfFold

autoHalfFold(value: boolean)

Sets whether to enable auto-rotation for the **FolderStack** component in half-fold status. When the system auto-rotate switch is turned off, this attribute controls whether **FolderStack** performs auto-rotation in half-fold status.

Typical usage: When the user has turned off the auto-rotate function in system settings, the app layout orientation can still be automatically adjusted based on the fold status when the foldable device is in half-fold status.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether to enable auto rotation. Default value: **true**. When set to **true**, **FolderStack** automatically rotates during layout in the half-fold status (see [FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#foldstatus11)). When set to **false**, FolderStack does not automatically rotate in the half-fold status. This attribute takes effect only when system auto rotation is disabled. When system auto rotation is enabled, this attribute does not take effect, and **FolderStack** follows the system rotation behavior. This parameter takes effect only on dual-fold devices. When the parent component of **FolderStack** is an if/else conditional rendering node, this parameter becomes invalid. Illegal value: processed as the default value. |

#### Events

In addition to the [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events), the following events are supported.

#### onFolderStateChange

onFolderStateChange(callback: OnFoldStatusChangeCallback)

Triggered when the fold status of the current device changes (this callback takes effect only in landscape mode).

Typical usage scenario: Adjust the application layout based on the fold status, for example, displaying a two-column layout in the expanded status and adjusting the content distribution of the upper and lower half-screens in the half-fold status.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [OnFoldStatusChangeCallback](#onfoldstatuschangecallback18) | Yes | Callback invoked when the fold state of the device changes. |

#### onHoverStatusChange12+

onHoverStatusChange(handler: OnHoverStatusChangeCallback)

Triggered when the hover status of the current device changes.

Typical usage: Adjust the app layout and interaction logic based on the hover status, for example, optimizing the content display on the upper and lower screens in hover mode.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [OnHoverStatusChangeCallback](#onhoverstatuschangecallback18) | Yes | Callback invoked when the hover state of the device changes. |

#### OnHoverStatusChangeCallback18+

type OnHoverStatusChangeCallback = (param: HoverEventParam) => void

Defines the current allback invoked when the hover state of the device changes.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| param | [HoverEventParam](#hovereventparam12) | Yes | Parameters related to the hover state of the device, including the fold state, hover state, application orientation, and window mode enumeration of the device. |

#### OnFoldStatusChangeCallback18+

type OnFoldStatusChangeCallback = (event: OnFoldStatusChangeInfo) => void

Triggered when the fold status changes. This callback takes effect only in landscape mode.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [OnFoldStatusChangeInfo](#onfoldstatuschangeinfo18) | Yes | Message when the fold status changes. It takes effect only in landscape mode. |

#### OnFoldStatusChangeInfo18+

Defines the message when the fold status changes, which takes effect only in landscape mode.

To standardize anonymous object definitions, the element definitions here have been revised in API version 18. While historical version information is preserved for anonymous objects, there may be cases where the outer element's @since version number is higher than inner elements'. This does not affect interface usability.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| foldStatus11+ | [FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#foldstatus11) | No | No | Fold status of the current device. **Atomic service API:** This API can be used in atomic services since API version 12. |

#### HoverEventParam12+

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| foldStatus | [FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#foldstatus11) | No | No | Current fold state of the device. |
| isHoverMode | boolean | No | No | Whether hover mode is enabled. **true**: Hover mode is enabled. **false**: Hover mode is disabled. |
| appRotation | [AppRotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#approtation12) | No | No | Rotation angle of the current app orientation. |
| windowStatusType | [WindowStatusType](#windowstatustype12) | No | No | Window mode. |

#### WindowStatusType12+

type WindowStatusType = import('../api/@ohos.window').default.WindowStatusType

Enumerates the window modes.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Device behavior differences**: On wearables, calling this API results in a runtime exception indicating that the API is undefined. On other devices, the API works correctly.

| Type | Description |
| --- | --- |
| import('../api/@ohos.window').default.[WindowStatusType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#windowstatustype11) | Window mode. |

#### Examples

#### Example 1: Implementing the Foldable Device Hover Capability with FolderStack

This example implements the foldable device hover capability.

```
@Entry
@Component
struct Index {
  build() {
    Column() {
      // Set upperItems to IDs of the child components to be moved to the upper half screen in the hover state. Other components are stacked in the lower half screen.
      FolderStack({ upperItems: ['upperitemsId'] }) {
        // This column is automatically moved up to the upper half screen.
        Column() {
          Text('video zone').height('100%').width('100%').textAlign(TextAlign.Center).fontSize(25)
        }.backgroundColor('rgb(0, 74, 175)').width('100%').height('100%').id('upperitemsId')

        // The following two columns are stacked in the lower half screen.
        Column() {
          Text('video title')
            .width('100%')
            .height(50)
            .textAlign(TextAlign.Center)
            .backgroundColor('rgb(213, 213, 213)')
            .fontSize(25)
        }.width('100%').height('100%').justifyContent(FlexAlign.Start)

        Column() {
          Text('video bar ')
            .width('100%')
            .height(50)
            .textAlign(TextAlign.Center)
            .backgroundColor('rgb(213, 213, 213)')
            .fontSize(25)
        }.width('100%').height('100%').justifyContent(FlexAlign.End)
      }
      .backgroundColor('rgb(39, 135, 217)')
      // Set whether to enable animation.
      .enableAnimation(true)
      // Set whether to enable auto-rotate.
      .autoHalfFold(true)
      // Called when the folding status changes.
      .onFolderStateChange((msg) => {
        if (msg.foldStatus === FoldStatus.FOLD_STATUS_EXPANDED) {
          console.info('The device is currently in the expanded state')
        } else if (msg.foldStatus === FoldStatus.FOLD_STATUS_HALF_FOLDED) {
          console.info('The device is currently in the half folded state')
        } else {
          // ...
        }
      })
      // The hoverStatusChange callback is invoked when the hover status changes.
      .onHoverStatusChange((msg) => {
        console.info('this foldStatus:' + msg.foldStatus);
        console.info('this isHoverMode:' + msg.isHoverMode);
        console.info('this appRotation:' + msg.appRotation);
        console.info('this windowStatusType:' + msg.windowStatusType);
      })
      // If the folderStack component does not occupy the full screen, it is used as a common stack.
      .alignContent(Alignment.Bottom)
      .height('100%')
      .width('100%')

    }
    .height('100%')
    .width('100%')
    .borderWidth(1)
    .borderColor('rgb(213, 213, 213)')
    .backgroundColor('rgb(0, 74, 175)')
    .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.BOTTOM])
  }
}
```

**Figure 1** Expanded state in landscape mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/8i0eTrzSQlGJBUsohoitvg/en-us_image_0000002800111570.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=0786791F64E296ECD48E2877DE6462E386D04A4D5FE394B11B057369A186F4C8)

**Figure 2** Half-fold state in landscape mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/oeBCy6BWRbOy0GpFN6LC6g/en-us_image_0000002828551459.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=61D91C9596C267A3A2A36DE484671399E2FB3A021022C965CF1AA48C253E7587)

#### Example 2: Dynamically Setting Attributes and Methods of the FolderStack Component Using attributeModifier

This example demonstrates how to dynamically set the **onFolderStateChange** and **onHoverStatusChange** methods of the **FolderStack** component using **attributeModifier**.

```
// xxx.ets
class MyFolderStackModifier implements AttributeModifier<FolderStackAttribute> {
  applyNormalAttribute(instance: FolderStackAttribute): void {
    // Called when the folding status changes.
    instance.onFolderStateChange((msg) => {
      if (msg.foldStatus === FoldStatus.FOLD_STATUS_EXPANDED) {
        console.info('The device is currently in the expanded state')
      } else if (msg.foldStatus === FoldStatus.FOLD_STATUS_HALF_FOLDED) {
        console.info('The device is currently in the half folded state')
      } else if (msg.foldStatus === FoldStatus.FOLD_STATUS_FOLDED) {
        console.info('The device is currently in the folded state')
      } else {
        // ...
      }
    })
    // The hoverStatusChange callback is invoked when the hover status changes.
    instance.onHoverStatusChange((msg) => {
      console.info('this foldStatus:' + msg.foldStatus);
      console.info('this isHoverMode:' + msg.isHoverMode);
      console.info('this appRotation:' + msg.appRotation);
      console.info('this windowStatusType:' + msg.windowStatusType);
    })
  }
}

@Entry
@Component
struct attributeDemo {
  @State modifier: MyFolderStackModifier = new MyFolderStackModifier()

  build() {
    Column() {
      // Set upperItems to IDs of the child components to be moved to the upper half screen in the hover state. Other components are stacked in the lower half screen.
      FolderStack({ upperItems: ['upperitemsId'] }) {
        // This column is automatically moved up to the upper half screen.
        Column() {
          Text('video zone').height('100%').width('100%').textAlign(TextAlign.Center).fontSize(25)
        }.backgroundColor('rgb(0, 74, 175)').width('100%').height('100%').id('upperitemsId')

        // The following two columns are stacked in the lower half screen.
        Column() {
          Text('video title')
            .width('100%')
            .height(50)
            .textAlign(TextAlign.Center)
            .backgroundColor('rgb(213, 213, 213)')
            .fontSize(25)
        }.width('100%').height('100%').justifyContent(FlexAlign.Start)

        Column() {
          Text('video bar ')
            .width('100%')
            .height(50)
            .textAlign(TextAlign.Center)
            .backgroundColor('rgb(213, 213, 213)')
            .fontSize(25)
        }.width('100%').height('100%').justifyContent(FlexAlign.End)
      }
      .backgroundColor('rgb(39, 135, 217)')
      // Set whether to enable animation.
      .enableAnimation(true)
      // Set whether to enable auto-rotate.
      .autoHalfFold(true)
      .attributeModifier(this.modifier)
      // If the <folderStack> component does not occupy the full screen, it is used as a common stack.
      .alignContent(Alignment.Bottom)
      .height('100%')
      .width('100%')
    }
    .height('100%')
    .width('100%')
    .borderWidth(1)
    .borderColor('rgb(213, 213, 213)')
    .backgroundColor('rgb(0, 74, 175)')
    .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.BOTTOM])
  }
}
```

**Figure 1** Expanded state in landscape mode

Expected log:

The device is currently in the expanded state

this foldStatus:1

this isHoverMode:0

this appRotation:3

this windowStatusType:1

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/PDTE7sNwTUSpeATN-F4zKw/en-us_image_0000002828671393.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E908BC324C79DD83731256522758023F3442B8CE2BA08A9ADBD8EFF8D326756)

**Figure 2** Half-fold state in landscape mode

Expected log:

The device is currently in the half folded state

this foldStatus:3

this isHoverMode:1

this appRotation:3

this windowStatusType:1

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/gZmm7QpFST6jvWCM6ZY1og/en-us_image_0000002800271504.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=237CDDDBC8117BF55990AF601877DA1D8283200A07CE1CEEA4DF86313624E72E)
