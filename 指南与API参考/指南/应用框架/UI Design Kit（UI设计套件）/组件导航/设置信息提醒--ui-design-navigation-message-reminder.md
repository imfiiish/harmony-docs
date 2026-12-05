---
title: "设置信息提醒"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-design-navigation-message-reminder
fileName: ui-design-navigation-message-reminder
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > UI Design Kit（UI设计套件） > 组件导航"
updated: "2026-11-30 07:09:56"
---
# 设置信息提醒

#### 场景介绍

从5.1.0(18)版本开始，导航组件新增支持菜单栏设置信息提醒能力。

当应用开发者需要在导航组件菜单项右上角附加消息提醒时，可以通过设置标题栏菜单中的[badge](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdsnavigation#hdsnavigationbadgeiconoptions)属性，实现信息提醒能力。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/tG88l2IoQUeimP71pNJaxw/zh-cn_image_0000002798151952.png?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDFE34DF259D3BF47DEA80DAC4C0934983F6BB39C171AEA7824E0C364A808DAF)

#### 开发步骤

1. 导入相关模块。
  ```
  // 从6.0.2(22)版本开始，无需手动导入HdsNavigationAttribute。具体请参考HdsNavigation的导入模块说明。
  import { HdsNavigation, HdsNavigationAttribute, HdsNavigationTitleMode } from '@kit.UIDesignKit';
  ```
2. 创建一级导航组件，通过配置titleBar中menu的badge属性，设置信息提醒样式。
  ```
  @Entry
  @Component
  struct Index {
    build() {
      HdsNavigation() { // 创建HdsNavigation组件
      }
      .titleBar({
        content: {
          // 标题栏内容设置
          menu: {
            // 标题栏菜单区域内容设置
            value: [{
              content: {
                // 第一个菜单项内容设置
                label: 'menu1',
                icon: $r('sys.symbol.AI_search'),
                isEnabled: true
              },
              badge: {
                // 第一个菜单项信息提醒设置
                count: 1
              }
            }, {
              content: {
                // 设置第二个菜单项内容，设置为普通文本按钮
                label: 'menu2',
                icon: $r('sys.symbol.wifi'),
                isEnabled: true,
                componentId: 'menu_1',
                action: () => {
                }
              },
              badge: {
                // 第二个菜单项信息提醒设置
                value: '消息'
              }
            }]
          },
          title: { mainTitle: 'MainTitle' },
        }
      })
      .titleMode(HdsNavigationTitleMode.MINI)
      .hideBackButton(true)
    }
  }
  ```
