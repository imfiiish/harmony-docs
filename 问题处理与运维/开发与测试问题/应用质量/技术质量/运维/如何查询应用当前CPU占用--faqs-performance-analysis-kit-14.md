---
title: "如何查询应用当前CPU占用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-14
fileName: faqs-performance-analysis-kit-14
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维"
updated: "2026-11-03 03:57:14"
---
# 如何查询应用当前CPU占用

目前有两种方式查询当前CPU占用：

在代码中查询：

可以使用 `hidebug.getCpuUsage` 接口查询 CPU 占用。参考代码如下：

```
let cpuUsage: number = hidebug.getCpuUsage();
```

在命令行中查询：

- 根据hdc命令行工具指导，完成环境准备。
- 正常连接设备。
  ```
  hidumper --cpuusage <pid>
  hidumper --cpuusage
  ```

**参考链接**

[hidebug.getCpuUsage](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-hidebug#hidebuggetcpuusage9)

[hidumper](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hidumper)
