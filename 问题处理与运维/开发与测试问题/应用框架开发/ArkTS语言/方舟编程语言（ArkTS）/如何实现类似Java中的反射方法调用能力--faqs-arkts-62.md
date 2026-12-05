---
title: "如何实现类似Java中的反射方法调用能力"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-62
fileName: faqs-arkts-62
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:30"
---
# 如何实现类似Java中的反射方法调用能力

可以通过[动态import](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-dynamic-import#动态import实现方案介绍)的方式实现类似反射能力，具体实现可参考以下代码。

```
import('./module').then(
  module => {
    const t = module.DataTable.tagName();
  });
```

```
export class DataTable {
  constructor() {
  }
  static tagName(){
    return 'data-table'
  }
}
```
