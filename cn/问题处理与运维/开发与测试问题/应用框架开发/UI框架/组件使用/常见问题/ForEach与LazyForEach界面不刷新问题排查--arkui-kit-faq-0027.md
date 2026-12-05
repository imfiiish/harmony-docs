---
title: "ForEach与LazyForEach界面不刷新问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkui-kit-faq-0027
fileName: arkui-kit-faq-0027
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用 > 常见问题"
updated: "2026-10-27 03:22:16"
---
# ForEach与LazyForEach界面不刷新问题排查

**Q：使用ForEach&LazyForEach循环渲染时，会出现更改数据源时，界面不刷新的情况。如何解决？**

**A**：ForEach/LazyForEach 刷新原理：如果未提供 keyGenerator，框架会基于 item 和 index 自动生成 key。默认的键值生成函数为 `(item: T, index: number) => index + '__' + JSON.stringify(item)`。修改状态变量数据源时，ForEach 或 LazyForEach 会捕捉到 key 的变化，从而通过重建组件节点来刷新。

参考链接：[LazyForEach：数据懒加载](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach)、[ForEach：循环渲染](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-rendering-control-foreach)。
