---
title: "窗口沉浸式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-window-immersive
fileName: bpta-multi-device-window-immersive
lang: cn
section: "最佳实践 > 多设备开发 > 一次开发，多端部署 > 多设备界面开发 > 多设备窗口形态"
updated: "2026-11-30 07:59:44"
---
# 窗口沉浸式

#### 概述

沉浸式模式是指通过减少无关元素的干扰，使应用界面更加专注于内容呈现，以提升用户体验的设计模式。典型应用的全屏窗口，其UI元素包括[状态栏](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/status-bar-0000001776775568)、应用界面和底部[导航条](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/navigation-0000001957075737)。其中，状态栏和导航条在沉浸式布局下称为避让区，避让区之外的区域称为安全区（如下图）。沉浸式页面开发通常通过将应用页面延伸至状态栏和导航条，达到以下目的：

- 视觉统一：应用页面与避让区（状态栏、导航条）色调统一，避免界面割裂，提供更好的视觉体验。
- 布局扩展：充分利用屏幕可视区域，使页面内容延伸到状态栏和导航条区域（即“安全区”之外的避让区），获得更大的布局空间。
- 沉浸体验：在游戏、视频等场景中隐藏系统元素，提供无干扰的全屏体验。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/7cpMOXNsR3qF245i7oFD0A/zh-cn_image_0000002499414192.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=280308A57C2CBDF47EC5909E8071A7D6A057EA52C5B09BEA032DF141C781F6A8)

本文将介绍沉浸式原理、实现方案，并提供常见沉浸式页面开发场景下适配问题的解决方案。

- 顶部或底部背景延伸案例
- 挖孔避让案例
- 自由窗口标题栏沉浸案例

#### 实现原理

沉浸式实现主要考虑如下两个因素：

1. 实现沉浸式效果：通过特定方法、属性或接口，使页面突破安全区或标题栏限制，延伸至目标区域。
  页面沉浸式效果实现方案分为窗口、组件两个层级：
  - 窗口级：应用级全局沉浸，作用于所有页面。
  - 组件级：作用于当前组件，可针对单个页面内的多个组件分别配置。
2. 避让处理：避免页面内容与避让区的系统信息（如电量、时间）、交互功能（如导航条手势）或窗口控制键（如关闭、最小化）发生遮挡和冲突。

#### 实现沉浸式效果

- 方案一：组件设置背景沉浸（组件级）
  组件与避让区边界重合时，设置组件的[background()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-background#background10)属性，将组件背景扩展至避让区，页面布局仍在安全区内。
  该接口为组件级，不同组件可设置不同背景色并扩展至对应避让区（如顶部组件设置红色背景并扩展至顶部状态栏，底部组件设置蓝色背景并扩展至底部导航条）。若页面背景色统一，可设置最外层父组件的background()属性，实现页面的沉浸式效果。
  此方案中，只需设置一次代码属性，即可实现同一组件在不同窗口模式、窗口方向下的沉浸效果。但界面元素仅做绘制延伸，无法单独布局至状态栏和导航条区域。当页面支持滚动时，滚动区域无法延伸至状态栏和导航条。
  | 原始布局（设置backgroundColor()效果） | 组件设置背景沉浸 |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/4tUv9RqGRAq0FgONujbYxQ/zh-cn_image_0000002518622962.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8189BF14C03BBC1FCD7B3E18204D2747EE2C9FF8F75CAC63759C128AE4D2CB8E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/hC8oXPDjSw6JgsbXzaTXpA/zh-cn_image_0000002531374081.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=330ACC486FD4EA7BC2B915000E2EC3DD38DCAE4414E8CE102B9DD2B0DF4EAFD6) |
  [backgroundColor()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor)：背景颜色限定在安全区内。
  [background()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-background#background10)：背景颜色扩展至顶部状态栏及底部导航条区域。
- 方案二：组件设置页面沉浸（组件级）
  通过设置[ignoreLayoutSafeArea()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#ignorelayoutsafearea20)并设置高度为LayoutPolicy.matchParent适应父组件，页面背景与布局均扩展至顶部状态栏和底部导航条。作为组件级的沉浸式方案，每个页面均需单独配置。当页面内容与避让区发生冲突时，需由开发者手动进行避让处理。
  | 原始布局 | 组件设置页面沉浸 |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/RmkukmssRFmZUETELOrXEg/zh-cn_image_0000002499574174.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BFD205D87B100D6C1FFD73DB742CA5A97E64604AEA108823A5B1318142E99CC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/BBTq9CocQT2FFh39F5VTQQ/zh-cn_image_0000002499414200.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=407B7B2A848115C53F2E9D70D4738E54AB25D0F98A831C8441E16CC256E3CE99) |
- 方案三：安全区域拓展（组件级）
  设置组件的[expandSafeArea](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#expandsafearea)属性，将组件的安全区域延伸至状态栏或导航条区域，同时保持子组件在安全区内布局，无需额外避让处理。支持指定系统避让区域类型（[SafeAreaType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#safeareatype)）和延伸方向（[SafeAreaEdge](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#safeareaedge)），实现沉浸式的方案可参考[组件安全区方案](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-develop-apply-immersive-effects#组件安全区方案)。
  | 原始布局 | 扩展至状态栏和导航条 | 仅扩展至状态栏 | 仅扩展至导航条 |
  | --- | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/-cn8CV1VSlWeV4Q7_4245g/zh-cn_image_0000002531334135.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=28EA6C5D50ABBC75308C3337822233AA00ED7A84681F16FC11794A5296AC996C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/N8pnssgQSXej-HQjZQ6hjg/zh-cn_image_0000002531374089.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C743DC30779262D87138BC9E834A706A08EE5C58146B3F04790CB29F331D055) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/UHZZo7TSSZa3dt5trs3zLQ/zh-cn_image_0000002499574180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=782E13B33EF293D966B8D6CFBF82BC168115E042CDCEA246041E949F01AF62AD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/LUuL1i8VRSC0lVvKG0jm0g/zh-cn_image_0000002499414206.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=0361651B82B69AED5D25D345C25720B49E926B2EE94D3A4A2C9FA020A7BEE092) |
  - 边界重合要求：组件必须与安全区域边界重合（例如顶部组件需紧贴屏幕顶部）。
  - 组件尺寸限制：配置expandSafeArea属性将组件进行绘制扩展时，需要关注组件不能配置固定宽高尺寸，百分比除外。
  - 滚动容器限制：当父容器是滚动容器时，expandSafeArea属性设置无效。
- 方案四：窗口设置沉浸式显示（窗口级）
  调用窗口强制全屏布局接口[setWindowLayoutFullScreen()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-window-window#setwindowlayoutfullscreen9)设置窗口为沉浸式布局。页面布局范围从安全区域扩展为整个窗口（包括状态栏和导航条），布局范围扩展效果同[组件设置页面沉浸](#table11224183514210)。
  该方案为窗口级沉浸方案，沉浸式布局生效时，所有页面均开启全屏模式，需要开发者在各页面进行避让处理。

各沉浸式方案对比如下：

| 对比维度 | 组件设置背景沉浸 | 组件设置页面沉浸 | 安全区域拓展 | 窗口设置沉浸式显示 |
| --- | --- | --- | --- | --- |
| 级别 | 组件级 | 组件级 | 组件级 | 窗口级 |
| 特点 | 仅背景扩展至避让区，内容默认在安全区 | 背景与内容均扩展至避让区 | 仅背景扩展至避让区，内容默认在安全区 支持指定系统避让区域类型和延伸方向 | 所有页面布局范围扩展至全屏，不自动避让 |
| 使用场景 | 仅页面背景沉浸的场景 | 需组件内容完全覆盖屏幕的场景 | 需要指定延伸区域类型的局部延伸场景 | 应用所有页面均需实现沉浸式 |
| 优点 | 使用简单，易理解 一次配置适配不同窗口模式、窗口方向 支持多组件不同背景扩展 | 使用简单，易理解 一次配置适配不同窗口模式、窗口方向 | 能够对扩展不同的安全区域进行配置 子组件仍在安全区内布局，无需额外的避让处理 | 全局统一生效，适配逻辑集中 |
| 缺点 | 滚动内容无法延伸至避让区 需为每个页面单独配置 | 内容易与避让区元素冲突，需手动处理避让 需为每个页面单独配置 | 滚动内容无法延伸至避让区 参数复杂，理解成本过高 | 需手动计算避让区高度，处理所有内容避让 |

窗口沉浸式效果由不同页面的沉浸实现，页面沉浸式效果由不同组件的沉浸策略组合而成。建议通过组件沉浸方案为每个页面配置不同的沉浸策略，以实现应用的沉浸效果。

#### 避让处理

由于避让区本身有内容展示（如状态栏中的电量、时间等系统信息），或是手势交互（如导航条点击或上滑），在实现应用页面沉浸式效果后，往往会和避让区域产生UI元素的遮挡、视觉上的违和或交互上的冲突等问题，开发者可以针对不同场景选择合适的方式进行适配。

- 使用Window.setWindowSystemBarEnable()方法或Window.setSpecificSystemBarEnabled()方法设置状态栏和导航条的显隐。
  | 显示状态栏和导航条 | 隐藏状态栏和导航条 |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/EBi49tYTRruocK9GsxouNQ/zh-cn_image_0000002531334139.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2BFBFE3B6C93509E78EE19730F1A744AD5FB932AF1CB63FB4068E6688FF1FB6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/3uHeke0jSRyhr5adYDAtHA/zh-cn_image_0000002531374093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=84D6E43A778386EDAC2933BC000C1C5EF36CEA3936BCC55D548FB01DE1E5609B) |
- 使用Window.getWindowAvoidArea()方法获取避让区域的高度，设置应用页面内容的上下padding实现避让状态栏和导航条。
  | 避让前 | 避让后 |
  | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/oCGHYA10TH6cfQftv7aO9A/zh-cn_image_0000002499574186.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=43768EDA385A5CEB039F21D913CA20823EF834890C5436C1D1955D34DCCFBFAB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/IHRZjwNDR5yab4HTZ_IW9g/zh-cn_image_0000002499414210.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8771D7695F920A1E2ADE74BE3B88367FB6427BC007C98327A408FCDFE771C80F) |
- 使用on('avoidAreaChange')动态监听避让区变化。
  - 通过AvoidAreaType.TYPE_SYSTEM获取状态栏区域信息。
  - 通过AvoidAreaType.TYPE_NAVIGATION_INDICATOR获取底部导航条区域信息。
  - 通过AvoidAreaType.TYPE_CUTOUT获取挖孔区信息。

#### 自由窗口标题栏沉浸

在PC设备及平板和Mate XTs设备的自由多窗模式下，开发者可以设置应用窗口的标题栏不可见，将应用页面扩展至原标题栏区域，实现窗口的沉浸式效果。组件沉浸式的策略不适用于自由窗口标题栏的沉浸，需要开发者单独适配。

自由窗口标题栏包含应用图标、应用名称和三个按钮（全屏/还原、最小化、关闭）。通过设置标题栏不可见，隐藏应用图标和应用名称，保留三键区，实现窗口的沉浸式效果。

- 使用setWindowDecorVisible(false)设置隐藏标题栏，只显示右上角三键，此时应用页面拓展至标题栏区域。
- 使用setWindowDecorHeight()接口设置标题栏高度，控制右上角三键区显示以及显示高度。
- 使用setDecorButtonStyle()接口设置右上角按钮颜色、大小、间距、圆角半径等样式。
- 使用getTitleButtonRect()获取窗口标题栏上的三键区位置和大小，用于不同场景下的页面布局避让。
- 使用on('windowTitleButtonRectChange')注册右上角三键大小变化监听。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/NCH43Nr_TpOonnv2t-6k4g/zh-cn_image_0000002531334143.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A49235BD4155DF8152139CF83CC502F60B7712FA8621E7CF7144F8528823259)

#### 顶部或底部背景延伸案例

#### 场景描述

页面背景需延伸至状态栏与导航条区域，页面内容在安全区内展示。

| 全屏 | 分屏 | 悬浮窗 |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/UuddgoHRSsy9vmz9aUV6QA/zh-cn_image_0000002531374097.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=61A4024649ECCB2CFD08626FB5F7BCAEA44A728E452EA9C18C50A7E6EBC4EB1D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/HT0JIxv7ROOM8fIdt2qd2A/zh-cn_image_0000002499574190.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=988FFF7C022638F69174990C50933062ADD1D98F4F76DA80BCE9428576699EA7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/BqG2fKIKTk-Ak0zuvj4dtA/zh-cn_image_0000002499414212.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8506093D9C56186F9130B15A71A886C6942F7491BC6D21A760B17B4F469B48A) |

#### 开发步骤

1. 方案一：组件设置背景沉浸
  组件设置[background()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-background#background10)实现背景延伸，内容自动保留在安全区内，自动适配不同窗口模式和窗口方向下避让区的变化。
  ```
  Column() {
    // ...
  }
  // Add a background for the component to achieve immersive background effect
  .background('#F1F3F5')
  ```
2. 方案二：组件设置页面沉浸 + 避让处理
  - 通过设置ignoreLayoutSafeArea()并设置高度为LayoutPolicy.matchParent适应父组件，将页面扩展至避让区。
    ```
    Column() {
      // ...
    }
    // Expands the layout safe area of a component.
    .ignoreLayoutSafeArea()
    .height(LayoutPolicy.matchParent)
    ```
  - 通过Window.getWindowAvoidArea()方法获取状态栏和导航条高度，并用状态变量avoidSystem记录。
    ```
    // Get the avoid area.
    this.mainWindowInfo.avoidSystem = this.mainWindow.getWindowAvoidArea(window.AvoidAreaType.TYPE_SYSTEM);
    ```
  - 使用on('avoidAreaChange')事件监听避让区域的变化，在监听回调中更新状态变量avoidSystem。
    ```
    public onAvoidAreaChange: (avoidOptions: window.AvoidAreaOptions) => void =
      (avoidOptions: window.AvoidAreaOptions) => {
        if (avoidOptions.type === window.AvoidAreaType.TYPE_SYSTEM) {
          // Default area of the system.
          this.mainWindowInfo.avoidSystem = avoidOptions.area;
        } else if (avoidOptions.type === window.AvoidAreaType.TYPE_CUTOUT) {
          // Cutout area.
          this.mainWindowInfo.avoidCutout = avoidOptions.area;
          this.updateAvoidPadding(avoidOptions.area);
        } else if (avoidOptions.type === window.AvoidAreaType.TYPE_SYSTEM_GESTURE) {
          // Side return gesture area.
          this.mainWindowInfo.avoidSystemGesture = avoidOptions.area;
        } else if (avoidOptions.type === window.AvoidAreaType.TYPE_KEYBOARD) {
          // Fixed soft keyboard area.
          this.mainWindowInfo.avoidKeyboard = avoidOptions.area;
        } else if (avoidOptions.type === window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR) {
          // Bottom navigation bar.
          this.mainWindowInfo.avoidNavigationIndicator = avoidOptions.area;
        }
      };
    ```
  - 设置组件的上下padding分别为状态栏和导航条的高度，使内容避让状态栏和导航条，仅在安全区域显示。
    ```
    Column() {
      // ...
    }
    // ...
    // Set the top and bottom padding to avoid status bar and navigation bar.
    .padding({
      top: this.windowUtil?.mainWindowInfo.avoidSystem?.topRect.height + 'px',
      bottom: this.windowUtil?.mainWindowInfo.avoidNavigationIndicator?.bottomRect.height + 'px'
    })
    ```
  推荐使用上述两种方案实现，相比窗口设置沉浸显示和安全区域拓展，这两种方案实现方式简单易理解，且自动适配不同窗口模式和方向。

#### 挖孔避让案例

#### 场景描述

在需要充分利用屏幕可视区域的场景中，若要在状态栏显示重要信息或操作按钮，不仅需隐藏原始状态栏和导航条，还需对挖孔区域进行避让。这种情况下可以将背景全屏沉浸，内容区对挖孔区域做避让处理。

在以下场景中，挖孔区尺寸可能发生变化，因此需要监听避让区高度等信息的变化，确保UI布局及时适配调整。

- 窗口模式切换（全屏/悬浮窗/分屏等）
- 设备旋转
- 折叠状态切换（展开、折叠）

以设备旋转为例，效果图如下。

| 竖屏-挖孔区在顶部 | 横屏-挖孔区在左侧 | 反向竖屏-挖孔区在底部 | 反向横屏-挖孔区在右侧 |
| --- | --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/NpQFHZDuRA2YNniH-U7aHg/zh-cn_image_0000002531334147.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D73BE614671D8582D5BBA5A516A51EE3346474AD8116E486A406722FF3D1CABA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/PX3F9tCgRfG-RJfn_Aa6bA/zh-cn_image_0000002531374103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=218F2E8ABC2DB4510939E6AD46839BDF61754C12772E4B58BCF2A0B6C6D4A279) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/ys5ITyFdTNO-KLFS88GwMQ/zh-cn_image_0000002499574194.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6765628E439822C985A0A22F36E6637714D1ED84B5113251F56CB09B200E651) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/hjZ1z0zGQWOYSg9DjwVz8w/zh-cn_image_0000002499414218.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=68EAA93D0A7C651AA309722BC95002525442877F61E7CF49AA628C2821BC210F) |

#### 开发步骤

1. 使用ignoreLayoutSafeArea()和height(LayoutPolicy.matchParent)，实现页面沉浸。
  ```
  Column() {
    // ...
  }
  // Expands the layout safe area of a component.
  .ignoreLayoutSafeArea()
  .height(LayoutPolicy.matchParent)
  ```
2. 使用setWindowSystemBarEnable()隐藏状态栏和导航条。
  ```
  // Hide the status bar and navigation bar.
  this.mainWindow.setWindowSystemBarEnable([]).catch((error: BusinessError) => {
    let err = error as BusinessError;
    hilog.error(0x0000, 'testLog', `setWindowSystemBarEnable failed. Code:${err.code}, message:${err.message}`);
  });
  ```
3. 使用on('avoidAreaChange')动态监听避让区变化，通过AvoidAreaType.TYPE_CUTOUT来获取挖孔区域信息。
  ```
  public onAvoidAreaChange: (avoidOptions: window.AvoidAreaOptions) => void =
    (avoidOptions: window.AvoidAreaOptions) => {
      if (avoidOptions.type === window.AvoidAreaType.TYPE_SYSTEM) {
        // Default area of the system.
        this.mainWindowInfo.avoidSystem = avoidOptions.area;
      } else if (avoidOptions.type === window.AvoidAreaType.TYPE_CUTOUT) {
        // Cutout area.
        this.mainWindowInfo.avoidCutout = avoidOptions.area;
        this.updateAvoidPadding(avoidOptions.area);
      } else if (avoidOptions.type === window.AvoidAreaType.TYPE_SYSTEM_GESTURE) {
        // Side return gesture area.
        this.mainWindowInfo.avoidSystemGesture = avoidOptions.area;
      } else if (avoidOptions.type === window.AvoidAreaType.TYPE_KEYBOARD) {
        // Fixed soft keyboard area.
        this.mainWindowInfo.avoidKeyboard = avoidOptions.area;
      } else if (avoidOptions.type === window.AvoidAreaType.TYPE_NAVIGATION_INDICATOR) {
        // Bottom navigation bar.
        this.mainWindowInfo.avoidNavigationIndicator = avoidOptions.area;
      }
    };
  ```
4. 根据挖孔区方位，确定避让方向，并记录在状态变量avoidAreaPadding中。
  - 挖孔区在顶部，则顶部避让 = 挖孔区距屏幕顶部边缘的距离 + 挖孔区域的高度。
  - 挖孔区在左侧，则左侧避让 = 挖孔区距屏幕左侧边缘的距离 + 挖孔区域的宽度。
  - 挖孔区在右侧，则右侧避让 = 屏幕宽度 - 挖孔区距屏幕左侧边缘的距离。
  - 挖孔区在底部，则底部避让 = 屏幕高度 - 挖孔区距屏幕顶部距离。
  ```
  updateAvoidPadding(area: window.AvoidArea) {
    const avoidAreaPadding: Padding = {};
    try {
      // Top cutout area: set top padding.
      if (area.topRect.height > 0) {
        avoidAreaPadding.top = this.uiContext?.px2vp(area.topRect.height + area.topRect.top);
      }
      // Left cutout area: set left padding.
      if (area.leftRect.width > 0) {
        avoidAreaPadding.left = this.uiContext?.px2vp(area.leftRect.left + area.leftRect.width);
      }
      // Right cutout area: set right padding.
      if (area.rightRect.width > 0) {
        avoidAreaPadding.right = this.uiContext?.px2vp(display.getDefaultDisplaySync().width - area.rightRect.left);
      }
      // Bottom cutout area: set bottom padding.
      if (area.bottomRect.height > 0) {
        avoidAreaPadding.bottom = this.uiContext?.px2vp(display.getDefaultDisplaySync().height - area.bottomRect.top);
      }
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'TestLog', `Failed to set avoid padding. Code: ${err.code}, message: ${err.message}`);
    }
    this.mainWindowInfo.avoidAreaPadding = avoidAreaPadding;
  }
  ```
5. 设置组件padding，进行避让。
  ```
  Column() {
    // ...
  }
  // ...
  // Set paddings to avoid notch.
  .padding(this.mainWindowInfo?.avoidAreaPadding)
  ```

#### 自由窗口标题栏沉浸案例

#### 场景描述

自由窗口模式下，需隐藏默认标题栏，保留关闭、最小化、最大化三键区，使页面延伸至原标题栏区域，实现窗口沉浸式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/giLBhVjSTH-H5AzEqc6wmA/zh-cn_image_0000002531334153.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9544E503A9D67099300A6F84F8D7F4677B2E3D4284375D9DCB3A6A3E29A2DAE4)

#### 开发步骤

1. 使用setWindowDecorVisible(false)接口设置标题栏的隐藏，仅保留右上角的三键区。
  ```
  this.mainWindow.setWindowDecorVisible(false);
  ```
2. 使用setWindowDecorHeight()接口设置标题栏高度，控制右上角三键区显示高度。
  ```
  this.mainWindow.setWindowDecorHeight(56);
  ```
3. 使用setDecorButtonStyle()接口设置右上角按钮大小，和页面顶部icon大小保持一致。
  ```
  this.mainWindow.setDecorButtonStyle({ buttonIconSize: 24 });
  ```
4. 使用on('windowTitleButtonRectChange')注册右上角三键大小变化监听，用于页面布局避让。
  ```
  public onWindowButtonRectChange: (titleButtonRect: window.TitleButtonRect) => void =
    (titleButtonRect: window.TitleButtonRect) => {
      // Update the rectangle information of the title bar button.
      this.mainWindowInfo.titleButtonRect = titleButtonRect;
    }
  ```
5. 使用padding进行布局避让。
  ```
  Column() {
    // ...
  }
  .padding({
    right: this.mainWindowInfo.isImmersive === ImmersiveType.IMMERSIVE ? this.mainWindowInfo.titleButtonRect?.width :
      0
  })
  ```

#### 示例代码

[沉浸式页面开发](https://gitcode.com/harmonyos_samples/Immersive)
