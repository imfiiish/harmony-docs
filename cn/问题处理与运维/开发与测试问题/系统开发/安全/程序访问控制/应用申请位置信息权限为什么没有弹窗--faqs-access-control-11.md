---
title: "应用申请位置信息权限为什么没有弹窗"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-access-control-11
fileName: faqs-access-control-11
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 程序访问控制"
updated: "2026-10-27 03:22:20"
---
# 应用申请位置信息权限为什么没有弹窗

#### 可能原因

未在module.json5文件中配置相关位置权限。

#### 解决措施

主要涉及三种权限：

- ohos.permission.LOCATION用于获取精准位置。
- ohos.permission.APPROXIMATELY_LOCATION用于获取模糊位置。
- ohos.permission.LOCATION_IN_BACKGROUND用于后台定位的场景。

开发者根据需要在module.json5文件中配置进行声明，并获取用户明确授权方可使用，获取授权有两种方式：（1）通过[requestPermissionsFromUser接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9)向用户弹窗以获得授权。（2）跳转到应用权限设置页面，打开开关进行授权。

#### 参考链接

[申请位置权限开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/location-permission-guidelines)
