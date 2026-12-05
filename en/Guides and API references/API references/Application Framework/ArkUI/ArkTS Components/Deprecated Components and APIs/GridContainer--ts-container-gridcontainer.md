---
title: "GridContainer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcontainer
fileName: ts-container-gridcontainer
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Deprecated Components and APIs"
updated: "2026-12-02 11:56:19"
---
# GridContainer

A vertical grid layout container, used only in grid layout scenarios. The grid layout implements responsive layout by dividing the container width into a specified number of columns, allowing child components to occupy different numbers of columns and offsets. It is suitable for responsive page layouts, multi-column content display, dashboard layouts, and other scenarios.

This component is deprecated since API version 9. You are advised to use the new components [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol) and [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) instead.

This component is supported since API version 7. New APIs added in later versions are marked with superscripts to indicate their starting version.

#### Child Components

Supported

#### APIs

#### GridContainer(deprecated)

GridContainer(value?: GridContainerOptions)

Creates a vertical grid layout container.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#apis) or [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#apis) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [GridContainerOptions](#gridcontaineroptionsdeprecated) | No | Configuration parameter of **GridContainer**, used to set the number of columns, device width type, gutter, and margin of the grid layout. If not passed, the default configuration is used. |

#### GridContainerOptions(deprecated)

Defines the grid layout container configuration parameter object, which is used to set the number of columns, device width type, gutter, and margin for the **GridContainer** component.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [GridColOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions) or [GridRowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| columns | number \| 'auto' | No | Yes | Total number of columns in the current layout. The value of the number type must be a positive integer. When set to a number, a fixed number of columns layout is used. When set to 'auto', the system automatically determines the number of columns based on the device width type (2 columns for XS, 4 columns for SM, 8 columns for MD, and 12 columns for LG). If 0 or a negative number is passed in, it is regarded as not set, and the system automatically determines the number of columns. Default value: **'auto'** |
| sizeType | [SizeType](#sizetypedeprecated) | No | Yes | Device width type for responsive layout. Default value: **SizeType.Auto** |
| gutter | number \| string | No | Yes | Column spacing of the grid layout. Percentage is not supported. The default unit of the number type is vp, and the value range is [0, +∞). If not set, it is automatically determined based on the device width type: 12vp for XS and 24vp for SM/MD/LG. |
| margin | number \| string | No | Yes | Side spacing of the grid layout. Percentage is not supported. The default unit of the number type is vp, and the value range is [0, +∞). If not set, it is automatically determined based on the device width type: 12vp for XS, 24vp for SM, 32vp for MD, and 48vp for LG. |

#### SizeType(deprecated)

Enumerates device width types, used to distinguish device types of different widths in the grid layout to implement responsive layout.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [GridColColumnOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#gridcolcolumnoption) or [GridRowColumnOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowcolumnoption) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Description |
| --- | --- |
| XS | Device with minimum width. Width ≤ 320 vp. |
| SM | Device with small width. Width 320 vp-600 vp. |
| MD | Device with medium width. Width 600 vp-840 vp. |
| LG | Device with large width. Width ≥ 840 vp. |
| Auto | Automatically matches the appropriate size type based on the device width. |

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) and attributes of the [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column#attributes) component are supported.

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are supported.

#### Example

```
// xxx.ets
// Grid layout example: GridContainer in conjunction with useSizeType to implement responsive layout
@Entry
@Component
struct GridContainerExample {
  @State sizeType: SizeType = SizeType.XS // Current device width type

  build() {
    Column({ space: 5 }) {
      // Configure a 12-column grid layout with 10 vp column spacing and 20 vp side spacing.
      GridContainer({ columns: 12, sizeType: this.sizeType, gutter: 10, margin: 20 }) {
        Row() {
          // The child component uses useSizeType to set the span (number of columns) and offset (number of offset columns) for different device width types.
          Text('1')
            .useSizeType({
              xs: { span: 6, offset: 0 },
              sm: { span: 2, offset: 0 },
              md: { span: 2, offset: 0 },
              lg: { span: 2, offset: 0 }
            })
            .height(50).backgroundColor(0x4682B4).textAlign(TextAlign.Center)
          Text('2')
            .useSizeType({
              xs: { span: 2, offset: 6 },
              sm: { span: 6, offset: 2 },
              md: { span: 2, offset: 2 },
              lg: { span: 2, offset: 2 }
            })
            .height(50).backgroundColor(0x00BFFF).textAlign(TextAlign.Center)
          Text('3')
            .useSizeType({
              xs: { span: 2, offset: 8 },
              sm: { span: 2, offset: 8 },
              md: { span: 6, offset: 4 },
              lg: { span: 2, offset: 4 }
            })
            .height(50).backgroundColor(0x4682B4).textAlign(TextAlign.Center)
          Text('4')
            .useSizeType({
              xs: { span: 2, offset: 10 },
              sm: { span: 2, offset: 10 },
              md: { span: 2, offset: 10 },
              lg: { span: 6, offset: 6 }
            })
            .height(50).backgroundColor(0x00BFFF).textAlign(TextAlign.Center)
        }
      }.width('90%')

      Text('Click Simulate to change the device width').fontSize(9).width('90%').fontColor(0xCCCCCC)
      // Click the button to switch the device width type and observe the responsive layout changes.
      Row() {
        Button('XS')
          .onClick(() => {
            this.sizeType = SizeType.XS
          }).backgroundColor(0x317aff)
        Button('SM')
          .onClick(() => {
            this.sizeType = SizeType.SM
          }).backgroundColor(0x317aff)
        Button('MD')
          .onClick(() => {
            this.sizeType = SizeType.MD
          }).backgroundColor(0x317aff)
        Button('LG')
          .onClick(() => {
            this.sizeType = SizeType.LG
          }).backgroundColor(0x317aff)
      }
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/gO4oDk_XTemdzPJSn5bMXw/en-us_image_0000002800111626.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=F97AF1BC7FEFE0D0B67991335BEBB67B7B1BCD1819DAAB7FDF1A1675AA2930B2)
