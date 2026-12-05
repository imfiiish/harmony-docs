---
title: "ArkTS是否支持多继承"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-95
fileName: faqs-arkts-95
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:33"
---
# ArkTS是否支持多继承

接口支持多继承，类仅支持单继承。示例如下：

```
class TestClassA {
  address: string = '';
}

class TestClassB {
  name: string = '';
}

// report errors：Classes can only extend a single class.
// class TestClassC extends TestClassA, TestClassB {
// }

interface AreaSize {
  calculateAreaSize(): number;
}

interface Cal {
  Sub(a: number, b: number): number;
}

interface Area extends AreaSize, Cal {
  areaName: string;
  length: number;
  width: number;
}
```
