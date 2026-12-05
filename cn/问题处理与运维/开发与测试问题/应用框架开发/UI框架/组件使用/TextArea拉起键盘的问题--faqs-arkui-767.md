---
title: "TextArea拉起键盘的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-767
fileName: faqs-arkui-767
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:14"
---
# TextArea拉起键盘的问题

#### 问题现象

如何在TextArea组件展示时拉起键盘，并通过按钮控制键盘的拉起和关闭？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/yZ3V2317Ra60a_th0aLgAA/zh-cn_image_0000002658915019.png?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EC99672D7CF27F49FE671DCCED28BE362101821941AD4928A211EB5B96E64E1)

#### 背景知识

- TextArea：多行文本输入框组件，当输入的文本内容超过组件宽度时会自动换行显示。
- clearFocus：清除焦点，将焦点强制转移到页面根容器节点，焦点链路上其他节点失焦。
- requestFocus：通过组件的id将焦点转移到组件树对应的实体节点。当前帧生效。

#### 解决方案

1. 设置defaultFocus属性为true来指定TextArea组件为当前页的默认焦点；
2. 创建isFocus变量标识当前键盘是否拉起状态；
3. 根据isFocus值响应对应的点击事件，使用clearFocus、requestFocus接口控制键盘拉起与关闭状态。
  ```
  import { window } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct TextAreaExample {
    @State operate: string = '收起键盘';
    @State isFocus: boolean = false;
    private controller: TextInputController = new TextInputController();
  
    aboutToAppear() {
      window.getLastWindow(this.getUIContext().getHostContext(), (err, win) => {
        if (err.code) {
          return;
        }
        win.setWindowLayoutFullScreen(true);
      });
    }
  
    build() {
      Column() {
        TextArea({ placeholder: '请输入...', controller: this.controller })
          .padding(12)
          .borderRadius(30)
          .id('myTextArea')
          .defaultFocus(true)
          .margin({ top: 10, bottom: 10 })
          .onFocus(() => {
            this.isFocus = true;
          })
          .onBlur(() => {
            this.isFocus = false;
          })
  
        Button(this.operate)
          .fontSize(16)
          .type(ButtonType.Normal)
          .borderRadius(25)
          .margin({ top: 50, bottom: 60 })
          .backgroundColor(0x0A59F7)
          .onClick(() => {
            if (this.isFocus) {
              this.getUIContext().getFocusController().clearFocus();
              this.operate = '唤起键盘';
            } else {
              this.getUIContext().getFocusController().requestFocus('myTextArea');
              this.operate = '收起键盘';
            }
          })
      }
      .height('100%')
      .width('100%')
      .padding(16)
      .backgroundColor(0xF1F3F5)
      .justifyContent(FlexAlign.Center)
    }
  }
  ```

#### 常见FAQ

Q：TextArea中如何点击外部收起软键盘？

A：可以通过输入法服务InputMethodController的[stopInputSession](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inputmethod#stopinputsession9)接口，控制点击空白区域是否收起键盘。

```
import { inputMethod } from '@kit.IMEKit';

@Entry
@Component
struct Index {
  build() {
    Column() {
      TextArea()
    }
    .height('100%')
    .onTouch(() => {
      // 收起键盘
      let inputMethodController = inputMethod.getController();
      inputMethodController.stopInputSession()
    })
  }
}
```

Q：TextArea中如何设置成点击不拉起软键盘，仅作为滚动文本展示？

A：使用[focusable](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-focus#focusable)控制当前组件无法获得焦点。

Q：TextArea如何在enterKeyType为send的情况下，点击发送不收起键盘？

A：TextArea组件中自定义onsubmit方法，在按下软键盘回车键时，使用SubmitEvent.keepEditableState阻止输入法在失焦情况下关闭。示例代码如下：

```
@Entry
@Component
struct Index {
  build() {
    Column() {
      TextArea().enterKeyType(EnterKeyType.Send)
        .onSubmit((enterKey: EnterKeyType, event?: SubmitEvent) => {
          event?.keepEditableState()
        })
    }
  }
}
```
