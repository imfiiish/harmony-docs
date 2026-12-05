---
title: "@ohos.arkui.componentSnapshot (Component Snapshot)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentsnapshot
fileName: js-apis-arkui-componentsnapshot
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:56:23"
---
# @ohos.arkui.componentSnapshot (Component Snapshot)

The **componentSnapshot** module provides APIs for obtaining component snapshots, including snapshots of components that have been loaded and snapshots of components that have not been loaded yet. Snapshots are strictly limited to the component's layout bounds. Content drawn outside the area of the owning component or the parent component is not visible in the snapshots. In addition, sibling components stacked in the component's area are not displayed in the snapshot.

Transformation attributes such as scaling, translation, and rotation only apply to the child components of the target component. Applying these transformation attributes directly to the target component itself has no effect; the snapshot will still display the component as it appears before any transformations are applied.

For typical use cases (for example, long screenshots) and best practices of component snapshots, see [Using Component Snapshot (ComponentSnapshot)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-uicontext-component-snapshot).

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.
- In scenarios where [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) is used to, for example, display video or camera streams, obtain images through [createPixelMapFromSurface](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-f#imagecreatepixelmapfromsurface11), instead of through an API in this module.
- If the content of a component does not fill the entire area allocated for it, any remaining space in the snapshot will be rendered as transparent pixels. In addition, if the component uses [image effects](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect) or other effect-related attributes, the resulting snapshot may not be as expected. To address these potential issues, check whether the component's transparent content area needs to be filled, or use the window screenshot API [snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#snapshot9) instead.
- You can preview how this component looks on a real device, but not in DevEco Studio Previewer.

#### Modules to Import

```
import { componentSnapshot } from '@kit.ArkUI';
```

#### componentSnapshot.get(deprecated)

get(id: string, callback: AsyncCallback<image.PixelMap>, options?: SnapshotOptions): void

Obtains the snapshot of a component that has been loaded based on the provided [component ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id). This API uses an asynchronous callback to return the result.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [get](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot#get12) instead. Before calling this API, you need to obtain the [ComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot) object using the [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 12, you can use the [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [ComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot) object associated with the current UI context.
- The snapshot captures content rendered in the last frame. If this API is called when the component triggers an update, the re-rendered content will not be included in the obtained snapshot.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | [ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id) of the target component. |
| callback | [AsyncCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#asynccallback)<image.[PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Yes | Callback used to return the result. |
| options12+ | [SnapshotOptions](#snapshotoptions12) | No | Custom settings of the snapshot. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Invalid ID. |

Directly using **componentSnapshot** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). To avoid this, you are advised to use **getUIContext()** to obtain a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance, and use [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) to obtain **componentSnapshot** associated with the instance.

**Example**

```
import { componentSnapshot } from '@kit.ArkUI';
import { image } from '@kit.ImageKit';

@Entry
@Component
struct SnapshotExample {
  @State pixmap: image.PixelMap | undefined = undefined

  build() {
    Column() {
      Row() {
        Image(this.pixmap).width(200).height(200).border({ color: Color.Black, width: 2 }).margin(5)
        // Replace $r('app.media.img') with the image resource file you use.
        Image($r('app.media.img'))
          .autoResize(true)
          .width(200)
          .height(200)
          .margin(5)
          .id("root")
      }

      Button("click to generate UI snapshot")
        .onClick(() => {
          // You are advised to use this.getUIContext().getComponentSnapshot().get().
          componentSnapshot.get("root", (error: Error, pixmap: image.PixelMap) => {
            if (error) {
              console.error(`error:${JSON.stringify(error)}`)
              return;
            }
            this.pixmap = pixmap
          }, { scale: 2, waitUntilRenderFinished: true })
        }).margin(10)
    }
    .width('100%')
    .height('100%')
    .alignItems(HorizontalAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/6qhsXZUGQjWxfY7xo4P6cg/en-us_image_0000002828670649.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F7050D743F3C9AD7918F8F1F45550096603C462F089D36930DEA1BBE57E6B68)

#### componentSnapshot.get(deprecated)

get(id: string, options?: SnapshotOptions): Promise<image.PixelMap>

Obtains the snapshot of a component that has been loaded based on the provided [component ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id). This API uses a promise to return the result.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [get](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot#get12-1) instead. Before calling this API, you need to obtain the [ComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot) object using the [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 12, you can use the [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [ComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot) object associated with the current UI context.
- The snapshot captures content rendered in the last frame. If this API is called when the component triggers an update, the re-rendered content will not be included in the obtained snapshot.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | [ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id) of the target component. |
| options12+ | [SnapshotOptions](#snapshotoptions12) | No | Custom settings of the snapshot. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<image.[PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Promise used to return the result. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Invalid ID. |

Directly using **componentSnapshot** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). To avoid this, you are advised to use **getUIContext()** to obtain a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance, and use [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) to obtain **componentSnapshot** associated with the instance.

**Example**

```
import { componentSnapshot } from '@kit.ArkUI';
import { image } from '@kit.ImageKit';

@Entry
@Component
struct SnapshotExample {
  @State pixmap: image.PixelMap | undefined = undefined

  build() {
    Column() {
      Row() {
        Image(this.pixmap).width(200).height(200).border({ color: Color.Black, width: 2 }).margin(5)
        // Replace $r('app.media.img') with the image resource file you use.
        Image($r('app.media.img'))
          .autoResize(true)
          .width(200)
          .height(200)
          .margin(5)
          .id("root")
      }

      Button("click to generate UI snapshot")
        .onClick(() => {
          // You are advised to use this.getUIContext().getComponentSnapshot().get().
          componentSnapshot.get("root", { scale: 2, waitUntilRenderFinished: true })
            .then((pixmap: image.PixelMap) => {
              this.pixmap = pixmap
            }).catch((err: Error) => {
            console.error(`error:${err}`)
          })
        }).margin(10)
    }
    .width('100%')
    .height('100%')
    .alignItems(HorizontalAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/DMIeeu4cSa696eehkObJxg/en-us_image_0000002828670649.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=E539E736FDD60B770CC2B103DCB8BD6D61C445A5E88F9B3C0A1A7D0068F07F46)

#### componentSnapshot.createFromBuilder(deprecated)

createFromBuilder(builder: CustomBuilder, callback: AsyncCallback<image.PixelMap>, delay?: number, checkImageStatus?: boolean, options?: SnapshotOptions): void

Renders a custom component in the application background and outputs its snapshot. This API uses an asynchronous callback to return the result. The coordinates and size of the offscreen component's drawing area can be obtained through the callback.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [createFromBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot#createfrombuilder12) instead. Before calling this API, you need to obtain the [ComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot) object using the [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 12, you can use the [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [ComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot) object associated with the current UI context.
- To account for the time spent in awaiting component building and rendering, the callback of offscreen snapshots has a delay of less than 500 ms.
- Components in the builder do not support the setting of animation-related attributes, such as [transition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component).
- If a component is on a time-consuming task, for example, an [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) or [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web) component that is loading online images, its loading may be still in progress when this API is called. In this case, the output snapshot does not represent the component in the way it looks when the loading is successfully completed.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| builder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | Builder of the custom component. **Note:** The global builder is not supported. If the width and height of the root component of the builder are both 0, the snapshot operation fails and error code 100001 is thrown. |
| callback | [AsyncCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#asynccallback)<image.[PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Yes | Callback used to return the result. The coordinates and size of the offscreen component's drawing area can be obtained through the callback. |
| delay12+ | number | No | Delay time for triggering the snapshot command. When an image component is used in the layout, delay time must be specified so that the system can decode the image resource. The larger the resource, the longer the decoding takes. It is recommended to use PixelMap resources that do not require decoding whenever possible. When PixelMap resources are used or **syncLoad** is set to **true** for the **Image** component, **delay** can be set to **0** to forcibly capture snapshots without waiting. This delay time does not refer to the time from API call to return. Since the system needs to perform temporary off-screen construction of the passed-in builder, the return time is usually longer than this delay. **Note:** In the builder passed to the snapshot API, state variables should not be used to control the construction of child components. If they must be used, they should not change when the snapshot API is called, to avoid unexpected snapshot results. Default value: **300** Unit: ms Value range: [0, +∞). Values less than 0 are processed as the default value. |
| checkImageStatus12+ | boolean | No | Whether to verify the image decoding status before taking a snapshot. The value **true** indicates to check whether all **Image** components have been decoded. The value **false** indicates to skip verification. If the verification is not completed, snapshot capture will be canceled and an exception will be returned. Default value: **false** |
| options12+ | [SnapshotOptions](#snapshotoptions12) | No | Custom settings of the snapshot. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Snapshot Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-snapshot), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | The builder is not a valid build function. |
| 160001 | An image component in builder is not ready for taking a snapshot. The check for the ready state is required when the checkImageStatus option is enabled. Applicable versions: 12+ |

Directly using **componentSnapshot** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). To avoid this, you are advised to use **getUIContext()** to obtain a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance, and use [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) to obtain **componentSnapshot** associated with the instance.

**Example**

```
import { componentSnapshot } from '@kit.ArkUI';
import { image } from '@kit.ImageKit';

@Entry
@Component
struct OffscreenSnapshotExample {
  @State pixmap: image.PixelMap | undefined = undefined

  @Builder
  RandomBuilder() {
    Flex({ direction: FlexDirection.Column, justifyContent: FlexAlign.Center, alignItems: ItemAlign.Center }) {
      Text('Test menu item 1')
        .fontSize(20)
        .width(100)
        .height(50)
        .textAlign(TextAlign.Center)
      Divider().height(10)
      Text('Test menu item 2')
        .fontSize(20)
        .width(100)
        .height(50)
        .textAlign(TextAlign.Center)
    }
    .width(100)
    .id("builder")
  }

  build() {
    Column() {
      Button("click to generate offscreen UI snapshot")
        .onClick(() => {
          // You are advised to use this.getUIContext().getComponentSnapshot().createFromBuilder().
          componentSnapshot.createFromBuilder(() => {
            this.RandomBuilder()
          },
            (error: Error, pixmap: image.PixelMap) => {
              if (error) {
                console.error(`error:${JSON.stringify(error)}`)
                return;
              }
              this.pixmap = pixmap
              // Save the pixmap to a file.
              // ....
              // Obtain the component size and position.
              let info = this.getUIContext().getComponentUtils().getRectangleById("builder")
              console.info(info.size.width + ' ' + info.size.height + ' ' + info.localOffset.x + ' ' +
              info.localOffset.y + ' ' + info.windowOffset.x + ' ' + info.windowOffset.y)
            }, 320, true, { scale: 2, waitUntilRenderFinished: true })
        })
      Image(this.pixmap)
        .margin(10)
        .height(200)
        .width(200)
        .border({ color: Color.Black, width: 2 })
    }.width('100%').margin({ left: 10, top: 5, bottom: 5 }).height(300)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/Y7bApuKuTEGBNSpJt0BVWA/en-us_image_0000002800270764.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=912B17A8D4F9FC6602D27DE098FA36F1731FAA33E682C2D8494DFAEE61EF0795)

#### componentSnapshot.createFromBuilder(deprecated)

createFromBuilder(builder: CustomBuilder, delay?: number, checkImageStatus?: boolean, options?: SnapshotOptions): Promise<image.PixelMap>

Renders a custom component in the application background and outputs its snapshot. This API uses a promise to return the result. The coordinates and size of the offscreen component's drawing area can be obtained through the promise.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [createFromBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot#createfrombuilder12-1) instead. Before calling this API, you need to obtain the [ComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot) object using the [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 12, you can use the [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [ComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot) object associated with the current UI context.
- To account for the time spent in awaiting component building and rendering, the callback of offscreen snapshots has a delay of less than 500 ms.
- Components in the builder do not support the setting of animation-related attributes, such as [transition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component).
- If a component is on a time-consuming task, for example, an [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) or [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web) component that is loading online images, its loading may be still in progress when this API is called. In this case, the output snapshot does not represent the component in the way it looks when the loading is successfully completed.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| builder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | Builder of the custom component. **Note:** The global builder is not supported. If the width and height of the root component of the builder are both 0, the screenshot operation fails and error code 100001 is thrown. |
| delay12+ | number | No | Delay time for triggering the screenshot command. When an image component is used in the layout, delay time must be specified to allow the system to decode the image resource. The larger the resource, the longer the decoding takes. It is recommended to use PixelMap resources that do not require decoding whenever possible. When PixelMap resources are used or **syncLoad** of the **Image** component is set to **true**, **delay** can be set to **0** to forcibly capture snapshots without waiting. This delay time does not refer to the time from API call to return. Since the system needs to perform temporary off-screen building of the passed-in builder, the return time is usually longer than this delay. **Note:** In the builder passed to the screenshot API, state variables should not be used to control the construction of child components. If they must be used, they should not change when the screenshot API is called, to avoid unexpected screenshot results. Default value: **300** Unit: ms |
| checkImageStatus12+ | boolean | No | Whether to verify the image decoding status before taking a snapshot. The value **true** indicates to check whether all **Image** components have been decoded. The value **false** indicates to skip verification. If the verification is not completed, snapshot capture will be canceled and an exception will be returned. Default value: **false** |
| options12+ | [SnapshotOptions](#snapshotoptions12) | No | Custom settings of the snapshot. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<image.[PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Promise used to return the result. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Snapshot Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-snapshot), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | The builder is not a valid build function. |
| 160001 | An image component in builder is not ready for taking a snapshot. The check for the ready state is required when the checkImageStatus option is enabled. Applicable versions: 12+ |

Directly using **componentSnapshot** can lead to the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). To avoid this, you are advised to use **getUIContext()** to obtain a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance, and use [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) to obtain **componentSnapshot** associated with the instance.

**Example**

```
import { componentSnapshot } from '@kit.ArkUI'
import { image } from '@kit.ImageKit'

@Entry
@Component
struct OffscreenSnapshotExample {
  @State pixmap: image.PixelMap | undefined = undefined

  @Builder
  RandomBuilder() {
    Flex({ direction: FlexDirection.Column, justifyContent: FlexAlign.Center, alignItems: ItemAlign.Center }) {
      Text('Test menu item 1')
        .fontSize(20)
        .width(100)
        .height(50)
        .textAlign(TextAlign.Center)
      Divider().height(10)
      Text('Test menu item 2')
        .fontSize(20)
        .width(100)
        .height(50)
        .textAlign(TextAlign.Center)
    }
    .width(100)
    .id("builder")
  }

  build() {
    Column() {
      Button("click to generate offscreen UI snapshot")
        .onClick(() => {
          // You are advised to use this.getUIContext().getComponentSnapshot().createFromBuilder().
          componentSnapshot.createFromBuilder(() => {
            this.RandomBuilder()
          }, 320, true, { scale: 2, waitUntilRenderFinished: true })
            .then((pixmap: image.PixelMap) => {
              this.pixmap = pixmap
              // Save the pixmap to a file.
              // ....
              // Obtain the component size and position.
              let info = this.getUIContext().getComponentUtils().getRectangleById("builder")
              console.info(`${info.size.width} ${info.size.height} ${info.localOffset.x} ${
              info.localOffset.y} ${info.windowOffset.x} ${info.windowOffset.y}`)
            }).catch((err: Error) => {
            console.error(`error:${err}`)
          })
        })
      Image(this.pixmap)
        .margin(10)
        .height(200)
        .width(200)
        .border({ color: Color.Black, width: 2 })
    }.width('100%').margin({ left: 10, top: 5, bottom: 5 }).height(300)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/hTfSHHidRn-JW2wZuHrAhw/en-us_image_0000002800270764.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=98212F72829799B8EB8C905D13A14FAAA67E8B3DE16C038085321EAD520607C4)

#### componentSnapshot.getSync12+

getSync(id: string, options?: SnapshotOptions): image.PixelMap

Obtains the snapshot of a component that has been loaded based on the provided [component ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id). This API synchronously waits for the snapshot to complete and returns a [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) object.

The snapshot captures content rendered in the last frame. If this API is called when the component triggers an update, the re-rendered content will not be included in the obtained snapshot.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | [ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id) of the target component. |
| options | [SnapshotOptions](#snapshotoptions12) | No | Custom options related to the snapshot, which are passed when custom snapshot behavior is needed, for example, setting the scale ratio, waiting for rendering to complete, snapshot area, color space, or dynamic range. Default snapshot configuration is used when this parameter is not passed. |

**Return value**

| Type | Description |
| --- | --- |
| image.[PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | **PixelMap** object of the component snapshot, which represents the captured component image. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal), [Snapshot Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-snapshot), and [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Invalid ID. |
| 160002 | Timeout. |
| 160003 | Unsupported color space or dynamic range mode in snapshot options. Applicable versions: 23+ |

Directly using **componentSnapshot** may cause the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). To avoid this, you are advised to use **getUIContext()** to obtain a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance, and use [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) to obtain the **componentSnapshot** associated with the instance.

**Example**

```
import { componentSnapshot } from '@kit.ArkUI';
import { image } from '@kit.ImageKit';

@Entry
@Component
struct SnapshotExample {
  @State pixmap: image.PixelMap | undefined = undefined

  build() {
    Column() {
      Row() {
        Image(this.pixmap).width(200).height(200).border({ color: Color.Black, width: 2 }).margin(5)
        // Replace $r('app.media.img') with the image resource file you use.
        Image($r('app.media.img'))
          .autoResize(true)
          .width(200)
          .height(200)
          .margin(5)
          .id('root')
      }

      Button('click to generate UI snapshot')
        .onClick(() => {
          try {
            // You are advised to use this.getUIContext().getComponentSnapshot().getSync().
            let pixelmap = componentSnapshot.getSync('root', { scale: 2, waitUntilRenderFinished: true });
            this.pixmap = pixelmap;
          } catch (error) {
            console.error(`getSync error message:${error.message}`);
          }
        }).margin(10)
    }
    .width('100%')
    .height('100%')
    .alignItems(HorizontalAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/1EpNaETWQHyXOIZZHZN-ig/en-us_image_0000002828670649.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=D880E51BA8775FE0493A1511B13F00DBFF959D7E68A76400CC45985B07DEE253)

#### SnapshotSizeLimitation

Defines the size limit of a component screenshot.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| maxWidth | number | No | No | Maximum width for the component snapshot. Value range: [0, +∞). The abnormal value is **-1**, indicating a failure to query the component snapshot size limit. Unit: px |
| maxHeight | number | No | No | Maximum height for the component snapshot. Value range: [0, +∞). The abnormal value is **-1**, indicating a failure to query the component snapshot size limit. Unit: px |

#### SnapshotOptions12+

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| scale | number | No | Yes | Scale ratio for rendering a PixelMap on the graphics side during snapshot. If the ratio is too large, the snapshot may take longer or fail. Value range: [0, +∞). Values less than or equal to 0 are treated as the default value. Default value: **1** **NOTE** Do not take snapshots of excessively large sizes. It is recommended that the snapshot size not exceed the screen size. If the target width or height of the snapshot exceeds the underlying limit, the snapshot will fail. The underlying limit varies by device. **Atomic service API:** This API can be used in atomic services since API version 12. |
| waitUntilRenderFinished | boolean | No | Yes | Whether to force the system to wait for all rendering commands to complete before taking the snapshot. The value **true** means the system is forced to wait for all rendering commands to complete before taking the snapshot, and **false** means the system is not forced to wait. This parameter ensures that the snapshot content is as up-to-date as possible and should be enabled whenever possible. Note that enabling this parameter may cause the API to take longer to return, depending on the size of the area that needs to be redrawn on the current page. Default value: **false** **Atomic service API:** This API can be used in atomic services since API version 12. |
| region15+ | [SnapshotRegionType](#snapshotregiontype15) | No | Yes | Rectangular region for the snapshot. The default region is the entire component. **Atomic service API:** This API can be used in atomic services since API version 15. |
| colorMode23+ | [ColorModeOptions](#colormodeoptions23) | No | Yes | Color space used for the snapshot. Default value: **{colorSpace: SRGB, isAuto: false}** **Atomic service API:** This API can be used in atomic services since API version 23. |
| dynamicRangeMode23+ | [DynamicRangeModeOptions](#dynamicrangemodeoptions23) | No | Yes | Dynamic range mode used for the snapshot. Default value: **{dynamicRangeMode: STANDARD, isAuto: false}** **Atomic service API:** This API can be used in atomic services since API version 23. |

#### ColorModeOptions23+

Defines the color space used for the snapshot.

**Atomic service API**: This API can be used in atomic services since API version 23.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| colorSpace | [colorSpaceManager.ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager#colorspace) | No | Yes | Color space used for the snapshot. If the color space used by the component to be captured is known, you can specify it through the colorSpace field and set isAuto to **false** to achieve the expected snapshot effect. The value can be **DISPLAY_P3**, **SRGB**, and **DISPLAY_BT2020_SRGB** in [colorSpaceManager.ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager#colorspace). Default value: **SRGB** If the value is **undefined**, **null**, or not set, the default value is used for the snapshot. Other invalid values will cause the snapshot to fail, and error code 160003 is returned. |
| isAuto | boolean | No | Yes | Whether the system automatically determines the color space to use. The value options are as follows: **true** indicates that the system automatically determines the color space to use. **false** indicates that the color space set through the colorSpace field is used for the snapshot. If an invalid value is used, the default value **false** is applied. Default value: **false** For off-screen snapshots, only **false** is supported. Otherwise, error code 160004 is returned. When isAuto is set to **true**, it is recommended to also set the waitUntilRenderFinished field in [SnapshotOptions](#snapshotoptions12) to **true** to ensure that the system can properly detect the mode used. When you are unsure about the color space used by the component, it is recommended to set isAuto to **true** so that the system automatically determines the color space based on the actual situation. When isAuto is to **true**, the value set in the colorSpace field will be ignored. In this case, if the component to be captured contains child components with different color spaces, the color space of the snapshot is the one with the highest priority, in the order of **DISPLAY_BT2020_SRGB** > **DISPLAY_P3** > **SRGB**. |

**Example**

```
import { image } from '@kit.ImageKit';
import { colorSpaceManager } from '@kit.ArkGraphics2D';

@Entry
@Component
struct SnapshotColorModeExample {
  @State pixmap: image.PixelMap | undefined = undefined;

  build() {
    Column() {
      Row() {
        Image(this.pixmap).width(200).height(200).border({ color: Color.Black, width: 2 }).margin(5)
        // Replace $r('app.media.img') with the image resource file you use.
        Image($r('app.media.img'))
          .autoResize(true)
          .width(200)
          .height(200)
          .margin(5)
          .id('root')
      }

      Button('click to generate UI snapshot')
        .onClick(() => {
          this.getUIContext().getComponentSnapshot().get('root', (error: Error, pixmap: image.PixelMap) => {
            if (error) {
              console.error(`error:${JSON.stringify(error)}`);
              return;
            }
            this.pixmap = pixmap;
          }, {
            scale: 2,
            waitUntilRenderFinished: true,
            // Set the color space to DISPLAY_P3.
            colorMode: { colorSpace: colorSpaceManager.ColorSpace.DISPLAY_P3, isAuto: false }
          })
        }).margin(10)
    }
    .width('100%')
    .height('100%')
    .alignItems(HorizontalAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/3MCHQgpBTCOJEC92aHuFBQ/en-us_image_0000002828670649.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=6AB5CCF455D7D6AA82E81D6ACCF1F85CD76F6A3CA6E55D58BB345A81D42957D2)

#### DynamicRangeModeOptions23+

Defines the dynamic range mode used for the snapshot.

**Atomic service API**: This API can be used in atomic services since API version 23.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dynamicRangeMode | [DynamicRangeMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#dynamicrangemode12) | No | Yes | Dynamic range mode used for snapshot. By default, the system takes snapshots in [STANDARD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#dynamicrangemode12) mode. If you know the dynamic range mode used by the component to be captured, you can specify the specific dynamic range mode through the dynamicRangeMode field and set isAuto to **false** to achieve the expected snapshot effect. Although there are three dynamic range modes, both **HIGH** and **CONSTRAINT** behave as HDR (High Dynamic Range). The **STANDARD** mode corresponds to SDR (Standard Dynamic Range). After a valid dynamic range mode is specified, the dynamic range actually used for the snapshot is affected by both the component being captured and the set value, as follows: 1. When the dynamic range of the component being captured is SDR, the snapshot actually uses SDR even if the dynamic range mode is specified as **HIGH**. 2. When the dynamic range of the component being captured is HDR, the snapshot actually uses the specified dynamic range mode. 3. When the [color space](#colormodeoptions23) is set to **SRGB** or **DISPLAY_P3**, the snapshot actually uses SDR as the dynamic range mode. 4. If the component being captured contains child components with both SDR and HDR, HDR is used. 5. If conditions 3 and 4 are met simultaneously, the snapshot actually uses SDR as the dynamic range mode. Value range: enumerated values of [DynamicRangeMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#dynamicrangemode12). Default value: **STANDARD** If the value is **undefined**, **null**, or not set, the default value is used for the snapshot. Other invalid values cause the snapshot to fail and return error code 160003. |
| isAuto | boolean | No | Yes | Whether the system automatically determines the dynamic range mode to use. The value options are as follows: **true** indicates that the system automatically determines the dynamic range mode to use. **false** indicates that the dynamic range mode set through the dynamicRangeMode field is used for the snapshot. Invalid values are treated as the default value **false**. Default value: **false** For off-screen snapshots, only **false** is supported. Otherwise, error code 160004 is returned. When isAuto is set to **true**, it is recommended to also set the waitUntilRenderFinished field in [SnapshotOptions](#snapshotoptions12) to **true** to ensure that the system can properly detect the mode used. When you are unsure about the dynamic range mode used by the component, it is recommended to set isAuto to **true** so that the system automatically determines the dynamic range mode based on the actual situation. When isAuto is set to **true**, the value set in the dynamicRangeMode field is ignored. |

**Example**

```
import { image } from '@kit.ImageKit';

@Entry
@Component
struct SnapshotDynamicRangeExample {
  @State pixmap: image.PixelMap | undefined = undefined;

  build() {
    Column() {
      Row() {
        Image(this.pixmap).width(200).height(200).border({ color: Color.Black, width: 2 }).margin(5)
        // Replace $r('app.media.img') with the image resource file you use.
        Image($r('app.media.img'))
          .autoResize(true)
          .width(200)
          .height(200)
          .margin(5)
          .id('root')
      }

      Button('click to generate UI snapshot')
        .onClick(() => {
          this.getUIContext().getComponentSnapshot().get('root', (error: Error, pixmap: image.PixelMap) => {
            if (error) {
              console.error(`error:${JSON.stringify(error)}`);
              return;
            }
            this.pixmap = pixmap;
          }, {
            scale: 2,
            waitUntilRenderFinished: true,
            // Set isAuto to true for the dynamic range mode.
            dynamicRangeMode: { dynamicRangeMode: DynamicRangeMode.STANDARD, isAuto: true }
          })
        }).margin(10)
    }
    .width('100%')
    .height('100%')
    .alignItems(HorizontalAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/PwFc_xZsQpCQCoN0EL6vBg/en-us_image_0000002828670649.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=C94ECD2C6124E5D991BA3964921001D01B1C870EC318F2DEA1C5843E653A7387)

#### SnapshotRegionType15+

type SnapshotRegionType = SnapshotRegion | LocalizedSnapshotRegion

Represents the region of a component to be captured in a snapshot. It can take one of the types listed in the table below.

**Atomic service API**: This API can be used in atomic services since API version 15.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| [SnapshotRegion](#snapshotregion15) | Rectangular region for capturing the component snapshot. |
| [LocalizedSnapshotRegion](#localizedsnapshotregion15) | Rectangular region for capturing the component snapshot, with horizontal flipping based on the layout direction. If the layout direction is right-to-left (RTL), the specified region is flipped horizontally to accommodate the RTL layout. |

#### SnapshotRegion15+

Defines the rectangular region for capturing the component snapshot.

**Atomic service API**: This API can be used in atomic services since API version 15.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| left | number | No | No | X-coordinate of the upper left corner of the rectangular region. Unit: px Value range: [0, Component width] |
| top | number | No | No | Y-coordinate of the upper left corner of the rectangular region. Unit: px Value range: [0, Component height] |
| right | number | No | No | X-coordinate of the lower right corner of the rectangular region. Unit: px Value range: [0, Component width] |
| bottom | number | No | No | Y-coordinate of the lower right corner of the rectangular region. Unit: px Value range: [0, Component height] |

#### LocalizedSnapshotRegion15+

Defines the rectangular region for capturing the component snapshot, with coordinates adjusted based on the layout direction (LTR or RTL).

**Atomic service API**: This API can be used in atomic services since API version 15.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| start | number | No | No | For LTR layouts: X-coordinate of the upper left corner of the rectangular region. For RTL layouts: X-coordinate of the upper right corner of the rectangular region. Unit: px Value range: [0, Component width] |
| top | number | No | No | For LTR layouts: Y-coordinate of the upper left corner of the rectangular region. For RTL layouts: Y-coordinate of the upper right corner of the rectangular region. Unit: px Value range: [0, Component height] |
| end | number | No | No | For LTR layouts: X-coordinate of the lower right corner of the rectangular region. For RTL layouts: X-coordinate of the lower left corner of the rectangular region. Unit: px Value range: [0, Component width] |
| bottom | number | No | No | For LTR layouts: Y-coordinate of the lower right corner of the rectangular region. For RTL layouts: Y-coordinate of the lower left corner of the rectangular region. Unit: px Value range: [0, Component height] |

Directly using **componentSnapshot** may cause the issue of [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). To avoid this, you are advised to use **getUIContext()** to obtain a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance, and use [getComponentSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentsnapshot12) to obtain **componentSnapshot** associated with the instance.

**Example**

```
import { image } from '@kit.ImageKit';

@Entry
@Component
struct SnapshotExample {
  @State pixmap: image.PixelMap | undefined = undefined

  build() {
    Column() {
      Row() {
        Column() {
          TextClock()
          Button('Button ABCDE').type(ButtonType.Normal)
          Row() {
            Checkbox()
            Text('√')
            Text(' | ')
            Checkbox()
            Text('×')
          }.align(Alignment.Start)

          TextInput()
        }
        .align(Alignment.Start)
        .id('component1')
        .width('600px')
        .height('600px')
        .borderRadius(6)
        .borderWidth(2)
        .borderColor(Color.Green)

      }

      Button('get capture')
        .onClick(() => {
          try {
            let pixelmap = this.getUIContext().getComponentSnapshot().getSync('component1',
              {
                scale: 2,
                waitUntilRenderFinished: true,
                region: {
                  start: 20,
                  top: 20,
                  end: 200,
                  bottom: 240
                }
              })
            this.pixmap = pixelmap;
          } catch (error) {
            console.error(`getSync error message:${error.message}`);
          }
        }).margin(10)
      Image(this.pixmap).border({ color: Color.Black, width: 2 }).width('600px')
    }.width('100%').align(Alignment.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/9dPthAAGRNyni2ijZi1ceg/en-us_image_0000002800110828.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA7B99052ADDAD4EE4AF36C76B5F8148CB014955E99E3BD86A740C5D91EB0353)
