---
title: "新建元服务卡片"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-service-create-page
fileName: atomic-service-create-page
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 开发第一个元服务"
updated: "2026-11-27 07:14:32"
---
# 新建元服务卡片

1. 在元服务中新建一张卡片。
  - 在“Project”窗口，在“entry”模块目录右键选择“New > Service Widget > Dynamic Widget”，进入卡片模板选择界面，如下图所示：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/XWhdItUHQzevin6oVzj-9A/zh-cn_image_0000002714364606.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=3592D9D8AF46543D857D8649D649517AEE0B0A58C9B1172EACD2600ED4559B7C)
  - 选择“Hello World”卡片模板，点击“Next”，进入卡片配置页面：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/5FtnxrhLS2yE8qyhjMhTOg/zh-cn_image_0000002743963505.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=354AEB3EED440D601DF9F7EE7F8F6DF9870F602DB71F2C5430EE8FBE581B2437)
    - Service widget name：卡片的名称，在同一个应用/服务中，卡片名称不能重复，且只能包含大小写字母、数字和下划线。
    - Display name：卡片预览面板上显示的卡片名称。仅API 11 及以上Stage工程支持配置该字段。
    - Description：卡片的描述信息。
    - Language：界面开发语言，可选择创建ArkTS/JS卡片。
      元服务只支持ArkTS卡片，不支持JS卡片。
    - Support dimension：选择卡片的规格。部分卡片支持同时设置多种规格。首次创建服务卡片时，将默认生成一个EntryCard目录，用于存放卡片快照。
    - Default dimension：在下拉框中可选择默认的卡片。
    - Ability name：选择一个挂靠服务卡片的Form Ability，或者创建一个新的Form Ability。
    - Module name：卡片所属的模块。
  - 卡片配置信息保持默认设置即可，点击“Finish”完成元服务默认卡片的新建。
2. 在默认卡片的UI页面中添加按钮，并为按钮添加动画效果。
  删除“**WidgetCard.ets**”文件中默认生成的卡片代码，新增如下示例代码：
  ```
  @Entry
  @Component
  struct WidgetCard {
    @State x: number = 1
    @State y: number = 1
  
    build() {
      Column() {
        Button('Click to enlarge')
          .onClick(() => {
            this.x = 1.1
            this.y = 1.1
          })
          .scale({ x: this.x, y: this.y })
          .animation({
            curve: Curve.EaseOut,
            playMode: PlayMode.AlternateReverse,
            duration: 200,
            onFinish: () => {
              this.x = 1
              this.y = 1
            }
          })
      }
      .padding('10vp')
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center)
    }
  }
  ```
3. 卡片动画效果预览。
  打开WidgetCard.ets文件，单击预览器中的
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/ADi6yykdRHuO6sI89yJydg/zh-cn_image_0000002714524568.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=17BC49E8A95B8C0C5BB861EB01C74973A82B26BDCDF4A25631C7F174578FD359)
  按钮进行刷新。效果如下图所示：
  **图1**卡片按钮点击动画效果 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/Gbdrr5-dSduCASdzAvnJ2w/zh-cn_image_0000002744123477.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=64D4C4A3D21DE235DA7F119C345F6F4CF4B594CED1C7329298E54BFB42B7E601)
4. 实现点击卡片跳转到首页，从而进入元服务。在卡片中添加如下示例代码，实现点击卡片空白处即可进入元服务。
  ```
  @Entry
  @Component
  struct WidgetCard {
    @State x: number = 1
    @State y: number = 1
  
    build() {
      Column() {
        Button('Click to enlarge')
          .onClick(() => {
            this.x = 1.1
            this.y = 1.1
          })
          .scale({ x: this.x, y: this.y })
          .animation({
            curve: Curve.EaseOut,
            playMode: PlayMode.AlternateReverse,
            duration: 200,
            onFinish: () => {
              this.x = 1
              this.y = 1
            }
          })
      }
      .padding('10vp')
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center)
      .onClick(() => {
        postCardAction(this, {
          "action": 'router',
          "abilityName": 'EntryAbility',
          "params": {
            "message": 'router test'
          }
        });
      })
    }
  }
  ```
5. 当需要替换元服务卡片的快照图片时，将“EntryCard > entry > base > snapshot > widget-2x2.png”替换成自定义的卡片快照效果图片：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/VVG2MA3lQOa6DvGTNaxn6Q/zh-cn_image_0000002714364604.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5D8D39D01DB8A41ECDF7F219304BB3E311B37C2DA8AD0E5900B0377FEEEF65E)
