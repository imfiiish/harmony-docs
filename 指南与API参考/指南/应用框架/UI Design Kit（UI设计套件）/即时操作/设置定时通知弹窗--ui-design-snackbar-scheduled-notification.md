---
title: "设置定时通知弹窗"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-design-snackbar-scheduled-notification
fileName: ui-design-snackbar-scheduled-notification
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > UI Design Kit（UI设计套件） > 即时操作"
updated: "2026-11-30 07:09:56"
---
# 设置定时通知弹窗

#### 场景介绍

从6.0.0(20)版本开始，新增支持设置定时通知弹窗。

[HdsSnackBar (即时操作)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdssnackbar)支持定时通知弹窗。当应用开发者需要定时通知提醒弹窗时，可以通过HdsSnackBar的show方法显示HdsSnackBar弹窗，设置duration是大于0的时间表示弹窗是定时消失的，默认定时时间是5000ms。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/8ecwxvl9R0SjTP_kHQxf1A/zh-cn_image_0000002826631905.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121148Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAE6730288C6A5EA1DE9F29B3B864A89631331C42C8D43266187B46AC637E2F2)

#### 开发步骤

1. 导入相关模块。
  ```
  import {
    HdsSnackBar,
    SnackBarIconOptions,
    SnackBarMessageOptions,
    SnackBarOperationOptions,
    SnackBarStyleOptions,
    SnackBarOperationType
  } from '@kit.UIDesignKit';
  ```
2. 创建UIContext，创建HdsSnackBar对象hdsSnackBar，调用HdsSnackBar对象的show方法可以显示HdsSnackBar弹窗，入参是左侧图标icon、中间文本message、右侧操作区operation、样式style，其中右侧操作区设置类型是带有右箭头的文本按钮，其中style中设置duration是2000ms表示HdsSnackBar弹窗2秒后定时消失。
3. 设置arrowButtonId和nextFocusId两个属性，支持开发者自定义Tab键走焦能力。
  ```
  @Entry
  @ComponentV2
  struct Index {
    uiContext: UIContext = this.getUIContext();
    hdsSnackBar: HdsSnackBar = new HdsSnackBar(this.uiContext);
    icon: SnackBarIconOptions = {
      icon: $r('sys.symbol.checkmark_circle')
    }
    message: SnackBarMessageOptions = {
      title: $r('sys.string.ohos_id_text_location_button_description_current_position'),
      content: $r('sys.string.ohos_id_text_save_button_description_save')
    }
    operation: SnackBarOperationOptions = {
      operationType: SnackBarOperationType.TEXT_WITH_ARROW,
      content: $r('sys.string.ohos_id_text_save_button_description_save_image'),
      arrowButtonId: 'snackBarArrowButton'
    }
    style: SnackBarStyleOptions = {
      nextFocusId: 'button',
      duration: 2000
    }
  
    build() {
      Column() {
        Blank()
          .height(400)
        Button('文字按钮和右箭头的SnackBar弹窗，2秒后定时消失')
          .onClick(() => {
            this.hdsSnackBar.show(this.icon, this.message, this.operation, this.style);
          })
          .id("button")
  
        Button('关注')
          .nextFocus({
            // 这里forward的id必须和SnackBarOperationOptions接口中传入的arrowButtonId相同
            forward: 'snackBarArrowButton'
          })
      }
      .width('100%')
      .height('100%')
      .backgroundColor(0xF1F3F5)
    }
  }
  ```
