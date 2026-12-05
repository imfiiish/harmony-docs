---
title: "Responsive Grid Layout (GridRow/GridCol)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-grid-layout
fileName: arkts-layout-development-grid-layout
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Component Layouts > Building a Layout"
updated: "2026-12-02 11:51:55"
---
# Responsive Grid Layout (GridRow/GridCol)

#### Overview

As an auxiliary positioning tool, the responsive grid layout is handy in UI design on mobile devices. It exhibits the following advantages:

1. Provides rules for layout design and resolves issues of dynamic layout across devices with different sizes. By dividing a page into equal-width columns and rows, you can easily locate and typeset page elements.
2. Provides a unified positioning method for the system to ensure layout consistency across layouts on different devices. This can reduce the complexity of design and development and improve work efficiency.
3. Provides a flexible spacing adjustment method for applications to accommodate special layout requirements. You can adjust the spacing between columns and between rows to control the typesetting of the entire page.
4. Automatic wrapping and adaptation: The grid layout can automatically wrap and adapt one-to-many layouts. When the number of page elements exceeds the capacity of a row or column, they automatically wrap to a new row or column and adapt the typesetting to different devices, making the page layout more flexible and adaptable.

The [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) component is a responsive grid container and must have [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol) as its child component.

#### GridRow

#### Breakpoints

**GridRow** defines breakpoints, which are screen width types in effect, based on screen width ([pixel unit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units), in vp). You can use the breakpoints to meet specific layout requirements.

By default, devices are categorized into four breakpoints.

| Breakpoint | Value Range (vp) | Device Description |
| --- | --- | --- |
| xs | [0, 320) | Minimum-width device. |
| sm | [320, 600) | Small-width device. |
| md | [600, 840) | Medium-width device. |
| lg | [840, +∞) | Large-width device. |

You can customize breakpoints using the [BreakPoints](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#breakpoints) parameter, supporting up to six breakpoints: xs, sm, md, lg, xl, and xxl.

| Breakpoint | Device Description |
| --- | --- |
| xs | Minimum-width device. |
| sm | Small-width device. |
| md | Medium-width device. |
| lg | Large-width device. |
| xl | Extra-large-width device. |
| xxl | Extra-extra-large-width device. |

- You can configure breakpoints using a monotonically increasing array based on your application's requirements. By default, the **GridRow** container supports four breakpoints. If no custom breakpoints are specified, the default array is ["320vp", "600vp", "840vp"]. Using the [BreakPoints](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#breakpoints) parameter, you can support up to six breakpoints, with a maximum array length of 5.
  If you provide an array [n0, n1, n2, n3, n4], the breakpoint ranges are calculated as follows.
  | Breakpoint | Value Range |
  | --- | --- |
  | xs | [0, n0) |
  | sm | [n0, n1) |
  | md | [n1, n2) |
  | lg | [n2, n3) |
  | xl | [n3, n4) |
  | xxl | [n4, INF) |
  ```
  breakpoints: {value: ['100vp', '200vp']} // Three breakpoints: xs (< 100 vp), sm (100–200 vp), md (> 200 vp)
  breakpoints: {value: ['320vp', '600vp']} // Three breakpoints: xs (< 320 vp), sm (320–600 vp), md (> 600 vp)
  breakpoints: {value: ['320vp', '600vp', '840vp', '1440vp']} // Five breakpoints: xs (< 320 vp), sm (320–600 vp), md (600–840 vp), lg (840–1440 vp), xl (> 1440 vp)
  ```
- The **GridRow** container implements breakpoints by listening for the changes in the window or container size, and sets the breakpoint references through [reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#breakpoints). Since the application may be displayed in non-full-screen mode, it is better to design the breakpoints with the application window width as the reference.
  For example, you can define breakpoints to divide the application width into six ranges, and configure [columns](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions) to specify the number of columns in the container for each breakpoint range.
  ```
  @Entry
  @Component
  struct WindowRefGridLayout {
    @State currentBp: string = 'unknown'
    @State bgColors: ResourceColor[] =
      ['rgb(213,213,213)', 'rgb(150,150,150)', 'rgb(0,74,175)', 'rgb(39,135,217)', 'rgb(61,157,180)', 'rgb(23,169,141)',
        'rgb(255,192,0)', 'rgb(170,10,33)'];
  
    build() {
      Column({ space: 6 }) {
        Text(this.currentBp)
  
        GridRow({
          columns: {
            xs: 2, // 2 columns for xs devices
            sm: 4, // 4 columns for sm devices
            md: 8, // 8 columns for md devices
            lg: 12, // 12 columns for lg devices
            xl: 12, // 12 columns for xl devices
            xxl: 12 // 12 columns for xxl devices
          },
          breakpoints: {
            value: ['320vp', '600vp', '840vp', '1440vp', '1600vp'], // Add custom breakpoints '1440vp' and '1600vp' while retaining default breakpoints ['320vp', '600vp', '840vp']. In practice, set breakpoint values based on actual usage scenarios to achieve one-time development for multi-device deployment.
            reference: BreakpointsReference.WindowSize
          }
        }) {
          ForEach(this.bgColors, (color: ResourceColor, index?: number | undefined) => {
            GridCol({ span: 1 }) { // All child components span 1 column.
              Row() {
                Text(`${index}`)
              }.width('100%').height('50vp')
            }.backgroundColor(color)
          })
        }
        .height(200)
        .border({ color: 'rgb(39,135,217)', width: 2 })
        .onBreakpointChange((breakPoint) => {
          this.currentBp = breakPoint
        })
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/P87R8fsgSLqJfWHsqBJ4xw/en-us_image_0000002828548917.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4266F96699188B65A0FEBE0AFC843288E9CFEAD931EDAD1226FE45BC33EE017)

#### Columns

The **columns** attribute defines the total number of columns in the **GridRow** container.

- Before API version 20, the default value of **columns** is 12. If **columns** is not set, the responsive grid layout is divided into 12 columns at any breakpoint.
- Since API version 20, the default value of **columns** is { xs: 2, sm: 4, md: 8, lg: 12, xl: 12, xxl: 12 }.
  ```
  // xxx.ets
  @Entry
  @Component
  struct GridColumnsWithDefaults {
    @State bgColors: ResourceColor[] =
      ['rgb(213,213,213)', 'rgb(150,150,150)', 'rgb(0,74,175)', 'rgb(39,135,217)', 'rgb(61,157,180)', 'rgb(23,169,141)',
        'rgb(255,192,0)', 'rgb(170,10,33)', 'rgb(213,213,213)', 'rgb(150,150,150)', 'rgb(0,74,175)', 'rgb(39,135,217)'];
  
    build() {
      GridRow() {
        ForEach(this.bgColors, (item: ResourceColor, index?: number | undefined) => {
          GridCol({ span: 1 }) {
            Row() {
              Text(`${index}`)
            }.width('100%').height('50')
          }.backgroundColor(item)
        })
      }
    }
  }
  ```
  Below shows the layout display before API version 20.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/KKR-XKRxTCOcyZfDho3WUg/en-us_image_0000002828668841.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=791C2864F659A6A374756AC229A3609CB3C5DF811AE614FC39A466FED79ADC13)
  Below shows the layout display since API version 20, using the sm device as an example where the default number of columns is 4.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/GhRE8Ea-RVeJ1f17enuyeQ/en-us_image_0000002800268962.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=04C5B1F85114881D141E7D46B8EB222B70E9A674F474F5999836045136F227F5)

**columns** supports two types: number and [GridRowColumnOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowcolumnoption). You can set the total column count of the grid layout in two ways.

- When **columns** is set to a number, the grid maintains the same number of columns across all device sizes. The following figures demonstrate the layout effects when the grid is configured with 4 and 8 columns respectively, with each child component spanning one column.
  ```
  // xxx.ets
  @Entry
  @Component
  struct FixedFourColumnGrid {
    @State bgColors: ResourceColor[] =
      ['rgb(213,213,213)', 'rgb(150,150,150)', 'rgb(0,74,175)', 'rgb(39,135,217)', 'rgb(61,157,180)', 'rgb(23,169,141)',
        'rgb(255,192,0)', 'rgb(170,10,33)'];
  
    build() {
      Column({ space: 6 }) {
        Text('columns: 4').alignSelf(ItemAlign.Start)
  
        Row() {
          GridRow({ columns: 4 }) {
            ForEach(this.bgColors, (item: ResourceColor, index?: number | undefined) => {
              GridCol({ span: 1 }) {
                Row() {
                  Text(`${index}`)
                }.width('100%').height('50')
              }.backgroundColor(item)
            })
          }
          .width('100%').height('100%')
        }
        .height(160)
        .border({ color: 'rgb(39,135,217)', width: 2 })
        .width('90%')
      }
    }
  }
  ```
  ```
  // xxx.ets
  @Entry
  @Component
  struct FixedEightColumnGrid {
    @State bgColors: ResourceColor[] =
      ['rgb(213,213,213)', 'rgb(150,150,150)', 'rgb(0,74,175)', 'rgb(39,135,217)', 'rgb(61,157,180)', 'rgb(23,169,141)',
        'rgb(255,192,0)', 'rgb(170,10,33)'];
  
    build() {
      Column({ space: 6 }) {
        Text('columns: 8').alignSelf(ItemAlign.Start)
  
        Row() {
          GridRow({ columns: 8 }) {
            ForEach(this.bgColors, (item: ResourceColor, index?: number | undefined) => {
              GridCol({ span: 1 }) {
                Row() {
                  Text(`${index}`)
                }.width('100%').height('50')
              }.backgroundColor(item)
            })
          }
          .width('100%').height('100%')
        }
        .height(160)
        .border({ color: 'rgb(39,135,217)', width: 2 })
        .width('90%')
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/yaSEw-sNR0OivJRBDJAHyw/en-us_image_0000002800109022.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D269CA819BE9ADE39DE28B78398C25E4F52604749290262163A165E51A9DD64)
- When **columns** is set to [GridRowColumnOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowcolumnoption), you can configure the number of grid columns for each of the six device sizes (xs, sm, md, lg, xl, and xxl).
  ```
  @Entry
  @Component
  struct GridRowColumnOptionLayout {
    @State bgColors: ResourceColor[] =
      ['rgb(213,213,213)', 'rgb(150,150,150)', 'rgb(0,74,175)', 'rgb(39,135,217)', 'rgb(61,157,180)', 'rgb(23,169,141)',
        'rgb(255,192,0)', 'rgb(170,10,33)'];
  
    build() {
      GridRow({
        columns: { sm: 4, md: 8 },
        breakpoints: {
          value: ['320vp', '600vp', '840vp', '1440vp', '1600vp'] // Add custom breakpoints '1440vp' and '1600vp' while retaining default breakpoints ['320vp', '600vp', '840vp']. In practice, set breakpoint values based on actual usage scenarios to achieve one-time development for multi-device deployment.
        }
      }) {
        ForEach(this.bgColors, (item: ResourceColor, index?: number | undefined) => {
          GridCol({ span: 1 }) {
            Row() {
              Text(`${index}`)
            }.width('100%').height('50')
          }.backgroundColor(item)
        })
      }
      .height(200)
      .border({ color: 'rgb(39,135,217)', width: 2 })
    }
  }
  ```
  Layout behavior before API version 20: If the number of grid columns is not configured for xs devices, the default value of 12 columns is used.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/3zqxUK-xTuKWmecBB___Kw/en-us_image_0000002828548919.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7E45EBDE65664E19A5E1AD6B911854A1F89347BE3594674041A38FDA5E1A5E5)
  Layout behavior since API version 20: xs devices inherit the number of grid columns from sm devices.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/sVg4DluhSh-CQCPdVR1UrQ/en-us_image_0000002828668843.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EA52F2A041A4AD50590D23B5D61792B01AE271BA24CF2E87A84ECE508336813)
  If only the grid column numbers for sm and md devices are configured, the xs, lg, xl, and xxl devices will use default values based on the [grid column number completion rules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowcolumnoption).

#### Alignment

In the grid layout, you can set the [direction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions) attribute of **GridRow** to define the direction in which child components are arranged. The options are [GridRowDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowdirection).Row (from left to right) or [GridRowDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowdirection).RowReverse (from right to left). An appropriate **direction** value can make the page layout more flexible and meet the design requirements.

- When child components are arranged from left to right (default):
  ```
  GridRow({ direction: GridRowDirection.Row }) { /* ... */ }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/q4qFWWhwRC22tufVaPQRbg/en-us_image_0000002800268964.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=459E2764715F05A4D7943290AC1F857831B533A88D19A4FC8020DED21B42BDC2)
- When child components are arranged from right to left:
  ```
  GridRow({ direction: GridRowDirection.RowReverse }) { /* ... */ }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/ld8cGUJPTzi4zuAODqhgRw/en-us_image_0000002800109024.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=42B34D09EF1E88AF8ED4F84F6B8D14B88E6E074E4722BC367CD2706076EEC649)

#### Gutters

In the **GridRow** component, [gutter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions) is used to set the spacing between adjacent child components in the horizontal and vertical directions.

- When **gutter** is set to a number, the number applies to both the horizontal and vertical directions. In the following example, the horizontal and vertical spacing between adjacent child components is set to **10**.
  ```
  GridRow({ gutter: 10 }) { /* ... */ }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/rZHuo7iwR1a7orrJZHO0Ag/en-us_image_0000002828548921.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B6F03BC56D0419BED93E92EFF555F62BD1A781F2A1883091DF292C3E349CE6E)
- When **gutter** is of type [GutterOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gutteroption), horizontal and vertical spacing can be set independently: the **x** property defines horizontal spacing, and the **y** property defines vertical spacing.
  ```
  GridRow({ gutter: { x: 20, y: 50 } }) { /* ... */ }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/dBkoCzOqTuaiPzeg6DBQCQ/en-us_image_0000002828668845.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=268B9F2632DCBF6C113A5A484B0FD797BCF4F6F83CA4ABA6A162FB6BFA2177EA)

#### GridCol

The [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol) component is a child component of the [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow) component. You can set the [span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions), [offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions), and [order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions) attributes of this component by passing parameters or using setters.

- Setting **span**
  ```
  let gSpan:Record<string,number> = { 'xs': 1, 'sm': 2, 'md': 3, 'lg': 4 }
  ```
  ```
  GridCol({ span: 2 }){}
  GridCol({ span: { xs: 1, sm: 2, md: 3, lg: 4 } }){}
  GridCol(){}.span(2)
  GridCol(){}.span(gSpan)
  ```
- Setting **offset**
  ```
  let gOffset:Record<string,number> = { 'xs': 1, 'sm': 2, 'md': 3, 'lg': 4 }
  ```
  ```
  GridCol({ offset: 2, span: 1 }){}
  GridCol({ offset: { xs: 2, sm: 2, md: 2, lg: 2 }, span: 1 }){}
  GridCol({ span: 1 }){}.offset(gOffset)
  ```
- Setting **order**
  ```
  let gOrder:Record<string,number> = { 'xs': 1, 'sm': 2, 'md': 3, 'lg': 4 }
  ```
  ```
  GridCol({ order: 2, span: 1 }){}
  GridCol({ order: { xs: 1, sm: 2, md: 3, lg: 4 }, span: 1 }){}
  GridCol({ span: 1 }){}.order(2)
  GridCol({ span: 1 }){}.order(gOrder)
  ```

#### span

Sets the number of columns occupied by a child component in the grid layout, which determines the child component width. The default value is **1**.

**span** supports two types: number and [GridColColumnOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#gridcolcolumnoption). You can set the number of columns that a grid subcomponent occupies within the grid container in two ways.

- When **span** is set to a number, the child component occupies the same number of columns across all screen sizes.
  ```
  // xxx.ets
  @Entry
  @Component
  struct SpanNumberExample {
    @State bgColors: ResourceColor[] =
      ['rgb(213,213,213)', 'rgb(150,150,150)', 'rgb(0,74,175)', 'rgb(39,135,217)', 'rgb(61,157,180)', 'rgb(23,169,141)',
        'rgb(255,192,0)', 'rgb(170,10,33)'];
  
    build() {
      GridRow({ columns: 8 }) {
        ForEach(this.bgColors, (color: ResourceColor, index?: number | undefined) => {
          GridCol({ span: 2 }) {
            Row() {
              Text(`${index}`)
            }.width('100%').height('50vp')
          }
          .backgroundColor(color)
        })
      }
      .border({ color: 'rgb(39,135,217)', width: 2 })
      .height('150vp')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/uA-nPq_9TO6Py0foxNr-RA/en-us_image_0000002800268966.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=169ABA452259110C842E5BEBEE5AD2E102576FEF24C8A1C2CF76FD5FA60FA5BA)
- When **span** is set to the **GridColColumnOption** type, you can configure different column spans for the six device sizes (xs, sm, md, lg, xl, and xxl). If column spans are only specified for certain breakpoints (for example, sm and md), the remaining breakpoints (xs, lg, xl, and xxl) will use default values based on the [GridColColumnOption completion rules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#gridcolcolumnoption).
  ```
  @Entry
  @Component
  struct SpanColumnOptionExample {
    @State currentBp: string = "unknown"
    @State bgColors: ResourceColor[] =
      ['rgb(213,213,213)', 'rgb(150,150,150)', 'rgb(0,74,175)', 'rgb(39,135,217)', 'rgb(61,157,180)', 'rgb(23,169,141)',
        'rgb(255,192,0)', 'rgb(170,10,33)'];
  
    build() {
      Column({ space: 6 }) {
        GridRow({ columns: 8 }) {
          ForEach(this.bgColors, (color: ResourceColor, index?: number | undefined) => {
            GridCol({
              span: {
                xs: 1,
                sm: 2,
                md: 3,
                lg: 4
              }
            }) {
              Row() {
                Text(`${index}`)
              }.width('100%').height('50vp')
            }
            .backgroundColor(color)
          })
        }
        .border({ color: 'rgb(39,135,217)', width: 2 })
        .height('150vp')
        .onBreakpointChange((breakPoint) => {
          this.currentBp = breakPoint
        })
  
        Text(this.currentBp)
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/gL_Yx_D2Tr-ozuRVA8_q_g/en-us_image_0000002800109026.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5AD1FD1549444A01DC958D56F8208834965A926FCFA7FA530D9735C884C4ABF)

#### offset

Sets the column offset of a child component relative to the previous child component. The default value is **0**.

- When **offset** is set to a number, the column offset remains consistent across all screen sizes.
  ```
  @Entry
  @Component
  struct OffsetNumberExample {
    @State bgColors: ResourceColor[] =
      ['rgb(213,213,213)', 'rgb(150,150,150)', 'rgb(0,74,175)', 'rgb(39,135,217)', 'rgb(61,157,180)', 'rgb(23,169,141)',
        'rgb(255,192,0)', 'rgb(170,10,33)'];
  
    build() {
      Column() {
        GridRow({ columns: 12 }) {
          ForEach(this.bgColors, (color: ResourceColor, index?: number | undefined) => {
            GridCol({ offset: 2, span: 1 }) {
              Row() {
                Text('' + index)
              }.width('100%').height('50vp')
            }
            .backgroundColor(color)
          })
        }
  
        Blank().width('100%').height(150)
      }.border({ color: 'rgb(39,135,217)', width: 2 })
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/aEypWleZTF2YQmCR3t8FXg/en-us_image_0000002828548923.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=91D00125322183513578D3D8E437867F1DD65D1399623702D0B9541BF626F4F7)
  On devices with lg and larger breakpoints, the grid is divided into 12 columns. Each child component occupies one column with a two-column offset, resulting in each component and its spacing occupying three columns in total. Four child components fit within a single row.
- When **offset** is set to the **GridColColumnOption** type, you can configure different offset values for specific screen size breakpoints (xs, sm, md, lg, xl, xxl).
  ```
  @Entry
  @Component
  struct OffsetColumnOptionExample {
    @State currentBp: string = 'unknown'
    @State bgColors: ResourceColor[] =
      ['rgb(213,213,213)', 'rgb(150,150,150)', 'rgb(0,74,175)', 'rgb(39,135,217)', 'rgb(61,157,180)', 'rgb(23,169,141)',
        'rgb(255,192,0)', 'rgb(170,10,33)'];
  
    build() {
      Column({ space: 6 }) {
        GridRow({ columns: 12 }) {
          ForEach(this.bgColors, (color: ResourceColor, index?: number | undefined) => {
            GridCol({
              offset: {
                xs: 1,
                sm: 2,
                md: 3,
                lg: 4
              },
              span: 1
            }) {
              Row() {
                Text('' + index)
              }.width('100%').height('50vp')
            }
            .backgroundColor(color)
          })
        }
        .height(200)
        .border({ color: 'rgb(39,135,217)', width: 2 })
        .onBreakpointChange((breakPoint) => {
          this.currentBp = breakPoint
        })
  
        Text(this.currentBp)
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/-O_X-XRNSBO21M3zGo2KWw/en-us_image_0000002828668847.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A561E35F00602954311F8D8EAC996399144D11EA0F6A7B3617C646750CC097C3)

#### order

The sequence number of a grid subcomponent, which determines the display order of subcomponents. When subcomponents have no **order** set or have the same **order** value, they are displayed in the order they appear in the code. When subcomponents have different **order** values, those with smaller values are displayed before those with larger values.

If **order** is set for only some child components, those with explicit **order** values are displayed after unordered components and sorted in ascending order.

- When **order** is set to a number, components maintain the same display sequence across all screen sizes.
  ```
  GridRow({ columns: 12 }) {
    GridCol({ order: 4, span: 1 }) {
      Row() {
        Text('1')
      }.width('100%').height('50vp')
    }.backgroundColor('rgb(213,213,213)')
  
    GridCol({ order: 3, span: 1 }) {
      Row() {
        Text('2')
      }.width('100%').height('50vp')
    }.backgroundColor('rgb(150,150,150)')
  
    GridCol({ order: 2, span: 1 }) {
      Row() {
        Text('3')
      }.width('100%').height('50vp')
    }.backgroundColor('rgb(0,74,175)')
  
    GridCol({ order: 1, span: 1 }) {
      Row() {
        Text('4')
      }.width('100%').height('50vp')
    }.backgroundColor('rgb(39,135,217)')
  }.border({ width: 1, color: 'rgb(39,135,217)' }).height('200vp')
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/A3spbpx1SI2YCeea34x4tw/en-us_image_0000002800268968.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=184BF846B105F4E5F2431455D4DCFB65A0E730DD65EB74073881CF3BD82551FF)
- When **order** is set to the **GridColColumnOption** type, you can configure different display sequences for specific screen size breakpoints (xs, sm, md, lg, xl, xxl). For example, you can define sequence 1234 for xs devices, 2341 for sm devices, 3412 for md devices, and 2431 for lg devices.
  ```
  @Entry
  @Component
  struct OrderColumnOptionExample {
    @State currentBp: string = 'unknown'
  
    build() {
      Column({ space: 5 }) {
        GridRow({ columns: 12 }) {
          GridCol({
            order: { xs: 1, sm: 5, md: 3, lg: 7 }, span: 1 }) {
            Row() {
              Text('1')
            }.width('100%').height('50vp')
          }.backgroundColor('rgb(213,213,213)')
  
          GridCol({
            order: { xs: 2, sm: 2, md: 6, lg: 1 }, span: 1 }) {
            Row() {
              Text('2')
            }.width('100%').height('50vp')
          }.backgroundColor('rgb(150,150,150)')
  
          GridCol({ order: { xs: 3, sm: 3, md: 1, lg: 6 }, span: 1 }) {
            Row() {
              Text('3')
            }.width('100%').height('50vp')
          }.backgroundColor('rgb(0,74,175)')
  
          GridCol({ order: { xs: 4, sm: 4, md: 2, lg: 5 }, span: 1 }) {
            Row() {
              Text('4')
            }.width('100%').height('50vp')
          }.backgroundColor('rgb(39,135,217)')
        }.border({ width: 1, color: 'rgb(39,135,217)' }).height('200vp').onBreakpointChange((breakpoint) => {
          this.currentBp = breakpoint
        })
  
        Text(this.currentBp)
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/Kre8tM3hQ6mf8YJsUkSZPQ/en-us_image_0000002800109028.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2D7074F433C3E02A9420043F14DFA12ED5C01841FBD9F8E5CB8BD1053B9D08F)

#### Nesting of Responsive Grid Components

Responsive grid components can be contained in other responsive grid components.

In the following example, the responsive grid divides the entire space into 12 parts. At the first layer, **GridCol** is nested in **GridRow**, and the space is divided into the large area in the center and the footer area. At the second layer, **GridCol** is nested in **GridRow**, and the space is divided into the left and right areas. The child components take up the space allocated by the parent component at the upper layer. In this example, the pink area is made up of 12 columns of the screen space, and the green and blue areas take up the 12 columns of the parent component proportionally.

```
@Entry
@Component
struct GridRowExample {
  build() {
    GridRow({ columns: 12 }) {
      GridCol({ span: 12 }) {
        GridRow({ columns: 12 }) {
          GridCol({ span: 2 }) {
            Row() {
              Text('left').fontSize(24)
            }
            .justifyContent(FlexAlign.Center)
            .height('90%')
          }.backgroundColor('#ff41dbaa')

          GridCol({ span: 10 }) {
            Row() {
              Text('right').fontSize(24)
            }
            .justifyContent(FlexAlign.Center)
            .height('90%')
          }.backgroundColor('#ff4168db')
        }
        .backgroundColor('#19000000')
      }

      GridCol({ span: 12 }) {
        Row() {
          Text('footer').width('100%').textAlign(TextAlign.Center)
        }.width('100%').height('10%').backgroundColor(Color.Pink)
      }
    }.width('100%').height(300)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/H8xmkGxiQk2mP8wNnJSSng/en-us_image_0000002828548925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A06A61864CC1AD673ED4F7079EEECF021E5BDAA3DCF879D5F098D87CE5E0330D)

To sum up, the responsive grid components are powerful tools with a wide range of customization capabilities. With the required attributes set at different breakpoints, such as [columns](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions), [margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#margin), [gutter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions), [gutter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions), and [span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions), the layout is created automatically. You do not need to pay attention to the specific device type and device state (such as landscape and portrait).
