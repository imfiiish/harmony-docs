---
title: "如何生成UUID的字符串"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-20
fileName: faqs-arkts-20
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:26"
---
# 如何生成UUID的字符串

使用util工具的generateRandomUUID函数可以生成字符串类型的UUID，示例如下：

```
let uuid = util.generateRandomUUID(true);
console.info("RFC 4122 Version 4 UUID:" + uuid); // Output randomly generated UUID
```

**参考链接**

[util.generateRandomUUID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-util#utilgeneraterandomuuid9)
