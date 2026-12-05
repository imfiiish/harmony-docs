---
title: "围棋棋子绘制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/canvas_go_chess_pieces-0000002289055858
fileName: canvas_go_chess_pieces-0000002289055858
lang: cn
section: "行业解决方案 > 行业分类 > 儿童类行业解决方案 > 关键场景示例"
updated: "2026-10-30 07:26:19"
---
# 围棋棋子绘制

#### 场景介绍

本示例基于[Canvas](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-components-canvas-canvas)组件、文本计算等能力实现了围棋棋子的绘制，也适用于五子棋、象棋等棋盘类游戏的绘制。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/Z5SFFkjdSf2SoLEUjfKIVQ/zh-cn_image_0000002806053285.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=43910B4B284F5F725658D1C9F8983A7C16214966859B6DD0EB90AA4F71F320DD)

#### 实现思路

1. 绘制棋盘：通过onAreaChange监听可用区域大小(折叠屏折叠/展开、窗口变化时都会回调)，取可用区域短边作为正方形棋盘边长，根据棋盘规格(flavor*flavor)计算网格间距、棋子大小以及棋盘在Canvas中的居中偏移量；尺寸变化后清空画布重绘棋盘与已落棋子，保证棋盘始终居中且位置准确。
  ```
  // Recalculates the size of the canvas and of the checkerboard based on the available area.
  // The available area changes when the foldable screen is folded or unfolded.
  private updateBoardSize(areaWidth: number, areaHeight: number): void {
    if (areaWidth <= 0 || areaHeight <= 0) {
      return;
    }
    // Uses the short side of the available area so that the checkerboard is displayed completely in any screen ratio.
    let size: number = Math.min(areaWidth, areaHeight);
    if (size === this.canvasSize) {
      return;
    }
    this.canvasSize = size;
    this.sideLen = size - this.borderMargin * 2;
    this.spaceLen = this.sideLen / (this.flavor - 1);
    this.boardLen = this.spaceLen - 2; // Preset size of a piece
    // Calculates the offset of the checkerboard in the canvas to keep it centered.
    this.offsetX = (size - this.sideLen) / 2;
    this.offsetY = this.offsetX;
  }
  
  // Clears the canvas and redraws the checkerboard together with all the pieces placed.
  private redrawAll(): void {
    if (!this.isCanvasReady || this.canvasSize <= 0) {
      return;
    }
    this.context.clearRect(0, 0, this.canvasSize, this.canvasSize);
    this.drawCheckerboard();
    for (let index = 0; index < this.chessmen.length; index++) {
      let chessman: ChessmanPosition = this.chessmen[index];
      this.drawChessman(this.getCenterX(chessman.col), this.getCenterY(chessman.row), index);
    }
  }
  
  // Draws the checkerboard based on the grid spacing.
  drawCheckerboard() {
    this.context.beginPath();
    this.context.strokeRect(this.offsetX, this.offsetY, this.sideLen, this.sideLen);
    for (let index = 0; index < this.flavor; index++) {
      // Draws the horizontal lines.
      this.context.beginPath();
      this.context.moveTo(this.offsetX + index * this.spaceLen, this.offsetY);
      this.context.lineTo(this.offsetX + index * this.spaceLen, this.offsetY + this.sideLen);
      this.context.stroke();
  
      // Draws the vertical lines.
      this.context.beginPath();
      this.context.moveTo(this.offsetX, this.offsetY + index * this.spaceLen);
      this.context.lineTo(this.offsetX + this.sideLen, this.offsetY + index * this.spaceLen);
      this.context.stroke();
    }
  }
  ```
2. 根据用户点击操作，获取Canvas组件上的点击位置，并计算当前位置距离最近的网格点。
  ```
  Canvas(this.context)
    .width(this.canvasSize)
    .height(this.canvasSize)
    .backgroundColor('#D1A738')
    .onReady(() => {
      this.isCanvasReady = true;
      // Draws the checkerboard.
      this.redrawAll();
    })
    .onAreaChange((oldValue: Area, newValue: Area) => {
      // Redraws the checkerboard and the pieces after the new canvas size takes effect.
      // The size changes when the foldable screen is folded or unfolded.
      if (this.parseLengthToVp(newValue.width) > 0) {
        this.redrawAll();
      }
    })
    .gesture(
      TapGesture({ count: 1 })
        .onAction((event: GestureEvent | undefined) => {
          if (event) {
            if (this.spaceLen <= 0) {
              return;
            }
            // Calculates the center position for drawing the piece.
            let value = event.fingerList[0];
  
            let col = Math.round((value.localX - this.offsetX) / this.spaceLen);
            let row = Math.round((value.localY - this.offsetY) / this.spaceLen);
  
            if (col < 0 || row < 0 || col > (this.flavor - 1) || row > (this.flavor - 1)) {
              return;
            }
            if (!this.hasBoardMark[col] || this.hasBoardMark[col][row]) {
              return;
            }
  
            this.hasBoardMark[col][row] = true;
            this.chessmen.push({ col: col, row: row });
            this.count = this.chessmen.length;
            // Draws the piece.
            this.drawChessman(this.getCenterX(col), this.getCenterY(row), this.count - 1);
          }
        })
    );
  ```
3. 绘制棋子：根据点击次数获取棋子上展示数字，并根据展示文本以及棋子大小计算字体大小；通过textAlign、textBaseline属性设置字体中心对齐。
  ```
  // Calculates the font size based on the size of the piece.
  getFontSize(text: string): number {
    if (this.boardLen <= 0) {
      return 1;
    }
    for (let fontSize = 1;; fontSize++) {
      let textSize = this.getUIContext().getMeasureUtils().measureTextSize({
        textContent: text,
        textAlign: TextAlign.JUSTIFY,
        constraintWidth: this.boardLen,
        fontSize: fontSize + 'vp'
      });
      let width = Number(textSize.width);
      let height = Number(textSize.height);
      if (this.getUIContext().px2vp(width) > this.boardLen || this.getUIContext().px2vp(height) > this.boardLen) {
        return fontSize - 2;
      }
    }
  }
  
  // ...
  
  drawChessman(realX: number, realY: number, index: number) {
    this.context.beginPath();
    this.context.arc(realX, realY, this.boardLen / 2, 0, 6.28);
    if (index % 2 === 0) {
      this.context.strokeStyle = '#000000';
      this.context.fillStyle = '#000000';
    } else {
      this.context.strokeStyle = '#FFFFFF';
      this.context.fillStyle = '#FFFFFF';
    }
    this.context.fill();
    this.context.stroke();
  
    // Adds the text.
    let text = this.getShowNumber(index);
    let fontSize = this.getFontSize(text);
    this.context.font = fontSize + 'vp';
    if (index % 2 === 0) {
      this.context.fillStyle = '#FFFFFF';
    } else {
      this.context.fillStyle = '#000000';
    }
    this.context.textAlign = 'center';
    this.context.textBaseline = 'middle';
    this.context.fillText(text, realX, realY);
  }
  ```
4. 避让状态栏与导航条：应用设置了全屏布局，需要自行避让系统规避区。使用getWindowAvoidArea读取顶部状态栏与底部导航条高度(单位px，需用px2vp转换)，将其设置为页面padding；同时监听avoidAreaChange，折叠/展开、导航栏显隐时实时更新padding，并触发棋盘重算与重绘。
  ```
  // Obtains the main window and listens for the change of the system avoid area, for example when the
  // foldable screen is folded or unfolded, or when the navigation bar is shown or hidden.
  private registerAvoidAreaListener(): void {
    let hostContext = this.getUIContext().getHostContext();
    if (!hostContext) {
      return;
    }
    let windowStage: window.WindowStage | undefined = (hostContext as common.UIAbilityContext).windowStage;
    if (!windowStage) {
      return;
    }
    try {
      this.windowClass = windowStage.getMainWindowSync();
      this.windowClass.on('avoidAreaChange', this.avoidAreaChangeCallback);
      this.updateAvoidArea();
    } catch (error) {
      hilog.warn(DOMAIN, 'testTag', 'Failed to obtain the avoid area of the window: %{public}s',
        JSON.stringify(error));
    }
  }
  
  // Updates the padding of the page with the system avoid area. The padding shrinks the available area,
  // so the checkerboard is always displayed in the safe area.
  private updateAvoidArea(): void {
    if (!this.windowClass) {
      return;
    }
    // The unit of the avoid area is px, which is converted to vp.
    let systemArea: window.AvoidArea = this.windowClass.getWindowAvoidArea(window.AvoidAreaType.TYPE_SYSTEM);
    let indicatorArea: window.AvoidArea =
      this.windowClass.getWindowAvoidArea(window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR);
    this.paddingTop = this.getUIContext().px2vp(systemArea.topRect.height);
    this.paddingBottom =
      this.getUIContext().px2vp(Math.max(systemArea.bottomRect.height, indicatorArea.bottomRect.height));
    this.paddingLeft = this.getUIContext().px2vp(systemArea.leftRect.width);
    this.paddingRight = this.getUIContext().px2vp(systemArea.rightRect.width);
  }
  ```
  ```
  Column() {
    Row() {
      // ...
    }
    .height('100%')
    .width('100%')
    .justifyContent(FlexAlign.Center)
    .alignItems(VerticalAlign.Center)
    .onAreaChange((oldValue: Area, newValue: Area) => {
      // Obtains the size of the available area and recalculates the size of the checkerboard.
      this.updateBoardSize(this.parseLengthToVp(newValue.width), this.parseLengthToVp(newValue.height));
    })
  }
  .alignItems(HorizontalAlign.Center)
  .height('100%')
  .width('100%')
  // Avoids the status bar and the navigation bar so that the checkerboard is not covered by them.
  .padding({
    top: this.paddingTop,
    bottom: this.paddingBottom,
    left: this.paddingLeft,
    right: this.paddingRight
  })
  ```

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 工程目录

```
├──entry/src/main/ets
│  ├──entryability
│  │  └──EntryAbility.ets                 // 应用入口
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets           
│  └──pages
│     └──Index.ets                        // 首页
└──entry/src/main/resources               // 应用静态资源目录
```

#### 参考文档

[Canvas](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-components-canvas-canvas)

[CanvasRenderingContext2D](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-canvasrenderingcontext2d)

[onAreaChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-component-area-change-event)

[getWindowAvoidArea](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#getwindowavoidarea9)

#### 示例代码

[围棋棋子绘制示例代码](https://gitcode.com/scenario_samples/canvasCheckerboard)
