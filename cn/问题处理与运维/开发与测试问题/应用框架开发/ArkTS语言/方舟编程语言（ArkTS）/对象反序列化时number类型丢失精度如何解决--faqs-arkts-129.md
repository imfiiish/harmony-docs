---
title: "对象反序列化时number类型丢失精度如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-129
fileName: faqs-arkts-129
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:39"
---
# 对象反序列化时number类型丢失精度如何解决

1. 通过JSON.parse()解析，可以通过传入options参数，指定options为bigIntMode: JSON.BigIntMode.PARSE_AS_BIGINT，来处理BigInt的模式。
  示例代码参考如下：
  ```
  import { JSON } from '@kit.ArkTS';
  
  let options: JSON.ParseOptions = {
    bigIntMode: JSON.BigIntMode.PARSE_AS_BIGINT,
  }
  let numberText = '{"largeNumber":1122333444455556666677777888889}';
  let numberObj = JSON.parse(numberText, (key: string, value: Object | undefined | null): Object | undefined | null => {
    if (key === "largeNumber") {
      return value;
    }
    return value;
  }, options) as Object;
  
  @Entry
  @Component
  struct BigIntDemo {
    @State str: string = 'bigint num';
  
    build() {
      Row() {
        Column() {
          Button(this.str)
            .onClick(() => {
              console.info((numberObj as object)?.["largeNumber"]); // 1122333444455556666677777888889
            })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
2. 使用三方库json-bigint处理。
