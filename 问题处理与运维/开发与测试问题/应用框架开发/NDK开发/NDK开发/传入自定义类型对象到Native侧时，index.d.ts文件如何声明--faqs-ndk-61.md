---
title: "传入自定义类型对象到Native侧时，index.d.ts文件如何声明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-61
fileName: faqs-ndk-61
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发"
updated: "2026-10-27 03:20:37"
---
# 传入自定义类型对象到Native侧时，index.d.ts文件如何声明

此处以testCb为例

```
class testCb {
  testNum: number = 0;
  testString: string = "";
}
```

方法一：

在index.d.ts文件中使用object类型进行声明。

```
export const modifyObject: (a: object) => object;
```

方法二：

创建xx.ts文件，并在该文件中导出类。然后在index.d.ts文件中导入并使用该类。

test.ts 导出类声明。

```
export class testCa {
  testNum: number = 0;
  testString: string = "";
}
```

在index.d.ts中导入并使用。

```
import { testCa } from "../../../ets/pages/interface/CustomObject"
export const test1: (a: testCa) => void;
```
