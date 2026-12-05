---
title: "hsp依赖检查错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-hsp-dependency-check-error
fileName: faqs-hsp-dependency-check-error
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > ASCF Toolkit"
updated: "2026-11-27 07:14:57"
---
# hsp依赖检查错误

**问题现象：**

在编译过程中，报错显示hsp依赖检查错误，缺失文件。

**可能原因：**

分包异步化功能依赖ASCF运行时版本为1.0.8及以上，需要在module.json5中修改依赖。

**解决措施：**

找到主包module.json5添加如下依赖：

```
 "dependencies": [
  {
    "bundleName": "com.huawei.hms.ascfruntime",
    "moduleName": "ascf",
      "versionCode": 10008300
  }
 ],
```
