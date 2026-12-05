---
title: "设置页签栏的模糊样式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-design-hds-tabs-fuzzy-style
fileName: ui-design-hds-tabs-fuzzy-style
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > UI Design Kit（UI设计套件） > 底部页签"
updated: "2026-11-30 07:09:56"
---
# 设置页签栏的模糊样式

#### 场景介绍

从6.0.0(20)版本开始，新增支持设置页签栏的模糊样式。

[HdsTabs (底部页签)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdstabs)容器组件扩展支持页签栏设置直接模糊和渐变模糊效果。

- 直接模糊
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/eoHo-gonSh-esNG_gBHvuw/zh-cn_image_0000002798151960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=704106C2FFAAD0C815110F9F579CBD74A087B6F847FD5B7F85A5DA9BA79F3C4B)
- 渐变模糊
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/NaLefksISc-xnBDb6kDU1Q/zh-cn_image_0000002797992032.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=51C56D6B7797E8A5B4799E861A848B17D89636928C9734C16641CA00709C230D)

#### 约束条件

1. 依赖页签栏位于容器底部，barPosition设置为BarPosition.End，vertical设置为false。
2. TabBar叠加在TabContent之上，barOverlap设置为true。
3. 去掉TabBar节点，barBackgroundBlurStyle默认设置的模糊的属性值为BlurStyle.NONE。

#### 开发步骤

1. 导入相关模块。
  ```
  // 从6.0.2(22)版本开始，无需手动导入HdsTabsAttribute。具体请参考HdsTabs的导入模块说明。
  import { HdsTabs, HdsTabsAttribute, HdsTabsController } from '@kit.UIDesignKit';
  ```
2. 创建Hds一级容器组件，设置HdsTabs组件的barBackgroundStyle样式，可以自定义模糊的颜色和高度，实现渐变模糊。
  1. 当开发者通过Tabs组件属性barBackgroundBlurStyle设置模糊时，HdsTabs的默认模糊效果失效。
  2. 当开发者通过Tabs组件属性barBackgroundEffect设置模糊时，HdsTabs的默认模糊效果失效。
  3. 当开发者通过Tabs组件属性barBackgroundColor设置背景色时，HdsTabs的默认模糊效果只有模糊半径生效，模糊半径为80vp。
  ```
  @Entry
  @Component
  struct Index {
    private controller: HdsTabsController = new HdsTabsController();
  
    build() {
      Column() {
        HdsTabs({ controller: this.controller }) {
          TabContent() {
            Column().width('100%').height('100%').backgroundColor(Color.Pink)
          }
          .tabBar({ icon: $r('app.media.startIcon'), text: '页签1' })
  
          TabContent() {
            Column().width('100%').height('100%').backgroundColor(Color.Blue)
          }
          .tabBar({ icon: $r('app.media.startIcon'), text: '页签2' })
        }
        .barOverlap(true)
        .barPosition(BarPosition.End)
        .vertical(false)
        .barBackgroundStyle({
          maskColor: Color.Yellow,
          maskHeight: 80
        })
      }
      .width('100%')
      .height('100%')
    }
  }
  ```
