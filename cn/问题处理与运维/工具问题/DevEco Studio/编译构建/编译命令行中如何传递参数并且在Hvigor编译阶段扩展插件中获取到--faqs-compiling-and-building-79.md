---
title: "编译命令行中如何传递参数并且在Hvigor编译阶段扩展插件中获取到"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-79
fileName: faqs-compiling-and-building-79
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:09"
---
# 编译命令行中如何传递参数并且在Hvigor编译阶段扩展插件中获取到

使用hvigor命令：

```
 > hvigorw -s -p key1=value2222
```

获取自定义参数代码：

```
// hvigorfile.ts
import { harTasks } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';

export default {
    system: harTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
    plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
console.log('value===', hvigor.getParameter().getExtParam('key1'));
```
