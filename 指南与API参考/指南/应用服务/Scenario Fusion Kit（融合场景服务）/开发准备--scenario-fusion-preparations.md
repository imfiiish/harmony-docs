---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-fusion-preparations
fileName: scenario-fusion-preparations
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Scenario Fusion Kit（融合场景服务）"
updated: "2026-11-30 07:06:39"
---
# 开发准备

请先参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作及指纹配置，再继续进行以下开发活动。

#### 申请权限

开发者需要根据实际场景申请对应权限，请保证符合[权限使用的基本原则](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-permission-mgmt-overview#权限使用的基本原则)。然后参考[声明权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/declare-permissions)声明对应权限。

| 权限 | 使用场景 |
| --- | --- |
| ohos.permission.GET_WIFI_INFO | 使用场景化API获取Wi-Fi信息需要申请该权限（使用5.0.1(13)及以上版本时不需要设置该权限）。 |
| ohos.permission.ACCESS_BLUETOOTH | 使用场景化API获取蓝牙信息需要申请该权限（使用5.0.1(13)及以上版本时不需要设置该权限）。 |

获取用户程序访问控制权限可参考[程序访问控制管理](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9)。
