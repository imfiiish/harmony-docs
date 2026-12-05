---
title: "如何在Web请求时添加header头"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-37
fileName: faqs-arkweb-37
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:15"
---
# 如何在Web请求时添加header头

可以通过loadUrl方法设置headers。该方法接收两个参数：url表示需要加载的URL，headers为数组类型表示附加的HTTP请求头。

```
// With parameter headers
this.controller.loadUrl('www.example.com', [{ headerKey: "headerKey", headerValue: "headerValue" }]);
```

**参考链接**

[loadUrl](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#loadurl)

[WebHeader](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-i#webheader)
