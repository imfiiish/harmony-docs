---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/development-preparation
fileName: development-preparation
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Ads Kit（广告服务）"
updated: "2026-11-30 07:06:39"
---
# 开发准备

#### 申请权限

应用在使用Ads Kit能力前，需要检查是否已经获取对应权限。如未获得授权，需要声明对应权限。

Ads Kit所需的权限有：

- ohos.permission.INTERNET：用于请求和展示广告、回传竞价结果。
- ohos.permission.APP_TRACKING_CONSENT：用于获取开放匿名设备标识符。

在模块的module.json5中配置所需申请的权限，其中跨应用关联权限[ohos.permission.APP_TRACKING_CONSENT](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionapp_tracking_consent)为user_grant权限，reason和abilities标签必填，配置方式参见[requestPermissions标签说明](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/declare-permissions#在配置文件中声明权限)。

示例代码如下所示：

```
{
  "module": {
    "requestPermissions": [
      {
        "name": "ohos.permission.APP_TRACKING_CONSENT",
        "reason": "$string:reason",
        "usedScene": {
          "abilities": [
            "EntryAbility"
          ],
          "when": "inuse"
        }
      },
      {
        "name": "ohos.permission.INTERNET"
      }
    ]
  }
}
```
