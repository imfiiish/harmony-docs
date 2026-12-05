---
title: "Grid Item Drag-and-Drop"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-grid-element-drag-exchange
fileName: arkts-grid-element-drag-exchange
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Lists and Grids"
updated: "2026-12-02 11:50:59"
---
# Grid Item Drag-and-Drop

#### Overview

The grid item drag-and-drop function is often used in apps. For example, this function is used when you need to drag an image to change the sequence of images arranged in a 9-square grid. When an image in the grid is dragged and dropped to change its sequence, the image sequence changes with the position of the dragged image, and animation is provided to achieve good user experience.

A grid layout is generally constructed by the [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) container component and its child component [GridItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem). The **Grid** component is used to set parameters related to the grid layout, and the **GridItem** component defines the features of the child component. The grid layout contains grid elements. When the [editMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#editmode8) attribute of the **Grid** container component is set to **true**, the edit mode of the **Grid** component can be enabled. First, enable the edit mode. Then, bind gestures such as [long press](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture) and [pan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture) to the [GridItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem) component. Finally, add the [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto) attribute and set the corresponding animation effect. In this way, the animation effect of dragging and dropping grid items is implemented, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/MTkdQK_UTu2VaXwlV13jCA/en-us_image_0000002828548989.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1636A523580EA5BF533B2D2B935BDA8F033A139BE17263D3D5E76571C2CE6B0)

#### How to Implement

#### Key Technologies

The drag-and-drop exchange of grid elements is implemented by using [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid) container component, [combined gesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-combined-gestures), and [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto).

- The Grid component can be used to construct the layout of grid items.
- The combined gestures can implement the effect of dragging and dropping items.
- Explicit animation can add animation effects during the process of dragging and dropping items.

Currently, the **Grid** component supports the drag-and-drop animation of **GridItem**. You can enable the animation effect by setting [supportAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#supportanimation8) to **true** for the **Grid** container component. However, the animation is supported only in scrolling mode (setting [rowsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#rowstemplate) or [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnstemplate)). Additionally, drag-and-drop animation is only supported in grids with fixed size rules; scenarios involving spanning across rows or columns are not supported. Therefore, in the cross-row or cross-column scenario, you need to customize the grid layout, gestures, and explicit animations to implement the drag-and-drop effect.

#### Development Process

In scenarios where the drag-and-drop function is required:

- Implement the grid layout, start editMode, and enter the edit mode to drag the GridItem in the Grid component.
- Bind related gestures to GridItem to implement the drag-and-drop operation.
- Use the explicit animation animateTo to implement the animation effect during the GridItem dragging.

#### Long Pressing to Drag Grid Items of the Same Size

#### Description

When editing images in a 9-square grid, you can long press an image (grid item) to change its sequence. When you drag the image, the nearby images move in real time to generate a new grid layout.

The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/dr_rP8YGSD25rO62FNA2HQ/en-us_image_0000002828668917.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=342A0C140128FD95E729F6C735EAF112CB453E5CD5857508F80D77D9025B88BB)

#### How to Develop

1. Develop a UI with uniformly sized grid items using a grid layout. In this case, [scrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#scrollbar) can be used to set the scrollbar status. If the value is **BarState.Off**, the scrollbar is not displayed. [columnsTemplate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnstemplate) can be used to set the number of columns, fixed column width, or minimum column width in the current grid layout. [columnsGap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#columnsgap) can be used to set the spacing between columns. [rowsGap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#rowsgap) can be used to set the spacing between rows.
  ```
  Grid() {
    ForEach(this.numbers, (item: number) => {
      GridItem() {
        Image($r(`app.media.image${item}`))
          .width('100%')
          .height(this.curBp === 'md' ? 131 : 105)
          .draggable(false)
          .animation({ curve: Curve.Sharp, duration: 300 })
      }
    }, (item: number) => item.toString())
  }
  .width(this.curBp === 'md' ? '66%' : '100%')
  .scrollBar(BarState.Off)
  .columnsTemplate('1fr 1fr 1fr')
  .columnsGap(this.curBp === 'md' ? 6 : 4)
  .rowsGap(this.curBp === 'md' ? 6 : 4)
  .height(this.curBp === 'md' ? 406 : 323)
  ```
2. If [editMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#editmode8) is set to **true** for the **Grid** component, the **Grid** component enters the edit mode. In this mode, you can drag the [GridItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem) inside the **Grid** component. Set [supportAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#supportanimation8) to **true**, that is, animation is supported when elements are dragged in the grid.
  ```
  .editMode(true)
  .supportAnimation(true)
  ```
3. Define the array exchange logic during drag-and-drop.
  ```
  changeIndex(index1: number, index2: number) {
    let tmp = this.numbers.splice(index1, 1);
    this.numbers.splice(index2, 0, tmp[0])
  }
  ```
4. Bind the [onItemDragStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#onitemdragstart8) and [onItemDrop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#onitemdrop8) events to the **Grid** component, set the image to be displayed during the drag operation in the [onItemDragStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#onitemdragstart8) callback, and complete the logic of exchanging the array positions in the [onItemDrop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#onitemdrop8) callback.
  The [onItemDragStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#onitemdragstart8) callback is triggered when the grid item is dragged, and the [onItemDrop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#onitemdrop8) callback is triggered when the drag operation is stopped.
  ```
  .onItemDragStart((_, itemIndex: number) => {
    this.imageNum = this.numbers[itemIndex];
    return this.pixelMapBuilder();
  })
  .onItemDrop((_, itemIndex: number, insertIndex: number, isSuccess: boolean) => {
    if (!isSuccess || insertIndex >= this.numbers.length) {
      return;
    }
    this.changeIndex(itemIndex, insertIndex);
  })
  ```

#### Long Pressing to Drag Grid Items of Different Sizes

#### Description

In some scenarios of displaying devices, there are grid items of different sizes. When a user wants to change the device sequence, the user may long press and drag a device image (grid item) to change its sequence. In the dragging process, the arrangement sequence is also changed, which generates a new grid layout.

The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/BnebxW3NQROiDFWEhHlysg/en-us_image_0000002800269034.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E1FD363EDE1B63A2C55ADC305111F0AC9BB625C3B5578924A53642CD4261AFD)

This solution applies only to the layout that contains a large grid item.

#### How to Develop

1. Develop a UI with various-sized grid items using a grid layout.
  ```
  Grid() {
    ForEach(this.numbers, (item: number) => {
      GridItem() {
        Stack({ alignContent: Alignment.TopEnd }) {
          Image(this.changeImage(item))
            .width('100%')
            .borderRadius(16)
            .objectFit(this.curBp === 'md' ? ImageFit.Fill : ImageFit.Cover)
            .draggable(false)
            .animation({ curve: Curve.Sharp, duration: 300 })
        }
      }
      .rowStart(0)
      .rowEnd(this.getRowEnd(item))
      .scale({ x: this.scaleItem === item ? 1.02 : 1, y: this.scaleItem === item ? 1.02 : 1 })
      .zIndex(this.dragItem === item ? 1 : 0)
      .translate(this.dragItem === item ? { x: this.offsetX, y: this.offsetY } : { x: 0, y: 0 })
      .hitTestBehavior(this.isDraggable(this.numbers.indexOf(item)) ? HitTestMode.Default : HitTestMode.None)
      // ...
    }, (item: number) => item.toString())
  }
  .width('100%')
  .height('100%')
  .editMode(true)
  .scrollBar(BarState.Off)
  .columnsTemplate('1fr 1fr')
  .supportAnimation(true)
  .columnsGap(12)
  .rowsGap(12)
  .enableScrollInteraction(true)
  ```
2. Define the calculation functions related to the moving of grid items. The **itemMove()** method is used to implement item exchange and reordering.
  ```
  itemMove(index: number, newIndex: number): void {
    if (!this.isDraggable(newIndex)) {
      return;
    }
    let tmp = this.numbers.splice(index, 1);
    this.numbers.splice(newIndex, 0, tmp[0]);
    this.bigItemIndex = this.numbers.findIndex((item) => item === 0);
  }
  
  isInLeft(index: number) {
    if (index === this.bigItemIndex) {
      return index % 2 == 0;
    }
    if (this.bigItemIndex % 2 === 0) {
      if (index - this.bigItemIndex === 2 || index - this.bigItemIndex === 1) {
        return false;
      }
    } else {
      if (index - this.bigItemIndex === 1) {
        return false;
      }
    }
    if (index > this.bigItemIndex) {
      return index % 2 == 1;
    } else {
      return index % 2 == 0;
    }
  }
  
  down(index: number): void {
    if ([this.numbers.length - 1, this.numbers.length - 2].includes(index)) {
      return;
    }
    if (this.bigItemIndex - index === 1) {
      return;
    }
    if ([14, 15].includes(this.bigItemIndex) && this.bigItemIndex === index) {
      return;
    }
    this.offsetY -= this.FIX_VP_Y;
    this.dragRefOffSetY += this.FIX_VP_Y;
    if (index - 1 === this.bigItemIndex) {
      this.itemMove(index, index + 1);
    } else {
      this.itemMove(index, index + 2);
    }
  }
  
  up(index: number): void {
    if (!this.isDraggable(index - 2)) {
      return;
    }
    if (index - this.bigItemIndex === 3) {
      return;
    }
    this.offsetY += this.FIX_VP_Y;
    this.dragRefOffSetY -= this.FIX_VP_Y;
    if (this.bigItemIndex === index) {
      this.itemMove(index, index - 2);
    } else {
      if (index - 2 === this.bigItemIndex) {
        this.itemMove(index, index - 1);
      } else {
        this.itemMove(index, index - 2);
      }
    }
  }
  
  left(index: number): void {
    if (this.bigItemIndex % 2 === 0) {
      if (index - this.bigItemIndex === 2) {
        return;
      }
    }
    if (this.isInLeft(index)) {
      return;
    }
    if (!this.isDraggable(index - 1)) {
      return;
    }
    this.offsetX += this.FIX_VP_X;
    this.dragRefOffSetX -= this.FIX_VP_X;
    this.itemMove(index, index - 1)
  }
  
  right(index: number): void {
    if (this.bigItemIndex % 2 === 1) {
      if (index - this.bigItemIndex === 1) {
        return;
      }
    }
    if (!this.isInLeft(index)) {
      return;
    }
    if (!this.isDraggable(index + 1)) {
      return;
    }
    this.offsetX -= this.FIX_VP_X;
    this.dragRefOffSetX += this.FIX_VP_X;
    this.itemMove(index, index + 1)
  }
  
  isDraggable(index: number): boolean {
    return index >= 0;
  }
  ```
3. Bind **GridItem** to combined gestures: long press and pan. Set the explicit animation in the callbacks of the gestures.
  ```
  .gesture(
    GestureGroup(GestureMode.Sequence,
      LongPressGesture({ repeat: true })
        .onAction(() => {
          this.getUIContext().animateTo({ curve: Curve.Friction, duration: 300 }, () => {
            this.scaleItem = item;
          })
        })
        .onActionEnd(() => {
          this.getUIContext().animateTo({ curve: Curve.Friction, duration: 300 }, () => {
            this.scaleItem = -1;
          })
        }),
      PanGesture({ fingers: 1, direction: null, distance: 0 })
        .onActionStart(() => {
          this.dragItem = item;
          this.dragRefOffSetX = 0;
          this.dragRefOffSetY = 0;
        })
        .onActionUpdate((event: GestureEvent) => {
          this.offsetX = event.offsetX - this.dragRefOffSetX;
          this.offsetY = event.offsetY - this.dragRefOffSetY;
          this.getUIContext().animateTo({ curve: curves.interpolatingSpring(0, 1, 400, 38) }, () => {
            let index = this.numbers.indexOf(this.dragItem);
            if (this.offsetY >= this.FIX_VP_Y / 2 && (this.offsetX <= 44 && this.offsetX >= -44)) {
              this.down(index);
            } else if (this.offsetY <= -this.FIX_VP_Y / 2 && (this.offsetX <= 44 && this.offsetX >= -44)) {
              this.up(index);
            } else if (this.offsetX >= this.FIX_VP_X / 2 && (this.offsetY <= 50 && this.offsetY >= -50)) {
              this.right(index);
            } else if (this.offsetX <= -this.FIX_VP_X / 2 && (this.offsetY <= 50 && this.offsetY >= -50)) {
              this.left(index);
            }
          })
        })
        .onActionEnd(() => {
          this.getUIContext().animateTo({ curve: curves.interpolatingSpring(0, 1, 400, 38) }, () => {
            this.dragItem = -1;
          })
          this.getUIContext().animateTo({ curve: curves.interpolatingSpring(14, 1, 170, 17), delay: 150 }, () => {
            this.scaleItem = -1;
          })
        })
    )
      .onCancel(() => {
        this.getUIContext().animateTo({ curve: curves.interpolatingSpring(0, 1, 400, 38) }, () => {
          this.dragItem = -1;
        })
        this.getUIContext().animateTo({ curve: curves.interpolatingSpring(14, 1, 170, 17), delay: 150 }, () => {
          this.scaleItem = -1;
        })
      })
  )
  ```

#### Exchanging Items Between Grids

When grid items need to be exchanged between two grids, the [GridObjectSortComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-gridobjectsortcomponent) component can be used. You can click the **Add** or **Remove** button to exchange grid items. For details, see [Example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-gridobjectsortcomponent#). You can also modify the [GridObjectSortComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-gridobjectsortcomponent) component based on the [source code](https://gitcode.com/openharmony/arkui_ace_engine/blob/master/advanced_ui_component/gridobjectsortcomponent/source/GridObjectSortComponent.ets) to implement more functions.

#### Directly Dragging Grid Items Without Long Pressing Them

#### Description

In scenarios where you do not need to long press an item, you can enable the items to be directly dragged. In this way, you can drag and drop items without long pressing them.

The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/LUzz5WWTSHeQs19ngpJBHg/en-us_image_0000002800109096.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDBBD3BA6C00B3EE374D6AA70254B0C238280ABC9D7B2EF8AF67FD90A6986E40)

#### How to Develop

1. Use the **Grid** layout and **GridItem** for UI development.
  ```
  Grid() {
    ForEach(this.numbers, (item: number) => {
      GridItem() {
        Column() {
          Image($r(`app.media.space${item}`))
            .width(44)
            .height(44)
            .draggable(false)
          Image($r('app.media.space_bottom'))
            .width(16)
            .height(16)
            .draggable(false)
        }
        .width('100%')
        .height(73)
        .justifyContent(FlexAlign.Center)
        .borderRadius(10)
        .backgroundColor('#F1F3F5')
        .animation({ curve: Curve.Sharp, duration: 300 })
      }
      .scale({ x: this.scaleItem === item ? 1.05 : 1, y: this.scaleItem === item ? 1.05 : 1 })
      .zIndex(this.dragItem === item ? 1 : 0)
      .translate(this.dragItem === item ? { x: this.offsetX, y: this.offsetY } : { x: 0, y: 0 })
      // ...
    }, (item: number) => item.toString())
  }
  .width('100%')
  .editMode(true)
  .scrollBar(BarState.Off)
  .columnsTemplate(this.curBp === 'md' ? '1fr 1fr 1fr 1fr 1fr' : '1fr 1fr 1fr 1fr')
  .columnsGap(12)
  .rowsGap(12)
  .margin({ top: 5 })
  ```
2. Define the functions during the movement of grid items.
  ```
  itemMove(index: number, newIndex: number): void {
    if (!this.isDraggable(newIndex)) {
      return;
    }
    let tmp = this.numbers.splice(index, 1);
    this.numbers.splice(newIndex, 0, tmp[0]);
  }
  
  down(index: number): void {
    if (!this.isDraggable(index + 5)) {
      return;
    }
    this.offsetY -= this.FIX_VP_Y;
    this.dragRefOffSetY += this.FIX_VP_Y;
    this.itemMove(index, index + 5)
  }
  
  up(index: number): void {
    if (this.curBp === 'md') {
      if (!this.isDraggable(index - 5)) {
        return;
      }
      this.offsetY += this.FIX_VP_Y;
      this.dragRefOffSetY -= this.FIX_VP_Y;
      this.itemMove(index, index - 5)
    } else {
      if (!this.isDraggable(index - 4)) {
        return;
      }
      this.offsetY += this.FIX_VP_Y;
      this.dragRefOffSetY -= this.FIX_VP_Y;
      this.itemMove(index, index - 4)
    }
  }
  
  left(index: number): void {
    if (!this.isDraggable(index - 1)) {
      return;
    }
    this.offsetX += this.FIX_VP_X;
    this.dragRefOffSetX -= this.FIX_VP_X;
    this.itemMove(index, index - 1)
  }
  
  right(index: number): void {
    if (!this.isDraggable(index + 1)) {
      return;
    }
    this.offsetX -= this.FIX_VP_X;
    this.dragRefOffSetX += this.FIX_VP_X;
    this.itemMove(index, index + 1)
  }
  
  lowerRight(index: number): void {
    if (!this.isDraggable(index + 3)) {
      return;
    }
    this.offsetX -= this.FIX_VP_X;
    this.dragRefOffSetX += this.FIX_VP_X;
    this.offsetY -= this.FIX_VP_Y;
    this.dragRefOffSetY += this.FIX_VP_Y;
    this.itemMove(index, index + 3);
  }
  
  upperRight(index: number): void {
    if (!this.isDraggable(index - 3)) {
      return;
    }
    this.offsetX -= this.FIX_VP_X;
    this.dragRefOffSetX += this.FIX_VP_X;
    this.offsetY += this.FIX_VP_Y;
    this.dragRefOffSetY -= this.FIX_VP_Y;
    this.itemMove(index, index - 3);
  }
  
  lowerLeft(index: number): void {
    if (!this.isDraggable(index + 3)) {
      return;
    }
    this.offsetX += this.FIX_VP_X;
    this.dragRefOffSetX -= this.FIX_VP_X;
    this.offsetY -= this.FIX_VP_Y;
    this.dragRefOffSetY += this.FIX_VP_Y;
    this.itemMove(index, index + 3);
  }
  
  upperLeft(index: number): void {
    if (!this.isDraggable(index - 3)) {
      return;
    }
    this.offsetX += this.FIX_VP_X;
    this.dragRefOffSetX -= this.FIX_VP_X;
    this.offsetY += this.FIX_VP_Y;
    this.dragRefOffSetY -= this.FIX_VP_Y;
    this.itemMove(index, index - 3);
  }
  
  isDraggable(index: number): boolean {
    return index >= 0;
  }
  ```
3. Bind the pan gesture to **GridItem** and set the explicit animation in the callback of the gesture.
  ```
  .gesture(
    PanGesture({ fingers: 1, direction: null, distance: 0 })
      .onActionStart(() => {
        this.dragItem = item;
        this.dragRefOffSetX = 0;
        this.dragRefOffSetY = 0;
      })
      .onActionUpdate((event: GestureEvent) => {
        this.offsetX = event.offsetX - this.dragRefOffSetX;
        this.offsetY = event.offsetY - this.dragRefOffSetY;
        this.getUIContext().animateTo({ curve: curves.interpolatingSpring(0, 1, 400, 38) }, () => {
          let index = this.numbers.indexOf(this.dragItem);
          if (this.curBp === 'md') {
            if (this.offsetX >= this.FIX_VP_X / 2 && (this.offsetY <= 50 && this.offsetY >= -50) &&
              ![4].includes(index)) {
              this.right(index);
            } else if (this.offsetX <= -this.FIX_VP_X / 2 && (this.offsetY <= 50 && this.offsetY >= -50)) {
              this.left(index);
            }
          } else {
            if (this.offsetY >= this.FIX_VP_Y / 2 && (this.offsetX <= 44 && this.offsetX >= -44) &&
              ![1, 2, 3, 4].includes(index)) {
              this.down(index);
            } else if (this.offsetY <= -this.FIX_VP_Y / 2 && (this.offsetX <= 44 && this.offsetX >= -44)) {
              this.up(index);
            } else if (this.offsetX >= this.FIX_VP_X / 2 && (this.offsetY <= 50 && this.offsetY >= -50) &&
              ![3, 4].includes(index)) {
              this.right(index);
            } else if (this.offsetX <= -this.FIX_VP_Y / 2 && (this.offsetY <= 50 && this.offsetY >= -50) &&
              ![4].includes(index)) {
              this.left(index);
            } else if (this.offsetX >= this.FIX_VP_X / 2 && this.offsetY >= this.FIX_VP_Y / 2) {
              this.lowerRight(index);
            } else if (this.offsetX >= this.FIX_VP_X / 2 && this.offsetY <= -this.FIX_VP_Y / 2) {
              this.upperRight(index);
            } else if (this.offsetX <= -this.FIX_VP_X / 2 && this.offsetY >= this.FIX_VP_Y / 2) {
              this.lowerLeft(index);
            } else if (this.offsetX <= -this.FIX_VP_X / 2 && this.offsetY <= -this.FIX_VP_Y / 2) {
              this.upperLeft(index);
            }
          }
        })
      })
      .onActionEnd(() => {
        this.getUIContext().animateTo({ curve: curves.interpolatingSpring(0, 1, 400, 38) }, () => {
          this.dragItem = -1;
        })
        this.getUIContext().animateTo({ curve: curves.interpolatingSpring(14, 1, 170, 17), delay: 150 }, () => {
          this.scaleItem = -1;
        })
      })
  )
  ```

#### Displaying the Jitter Animation After a Grid Item Is Long Pressed

#### Description

On the device list screen, if you want to remove a device, select the device and long press it to edit the grid items. In this case, the device images are jittering.

The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/V2c39GSHSESW_o22NlKL-w/en-us_image_0000002828548991.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=209F4728B9A8F5A86885F784531583891F2105E680439BE2F8DB77894A80F530)

#### How to Develop

1. Use the **Grid** layout and **GridItem** for UI development.
  ```
  Grid() {
    ForEach(this.numbers, (item: number) => {
      GridItem() {
        Stack({ alignContent: Alignment.TopEnd }) {
          Column() {
            Image($r(`app.media.space${item}`))
              .width(44)
              .height(44)
              .draggable(false)
            Image($r('app.media.space_bottom'))
              .width(16)
              .height(16)
              .draggable(false)
          }
          .width('100%')
          .height(73)
          .justifyContent(FlexAlign.Center)
          .borderRadius(10)
          .backgroundColor('#F1F3F5')
          .animation({ curve: Curve.Sharp, duration: 300 })
          .onClick(() => {
            return;
          })
  
          if (this.isEdit) {
            Image($r('app.media.close'))
              .width(20)
              .height(20)
              .objectFit(ImageFit.Contain)
              .draggable(false)
              .position({
                x: this.isFoldAble && this.foldStatus === 2 ? 60 :
                  this.isFoldAble && this.foldStatus === 1 ? 86 : 70,
                y: -8
              })
              .onClick(() => {
                this.getUIContext().animateTo({ duration: 300 }, () => {
                  this.numbers = this.numbers.filter((element) => element !== item);
                })
              })
          }
        }
      }
      .rotate({
        z: this.rotateZ,
        angle: 1,
        centerX: '50%',
        centerY: '50%'
      })
      .width('100%')
      .zIndex(this.dragItem === item ? 1 : 0)
      .translate(this.dragItem === item ? { x: this.offsetX, y: this.offsetY } : { x: 0, y: 0 })
      // ...
    }, (item: number) => item.toString())
  }
  .width('100%')
  .height('100%')
  .editMode(true)
  .clip(false)
  .scrollBar(BarState.Off)
  .columnsTemplate(this.curBp === 'md' ? '1fr 1fr 1fr 1fr 1fr' : '1fr 1fr 1fr 1fr')
  .columnsGap(12)
  .rowsGap(12)
  .margin({ top: 5 })
  ```
2. Add the jitter animation.
  ```
  private jumpWithSpeed(speed: number) {
    if (this.isEdit) {
      this.rotateZ = -1;
      this.getUIContext().animateTo({
        delay: 0,
        tempo: speed,
        duration: 1000,
        curve: Curve.Smooth,
        playMode: PlayMode.Normal,
        iterations: -1
      }, () => {
        this.rotateZ = 1;
      })
    } else {
      this.stopJump();
    }
  }
  ```
3. Define the stopJump() method, which can be used to stop the jitter of the grid item.
  ```
  private stopJump() {
    this.getUIContext().animateTo({
      delay: 0,
      tempo: 5,
      duration: 0,
      curve: Curve.Smooth,
      playMode: PlayMode.Normal,
      iterations: 1
    }, () => {
      this.rotateZ = 0;
    })
  }
  ```
4. Bind **GridItem** to combined gestures: long press and pan. Set the explicit animation in the callbacks of the gestures.
  ```
  .gesture(
    GestureGroup(GestureMode.Sequence,
      LongPressGesture({ repeat: true })
        .onAction(() => {
          if (!this.isEdit) {
            this.isEdit = true;
            this.jumpWithSpeed(5);
          }
        }),
      PanGesture({ fingers: 1, direction: null, distance: 0 })
        .onActionStart(() => {
          this.dragItem = item;
          this.dragRefOffSetX = 0;
          this.dragRefOffSetY = 0;
        })
        .onActionUpdate((event: GestureEvent) => {
          this.offsetX = event.offsetX - this.dragRefOffSetX;
          this.offsetY = event.offsetY - this.dragRefOffSetY;
          this.getUIContext().animateTo({ curve: curves.interpolatingSpring(0, 1, 400, 38) }, () => {
            let index = this.numbers.indexOf(this.dragItem);
            if (this.curBp === 'md') {
              if (this.offsetX >= this.FIX_VP_X / 2 && (this.offsetY <= 50 && this.offsetY >= -50) &&
                ![4].includes(index)) {
                this.right(index);
                this.stopJump();
                this.jumpWithSpeed(5);
              } else if (this.offsetX <= -this.FIX_VP_X / 2 &&
                (this.offsetY <= 50 && this.offsetY >= -50)) {
                this.left(index);
                this.stopJump();
                this.jumpWithSpeed(5);
              }
            } else {
              if (this.offsetY >= this.FIX_VP_Y / 2 && (this.offsetX <= 44 && this.offsetX >= -44) &&
              [...this.downArr].includes(index)) {
                this.down(index);
                this.stopJump();
                this.jumpWithSpeed(5);
              } else if (this.offsetY <= -this.FIX_VP_Y / 2 &&
                (this.offsetX <= 44 && this.offsetX >= -44)) {
                this.up(index);
                this.stopJump();
                this.jumpWithSpeed(5);
              } else if (this.offsetX >= this.FIX_VP_X / 2 && (this.offsetY <= 50 && this.offsetY >= -50) &&
                ![...this.rightArr].includes(index)) {
                this.right(index);
                this.stopJump();
                this.jumpWithSpeed(5);
              } else if (this.offsetX <= -this.FIX_VP_Y / 2 &&
                (this.offsetY <= 50 && this.offsetY >= -50) &&
                ![...this.leftArr].includes(index)) {
                this.left(index);
                this.stopJump();
                this.jumpWithSpeed(5);
              }
            }
          })
        })
        .onActionEnd(() => {
          this.getUIContext().animateTo({ curve: curves.interpolatingSpring(0, 1, 400, 38) }, () => {
            this.dragItem = -1;
          })
        })
    )
  )
  ```

#### Sample Code

- Implementing the Capability of Dragging and Exchanging Grid Elements
