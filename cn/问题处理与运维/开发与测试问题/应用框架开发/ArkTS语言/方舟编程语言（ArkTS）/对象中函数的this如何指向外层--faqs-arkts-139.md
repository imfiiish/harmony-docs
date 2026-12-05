---
title: "对象中函数的this如何指向外层"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-139
fileName: faqs-arkts-139
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:42"
---
# 对象中函数的this如何指向外层

通过箭头函数实现。参考代码如下：

```
interface T {
  start: () => number
}
@Component
struct PointingOuterLayer {
  @State num: number = 1
  obj: T = {
    start: () => {
      return this.num
    }
  }
```
