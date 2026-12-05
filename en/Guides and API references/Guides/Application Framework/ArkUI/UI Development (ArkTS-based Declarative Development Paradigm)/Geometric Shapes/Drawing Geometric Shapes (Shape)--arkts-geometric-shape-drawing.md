---
title: "Drawing Geometric Shapes (Shape)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-geometric-shape-drawing
fileName: arkts-geometric-shape-drawing
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Geometric Shapes"
updated: "2026-12-02 11:50:27"
---
# Drawing Geometric Shapes (Shape)

The drawing components are used to draw graphs on the page. The **Shape** component serves as the parent container for all drawing components and contains the common attributes shared by all drawing components. For details, see [Shape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-shape).

#### Creating a Drawing Component

You can create a drawing component through either of the following approaches:

- Using the **Shape** component as the parent container: This can implement SVG-like effects. The API syntax is as follows:
  ```
  Shape(value?: PixelMap)
  ```
  The optional **value** parameter specifies the drawing target. When it is provided, graphics are rendered to the specified **PixelMap** object. If it is omitted, drawing occurs in the current rendering target.
  ```
  Shape() {
    Rect().width(300).height(50)
  }
  ```
- Using a standalone drawing component for a specific geometric shape. Seven shapes are supported: [Circle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-circle), [Ellipse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-ellipse), [Line](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-line), [Polyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-polyline), [Polygon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-polygon), [Path](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-path), and [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-rect). The following uses the **Circle** API as an example:
  ```
  Circle(value?: { width?: string | number, height?: string | number })
  ```
  This API draws a circle where the diameter is determined by the smaller of the width and height values.
  ```
  Circle({ width: 150, height: 150 })
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/q1MmnBh5Sg-IkcmT6cad1w/en-us_image_0000002828549169.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C6637E00C2C40CE0106906577C8490FF8145939B3418E8BA3CF5C6DF75EA5B9)

#### Shape Viewport

```
viewPort(value: { x?: number | string, y?: number | string, width?: number | string, height?: number | string })
```

Creates a viewport, which is a rectangle in the user space that maps to the view boundary established for the associated SVG element. Among the four optional parameters, **x** and **y** represent the coordinates of the upper left corner of the viewport, and **width** and **height** represent the size of the viewport.

The following examples demonstrate how to use **viewPort**:

- Scaling graphics with **viewPort**:
  ```
  class Tmp {
    public x: number = 0;
    public y: number = 0;
    public width: number = 75;
    public height: number = 75;
  }
  
  class TmpOne {
    public x: number = 0;
    public y: number = 0;
    public width: number = 300;
    public height: number = 300;
  }
  
  @Entry
  @Component
  struct ViewPort1 {
    viep: Tmp = new Tmp();
    viep1: TmpOne = new TmpOne();
  
    build() {
      Column() {
        // Draw a circle whose width and height are both 75.
        // Replace $r('app.string.OriginalSizeCircle') with the actual resource file. In this example, the value in the resource file is "Original-size Circle component."
        Text($r('app.string.OriginalSizeCircle')).margin({ top: 20 })
        Circle({ width: 75, height: 75 }).fill('rgb(39, 135, 217)')
  
        Row({ space: 10 }) {
          Column() {
          // Create a Shape component with a width and height of 150, a cyan background, and a viewPort with a width and height of 75.
            // Fill the viewport with a blue rectangle and draw a 75-diameter circle in the viewport.
            // After the drawing is complete, the viewport is scaled up to match the component size.
            // Replace $r('app.string.EnlargedCircle') with the actual resource file. In this example, the value in the resource file is "Enlarged Circle component within the shape."
            Text($r('app.string.EnlargedCircle'))
            Shape() {
              Rect().width('100%').height('100%').fill('rgb(39, 135, 217)')
              Circle({ width: 75, height: 75 }).fill('rgb(213, 213, 213)')
            }
            .viewPort(this.viep)
            .width(150)
            .height(150)
            .backgroundColor('rgb(23, 169, 141)')
          }
  
          Column() {
            // Create a Shape component with a width and height of 150, a cyan background, and a viewPort with a width and height of 300.
            // Fill the viewPort with a gray rectangle, and draw a circle with a diameter of 75 in the viewPort.
            // After the drawing is complete, the viewport is scaled down to match the component size.
            // Replace $r('app.string.ShrunkCircle') with the actual resource file. In this example, the value in the resource file is "Reduced Circle component within the shape."
            Text($r('app.string.ShrunkCircle'))
            Shape() {
              Rect().width('100%').height('100%').fill('rgb(213, 213, 213)')
              Circle({ width: 75, height: 75 }).fill('rgb(39, 135, 217)')
            }
            .viewPort(this.viep1)
            .width(150)
            .height(150)
            .backgroundColor('rgb(23, 169, 141)')
          }
        }
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/rqiRSbNnRXyhVO4pC4snrg/en-us_image_0000002828669095.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BF1AF336331293276899D39F6CE5EC654B9F2A1E61E2324C1262331B0BC3661)
- Create a **Shape** component with a 300 x 300 size and yellow background. Set the viewport to 300 x 300. Fill the viewport with a blue rectangle and draw a 75-radius circle in the viewport.
  ```
  class TmpTwo {
    public x: number = 0;
    public y: number = 0;
    public width: number = 300;
    public height: number = 300;
  }
  
  @Entry
  @Component
  struct ViewPort2 {
    viep: TmpTwo = new TmpTwo();
  
    build() {
      Column() {
        Shape() {
          Rect().width('100%').height('100%').fill('#0097D4')
          Circle({ width: 150, height: 150 }).fill('#E87361')
        }
        .viewPort(this.viep)
        .width(300)
        .height(300)
        .backgroundColor('#F5DC62')
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/zMI0Ufn7TYKdPXnN9UQM8Q/en-us_image_0000002800269212.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=8722B2CDA3ADA86397C9929AE3B667E715E6479BABE07A1ABCE17AF1AD6D8479)
- Create a **Shape** component with a 300 x 300 size and yellow background. Set the viewport to 300 x 300. Fill the viewport with a blue rectangle and draw a 75-radius circle in the viewport. Then, apply a translation of 150 units right and 150 units down to the viewport.
  ```
  class TmpThree {
    public x: number = -150;
    public y: number = -150;
    public width: number = 300;
    public height: number = 300;
  }
  
  @Entry
  @Component
  struct ViewPort3 {
    viep: TmpThree = new TmpThree();
  
    build() {
      Column() {
        Shape() {
          Rect().width('100%').height('100%').fill('#0097D4')
          Circle({ width: 150, height: 150 }).fill('#E87361')
        }
        .viewPort(this.viep)
        .width(300)
        .height(300)
        .backgroundColor('#F5DC62')
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/2bEp2cN4Tm6Mxh9b8JKA3g/en-us_image_0000002800109274.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=0597A92D741D80375F17246344110848026094437B3F12D8884A1F1858FD583E)

#### Setting Styles

The example uses the **commands** parameter to define the path. For detailed syntax rules of this parameter, see [SVG Path Syntax](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-path#svg-path-syntax).

You can customize the component style by setting various style attributes.

- Use [fill](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-common#fill) to set the fill color of the component.
  ```
  Path()
    .width(100)
    .height(100)
    .commands('M150 0 L300 300 L0 300 Z')
    .fill('#E87361')
    .strokeWidth(0)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/KW1gI6jaR5Gqbh71Crtotg/en-us_image_0000002828549171.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4BA1453D7DE95A710FB5432851A39E58FC58074925A1F9DEFDF0078C7EF6014)
- Use [stroke](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-common#stroke) to set the stroke color of the component.
  ```
  Path()
    .width(100)
    .height(100)
    .fillOpacity(0)
    .commands('M150 0 L300 300 L0 300 Z')
    .stroke(Color.Red)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/skSHuWQ3R-SrluSqvb6lFQ/en-us_image_0000002828669097.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A1FAB441A68AF34DA4A44C5C9A45CA3B73A75C34F5E8F19C041EC098E69ACE4)
- Use [strokeOpacity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-common#strokeopacity) to set the stroke opacity.
  ```
  Path()
    .width(100)
    .height(100)
    .fillOpacity(0)
    .commands('M150 0 L300 300 L0 300 Z')
    .stroke(Color.Red)
    .strokeWidth(10)
    .strokeOpacity(0.2)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/bvKU4-KLQNqYNCkuTUyEEQ/en-us_image_0000002800269214.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=A350952BBB0445286C04EE081E50D15C731CCA4DB9F068A7E97591391001FFD8)
- Use [strokeLineJoin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-common#strokelinejoin) to set the stroke line join style. The line join style can be **Bevel** (using beveled connection path segments), **Miter** (using mitered connection path segments), or **Round** (using rounded connection path segments).
  ```
  Polyline()
    .width(100)
    .height(100)
    .fillOpacity(0)
    .stroke(Color.Red)
    .strokeWidth(8)
    .points([[20, 0], [0, 100], [100, 90]])
    // Set the join style of the stroke to Round.
    .strokeLineJoin(LineJoinStyle.Round)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/hYQ5IK9jQRGdSCglS5XKhQ/en-us_image_0000002800109276.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E7F66D315F33E248FAAE292D0B9E73E5A0A82DBDB62F4432167E7434B3C3D7E)
- Use [strokeMiterLimit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-common#strokemiterlimit) to set the maximum ratio between the miter length and stroke width.
  The miter length represents the distance from the outer corner point to the inner corner point, while the stroke width is defined by the [strokeWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-common#strokewidth) attribute.
  The value of **strokeMiterLimit** must be greater than or equal to **1**, and it takes effect only when [strokeLineJoin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-common#strokelinejoin) is set to **LineJoinStyle.Miter**.
  ```
  Polyline()
    .width(100)
    .height(100)
    .fillOpacity(0)
    .stroke(Color.Red)
    .strokeWidth(10)
    .points([[20, 0], [20, 100], [100, 100]])
    // Set the join style of the stroke to Miter.
    .strokeLineJoin(LineJoinStyle.Miter)
    // Set the maximum ratio between the miter length and stroke width.
    .strokeMiterLimit(1 / Math.sin(45 * Math.PI / 180))
  Polyline()
    .width(100)
    .height(100)
    .fillOpacity(0)
    .stroke(Color.Red)
    .strokeWidth(10)
    .points([[20, 0], [20, 100], [100, 100]])
    .strokeLineJoin(LineJoinStyle.Miter)
    .strokeMiterLimit(1.42)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/WDjwJh29SkGvq6mbG_ml_g/en-us_image_0000002828549173.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=E88A4D0EAFB2066A3CAFCDCE9358084F52E222F1DBEDF222325E98FDD881E3CB)
- Use [antiAlias](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-common#antialias) to set whether anti-aliasing is enabled. The default value is **true** (anti-aliasing enabled).
  ```
  // Enable anti-aliasing.
  Circle()
    .width(150)
    .height(200)
    .fillOpacity(0)
    .strokeWidth(5)
    .stroke(Color.Black)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/GqKEZcJpSkyeVriI-KygrA/en-us_image_0000002828669099.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=4157B1386BF8D45EE340349F37D759B444C5AE2B9C3D784A19F7BDE30532EC1E)
  ```
  // Disable anti-aliasing.
  Circle()
    .width(150)
    .height(200)
    .fillOpacity(0)
    .strokeWidth(5)
    .stroke(Color.Black)
    .antiAlias(false)
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/Jt5uu6brRuaKk89VUzSs1g/en-us_image_0000002800269216.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFC682AFD4141BA4A85DBE0FC9900BF539A9DA64494D9748BEB05BC58347B906)
- Use [mesh](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-shape#mesh8) to set the mesh effect, applying localized image deformation.
  The example uses the **commands** parameter to define the path. For detailed syntax rules of this parameter, see [SVG Path Syntax](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-path#svg-path-syntax).
  ```
  import { FrameNode, NodeController, RenderNode } from '@kit.ArkUI';
  import { image } from '@kit.ImageKit';
  import { drawing } from '@kit.ArkGraphics2D';
  
  let offCanvas: OffscreenCanvas = new OffscreenCanvas(150, 150);
  let ctx = offCanvas.getContext('2d');
  
  class DrawingRenderNode extends RenderNode {
  
    async draw(context: DrawContext) {
      const canvas = context.canvas;
      let pixelMap = ctx.getPixelMap(0, 0, 150, 150);
      const brush = new drawing.Brush(); // Only brush is supported. There is no drawing effect when pen is used.
      canvas.attachBrush(brush);
      let verts: number[] = [0, 0, 410, 0, 50, 0, 0, 180, 50, 180, 410, 180, 0, 360, 410, 360, 50, 360];
      canvas.drawPixelMapMesh(pixelMap, 2, 2, verts, 0, null, 0);
      canvas.detachBrush();
    }
  }
  
  const renderNode = new DrawingRenderNode();
  renderNode.frame = {
    x: 0,
    y: 0,
    width: 150,
    height: 150
  };
  
  class MyNodeController extends NodeController {
    private rootNode: FrameNode | null = null;
  
    makeNode(uiContext: UIContext): FrameNode | null {
      this.rootNode = new FrameNode(uiContext);
  
      const rootRenderNode = this.rootNode.getRenderNode();
      if (rootRenderNode !== null) {
        rootRenderNode.appendChild(renderNode);
      }
      return this.rootNode;
    }
  }
  
  @Entry
  @Component
  struct Mesh {
    private myNodeController: MyNodeController = new MyNodeController();
    @State showShape: boolean = false;
    @State pixelMap: image.PixelMap | undefined = undefined;
    @State shapeWidth: number = 150;
    @State strokeWidth: number = 1;
    @State meshArray: Array<number> = [0, 0, 50, 0, 410, 0, 0, 180, 50, 180, 410, 180, 0, 360, 50, 360, 410, 360];
  
    aboutToAppear(): void {
      // Replace 'resources/base/media/image.png' with the image resource file you use.
      let img: ImageBitmap = new ImageBitmap('resources/base/media/image.png');
      ctx.drawImage(img, 0, 0, 100, 100);
      this.pixelMap = ctx.getPixelMap(0, 0, 150, 150);
    }
  
    build() {
      Column() {
        Image(this.pixelMap)
          .backgroundColor('#86C5E3')
          .width(150)
          .height(150)
          .onClick(() => {
            // Replace 'resources/base/media/image.png' with the image resource file you use.
            let img: ImageBitmap = new ImageBitmap('resources/base/media/image.png');
            ctx.drawImage(img, 0, 0, 100, 100);
            this.pixelMap = ctx.getPixelMap(1, 1, 150, 150);
            this.myNodeController.rebuild();
            this.strokeWidth += 1;
          })
  
        NodeContainer(this.myNodeController)
          .width(150)
          .height(150)
          .backgroundColor(Color.Grey)
          .onClick(() => {
            this.meshArray = [0, 0, 50, 0, 410, 0, 0, 180, 50, 180, 410, 180, 0, 360, 50, 360, 410, 360];
          })
        Button('change mesh')
          .margin(5)
          .onClick(() => {
            this.meshArray = [0, 0, 410, 0, 50, 0, 0, 180, 50, 180, 410, 180, 0, 360, 410, 360, 50, 360];
          })
        Button('Show Shape')
          .margin(5)
          .onClick(() => {
            this.showShape = !this.showShape;
          })
  
        if (this.showShape) {
          Shape(this.pixelMap) {
            Path().width(150).height(60).commands('M0 0 L400 0 L400 150 Z')
          }
          .fillOpacity(0.2)
          .backgroundColor(Color.Grey)
          .width(this.shapeWidth)
          .height(150)
          .mesh(this.meshArray, 2, 2)
          .fill(0x317AF7)
          .stroke(0xEE8443)
          .strokeWidth(this.strokeWidth)
          .strokeLineJoin(LineJoinStyle.Miter)
          .strokeMiterLimit(5)
  
          Shape(this.pixelMap) {
            Path().width(150).height(60).commands('M0 0 L400 0 L400 150 Z')
          }
          .fillOpacity(0.2)
          .backgroundColor(Color.Grey)
          .width(this.shapeWidth)
          .height(150)
          .fill(0x317AF7)
          .stroke(0xEE8443)
          .strokeWidth(this.strokeWidth)
          .strokeLineJoin(LineJoinStyle.Miter)
          .strokeMiterLimit(5)
          .onDragStart(() => {
          })
  
          // The mesh attribute only takes effect when a PixelMap object is passed to the Shape component.
          Shape() {
            Path().width(150).height(60).commands('M0 0 L400 0 L400 150 Z')
          }
          .fillOpacity(0.2)
          .backgroundColor(Color.Grey)
          .width(this.shapeWidth)
          .height(150)
          .mesh(this.meshArray, 2, 2)
          .fill(0x317AF7)
          .stroke(0xEE8443)
          .strokeWidth(this.strokeWidth)
          .strokeLineJoin(LineJoinStyle.Miter)
          .strokeMiterLimit(5)
          .onClick(() => {
            this.pixelMap = undefined;
          })
        }
      }
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/z3-3rHf7RvmmFCo1HCI3xg/en-us_image_0000002800109278.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF4B92799E040F66979E740DD565330458861CC2D2A9B1FE06E3A845EBC9EA36)

#### Example Scenario

#### Drawing a Closed Path

Draw a closed path at the point (-80, -5) of the shape, with fill color rgb(213, 213, 213), line width 3, stroke color rgb(39, 135, 217), and miter join style (default value).

The example uses the **commands** parameter to define the path. For detailed syntax rules of this parameter, see [SVG Path Syntax](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-path#svg-path-syntax).

```
@Entry
@Component
struct ShapeExample {
  build() {
    Column({ space: 10 }) {
      Shape() {
        Path().width(200).height(60).commands('M0 0 L400 0 L400 150 Z')
      }
      .viewPort({
        x: -80,
        y: -5,
        width: 500,
        height: 300
      })
      .fill('rgb(213, 213, 213)')
      .stroke('rgb(39, 135, 217)')
      .strokeWidth(3)
      .strokeLineJoin(LineJoinStyle.Miter)
      .strokeMiterLimit(5)
    }.width('100%').margin({ top: 15 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/jlDGwrBlSz-EgYIFDx7EDg/en-us_image_0000002828549175.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D1376250DBDCFE520ABD6D047B2426C85F29471113391B6AEA7779A53430AB4)

#### Drawing a Circle and Ring

Draw a circle with a diameter of 150, and a ring with a diameter of 150 and a red dotted border. If the width and height differ, the drawing component will use the shorter side as the actual diameter.

In this example, the red dotted ring is implemented by setting the stroke dash pattern using the **strokeDashArray** attribute. For details about the **strokeDashArray** attribute, see [strokeDashArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-common#strokedasharray).

```
@Entry
@Component
struct CircleExample {
  build() {
    Column({ space: 10 }) {
      // Draw a circle whose diameter is 150.
      Circle({ width: 150, height: 150 })
      // Draw a ring with a diameter of 150 and a red dotted border.
      Circle()
        .width(150)
        .height(200)
        .fillOpacity(0)
        .strokeWidth(3)
        .stroke(Color.Red)
        .strokeDashArray([1, 2])
      // ...
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/Og5ASDp9S5ioZj5okCEtsg/en-us_image_0000002828669101.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3BC171F4E202E2600EC3BEFDD77FF4F873693D047EE482751349791880E3E86)

#### UI Visual Attribute Effects

Universal attributes such as [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor) and [linearGradient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-gradient-color#lineargradient) are applied to the component's background area, not its content area.

```
@Entry
@Component
struct CircleExample {
  build() {
    Column({ space: 10 }) {
      // ...
      // Draw a circle whose diameter is 150.
      Circle()
        .width(150)
        .height(200)
        .backgroundColor(Color.Pink) // This applies to 150 x 200 rectangular background, not the circular content area.
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/9AVTdCaBShGXc7HawJ6nBQ/en-us_image_0000002800269218.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=3120FB0DD39C8C5872E28F1F4700C39051CFDB633F33DF9CF7699F8EC97AB792)
