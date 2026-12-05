---
title: "如何在Index.ets中导出默认导出的对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-145
fileName: faqs-arkts-145
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:45"
---
# 如何在Index.ets中导出默认导出的对象

**问题现象**

```
// src/main/ets/api/AppInterfaces.ets
import { DemoService } from "../service/DemoService";
class AppInterfaces {
  demoService?: DemoService;
}
export default new AppInterfaces() as AppInterfaces;
// Index.ets
export AppInterfaces from './src/main/ets/api/AppInterfaces';
```

报错提示：Cannot find name 'AppInterfaces'. <ArkTSCheck>

**解决措施**

```
import { DemoService } from "../service/DemoService";
class AppInterfaces {
  demoService?: DemoService;
}
let test = new AppInterfaces()
export default test;
```
