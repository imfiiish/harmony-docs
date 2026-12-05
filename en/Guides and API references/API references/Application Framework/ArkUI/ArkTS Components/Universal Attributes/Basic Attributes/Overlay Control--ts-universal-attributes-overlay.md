---
title: "Overlay Control"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-overlay
fileName: ts-universal-attributes-overlay
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Basic Attributes"
updated: "2026-12-02 11:59:55"
---
# Overlay Control

The overlay feature allows you to place elements on top of a component.

The feature is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### overlay

overlay(value: string | CustomBuilder | ComponentContent, options?: OverlayOptions ): T

Adds an overlay to this component, which can be text, a custom component, or [ComponentContent](#componentcontent12). The overlay is positioned based on the current component. The overlay is not rendered through the component tree, meaning some APIs (for example, [getRectangleById](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentutils#componentutilsgetrectanglebyiddeprecated)) cannot access components within the overlay.

The overlay places the floating layer component above the bound component, blocking all user interactions with components beneath it. To enable interaction with underlying components, refer to [Example 2: Setting an Overlay Using a Custom Builder](#example-2-setting-an-overlay-using-a-custom-builder) and apply **.hitTestBehavior(HitTestMode.Transparent)** to the outermost component in the overlay builder. This configuration is particularly crucial for watermark implementations, where the overlay must not interfere with user interaction with the underlying content.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | string \| [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8)10+ \| [ComponentContent](#componentcontent12)12+ | Yes | Content of the overlay, which can be text or a custom component. **NOTE** When the overlay is a custom component, it cannot obtain focus through sequential keyboard navigation. Using **CustomBuilder** will cause the overlay content to be destroyed and recreated on page refresh, which may incur performance overhead. For scenarios with frequent page updates, using **ComponentContent** is recommended. |
| options | [OverlayOptions](#overlayoptions12) | No | Options for positioning the overlay. **NOTE** In versions earlier than API version 12, **options** is defined as follows: { align?: [Alignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#alignment), offset?: {x?: number, y?: number} } |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

The overlay node does not support mount/unmount events, such as [onAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-show-hide#onappear) and [onDisAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-show-hide#ondisappear).

#### OverlayOptions12+

To standardize anonymous object definitions, the element definitions here have been revised in API version 12. While historical version information is preserved for anonymous objects, there may be cases where the outer element's @since version number is higher than inner elements'. This does not affect interface usability.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| align7+ | [Alignment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#alignment) | No | Yes | Alignment of the overlay relative to the component. Default value: **TopStart** **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| offset7+ | [OverlayOffset](#overlayoffset12) | No | Yes | Offset of the overlay from the upper left corner. By default, the overlay is in the upper left corner of the component. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |

When both **align** and **offset** are set, the effects are combined. The overlay is first aligned relative to the component and then offset from its current upper left corner.

#### OverlayOffset12+

To standardize anonymous object definitions, the element definitions here have been revised in API version 12. While historical version information is preserved for anonymous objects, there may be cases where the outer element's @since version number is higher than inner elements'. This does not affect interface usability.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x7+ | number | No | Yes | Horizontal offset. Unit: vp. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| y7+ | number | No | Yes | Vertical offset. Unit: vp. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |

#### ComponentContent12+

type ComponentContent<T = Object> = ComponentContent<T>

Represents a constructor used to create a **ComponentContent** object.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent)<T> | Constructor used to create a **ComponentContent** object. |

#### Example

#### Example 1: Setting an Overlay Using a String

This example demonstrates how to set an overlay using a string.

```
// xxx.ets
@Entry
@Component
struct OverlayExample {
  build() {
    Column() {
      Column() {
        Text('floating layer')
          .fontSize(12).fontColor(0xCCCCCC).maxLines(1)
        Column() {
          // Replace $r('app.media.img') with the image resource file you use.
          Image($r('app.media.img'))
            .width(240).height(240)
            .overlay("Winter is a beautiful season, especially when it snows.", {
              align: Alignment.Bottom,
              offset: { x: 0, y: -15 }
            })
        }.border({ color: Color.Black, width: 2 })
      }.width('100%')
    }.padding({ top: 20 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/FehBCL-wQe6ZRDVrSFkFUQ/en-us_image_0000002800270874.png?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C6BCD6A4FC370109C8CDC4B19AC93C94798381C3DBC88ED1C20A8A2F5C1B0E4)

#### Example 2: Setting an Overlay Using a Custom Builder

This example demonstrates how to set an overlay using a custom builder.

```
// xxx.ets
@Entry
@Component
struct OverlayExample {
  @Builder
  OverlayNode() {
    Column() {
      // Replace $r('app.media.img1') with the image resource file you use.
      Image($r('app.media.img1'))
      Text("This is overlayNode").fontSize(20).fontColor(Color.White)
    }
    .width(180)
    .height(180)
    .alignItems(HorizontalAlign.Center)
    .hitTestBehavior(HitTestMode.Transparent) // Configure the overlay not to block interaction.
  }

  build() {
    Column() {
      // Replace $r('app.media.img2') with the image resource file you use.
      Image($r('app.media.img2'))
        .overlay(this.OverlayNode(), { align: Alignment.Center })
        .objectFit(ImageFit.Contain)
    }.width('100%')
    .border({ color: Color.Black, width: 2 }).padding(20)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/9B8xkI5LQLOSyKJB_ZW9iA/en-us_image_0000002800110936.png?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBB169F896BDD37F1EE7DAF2A2B7C2F98A51F0AE8E5AAE4FB1ECD7FA15439C3D)

#### Example 3: Setting an Overlay Using ComponentContent

This example demonstrates how to use **ComponentContent** to dynamically change the background color of the overlay.

```
// xxx.ets
import { ComponentContent } from '@kit.ArkUI';

class Params {
  backgroundColor: string | Resource = ""

  constructor(backgroundColor: string | Resource) {
    this.backgroundColor = backgroundColor;
  }
}

@Builder
function overlayBuilder(params: Params) {
  Row() {
  }.width('100%').height('100%').backgroundColor(params.backgroundColor)
}

@Entry
@Component
struct Page_4040 {
  @State overlayColor: string = 'rgba(0, 0, 0, 0.6)';
  private uiContext: UIContext = this.getUIContext();
  private overlayNode: ComponentContent<Params> =
    new ComponentContent(this.uiContext, wrapBuilder(overlayBuilder), new Params(this.overlayColor))

  aboutToAppear(): void {
    setInterval(() => {
      if (this.overlayColor.includes('0.6')) {
        this.overlayColor = 'rgba(0, 0, 0, 0.1)'
        this.overlayNode.update(new Params(this.overlayColor));
      } else {
        this.overlayColor = 'rgba(0, 0, 0, 0.6)'
        this.overlayNode.update(new Params(this.overlayColor));
      }
    }, 1000)
  }

  build() {
    Row() {
      Column() {
        Text(this.overlayColor)
          .fontSize(40)
          .fontWeight(FontWeight.Bold)
      }
      .width('100%')
    }
    .height('100%')
    .overlay(this.overlayNode)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/YbCqOBshRk-LQKRYRsnY5g/en-us_image_0000002828550827.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCD3DBAFD77F1068074B38D721054B7150A3EC25E6063D043C690AEB5E90BA12)
