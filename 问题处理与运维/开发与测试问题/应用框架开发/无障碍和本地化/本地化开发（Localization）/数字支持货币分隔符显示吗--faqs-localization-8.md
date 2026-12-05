---
title: "数字支持货币分隔符显示吗"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-localization-8
fileName: faqs-localization-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 无障碍和本地化 > 本地化开发（Localization）"
updated: "2026-10-27 03:20:21"
---
# 数字支持货币分隔符显示吗

可以通过NumberFormat设置数字的显示格式

```
let numberFormat = new Intl.NumberFormat('zh-CN');
console.info(`numfmt: ${numberFormat.format(1000000)}`);
```

**参考链接**

[numberformat使用参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-intl#numberformat)
