---
title: "Native侧如何获取可操作的文件目录"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-38
fileName: faqs-ndk-38
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发"
updated: "2026-10-27 03:20:32"
---
# Native侧如何获取可操作的文件目录

当前native侧暂无可直接获取文件目录的接口，可以通过ArkTS侧获取相关路径信息，然后传递到native侧使用。

ArkTS侧获取路径信息代码示例：

```
import { common } from '@kit.AbilityKit';

const context = AppStorage.get("context") as UIContext;
let hostContext = context.getHostContext() as common.UIAbilityContext;
let filesDir = hostContext.filesDir;
```
