---
title: "权限申请被拒绝后，再次申请权限，是否出现申请权限弹窗"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-access-control-1
fileName: faqs-access-control-1
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 程序访问控制"
updated: "2026-10-27 03:22:17"
---
# 权限申请被拒绝后，再次申请权限，是否出现申请权限弹窗

当用户拒绝过一次权限申请后，再次调用[requestPermissionsFromUser](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9)接口申请同一权限时，系统将不会再次弹出权限申请弹窗。对于申请授权的返回值请参见：[PermissionRequestResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-permissionrequestresult)。
