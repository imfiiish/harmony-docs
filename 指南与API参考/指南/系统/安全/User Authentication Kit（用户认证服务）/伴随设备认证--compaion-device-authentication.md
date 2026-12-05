---
title: "伴随设备认证"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/compaion-device-authentication
fileName: compaion-device-authentication
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > User Authentication Kit（用户认证服务）"
updated: "2026-11-30 07:14:15"
---
# 伴随设备认证

从API版本26.0.0开始，用户认证服务新增伴随设备认证方式。用户可通过佩戴的伴随设备完成身份认证。

#### 接口说明

具体参数、返回值、错误码等描述，请参考对应的[@ohos.userIAM.userAuth (用户认证)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth)。

| 接口名称 | 功能描述 |
| --- | --- |
| getUserAuthInstance(authParam: AuthParam, widgetParam: WidgetParam): UserAuthInstance | 获取UserAuthInstance对象，用于执行用户身份认证。发起伴随设备认证时，[AuthParam](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#authparam10)的authType需指定为[UserAuthType.COMPANION_DEVICE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8)。 |
| on(type: 'result', callback: IAuthCallback): void | 订阅用户身份认证结果。 |
| off(type: 'result', callback?: IAuthCallback): void | 取消订阅用户身份认证结果。 |
| start(): void | 执行用户认证。 |

#### 伴随设备无感认证

发起伴随设备认证前需先在主设备上“设置->生物识别与密码->协同认证”页面添加伴随设备。具体流程如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/ms-uMSNXR9SjBT2BIz74Rg/zh-cn_image_0000002797992120.png?HW-CC-KV=V1&HW-CC-Date=20261205T121153Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2C8AAC517D7FFFF48F64CF8E615F58AAF91AA0271F0F2643D407CD3ABE1AE7D)

发起伴随设备认证时，[AuthParam](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#authparam10)的authType只能指定为[UserAuthType.COMPANION_DEVICE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8)，不能与PIN、FACE、FINGERPRINT同时指定。

#### 开发准备

1. [申请权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/prerequisites#申请权限)：ohos.permission.ACCESS_BIOMETRIC。
2. 指定用户认证相关参数[AuthParam](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#authparam10)（包括挑战值、认证类型[UserAuthType.COMPANION_DEVICE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8)和认证等级[AuthTrustLevel](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#authtrustlevel8)）、配置认证控件界面[WidgetParam](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#widgetparam10)，调用[getUserAuthInstance](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetuserauthinstance10)获取认证对象。
3. 调用[UserAuthInstance.on('result')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#onresult10-1)接口订阅认证结果。
4. 调用[UserAuthInstance.start](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#start10)接口发起认证，通过[IAuthCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#iauthcallback10)回调返回认证结果[UserAuthResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#userauthresult10)。当认证成功时返回认证通过类型（[UserAuthType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8)）和令牌信息（AuthToken）。

**示例**

发起伴随设备认证，采用认证可信等级≥ATL2的伴随设备认证，获取认证结果。

```
companionDeviceAuthentication() {
  try {
    const randData = getRandData();
    if (!randData) {
      return;
    }
    // 设置认证参数
    const authParam: userAuth.AuthParam = {
      challenge: randData,
      authType: [userAuth.UserAuthType.COMPANION_DEVICE],
      authTrustLevel: userAuth.AuthTrustLevel.ATL2,
    };
    // 配置认证界面
    const widgetParam: userAuth.WidgetParam = {
      title: resourceToString($r('app.string.title')),
    };
    // 获取认证对象
    const userAuthInstance = userAuth.getUserAuthInstance(authParam, widgetParam);
    Logger.info('get userAuth instance successfully.');
    // 订阅认证结果
    userAuthInstance.on('result', {
      onResult: (result: userAuth.UserAuthResult) => {
        try {
          Logger.info('userAuthInstance callback.');
          this.result[ResultIndex.EXAMPLE_1] = (`${result.result}`);
          // 可在认证结束或其他业务需要场景，取消订阅认证结果。
          userAuthInstance.off('result');
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          Logger.error(`onResult failed, code: ${err?.code}, Message: ${err?.message}`);
        }
      }
    });
    // 启动认证
    userAuthInstance.start();
    Logger.info('auth start successfully.');
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    Logger.error(`auth failed, code is ${err?.code}, message is ${err?.message}`);
  }
}
```

#### 示例代码

- 可参考用户认证服务示例代码。
