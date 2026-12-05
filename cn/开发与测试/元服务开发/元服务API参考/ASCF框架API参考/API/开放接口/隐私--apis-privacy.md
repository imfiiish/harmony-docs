---
title: "隐私"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/apis-privacy
fileName: apis-privacy
lang: cn
section: "开发与测试 > 元服务开发 > 元服务API参考 > ASCF框架API参考 > API > 开放接口"
updated: "2026-11-27 06:56:06"
---
# 隐私

#### has.onPrivacyStateChanged

has.onPrivacyStateChanged(function callback)

监听隐私协议变化事件。

**起始版本：** 1.0.0

**参数：**

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| callback | function | 是 | 隐私协议变化事件的回调函数。 |

**callback返回值：**

在ASCF运行时2.0.1版本之前，返回值为JSON格式的string，需反序列化；2.0.1及以后版本，返回值为Object类型。返回值包括以下字段：

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| resultType | number | 用户是否同意隐私协议。返回resultType为1表示同意。 |
| appIndex | number | 应用包的分身索引标识，仅在分身应用中生效。 |

**示例：**

```
has.onPrivacyStateChanged((res) => {
  console.info('onPrivacyStateChanged:', res);
});
```

#### has.getPrivacySetting

has.getPrivacySetting(Object object)

查询隐私授权情况。

**起始版本：** 1.0.0

**参数：**

参数为Object对象，包括以下字段。

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| success | function | 否 | 接口调用成功的回调函数。 |
| fail | function | 否 | 接口调用失败的回调函数。 |
| complete | function | 否 | 接口调用结束的回调函数（调用成功、失败都会执行）。 |

**success返回值**：

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| needAuthorization | boolean | 是否需要用户授权隐私协议。 |

**错误码：**

| 错误码 | 错误信息 |
| --- | --- |
| 11000701 | getPrivacySetting error. |

**示例：**

```
has.getPrivacySetting({
  success: (res) => {
    console.info('getPrivacySetting success', res);
  },
  fail: (err) => {
    console.error('getPrivacySetting fail', err);
  },
  complete: (res) => {
    console.info('getPrivacySetting complete', res);
  }
});
```
