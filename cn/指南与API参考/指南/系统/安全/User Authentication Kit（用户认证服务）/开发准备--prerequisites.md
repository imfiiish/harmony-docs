---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/prerequisites
fileName: prerequisites
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > User Authentication Kit（用户认证服务）"
updated: "2026-11-30 07:13:57"
---
# 开发准备

应用在开发用户身份认证功能时，需要先了解以下流程，并根据实际需求参考对应指导开发。

- [查询设备支持的用户身份认证能力](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/obtain-supported-authentication-capabilities)。
- [发起身份认证请求，获取身份认证结果](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/start-authentication)。
- 校验和使用认证结果：请参考[通用密钥库二次认证密钥访问控制](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-identity-authentication-overview)。
- （可选）[认证过程中取消认证](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cancel-authentication)。
- （可选）[切换自定义认证](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/apply-custom-authentication)。

#### 申请权限

在开发具备用户身份认证的应用前，需要先申请权限ohos.permission.ACCESS_BIOMETRIC，应用才能使用生物特征识别能力（如人脸、指纹）进行身份认证。

该权限授权方式为system_grant（系统授权），开发者只需要在module.json5配置文件的requestPermissions标签中声明权限，即可获取系统授权。具体声明指导请参考[申请应用权限-声明权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/declare-permissions)。

如需查询和订阅用户识别结果，需申请ohos.permission.ACCESS_USER_PASSIVE_RECOGNITION，授权方式同为system_grant。
