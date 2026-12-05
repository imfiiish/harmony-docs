---
title: "被动获焦场景下，如何控制RichEditor不拉起软键盘"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-932
fileName: faqs-arkui-932
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:17"
---
# 被动获焦场景下，如何控制RichEditor不拉起软键盘

#### 问题现象

有一个UI，上方为Text，Text有bindMenu，点击会弹出Menu；下方为RichEditor，点击会弹出键盘。当RichEditor中处理输入态时、键盘处于弹出状态，点击Text弹出Menu，RichEditor中失焦、键盘消失。Menu消失后，RichEditor又获焦，键盘又弹出，怎样让键盘不再弹出？

问题效果预览：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/pOcXUYT_QZaSNHaEpzFKqw/zh-cn_image_0000002658799613.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121429Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAB42A87D459CA087D06C50B40BF78522B46676A7E37687A615EAF0C34EA25E5)

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/oqkepX81QCixSz5T9xgFKw/zh-cn_image_0000002628560254.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121429Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9EEF0F0E5C4C079E9E46BBE047E8480B1C149925CDF063E176F11E7173FF7C7)

#### 背景知识

- 焦点控制：自定义组件的走焦效果，可设置组件是否走焦和具体的走焦顺序。
- 焦点事件：焦点事件指页面焦点在可获焦组件间移动时触发的事件，组件可使用焦点事件来处理相关逻辑。
- requestFocus：方法语句中可使用的全局接口，调用此接口可以主动让焦点在下一帧渲染时转移至参数指定的组件上。
- enableKeyboardOnFocus：设置RichEditor通过点击以外的方式获焦时，是否主动拉起软键盘。

#### 解决方案

- 方案一：使用enableKeyboardOnFocus属性设置RichEditor通过点击以外的方式获焦时，不拉起软键盘（推荐方案）。
  ```
  @Entry
  @Component
  struct Index {
    message: string = 'Operation';
    controller: RichEditorController = new RichEditorController();
    options: RichEditorOptions = { controller: this.controller };
  
    build() {
      Column() {
        Text(this.message)
          .fontSize($r('app.float.page_text_font_size'))
          .fontWeight(FontWeight.Bold)
          .margin({ top: 20, bottom: 20 })
          .bindMenu(this.MyMenu)
          .id('TextComponent')
  
        RichEditor(this.options)
          .height(200)
          .borderWidth(2)
          .borderColor(Color.Black)
          .width('99%')
          .margin({ top: 20, bottom: 20 })
          .enableKeyboardOnFocus(false)
          .onReady(() => {
            this.controller.addTextSpan('创建RichEditor组件。', {
              style: {
                fontColor: Color.Black,
                fontSize: 15
              }
            });
          })
      }
      .height('100%')
      .width('100%')
    }
  
    @Builder
    MyMenu() {
      Menu() {
        MenuItem({ content: '复制', labelInfo: 'Ctrl+C' });
        MenuItem({ content: '粘贴', labelInfo: 'Ctrl+V' });
      }
    }
  }
  ```
- 方案二：使用onFocus、onBlur、onClick组合事件，定义变量richEditorClick属性，业务逻辑为：onClick事件中设置richEditorClick为true，onBlur事件中设置richEditorClick为false，onFocus事件中根据richEditorClick值判断是否清除焦点。
  ```
  @Entry
  @Component
  struct Scene2 {
    message: string = 'Operation';
    @State richEditorClick: boolean = false;
    controller: RichEditorController = new RichEditorController();
    options: RichEditorOptions = { controller: this.controller };
  
    build() {
      Column() {
        Text(this.message)
          .fontSize($r('app.float.page_text_font_size'))
          .fontWeight(FontWeight.Bold)
          .margin({top: 20, bottom: 20})
          .bindMenu(this.MyMenu)
          .id('Operation')
  
        RichEditor(this.options)
          .height(200)
          .borderWidth(2)
          .borderColor(Color.Black)
          .width('99%')
          .margin({top: 20, bottom: 20})
          .onFocus(() => {
            console.info(`RichEditor focus`);
            if (!this.richEditorClick) {
              this.getUIContext().getFocusController().clearFocus();
              // 部分组件可以使用该方法，如：Button组件支持，Text组件不支持
            }
          })
          .onBlur(() => {
            console.info(`RichEditor blur`);
            this.richEditorClick = false;
          })
          .onClick(() => {
            console.info(`RichEditor click`);
            this.richEditorClick = true;
          })
          .onReady(() => {
            this.controller.addTextSpan('创建RichEditor组件。', {
              style: {
                fontColor: Color.Black,
                fontSize: 15
              }
            });
          })
      }
      .height('100%')
      .width('100%')
    }
  
    @Builder
    MyMenu() {
      Menu() {
        MenuItem({ content: '复制', labelInfo: 'Ctrl+C' });
        MenuItem({ content: '粘贴', labelInfo: 'Ctrl+V' });
      }
    }
  }
  ```
- 方案三：在其他组件失焦时，主动选择一个组件作为焦点组件（使用requestFocus接口）。
  ```
  @Entry
  @Component
  struct Scene3 {
    message: string = 'Operation';
    controller: RichEditorController = new RichEditorController();
    options: RichEditorOptions = { controller: this.controller };
  
    build() {
      Column() {
        Button(this.message)
          .fontSize($r('app.float.page_text_font_size'))
          .fontWeight(FontWeight.Bold)
          .margin({top: 20, bottom: 20})
          .bindMenu(this.MyMenu)
          .id('Operation')
  
        RichEditor(this.options)
          .height(200)
          .borderWidth(2)
          .borderColor(Color.Black)
          .width('99%')
          .margin({top: 20, bottom: 20})
          .onReady(() => {
            this.controller.addTextSpan('创建RichEditor组件。', {
              style: {
                fontColor: Color.Black,
                fontSize: 15
              }
            });
          })
      }
      .height('100%')
      .width('100%')
    }
  
    @Builder
    MyMenu() {
      Menu() {
        MenuItem({ content: '复制', labelInfo: 'Ctrl+C' })
        MenuItem({ content: '粘贴', labelInfo: 'Ctrl+V' })
      }
      .onBlur(() => {
        // 部分组件可以使用该方法，如：Button组件支持，Text组件不支持
        this.getUIContext().getFocusController().requestFocus('Operation');
      })
    }
  }
  ```

#### 常见FAQ

Q：为什么不能通过设置[defaultFocus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-focus#defaultfocus9)属性为false，在其他组件失焦时，使RichEditor组件不再获取焦点？

A：defaultFocus仅在初次创建的页面第一次进入时生效。

#### 总结

RichEditor组件获焦时软键盘不主动弹起，有以下方式：

- 目标组件不获焦，其他组件失焦后，主动选择一个组件获焦。
- 通过onFocus/onBlur组合，被动获焦时清除焦点或将焦点转移到其他组件。
- 设置被动获焦后不主动拉起软键盘，如通过enableKeyboardOnFocus属性设置RichEditor组件点击以外的方式获焦时，不拉起软键盘。
