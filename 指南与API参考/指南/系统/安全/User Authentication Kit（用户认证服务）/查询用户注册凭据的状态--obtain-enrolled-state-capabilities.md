---
title: "查询用户注册凭据的状态"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/obtain-enrolled-state-capabilities
fileName: obtain-enrolled-state-capabilities
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > User Authentication Kit（用户认证服务）"
updated: "2026-11-30 07:14:14"
---
# 查询用户注册凭据的状态

调用者需感知用户注册凭据（人脸、指纹、口令）的变化，可使用该接口查询当前用户注册凭据的状态。

#### 接口说明

具体参数、返回值、错误码等描述，请参考对应的[userAuth.getEnrolledState](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetenrolledstate12)。

| 接口名称 | 功能描述 |
| --- | --- |
| getEnrolledState(authType : UserAuthType): EnrolledState | 根据指定的认证类型，查询用户注册凭据的状态，用于感知注册凭据变化。 |

#### 开发步骤

1. [申请权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/prerequisites#申请权限)：ohos.permission.ACCESS_BIOMETRIC。
2. 指定认证类型（[UserAuthType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8)），调用[getEnrolledState](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetenrolledstate12)接口查询用户注册凭据的状态。

以查询用户人脸注册凭据的状态为例：

```
obtainingEnrolledCredentialInformation() {
  try {
    let enrolledState = userAuth.getEnrolledState(userAuth.UserAuthType.FACE);
    Logger.info('get current enrolled state successfully.');
    return enrolledState.credentialDigest;
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    Logger.error(`get current enrolled state failed, code is ${err?.code}, message is ${err?.message}`);
    return false;
  }
}
```

#### 示例代码

- 可参考用户认证服务示例代码。
