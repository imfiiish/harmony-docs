---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-development-preparation
fileName: atomic-development-preparation
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 经营履约能力开发 > 广告"
updated: "2026-11-27 07:15:03"
---
# 开发准备

#### 申请权限

元服务在使用Ads Kit能力前，需要检查是否已经获取对应权限。如未获得授权，需要声明对应权限。

Ads Kit所需的权限有：

- ohos.permission.INTERNET：用于请求和展示广告、回传竞价结果。

在模块的module.json5中配置所需申请的权限，示例代码如下所示：

```
{
  "module": {
    "requestPermissions": [
      {
        "name": "ohos.permission.INTERNET"
      }
    ]
  }
}
```
