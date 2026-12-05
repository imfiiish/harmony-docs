---
title: "如何实现Web和Webview对前端常用框架（如Vue，React）的适配"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-35
fileName: faqs-arkweb-35
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:15"
---
# 如何实现Web和Webview对前端常用框架（如Vue，React）的适配

以Vue工程为例，使用runJavaScript API和javaScriptProxy API实现与Vue工程的交互。

- runJavaScript API异步执行JavaScript脚本并返回结果。
- javaScriptProxy API注入JavaScript对象到window对象并调用方法。
- 可以将Vue中的方法绑定到document对象上，实现Vue与JavaScript脚本的交互。

**参考链接**

[runJavaScript](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascript)

[javaScriptProxy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-attributes#javascriptproxy)
