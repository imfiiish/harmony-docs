---
title: "Overview of Graphics Drawing and Display"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphic-drawing-overview
fileName: graphic-drawing-overview
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Graphics Drawing and Display"
updated: "2026-12-02 11:47:07"
---
# Overview of Graphics Drawing and Display

#### Overview

During application development, you often need to draw different elements. Typically, you can use ArkUI components to draw the desired elements or effects. However, sometimes these components cannot meet the needs for custom graphics or effects. In such cases, you can turn to the Drawing module for flexible custom drawing. In addition, ArkUI components can be directly displayed on the screen, while Drawing focuses more on drawing and requires other modules to display the drawing results on the screen.

#### Drawing Capabilities and Workflow

**Figure 1** Main capabilities of graphics drawing

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/Fifl_rwPQUG-ty7oMFGxfQ/en-us_image_0000002800110118.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=3275F6F76BDDB60FB78AB177E06524B607C06FD1E76156996021FD96AEA9AD48)

ArkGraphics 2D provides a series of flexible and diversified graphics drawing APIs based on the 2D image rendering engine. The APIs are classified into canvas operations, drawing effects, and primitive drawing. The preceding figure shows the key capabilities supported by each part. More capabilities may be supported in the future. For details, see the corresponding API reference.

Canvas operations, drawing effects, and primitive drawing are also key steps and processes for implementing graphics drawing. For details, see the following figure.

**Figure 2** Workflow of graphics drawing

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/HMhc-2_dSVeqYe836W7LzA/en-us_image_0000002828550015.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEE6FCA89442AFA04EC112A24242F3E93B9EEC92129009AF9C4C8FD9E8C948F4)

The 2D graphics drawing process is similar to the actual drawing process. The preceding figure uses the drawing of a rotated red filled rectangle as an example to describe the graphics drawing workflow. The procedure is as follows:

1. **(Mandatory) Create a canvas**: The canvas is the carrier of graphics drawing and is the most critical part. Before drawing graphics, you need to create a canvas to ensure that the graphics can be carried and then perform subsequent settings and operations.
2. **(Optional) Perform canvas operations**: After a canvas is created, you can perform operations on the canvas, such as clipping, rotation, and scaling. This step is optional. You can perform canvas operations as needed.
3. **(Optional) Set the drawing effect**: The drawing effect is implemented through the brush and pen. The pen is used for the outline of the graphics, and the brush is used for the internal area of the graphics. You can use brushes and pens to implement various fill and stroke effects. You can set related effects based on the specific UI effect and requirements. If no drawing effect is set, the default drawing effect is used.
4. **(Mandatory) Draw primitives**: The last step of drawing graphics is to draw primitives. No matter how complex the graphics are, they are different combinations of basic primitives. ArkGraphics 2D supports the drawing of multiple primitives. After creating a canvas and completing related operations and settings, you can select the corresponding primitives to complete the drawing process.

#### Displaying the Drawing Result

The preceding content describes the main drawing capabilities and workflow of ArkGraphics 2D based on the 2D image rendering engine. After drawing is complete based on the canvas, you need to display the drawing result on the screen to implement the visible graphical UI content on the screen.

The drawing display modes are as follows:

1. Displaying on the screen through [RenderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode) (ArkTS): Obtain the canvas through **RenderNode**, draw the canvas, and display the drawing result on the screen through **RenderNode**. For details, see [Obtaining a Canvas and Displaying Drawing Results (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/canvas-get-result-draw-arkts#obtaining-a-canvas-that-can-be-directly-displayed).
2. Displaying the drawing result on the screen through XComponent (C/C++): Create a canvas, draw the canvas, copy the drawing result to the buffer, and display the drawing result on the screen through XComponent. For details, see [Obtaining a Canvas and Displaying Drawing Results (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/canvas-get-result-draw-c#obtaining-a-canvas-that-can-be-directly-displayed).

#### Relationship with the Canvas Component

The [Canvas component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas) also has the self-drawing capability. There are two sets of APIs: [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d)/[OffscreenCanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-offscreencanvasrenderingcontext2d) and [DrawingRenderingContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawingrenderingcontext). The content drawn by the two sets of drawing APIs can be displayed on the bound Canvas component.

**CanvasRenderingContext2D** encapsulates the native Drawing APIs of ArkGraphics 2D based on the W3C standard, which facilitates the reuse of the drawing logic of web applications. Therefore, **CanvasRenderingContext2D** is applicable to scenarios such as web applications and games, prototyping, data visualization, online drawing boards, teaching tools, and creative applications.

The [Canvas component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas) also uses the [Native Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing) APIs at the underlying layer to implement drawing functionality, so there is no essential difference in drawing capabilities between the two. However, due to the multi-layer encapsulation, the Canvas component is less capable than the Native Drawing Canvas ([drawing_canvas.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-canvas-h)) in terms of hardware proximity. Therefore, for scenarios with high performance requirements, complex drawing, or strong hardware dependency, such as professional graphics processing software, desktop or mobile apps, using the Canvas component for drawing may cause performance issues like stuttering and frame drops. In such cases, you can use the self-drawing capability of the Native Drawing APIs to ensure the drawing performance of your app.

#### Constraints

The unit used during graphics drawing is pixel (px).

#### Sample Code

- Drawing (ArkTS)
- Drawing (C/C++)
