---
title: "如何清除输入框焦点"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-296
fileName: faqs-arkui-296
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:40"
---
# 如何清除输入框焦点

可以使用FocusController的[clearFocus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#clearfocus12)方法来清除焦点并关闭软键盘，示例代码如下：

```
this.getUIContext().getFocusController().clearFocus()
```
