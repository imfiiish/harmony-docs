---
title: "ArkTS正则表达式使用常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkts-kit-faq-0005
fileName: arkts-kit-faq-0005
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS） > 常见问题"
updated: "2026-10-27 03:21:52"
---
# ArkTS正则表达式使用常见问题

**Q：如何使用正则表达式？**

**A**：首先使用new RegExp()定义一个正则表达式：

```
const reg = new RegExp('ba');
```

然后，通过test() 方法检测字符串是否匹配，如果字符串中有匹配的值返回true，否则返回false：

```
const res = reg.test('bar');
console.info('result', res);
```
