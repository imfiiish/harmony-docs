---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/weather-service-preparations
fileName: weather-service-preparations
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Weather Service Kit（天气服务）"
updated: "2026-11-30 07:06:39"
---
# 开发准备

在阅读本章节前，请先参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作及指纹配置，再继续进行以下开发活动。

#### 开通天气服务

Weather Service Kit当前仅面向系统应用开放，暂不对外开放。

1. 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console#/home)。
2. 在所有应用模块，点击对应应用。
3. 选择“开放能力管理”页签，勾选“天气服务”能力开关，点击保存按钮。

#### 申请权限

应用在使用Weather Service Kit能力前，需在应用的module.json5配置文件中声明所需权限。涉及的权限包括：

- ohos.permission.INTERNET：用于请求对应天气相关数据。

```
{
  "module": {
    // ...
    "requestPermissions": [
      {
        "name": "ohos.permission.INTERNET",
        // ...
      },
      // ...
    ]
  }
}
```

#### 配置Profile文件

在接口调用过程中，天气服务会对您的Profile文件进行鉴权。因此，您需要在开通天气服务后，按照[配置签名信息](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview#配置签名信息)的流程，申请并配置签名信息。

#### （可选）申请位置权限

获取用户当前位置的天气数据，需要调用Location Kit（位置服务）获取当前位置经纬度信息，使用前参考[申请权限](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-geolocationmanager#申请权限)。
