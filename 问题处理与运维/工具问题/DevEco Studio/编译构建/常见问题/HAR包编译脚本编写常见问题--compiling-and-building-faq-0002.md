---
title: "HAR包编译脚本编写常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/compiling-and-building-faq-0002
fileName: compiling-and-building-faq-0002
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建 > 常见问题"
updated: "2026-10-27 03:15:18"
---
# HAR包编译脚本编写常见问题

**Q：如何写har包的编译脚本？**

**A**：在har包目录下的hvigorfile.ts文件中编写代码如下：

```
import { harTasks } from '@ohos/hvigor-ohos-plugin';

function harTask(): HvigorPlugin {
    return {
        pluginId: 'harTask',
        apply(node: HvigorNode) {
            console.log('hello harTasks!');
        }
    }
}

export default {
    system: harTasks,
    plugins: [harTask()]
}
```
