---
title: "TextInput组件的下划线设置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1413
fileName: faqs-arkui-1413
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:06"
---
# TextInput组件的下划线设置

#### 问题现象

开发者在使用TextInput组件时，对组件的下划线使用有以下几个经典场景：

- 场景一：如何实现TextInput组件下划线在文本输入时的动态显示和隐藏？
- 场景二：TextInput设置类型不是InputType.Normal类型时，如何设置下划线？
- 场景三：如何实现TextInput组件的下划线在获得焦点时闪烁的效果？

#### 背景知识

- TextInput是单行文本输入框组件，下划线只支持InputType.Normal类型，其他如Password或者Number类型时，设置showUnderline下划线不会生效。
- outline属性（轮廓）是绘制于元素周围的一条线，位于边框边缘的外围，可起到突出元素的作用。

#### 解决方案

- 场景一：TextInput组件，可以按需配置显示还是隐藏下划线，可参考官方文档设置下划线。
- 场景二：当TextInput设置类型不是InputType.Normal类型时，可通过outline属性来设置下划线。
  ```
  @Entry
  @Component
  struct PageOne {
    build() {
      Row() {
        Column() {
          TextInput({ placeholder: 'input your password...' })
            .width('95%')
            .height(40)
            .margin(20)
            .type(InputType.Password)
            .maxLength(9)
            .showPasswordIcon(true)
            .backgroundColor('#00000000')
            // 设置下划线
            .outline({
              width: { bottom: 1 },
              color: Color.Black,
            });
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/6TUABTpHQtOamaeh9Zo_Mw/zh-cn_image_0000002658962481.png?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=BABD397F9EF27BBCDBB9A967CE3F98796E1146078E829189F8219B153B3028DA)
- 场景三：要添加闪烁效果，可以在输入框获得焦点时通过定时器来交替改变下划线的颜色。
  ```
  @Entry
  @Component
  struct PageTwo {
    @State bottomColor: Color = Color.Black;
  
    build() {
      Row() {
        Column() {
          TextInput({ placeholder: 'input your password...' })
            .type(InputType.Normal)
            .width('95%')
            .height(50)
            .showUnderline(true)
            .underlineColor({
              normal: this.bottomColor,
  
            })
            .onFocus(() => {
              setInterval(() => {
                this.bottomColor = this.bottomColor === Color.Red ? Color.Blue : Color.Red;
              }, 500); // 每500毫秒改变一次颜色
            });
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
  效果预览：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/tDNGD6xVRG6QCinP2z360Q/zh-cn_image_0000002628603270.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=09A0A9EABC8C7E560ED6882BD866843BC99425DFC039E673E2057F5ABB57DF26)
