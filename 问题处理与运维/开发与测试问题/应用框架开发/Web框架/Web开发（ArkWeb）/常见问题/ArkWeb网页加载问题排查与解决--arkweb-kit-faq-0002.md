---
title: "ArkWeb网页加载问题排查与解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkweb-kit-faq-0002
fileName: arkweb-kit-faq-0002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb） > 常见问题"
updated: "2026-10-27 03:21:49"
---
# ArkWeb网页加载问题排查与解决

**Q：Web组件加载发生错误对应错误码如何获取？**

**A**：网页加载遇到错误时触发[onErrorReceive](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-events#onerrorreceive)回调。回调函数会返回相关错误码，需要了解错误码的具体含义。相关错误码可以参考[@ohos.web.netErrorList (ArkWeb网络协议栈错误列表)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-neterrorlist)。

**Q：Webview如何加载带有#路由的链接？**

**A**：Web组件的src使用'resource://rawfile/LoadWebLink.html#AAA'这种格式进行加载，具体可参考如下代码：

```
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct LoadWebLink {
  controller: webview.WebviewController = new webview.WebviewController();

  build() {
    RelativeContainer() {
      Web({ src: 'resource://rawfile/LoadWebLink.html#AAA', controller: this.controller })
    }
    .height('100%')
    .width('100%')
  }
}
```
