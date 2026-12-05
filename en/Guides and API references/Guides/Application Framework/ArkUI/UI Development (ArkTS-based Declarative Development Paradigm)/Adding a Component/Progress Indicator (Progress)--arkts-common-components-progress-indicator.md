---
title: "Progress Indicator (Progress)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-progress-indicator
fileName: arkts-common-components-progress-indicator
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Adding a Component"
updated: "2026-12-02 11:50:26"
---
# Progress Indicator (Progress)

The **Progress** component is used to provide an indicator that shows the progress of an operation. For details, see [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress).

#### Creating a Progress Indicator

Progress is created by calling an API. The API call method is as follows:

```
Progress(options: {value: number, total?: number, type?: ProgressType})
```

In the API, **value** is used to set the current progress value, **total** is used to set the total progress length, and **type** is used to set the Progress style.

```
Progress({ value: 24, total: 100, type: ProgressType.Linear }) // Create a linear progress indicator with a total progress of 100 and a current progress value of 24.
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/gjzhh56QRai0yL9LS8-1WA/en-us_image_0000002828669051.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=15598F7896AC93C22EA47C6EA8BF4469398BBF57E7E26482140AEA126E27C268)

#### Setting the Progress Indicator Style

Progress provides five types. You can set the progress indicator style through [ProgressType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress#progresstype8). The ProgressType types include: ProgressType.Linear (linear style), ProgressType.Ring (ring style without scale), ProgressType.ScaleRing (ring style with scale), ProgressType.Eclipse (circular style), and ProgressType.Capsule (capsule style).

- Linear style progress indicator (default type)
  Since API version 9, when the component height is greater than its width, the progress indicator is displayed vertically in an adaptive manner. When the component height equals its width, it remains displayed horizontally.
  ```
  Progress({ value: 20, total: 100, type: ProgressType.Linear }).width(200).height(50)
  Progress({ value: 20, total: 100, type: ProgressType.Linear }).width(50).height(200)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/SvqT2na0SK6KcV8DTxMAyg/en-us_image_0000002800269168.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F4D8929AF1DF89FED2D27E6623D2CDDFC1009FE8DCB60D39EBBD27F2D528BB2)
- Ring-style progress indicator without scale marks
  ```
  // From left to right, ring progress indicator No. 1: the default foreground color is a blue gradient, and the default strokeWidth is 4.0 vp.
  Progress({ value: 40, total: 150, type: ProgressType.Ring }).width(100).height(100)
  // From left to right, ring progress indicator No. 2.
  Progress({ value: 40, total: 150, type: ProgressType.Ring }).width(100).height(100)
    .color(Color.Grey)    // The progress indicator foreground color is gray.
    .style({ strokeWidth: 15})    // Set the strokeWidth progress indicator width to 15vp.
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/VddjHGtBQHqy4bk0ksvmjA/en-us_image_0000002800109230.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=FDE45E4372775D914641D64CAE6B80A98237F2C55333AC3671DB68E81FD0F90E)
- Ring-style progress indicator with scale marks
  ```
  Progress({ value: 20, total: 150, type: ProgressType.ScaleRing }).width(100).height(100)
    .backgroundColor(Color.Black)
    .style({ scaleCount: 20, scaleWidth: 5 })    // Set the total scale count of the ring-style progress indicator with scale marks to 20 and the scale width to 5 vp.
  Progress({ value: 20, total: 150, type: ProgressType.ScaleRing }).width(100).height(100)
    .backgroundColor(Color.Black)
    .style({ strokeWidth: 15, scaleCount: 20, scaleWidth: 5 })    // Set the scale ring progress indicator width to 15 vp, the total scale count to 20, and the scale width to 5 vp.
  Progress({ value: 20, total: 150, type: ProgressType.ScaleRing }).width(100).height(100)
    .backgroundColor(Color.Black)
    .style({ strokeWidth: 15, scaleCount: 20, scaleWidth: 3 })    // Set the scale ring progress indicator width to 15 vp, the total scale count to 20, and the scale width to 3 vp.
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/eT9_a5d3T06qLwjYgRZ44w/en-us_image_0000002828549127.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=6477E86FA988F70AD10ED1D57117F6BBC22E58BD314AA29946437C584717322D)
- Circular-style progress indicator
  ```
  // From left to right, circular progress indicator No. 1, with the default foreground color blue.
  Progress({ value: 10, total: 150, type: ProgressType.Eclipse }).width(100).height(100)
  // From left to right, circular-style progress indicator No. 2, with the foreground color set to gray.
  Progress({ value: 20, total: 150, type: ProgressType.Eclipse }).color(Color.Grey).width(100).height(100)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/qUBleQMwReOhTPLy952fnw/en-us_image_0000002828669053.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=600E7BF6673EF203A1C0083CBF4BA0073A3BD9D2AE32E71591CE70AA98A69A7E)
- Capsule style progress indicator
  - The progress display at the rounded ends is consistent with the ProgressType.Eclipse style.
  - The progress display in the middle section is a rectangular indicator, similar to the ProgressType.Linear style.
  - When the component height is greater than the width, it automatically adapts to vertical display.
  ```
  Progress({ value: 10, total: 150, type: ProgressType.Capsule }).width(100).height(50)
  Progress({ value: 20, total: 150, type: ProgressType.Capsule }).width(50).height(100).color(Color.Grey)
  Progress({ value: 50, total: 150, type: ProgressType.Capsule }).width(50).height(100).color(Color.Blue).backgroundColor(Color.Black)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/7d-Xl63SSQyf9uwQVIvVyg/en-us_image_0000002800269170.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=22CFA64F0B71B2BDC0440634FED3DB1F1D43523E2BC172FFCE49E15E3E48F06E)

#### Example

To update the current progress value, for example, in an app installation progress indicator, you can tap the **Button** to increase progressValue. The value attribute assigns progressValue to the Progress component, which then triggers a refresh and updates the current progress.

```
@Entry
@Component
struct ProgressCase1 {
  @State progressValue: number = 0;    // Set the initial value of the progress indicator to 0.
  build() {
    Column() {
      Column() {
        Progress({value:this.progressValue, total:100, type:ProgressType.Capsule}).width(200).height(50)
        Row().width('100%').height(5)
        // Replace $r('app.string.progress_add') with the actual resource file. In this sample, the value of the resource file is "progress indicator+5".
        Button($r('app.string.progress_add'))
          .onClick(()=>{
            this.progressValue += 5;
            if (this.progressValue > 100){
              this.progressValue = 0;
            }
          })
      }
    }.width('100%').height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/bqEBeaCMT9aav8cqPzj3Vg/en-us_image_0000002800109232.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A3E2EED078D94BDFAC84AB2C27CF16BCFA4542B8E4F4DB2C5AC8F5BD19E3D78)
