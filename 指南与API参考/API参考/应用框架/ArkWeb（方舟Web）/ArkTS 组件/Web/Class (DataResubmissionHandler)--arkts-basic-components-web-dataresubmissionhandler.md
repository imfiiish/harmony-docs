---
title: "Class (DataResubmissionHandler)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-dataresubmissionhandler
fileName: arkts-basic-components-web-dataresubmissionhandler
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkWeb（方舟Web） > ArkTS 组件 > Web"
updated: "2026-11-30 07:20:48"
---
# Class (DataResubmissionHandler)

DataResubmissionHandler是Web组件中处理网页表单数据重新提交的处理类。当网页需要重新提交之前已发送的表单数据时，Web组件会通过onDataResubmitted事件回调提供DataResubmissionHandler实例给应用，允许应用决定是否重新提交表单数据或取消导航。

- 该组件从API version 8开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。
- 本Class从API version 9开始支持。
- 示例效果请以真机运行为准。

#### constructor9+

constructor()

DataResubmissionHandler的构造函数。

**系统能力：** SystemCapability.Web.Webview.Core

#### resend9+

resend(): void

重新发送表单数据。

**系统能力：** SystemCapability.Web.Webview.Core

**示例：**

```
// xxx.ets
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct WebComponent {
  controller: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Web({ src: 'www.example.com', controller: this.controller })
        .onDataResubmitted((event) => {
          console.info('onDataResubmitted');
          event.handler.resend();
        })
    }
  }
}
```

#### cancel9+

cancel(): void

取消重新发送表单数据。

**系统能力：** SystemCapability.Web.Webview.Core

**示例：**

```
// xxx.ets
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct WebComponent {
  controller: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Web({ src: 'www.example.com', controller: this.controller })
        .onDataResubmitted((event) => {
          console.info('onDataResubmitted');
          event.handler.cancel();
        })
    }
  }
}
```
