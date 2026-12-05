---
title: "Is there an alternative solution for handling '9-patch' images (also known as 'draw9patch,' '.9 images,' and 'dot9 images')?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-208
fileName: faqs-arkui-208
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# Is there an alternative solution for handling "9-patch" images (also known as "draw9patch," ".9 images," and "dot9 images")?

The **Image** component provides an API with the same functionality as a 9-patch image. You can set the **resizable** attribute to set **ResizableOptions**, which are the image options that can be adjusted when the image is stretched. The **slice** parameter in **ResizableOptions** has four properties: **top**, **left**, **bottom**, and **right**, representing the distances that remain unchanged when the image is stretched in the up, down, left, and right directions.

The code snippet is as follows:

```
@Entry
@Component
struct NineMapPrinciple {
  build() {
    Row() {
      Image($r('app.media.startIcon'))
        .resizable({ slice: { top: 10, left: 10, bottom: 50, right: 50 } })
    }
    .height('50%')
  }
}
```

The common use of 9-patch images is to achieve the effect of stretching chat bubbles. The code snippet is as follows:

```
@Entry
@Component
struct ChatBubbleStretchDemo {
  @State text: string = 'Hello World Hello World Hello World Hello World';
  @State left: number = 10;
  @State right: number = 10;
  @State top: number = 10;
  @State bottom: number = 10;
  @State line: number = 2;
  @State textSize: SizeOptions = this.getUIContext().getMeasureUtils().measureTextSize({
    textContent: this.text
  });

  build() {
    Column() {
      Stack() {
        Image($r('app.media.lightBluexhdpi'))
          .width(this.getUIContext().px2vp(Number(`${this.textSize.width}`)) < 350 ? 60 + px2vp
          (Number(`${this.textSize.width}`)) : 350)
          .height(this.text.length < 40 ? 50 + px2vp(Number(`${this.textSize.height}`))
            : 50 + (this.getUIContext().px2vp(Number(`${this.textSize.height}`)) * this.line))
          // The reason for using the px unit is that the image itself is a physical pixel, and the segmentation algorithm is executed on the image itself. Therefore, these values are ultimately converted into physical pixel values.
          // Therefore, these divided lines must not exceed the size of the picture itself.
          .resizable({
            slice: {
              top: `${this.top}px`,
              left: `${this.left}px`,
              bottom: `${this.bottom}px`,
              right: `${this.right}px`
            }
          })
        Text(this.text)
      }
      .width(350)
      .height(200)
    }
    .height('100%')
    .width('100%')
  }
}
```

The figures below show the effects.

Normal size

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/UHWtze4vQ-yxWtNh2PttWw/en-us_image_0000002229758793.png?HW-CC-KV=V1&HW-CC-Date=20261205T130710Z&HW-CC-Expire=31536000000&HW-CC-Sign=715F15B4F689868EE381880AD170D7E5B32F8213D057A1564C959C47CB55EB2C)

Stretched left and right

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/Pu4_HlQHQV6H0fNkEcempA/en-us_image_0000002194158916.png?HW-CC-KV=V1&HW-CC-Date=20261205T130710Z&HW-CC-Expire=31536000000&HW-CC-Sign=3469D9B011DC93C4E813FDFCE607EC98877C004F62E05F886A173A76533580E3)

Stretched up and down for multiple lines

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/aHUT0Gu2QYWywI7Eb4_KVQ/en-us_image_0000002194318528.png?HW-CC-KV=V1&HW-CC-Date=20261205T130710Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E2723EFCF0381456DF31E365FA95DE6042F3EB19232B92C9E486C8B76F13D7F)

The preceding example stretches the middle of the image while keeping the four sides unchanged. Another stretching mode is available, which stretches the four sides of the image while keeping the middle unchanged. The following is an example:

```
import { drawing } from '@kit.ArkGraphics2D';

@Entry
@Component
struct DrawingLatticeResizeDemo {
  // lattice grid definition
  private xDivs: Array<number> = [40, 100, 120, 180];
  private yDivs: Array<number> = [];
  private fXCount: number = 4;
  private fYCount: number = 0;
  private drawingLatticeFirst: DrawingLattice =
    drawing.Lattice.createImageLattice(this.xDivs, this.yDivs, this.fXCount, this.fYCount);
  @State widthValue: number = 260;
  @State heightValue: number = 260;

  build() {
    Scroll() {
      Column({ space: 20 }) {
        Text('Dynamic Resize by Lattice')
          .fontSize(22)
          .fontWeight(FontWeight.Bold)

        // The picture shows
        Image($r('app.media.lightBluexhdpi'))
          .width(String(this.widthValue) + 'px')
          .height(String(this.heightValue) + 'px')
          .borderWidth(2)
          .resizable({
            lattice: this.drawingLatticeFirst
          })

        // Width adjustment
        Column({ space: 5 }) {
          Text(`Width: ${this.widthValue.toFixed(0)} px`)
          Slider({
            value: this.widthValue,
            min: 100,
            max: 400,
            step: 10
          })
            .onChange(value => {
              this.widthValue = value;
            })
        }

        // Height adjustment
        Column({ space: 5 }) {
          Text(`Width: ${this.heightValue.toFixed(0)} px`)
          Slider({
            value: this.heightValue,
            min: 78,
            max: 400,
            step: 10
          })
            .onChange(value => {
              this.heightValue = value;
            })
        }
      }
      .width('100%')
      .padding(20)
    }
  }
}
```

**Reference**

[ResizableOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#resizableoptions11)
