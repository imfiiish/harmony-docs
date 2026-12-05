---
title: "Page Turning in a Reader"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-reader-page-flip
fileName: bpta-reader-page-flip
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > News Reading"
updated: "2026-11-23 13:52:22"
---
# Page Turning in a Reader

#### Overview

In a text reader app, different page turning effects can be used to display page changes. Generally, the following page turning effects are available:

- Vertical page turning: allows users to swipe the page up or down to read ebooks, long articles, and the like.
- Horizontal page turning: allows users to swipe the page to the left to display the next page or swipe the page to the right to display the previous page, offering a coherent transition effect.
- Physical-like page flip: simulates the physical act of turning a page in a book and shows the bent page effect through setting the arc deformation and shadow projection of the page edge, providing an immersive reading experience.

This topic describes how to implement the preceding page turning effects through the development process and examples.

#### Vertical Page Turning

#### Scenario

When users swipe pages up, the current page content exits through the top edge while the next page content enters from the bottom, and vice versa. The implementation effect is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/buS1myqvTY6g8FYfrpyNbg/en-us_image_0000002795564540.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FC529589F467A4D8771640542CF52E04A2E89892898B5812B81C5AEFF7B9719)

#### How to Implement

Use the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component to enable the content to slide up and down. Use the [ListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem) component to store the content of each page. You can customize the page content. This topic uses the **Text** component to display the page content.

#### How to Develop

1. Construct mock data.
  ```
  // entry/src/main/ets/view/UpDownFlipPage.ets
  @Link currentPageNum: number;
  private data: BasicDataSource = new BasicDataSource([]);
  // ...
  aboutToAppear(): void {
    for (let i = Constants.PAGE_FLIP_PAGE_START; i <= Constants.PAGE_FLIP_PAGE_END; i++) {
      this.data.pushItem(Constants.PAGE_FLIP_RESOURCE + i.toString());
    }
    // ...
  }
  ```
2. Use the List component to implement the vertical page turning effect.
  ```
  // entry/src/main/ets/view/UpDownFlipPage.ets
  List({ initialIndex: this.currentPageNum - 1, scroller: this.scroller }) {
    LazyForEach(this.data, (item: string) => {
      ListItem() {
        Text($r(item))
        // ...
      }
    }, (item: string, index: number) => index + JSON.stringify(item))
  }
  // ...
  .onScrollIndex((firstIndex: number) => {
    this.currentPageNum = firstIndex + 1;
  })
  ```

#### Horizontal Page Turning

#### Scenario

This effect simulates card switching. The previous page enters from the left edge and completely covers the current page, which then exits from the other side of the screen. During the transition, the page moves as a whole plane without bending or folding. The implementation effect is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/KveF95ihSzeFgfGFFfQt7g/en-us_image_0000002823964599.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B904320C06656B2280FB037A451EB6986F8EBA841CBD2822014DEAEB04BD3007)

#### How to Implement

Use the [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) container to store pages 1, 2, and 3, and the [translate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#translate) attribute to move the upper-layer page to the left edge by the screen width. Use the [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture) event to determine the pan gesture direction and figure movement distance. Based on the results, page 1 slides rightwards into the screen or page 2 slides leftwards out of the screen. After the pan gesture ends, use [explicit animation (animateTo)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation) to move the page to the window edge and re-render pages 1, 2, and 3.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/oPtM53cnRp6vj4G6aJlpwA/en-us_image_0000002823964597.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEFD6E08C79FFDA13AB0C9DB1CAE75FBFDCDBBC1330FF00FA5FA9289CD9B0AD2)

#### How to Develop

1. Use the Stack container to store three pages and move the upper-layer page to the left out of the screen.
  ```
  // entry/src/main/ets/view/CoverFlipPage.ets
  @Component
  export struct CoverFlipPage {
    // ...
    @State offsetX: number = 0;
    @State screenW: number = 0;
    // ...
  
    build() {
      Stack() {
        // Next page.
        ReaderPage({ content: this.rightPageContent })
  
        // Current page.
        ReaderPage({ content: this.midPageContent })
          .translate({ x: this.offsetX >= Constants.PAGE_FLIP_ZERO ? Constants.PAGE_FLIP_ZERO : this.offsetX })
          // ...
  
        // Previous page, shift the window width to the left.
        ReaderPage({ content: this.leftPageContent })
          .translate({ x: -this.screenW + this.offsetX })
          // ...
      }
      // ...
    }
    // ...
  }
  ```
2. Obtain the finger movement distance via the pan gesture event and modify the state variable offsetX to refresh the page, thereby controlling the page movement. After the gesture ends, call the custom method pageAnimateTo() to execute the explicit animation and complete the remaining page sliding.
  ```
  // entry/src/main/ets/view/CoverFlipPage.ets
  .gesture(
    PanGesture(this.panOption)
      .onActionUpdate((event?: GestureEvent) => {
        // ...
          this.offsetX = event.offsetX;
          // ...
      })
      .onActionEnd(() => {
        // ...
          this.pageAnimateTo(false);
          // ...
      })
  )
  ```
3. Set the end value of offsetX in pageAnimateTo(). For the rightward gesture, the value is the screen width (screenW); for the leftward gesture, the value is the negative screen width (-screenW). With this setting, pageAnimateTo() automatically inserts a transition animation. After the animation is played, offsetX is reset to 0 in the onFinish() callback and the custom method simulatePageContent() is executed to update the data displayed on the ReaderPage component of each content page.
  ```
  // entry/src/main/ets/view/CoverFlipPage.ets
  private pageAnimateTo(isClick: boolean, isLeft?: boolean) {
    this.getUIContext().animateTo({
      duration: Constants.PAGE_FLIP_TO_AST_DURATION,
      curve: Curve.EaseOut,
      onFinish: () => {
        // ...
        this.offsetX = Constants.PAGE_FLIP_ZERO;
        this.simulatePageContent();
        // ...
      }
    }, () => {
      // ...
          this.offsetX = this.screenW;
          // ...
          this.offsetX = -this.screenW;
          // ...
    });
  }
  ```

#### Physical-like Page Flip

#### Scenario

This effect simulates the physical page flip experience of a paper book. When users drag the upper right or lower right corner of a page, the dragged page bends or folds with the movement of the finger. During the page flip, the back of the current page (a mirrored page) and the next page covered by the current page can be gradually displayed. The transition track is designed using the Bézier curve, and the shadow is used to enhance the three-dimensional effect. The implementation effect is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/G8M-Qn1BTKSERVCoWVsJbA/en-us_image_0000002795404600.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2FA5DC7A45E20C9FFE112D2697B1DD30AC11D80DA01E3464A9B8C7D6DA48010)

#### How to Implement

Based on the horizontal page turning effect, the physical-like page flip effect uses the system API to take a screenshot of the current page or previous page and save the screenshot as a pixelMap. The pixelMap is then passed to [@ohos.graphics.drawing (drawing module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-drawing) of ArkGraphics 2D to draw the current page, back page, and shadow. Page drawing is triggered by [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture). The system can obtain the position of the finger on the screen and use the position information to calculate the related points on which the page flip curve depends. When the gesture ends, a timer is used to simulate the touch point and trigger page drawing. The drawing is terminated based on the end condition.

**Implementation Key Points**

1. Control points for physical-like page flip: Physical-like page flip effect is implemented through the three areas showed in the figure below. To draw the curve and straight line, you need to calculate a group of specific coordinates. For details about the calculation formula, see the next section "How to Develop."
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/IhVHKl3HRw-p0gdC82PZeg/en-us_image_0000002824004583.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=2481EF11D98715B614A8B9BD01F25706E1AA499CCBA392E178C7A65F77460AED)
2. Curve drawing: Use the APIs of @ohos.graphics.drawing (drawing module) to draw a curve based on the coordinates. For example, use Path.lineTo() to connect line segments, Path.quadTo() to implement the quadratic Bézier curve, and Canvas.clipPath() to clip the canvas.
3. Content drawing: The content to draw comes from the pixelMap obtained by using the componentSnapshot.getSync() API of @ohos.arkui.componentSnapshot (component screenshot). Use the Canvas.drawPixelMapMesh() API of @ohos.graphics.drawing (drawing module) to implement the drawing.
4. Shadow rendering: Set ShaderEffect of @ohos.graphics.drawing (drawing module) for the brush and configure related parameters to draw the gradient shadow.

#### How to Develop

1. Implement the layout of the physical-like page flip effect.
  Same as the layout of the horizontal page turning effect, the current page and next page are overlapped in the screen area, and the previous page moves left out of the screen. However, the **NodeContainer** component is used for this effect. It is displayed when the pan gesture event is triggered to draw the physical-like page flip effect and is hidden when the effect ends.
  ```
  // entry/src/main/ets/view/EmulationFlipPage.ets
  Stack() {
    // Page area is the same as overlay page cover.
    ReaderPage({ content: this.rightPageContent })
  
    ReaderPage({ content: this.midPageContent })
      .translate({ x: this.offsetX >= Constants.PAGE_FLIP_ZERO ? Constants.PAGE_FLIP_ZERO : this.offsetX })
      .id('middlePage')// Mark the component ID and use it as a screenshot.
      // ...
  
    ReaderPage({ content: this.leftPageContent })
      .translate({ x: -this.screenW + this.offsetX })
      .id('leftPage') // Mark the component ID and use it as a screenshot.
  
    // Display when flipping pages, drawing the current or previous page.
    NodeContainer(this.myNodeController)
      .width(this.getUIContext().px2vp(this.windowWidth))
      .height(this.getUIContext().px2vp(this.windowHeight))
      .visibility(this.isNodeShow ? Visibility.Visible : Visibility.None)
  }
  ```
2. Implement pan gesture events.
  1. When the pan gesture event is triggered, the horizontal and vertical coordinates of the first touch point on the screen are recorded. The horizontal coordinate is used to determine the slide direction of the page when the gesture ends, and the vertical coordinate is used to determine the start position of the gesture (upper part, middle part, or lower part of the screen). Distinguish the physical-like page types during drawing.
    ```
    // entry/src/main/ets/view/EmulationFlipPage.ets
    build() {
      // ...
      Stack() {
        // ...
      }
      .gesture(
        PanGesture({ fingers: 1 })
          .onActionUpdate((event: GestureEvent) => {
            // ...
            if (this.panPositionX === 0) {
              this.initPanPositionX(tmpFingerInfo);
              return;
            }
            // ...
          })
          // ...
      )
      // ...
    }
    // ...
    private initPanPositionX(tmpFingerInfo: FingerInfo): void {
      this.panPositionX = tmpFingerInfo.localX;
      let panPositionY = this.getUIContext().vp2px(tmpFingerInfo.localY);
    
      // Obtain the position of the first touch point and determine the starting area for sliding.
      if (panPositionY < (this.windowHeight / 3)) {
        this.drawPosition = DrawPosition.DP_TOP;
      } else if (panPositionY >
        (this.windowHeight * 2 / 3)) {
        this.drawPosition = DrawPosition.DP_BOTTOM;
      } else {
        this.drawPosition = DrawPosition.DP_MIDDLE;
      }
    }
    ```
  2. In the onActionUpdate callback, when the coordinates of the second touch point are detected, compare the horizontal coordinate with that of the first touch point. If the value is greater than that of the first touch point, the gesture is rightward, and the previous page is captured to draw a physical-like page and cover the current page. If the value is less than that of the first touch point, the gesture is leftward, and the current page is captured to draw a physical-like page and hidden, and the next page is displayed. Set the NodeContainer component to the visible state.
    ```
    // entry/src/main/ets/view/EmulationFlipPage.ets
    build() {
      // ...
      Stack() {
        // ...
      }
      .gesture(
        PanGesture({ fingers: 1 })
          .onActionUpdate((event: GestureEvent) => {
            // ...
            // Perform a check before starting to draw.
            if (!this.isDrawing) {
              // ...
              this.firstDrawingInit(tmpFingerInfo);
            }
            // ...
          })
          // ...
      )
      // ...
    }
    // ...
    private firstDrawingInit(tmpFingerInfo: FingerInfo): void {
      // The initial sliding direction of the page is used to determine whether to continue or cancel flipping forward or backward.
      if (this.panPositionX < tmpFingerInfo.localX) {
        // When flipping forward, take a screenshot of the previous page, and the flipping type is middle flipping.
        this.pageMoveForward = MoveForward.MF_FORWARD;
        this.snapPageId = 'leftPage';
        this.drawPosition = DrawPosition.DP_MIDDLE
      } else {
        // When flipping back, take a screenshot of the current page and hide it.
        this.pageMoveForward = MoveForward.MF_BACKWARD;
        this.snapPageId = 'middlePage';
        this.isMiddlePageHide = true;
      }
    
      // Take a screenshot after confirming the sliding direction of the page.
      if (this.pagePixelMap) {
        this.pagePixelMap.release();
      }
      try {
        this.pagePixelMap = this.getUIContext().getComponentSnapshot().getSync(this.snapPageId);
      } catch (error) {
        hilog.error(0x0000, 'EmulationFlip',
          `getComponentSnapshot().getSync failed. Cause: ${JSON.stringify(error)}`)
      }
      this.isDrawing = true;
      this.isNodeShow = true;
    }
    ```
  3. Convert the obtained horizontal and vertical coordinates to the values in px for drawing the physical-like page, and save the data to AppStorage. Compare the current horizontal coordinate with the previous one to determine the gesture direction, that is, the direction of page flip when the gesture ends. Record the current horizontal coordinate. Call the newRectNode() method to update the NodeContainer component.
    ```
    // entry/src/main/ets/view/EmulationFlipPage.ets
    build() {
      // ...
      Stack() {
        // ...
      }
      .gesture(
        PanGesture({ fingers: 1 })
          .onActionUpdate((event: GestureEvent) => {
            // ...
            // Execute drawing.
            this.drawing(tmpFingerInfo);
          })
          // ...
      )
      // ...
    }
    // ...
    private drawing(tmpFingerInfo: FingerInfo): void {
      // Determine the latest sliding direction of the gesture, and after releasing the gesture,
      // combine it with the sliding direction of the page to determine whether to flip or cancel.
      if (this.panPositionX < tmpFingerInfo.localX) {
        this.gestureMoveForward = MoveForward.MF_FORWARD;
        this.panPositionX = tmpFingerInfo.localX;
      } else {
        this.gestureMoveForward = MoveForward.MF_BACKWARD;
        this.panPositionX = tmpFingerInfo.localX;
      }
      AppStorage.setOrCreate('drawState', DrawState.DS_MOVING);
    
      // Convert to px units.
      this.positionX = this.getUIContext().vp2px(tmpFingerInfo.localX);
      this.positionY = this.getUIContext().vp2px(tmpFingerInfo.localY);
      AppStorage.setOrCreate('positionX', this.positionX);
      AppStorage.setOrCreate('positionY', this.positionY);
    
      // Execute drawing.
      this.newRectNode();
    }
    ```
3. Draw the physical-like page.
  1. The NodeContainer component controller clears all nodes and adds rendering nodes, which are used to draw the physical-like page.
    ```
    // entry/src/main/ets/view/EmulationFlipPage.ets
    newRectNode() {
      // Creates a RectRenderNode object.
      const rectNode = new RectRenderNode();
      // ...
      this.myNodeController.clearNodes();
      this.myNodeController.addNode(rectNode);
    }
    ```
  2. When RenderNode is used for drawing, the draw() method is called. Then the init() method is called to obtain the horizontal and vertical coordinates of the touch point saved in AppStorage, determine the start position of the gesture, and calculate the coordinates required for drawing the physical-like page and values required for drawing shadows. Calculate the coordinates of page corner point A based on the touch point of the gesture, and set the vertical coordinate range of point A to control the effect of page flip. Save the vertical coordinate of point A. For details about how to calculate each point, see the following sample code. After the calculation is complete, check whether the area with the page flip effect is still within the screen area and save the check result.
    ```
    // entry/src/main/ets/viewmodel/PageNodeController.ets
    export class RectRenderNode extends RenderNode {
      // ...
      draw(context: DrawContext): void {
        const canvas = context.canvas;
    
        // Initialize data.
        init();
        // ...
      }
    }
    // ...
    /**
     * Initialize data.
     */
    function init(): void {
      // ...
      // Obtain touch points.
      let x: number = AppStorage.get('positionX') as number;
      let y: number = AppStorage.get('positionY') as number;
      let viewWidth: number = AppStorage.get('windowWidth') as number;
      let viewHeight: number = AppStorage.get('windowHeight') as number;
      pointA = new MyPoint(x, y);
      // ...
      let touchPoint = new MyPoint(x, y);
      let drawState: number = AppStorage.get('drawState') as number;
      let drawStartPosition: number = AppStorage.get('drawPosition') as number;
    
      // Determine the area where sliding begins.
      if (DrawPosition.DP_TOP === drawStartPosition) {
        // The touch point is at the top.
        pointF = new MyPoint(viewWidth, 0);
        if (drawState !== DrawState.DS_RELEASE) {
          calcPointAByTouchPoint(touchPoint);
        }
      } else if (DrawPosition.DP_BOTTOM === drawStartPosition) {
        // The touch point is below.
        pointF = new MyPoint(viewWidth, viewHeight);
        if (drawState !== DrawState.DS_RELEASE) {
          calcPointAByTouchPoint(touchPoint);
        }
      } else {
        // The touch point is in the middle.
        pointA.y = viewHeight - 1;
        pointF.x = viewWidth;
        pointF.y = viewHeight;
      }
      // Saves the y-coordinate of point A.
      AppStorage.setOrCreate<number>('flipPositionY', pointA.y);
    
      // Calculate all path points.
      calcPointsXY();
    }
    
    /**
     * Calculate the y-coordinate of point A based on the touch point.
     * @param touchPoint Touch point.
     */
    function calcPointAByTouchPoint(touchPoint: MyPoint): void {
      let viewWidth: number = AppStorage.get('windowWidth') as number;
      let viewHeight: number = AppStorage.get('windowHeight') as number;
      let r = Constants.SIXTY_PERCENT * viewWidth;
      pointA.x = touchPoint.x;
    
      // Reset the y value and restrict the region where the y value is located.
      if (pointF.y === viewHeight) {
        let tmpY = viewHeight - Math.abs(Math.sqrt(Math.pow(r, 2) - Math.pow(touchPoint.x - (viewWidth - r), 2)))
        pointA.y = touchPoint.y >= tmpY ? touchPoint.y : tmpY;
      } else {
        let tmpY = Math.abs(Math.sqrt(Math.pow(r, 2) - Math.pow(touchPoint.x - (viewWidth - r), 2)))
        pointA.y = touchPoint.y >= tmpY ? tmpY : touchPoint.y;
      }
    }
    
    /**
     * Calculate the coordinates of each path point.
     */
    function calcPointsXY(): void {
      pointG.x = (pointA.x + pointF.x) / 2;
      pointG.y = (pointA.y + pointF.y) / 2;
    
      pointE.x = pointG.x - (pointF.y - pointG.y) * (pointF.y - pointG.y) / (pointF.x - pointG.x);
      pointE.y = pointF.y;
    
      pointH.x = pointF.x;
      pointH.y = pointG.y - (pointF.x - pointG.x) * (pointF.x - pointG.x) / (pointF.y - pointG.y);
    
      pointC.x = pointE.x - (pointF.x - pointE.x) / 2;
      pointC.y = pointF.y;
    
      pointJ.x = pointF.x;
      pointJ.y = pointH.y - (pointF.y - pointH.y) / 2;
    
      pointB = getIntersectionPoint(pointA, pointE, pointC, pointJ);
      pointK = getIntersectionPoint(pointA, pointH, pointC, pointJ);
    
      pointD.x = (pointC.x + 2 * pointE.x + pointB.x) / 4;
      pointD.y = (2 * pointE.y + pointC.y + pointB.y) / 4;
    
      pointI.x = (pointJ.x + 2 * pointH.x + pointK.x) / 4;
      pointI.y = (2 * pointH.y + pointJ.y + pointK.y) / 4;
    
      //Calculate the distance from point d to line ae and use it to draw shadows.
      let lA: number = pointA.y - pointE.y;
      let lB: number = pointE.x - pointA.x;
      let lC: number = pointA.x * pointE.y - pointE.x * pointA.y;
      lPathAShadowDis = Math.abs((lA * pointD.x + lB * pointD.y + lC) / Math.hypot(lA, lB));
    
      // Calculate the distance from point i to ah and use it to draw shadows.
      let rA: number = pointA.y - pointH.y;
      let rB: number = pointH.x - pointA.x;
      let rC: number = pointA.x * pointH.y - pointH.x * pointA.y;
      rPathAShadowDis = Math.abs((rA * pointI.x + rB * pointI.y + rC) / Math.hypot(rA, rB));
    
      // Check if the drawing area is still in the window. If it is not in the window, the drawing ends.
      if (!checkDrawingAreaInWindow()) {
        AppStorage.setOrCreate('isFinished', true);
      }
    }
    ```
  3. Configure the shaderEffect required for drawing the shadow based on the values calculated in the previous step, and use the canvas and brush to draw the shadow.
    ```
    // entry/src/main/ets/viewmodel/PageNodeController.ets
    export class RectRenderNode extends RenderNode {
      // ...
      draw(context: DrawContext): void {
        const canvas = context.canvas;
    
        // ...
        // Draw the shadow shown on the next page.
        drawPathBShadow(canvas);
        // ...
      }
    }
    // ...
    /**
     * Draw the shadow shown on the next page.
     *
     * @param canvas canvas
     */
    function drawPathBShadow(canvas: drawing.Canvas) {
      canvas.save()
      // Gradient color array.
      let deepColor: number = 0xff111111;
      let lightColor: number = 0x00111111;
      let gradientColors: number[] = [deepColor, lightColor];
      let viewWidth: number = AppStorage.get('windowWidth') as number;
      let viewHeight: number = AppStorage.get('windowHeight') as number;
    
      // The distance from A to F.
      let aToF = Math.hypot((pointA.x - pointF.x), (pointA.y - pointF.y));
      // The distance from A to F.
      let viewDiagonalLength = Math.hypot(viewWidth, viewHeight);
    
      let left: number = 0;
      let right: number = 0;
      let top: number = pointC.y;
      let bottom: number = viewDiagonalLength + pointC.y;
    
      if (pointF.x === viewWidth && pointF.y === 0) {
        // The F point is located in the upper right corner.
        left = pointC.x;
        right = pointC.x + aToF / 4;
      } else {
        left = pointC.x - aToF / 4;
        right = pointC.x;
      }
    
      // Calculate the rotation angle between two points (calculated in radians and converted into angles).
      let deltaX: number = pointH.y - pointF.y;
      let deltaY: number = pointE.x - pointF.x;
      let radians: number = Math.atan2(deltaY, deltaX);
      // Convert radians to angles.
      let rotateDegrees: number = radians * 180 / Math.PI;
    
      let startPt: common2D.Point = { x: pointF.y === 0 ? right : left, y: top };
      let endPt: common2D.Point = { x: pointF.y === 0 ? left : right, y: top };
      let shaderEffect = drawing.ShaderEffect.createLinearGradient(endPt, startPt, gradientColors, drawing.TileMode.MIRROR);
    
      // Perform rotation.
      canvas.rotate(rotateDegrees, pointC.x, pointC.y);
    
      // Draw shadows.
      let rect: common2D.Rect = {
        left: left,
        top: top,
        right: right,
        bottom: bottom
      };
      drawShadow(canvas, shaderEffect, rect);
    }
    // ...
    /**
     * Draw shaded areas.
     *
     * @param canvas canvas
     * @param shaderEffect shader effect
     * @param rect rect
     */
    function drawShadow(canvas: drawing.Canvas, shaderEffect: drawing.ShaderEffect, rect: common2D.Rect) {
      let tmpBrush = new drawing.Brush();
      tmpBrush.setShaderEffect(shaderEffect);
      canvas.attachBrush(tmpBrush);
      canvas.drawRect(rect.left, rect.top, rect.right, rect.bottom);
      canvas.detachBrush();
      canvas.restore();
    }
    ```
  4. Draw the back page and shadow for the physical-like page. Determine the back area pathC based on the points required for drawing curves, and use the clipPath() method to clip the area. Set the rotation matrix for the area, and rotate and flip the pixelMap of the captured page to the back side of the current page. Draw the shadow of the back page using the same algorithm as that in the previous step.
    ```
    // entry/src/main/ets/viewmodel/PageNodeController.ets
    export class RectRenderNode extends RenderNode {
      // ...
      draw(context: DrawContext): void {
        const canvas = context.canvas;
    
        // ...
        // Draw the back area for flipping pages.
        drawPathC(canvas);
        // ...
      }
    }
    // ...
    /**
     * Draw the back area for flipping pages.
     *
     * @param canvas canvas
     */
    function drawPathC(canvas: drawing.Canvas): void {
      if (canIUse('SystemCapability.Graphics.Drawing')) {
        canvas.attachBrush(pathABrush);
        pathC.reset();
        pathC.moveTo(pointI.x, pointI.y);
        pathC.lineTo(pointD.x, pointD.y);
        pathC.lineTo(pointB.x, pointB.y);
        pathC.lineTo(pointA.x, pointA.y);
        pathC.lineTo(pointK.x, pointK.y);
        pathC.close();
        canvas.drawPath(pathC);
    
        // Draw the content on the back.
        canvas.save();
        canvas.clipPath(pathC);
    
        // Set the inversion and rotation matrices.
        let eh = Math.hypot(pointF.x - pointE.x, pointH.y - pointF.y);
        let sin0 = (pointF.x - pointE.x) / eh;
        let cos0 = (pointH.y - pointF.y) / eh;
        let value: Array<number> = [0, 0, 0, 0, 0, 0, 0, 0, 1.0];
        value[0] = -(1 - 2 * sin0 * sin0);
        value[1] = 2 * sin0 * cos0;
        value[3] = 2 * sin0 * cos0;
        value[4] = 1 - 2 * sin0 * sin0;
    
        let matrix = new drawing.Matrix();
        matrix.reset();
        matrix.setMatrix(value);
        matrix.preTranslate(-pointE.x, -pointE.y);
        matrix.postTranslate(pointE.x, pointE.y);
        canvas.concatMatrix(matrix);
    
        // Draw the current page on the back.
        let pagePixelMap: image.PixelMap = AppStorage.get('pagePixelMap') as image.PixelMap;
        let viewWidth: number = AppStorage.get('windowWidth') as number;
        let viewHeight: number = AppStorage.get('windowHeight') as number;
        let verts: Array<number> = [0, 0, viewWidth, 0, 0, viewHeight, viewWidth, viewHeight];
        canvas.drawPixelMapMesh(pagePixelMap, 1, 1, verts, 0, null, 0);
        canvas.restore();
    
        // Change the color on the back.
        canvas.detachBrush();
        canvas.attachBrush(pathCBrush);
        canvas.drawPath(pathC);
        canvas.detachBrush();
    
        // Draw shadows in the back area.
        canvas.save();
        canvas.clipPath(pathC);
        drawPathCShadow(canvas);
        canvas.restore();
      }
    }
    ```
  5. Draw the text area and shadow on the left of the page. Specifically, determine the back area pathA based on the points required for drawing curves, clip the area, and draw the pixelMap of the saved page in the area and the shadow of the area. Now, the physical-like page drawing is complete.
    ```
    // entry/src/main/ets/viewmodel/PageNodeController.ets
    export class RectRenderNode extends RenderNode {
      // ...
      draw(context: DrawContext): void {
        const canvas = context.canvas;
    
        // ...
        // Retrieve the cropped area of the current page.
        getPathA();
    
        // Draw the current page area.
        drawPathAContent(canvas);
      }
    }
    
    /**
     * Retrieve the cropped area of the current page.
     */
    function getPathA(): void {
      if (canIUse('SystemCapability.Graphics.Drawing')) {
        let viewWidth: number = AppStorage.get('windowWidth') as number;
        let viewHeight: number = AppStorage.get('windowHeight') as number;
        // Point F is located in the upper right corner, calculate pathA.
        if (pointF.x === viewWidth && pointF.y === 0) {
          pathA.reset();
          pathA.lineTo(pointC.x, pointC.y);
          pathA.quadTo(pointE.x, pointE.y, pointB.x, pointB.y);
          pathA.lineTo(pointA.x, pointA.y);
          pathA.lineTo(pointK.x, pointK.y);
          pathA.quadTo(pointH.x, pointH.y, pointJ.x, pointJ.y);
          pathA.lineTo(viewWidth, viewHeight);
          pathA.lineTo(0, viewHeight);
          pathA.close();
        }
        // Point F is located in the bottom right corner, calculate pathA.
        if (pointF.x === viewWidth && pointF.y === viewHeight) {
          pathA.reset();
          pathA.lineTo(0, viewHeight);
          pathA.lineTo(pointC.x, pointC.y);
          pathA.quadTo(pointE.x, pointE.y, pointB.x, pointB.y);
          pathA.lineTo(pointA.x, pointA.y);
          pathA.lineTo(pointK.x, pointK.y);
          pathA.quadTo(pointH.x, pointH.y, pointJ.x, pointJ.y);
          pathA.lineTo(viewWidth, 0);
          pathA.close();
        }
      }
    }
    // ...
    
    /**
     * Draw the current page area.
     *
     * @param canvas canvas
     */
    function drawPathAContent(canvas: drawing.Canvas): void {
      if (canIUse('SystemCapability.Graphics.Drawing')) {
        canvas.attachBrush(pathABrush);
    
        canvas.save();
        canvas.clipPath(pathA);
    
        // Obtain a screenshot pixelMap for displaying the current page.
        let pagePixelMap: image.PixelMap = AppStorage.get('pagePixelMap') as image.PixelMap;
        let viewWidth: number = AppStorage.get('windowWidth') as number;
        let viewHeight: number = AppStorage.get('windowHeight') as number;
        let verts: Array<number> = [0, 0, viewWidth, 0, 0, viewHeight, viewWidth, viewHeight];
        // Execute drawing.
        canvas.drawPixelMapMesh(pagePixelMap, 1, 1, verts, 0, null, 0);
        canvas.restore();
    
        // Draw the shadow of the current page.
        if (AppStorage.get('drawPosition') === DrawPosition.DP_MIDDLE) {
          drawPathAHorizontalShadow(canvas);
        } else {
          drawPathALeftShadow(canvas);
          drawPathARightShadow(canvas);
        }
      }
    }
    ```
4. Obtain the vertical coordinate of the last-drawn page corner point A after the pan gesture ends. Determine the movement direction of the current gesture, set the step value for automatic drawing, and use a timer to perform automatic drawing.
  ```
  // entry/src/main/ets/view/EmulationFlipPage.ets
  build() {
    // ...
    Stack() {
      // ...
    }
    .gesture(
      PanGesture({ fingers: 1 })
      // ...
        .onActionEnd(() => {
          // ...
  
          // Perform automatic sliding.
          this.autoFlipPage();
          this.isDrawing = false;
        })
    )
    // ...
  }
  // ...
  
  /**
   * Perform automatic drawing.
   */
  private autoFlipPage(): void {
    AppStorage.set('drawState', DrawState.DS_RELEASE);
    // Get the vertical axis of the drawn footer.
    AppStorage.setOrCreate('positionY', (AppStorage.get('flipPositionY') as number));
    let num: number = Constants.DISTANCE_FRACTION;
    if (this.gestureMoveForward === MoveForward.MF_FORWARD) {
      // Page forward to calculate diff.
      let xDiff = (this.windowWidth - this.positionX) / num;
      let yDiff = 0;
      if (this.drawPosition === DrawPosition.DP_BOTTOM) {
        yDiff = (this.windowHeight - this.positionY) / num;
      } else {
        yDiff = (0 - this.positionY) / num;
      }
  
      this.setTimer(xDiff, yDiff, () => {
        this.newRectNode();
      });
    } else {
      // Next Page.
      this.setTimer(Constants.FLIP_X_DIFF, 0, () => {
        this.newRectNode();
      });
    }
  }
  ```
5. Implement automatic drawing of the page flip effect.
  1. The page needs to be automatically flipped to the right or left to display the previous or next page based on the movement direction of the last gesture. Calculate the new touch point based on the step value obtained in the previous step and perform new drawing. Update the touch point using a timer.
    ```
    // entry/src/main/ets/view/EmulationFlipPage.ets
    private setTimer(xDiff: number, yDiff: number, drawNode: () => void) {
      // Automatically flip forward.
      if (this.gestureMoveForward === MoveForward.MF_FORWARD) {
        this.timeID = setInterval((xDiff: number, yDiff: number, drawNode: () => void) => {
          let x = AppStorage.get('positionX') as number + xDiff;
          let y = AppStorage.get('positionY') as number + yDiff;
          // Page forward termination condition.
          if (x >= (AppStorage.get('windowWidth') as number) - 1 || y >= (AppStorage.get('windowHeight') as number) ||
            y <= 0) {
            this.finishLastGesture();
          } else {
            AppStorage.setOrCreate('positionX', x);
            AppStorage.setOrCreate('positionY', y);
            drawNode();
          }
        }, Constants.TIMER_DURATION, xDiff, yDiff, drawNode);
      } else {
        // Automatically flip backwards.
        AppStorage.setOrCreate('isFinished', false);
        this.timeID = setInterval((xDiff: number, _: number, drawNode: () => void) => {
          let x = AppStorage.get('positionX') as number + xDiff;
          let y = AppStorage.get('positionY') as number;
          // Obtain the termination condition for determining when flipping back to draw.
          let isFinished: boolean = AppStorage.get('isFinished') as boolean;
          if (isFinished) {
            // End automatic drawing.
            this.finishLastGesture();
          } else {
            AppStorage.setOrCreate('positionX', x);
            AppStorage.setOrCreate('positionY', y);
            drawNode();
          }
        }, Constants.TIMER_DURATION, xDiff, yDiff, drawNode);
      }
    }
    ```
  2. Add a condition to the timer to determine whether the drawing ends. For example, when the page is flipped rightwards, use the horizontal and vertical coordinates of the touch point for determination; when the page is flipped leftwards, check whether the drawing area is still stored in the screen using the curve key points. Execute finishLastGesture() to end the drawing.
    ```
    // entry/src/main/ets/view/EmulationFlipPage.ets
    private setTimer(xDiff: number, yDiff: number, drawNode: () => void) {
      // Automatically flip forward.
      if (this.gestureMoveForward === MoveForward.MF_FORWARD) {
        this.timeID = setInterval((xDiff: number, yDiff: number, drawNode: () => void) => {
          // ...
          // Page forward termination condition.
          if (x >= (AppStorage.get('windowWidth') as number) - 1 || y >= (AppStorage.get('windowHeight') as number) ||
            y <= 0) {
            this.finishLastGesture();
          } else {
            // ...
          }
        }, Constants.TIMER_DURATION, xDiff, yDiff, drawNode);
      } else {
        // Automatically flip backwards.
        AppStorage.setOrCreate('isFinished', false);
        this.timeID = setInterval((xDiff: number, _: number, drawNode: () => void) => {
          // ...
          // Obtain the termination condition for determining when flipping back to draw.
          let isFinished: boolean = AppStorage.get('isFinished') as boolean;
          if (isFinished) {
            // End automatic drawing.
            this.finishLastGesture();
          } else {
            // ...
          }
        }, Constants.TIMER_DURATION, xDiff, yDiff, drawNode);
      }
    }
    ```
6. After the page filp effect ends, clear the timer, update the page content based on the initial page movement direction and the final gesture movement direction, and redraw the page. Reset the state variables of the gesture and drawing process. Now, the physical-like page filp effect drawing ends.
  ```
  // entry/src/main/ets/view/EmulationFlipPage.ets
  private finishLastGesture() {
    clearInterval(this.timeID);
    this.timeID = -1;
  
    // Previous page.
    if (this.pageMoveForward === MoveForward.MF_FORWARD && this.gestureMoveForward === MoveForward.MF_FORWARD) {
      this.currentPageNum--;
      this.simulatePageContent();
    }
  
    // Next page.
    if (this.pageMoveForward === MoveForward.MF_BACKWARD && this.gestureMoveForward === MoveForward.MF_BACKWARD) {
      this.currentPageNum++;
      this.simulatePageContent();
    }
  
    AppStorage.setOrCreate('positionX', -1);
    AppStorage.setOrCreate('positionY', -1);
    AppStorage.setOrCreate('drawPosition', DrawPosition.DP_NONE);
    AppStorage.setOrCreate('drawState', DrawState.DS_NONE);
    this.isMiddlePageHide = false;
    this.isNodeShow = false;
    this.gestureMoveForward = MoveForward.MF_NONE;
    this.panPositionX = 0;
    this.drawPosition = DrawPosition.DP_NONE;
    this.isDrawing = false;
    this.pagePixelMap?.release();
  }
  ```

#### Sample Code

[Page Flip Effect](https://gitcode.com/harmonyos_samples/PageFlip)
