---
title: "如何在系统深色模式下使用getColorSync(resource)返回深色颜色值"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-354
fileName: faqs-arkui-354
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# 如何在系统深色模式下使用getColorSync(resource)返回深色颜色值

目前有两种方案可供参考：

1. 传递资源ID。
  ```
  this.getUIContext().getHostContext()?.resourceManager.getColorSync($r('app.color.xxx').id);
  ```
2. 在配置了dark限定词目录的包的module.json5文件中添加配置。
  ```
  "metadata": [
    {
      "name": "ContextResourceConfigLoadFromParentTemp",
      "value": "true"
    }
  ],
  ```
