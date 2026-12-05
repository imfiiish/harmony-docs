---
title: "如何选择图文混排的实现方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-23
fileName: faqs-arkui-23
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:38"
---
# 如何选择图文混排的实现方案

1. 轻量级Span和ImageSpan图文混排：可通过Text组件中嵌套ImageSpan子组件和Span子组件的方式，实现图文混排。具体实现可参考ImageSpan中的示例1（设置对齐方式）。
2. 富文本RichEditor支持文本交互式编辑和图文混排，通过addTextSpan()方法添加文本内容，通过addImageSpan()方法添加图片内容。具体实现可参考RichEditor中的示例1（更新文本样式）。
