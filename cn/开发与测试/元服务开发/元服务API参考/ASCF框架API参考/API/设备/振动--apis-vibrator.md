---
title: "振动"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/apis-vibrator
fileName: apis-vibrator
lang: cn
section: "开发与测试 > 元服务开发 > 元服务API参考 > ASCF框架API参考 > API > 设备"
updated: "2026-11-27 06:56:06"
---
# 振动

#### has.vibrateShort

has.vibrateShort(Object object)

使设备发生较短时间的振动（15ms）。

**起始版本：** 1.0.0

**需要权限：** 在module.json5中声明**ohos.permission.VIBRATE**。

**参数：**

参数为Object对象，包括以下字段。

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| type | string | 是 | 振动强度类型，有效值为：heavy、medium、light。 |
| success | function | 否 | 接口调用成功的回调函数。 |
| fail | function | 否 | 接口调用失败的回调函数。 |
| complete | function | 否 | 接口调用结束的回调函数（调用成功、失败都会执行）。 |

**fail返回值：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| errMsg | string | 错误信息。 |

**错误码信息：**

| 错误码 | 错误信息 |
| --- | --- |
| 12000401 | vibrateShort error. 更多错误信息参考：[振动错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-vibrator) |

**示例：**

```
has.vibrateShort({
  type: 'heavy',
  success: (res) => {
    console.info('vibrateShort success', res);
  },
  fail: (err) => {
    console.error('vibrateShort fail', err);
  },
  complete: (res) => {
    console.info('vibrateShort complete', res);
  }
});
```

#### has.vibrateLong

has.vibrateLong(Object object)

使设备发生较长时间的振动（400ms）。

**起始版本：** 1.0.0

**需要权限：** 在module.json5中声明**ohos.permission.VIBRATE**。

**参数：**

参数为Object对象，包括以下字段。

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| success | function | 否 | 接口调用成功的回调函数。 |
| fail | function | 否 | 接口调用失败的回调函数。 |
| complete | function | 否 | 接口调用结束的回调函数（调用成功、失败都会执行）。 |

**错误码信息：**

| 错误码 | 错误信息 |
| --- | --- |
| 12000501 | vibrateLong error. 更多错误信息参考：[振动错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-vibrator) |

**示例：**

```
has.vibrateLong({
  success: () => {
    console.info('vibrateLong success');
  },
  fail: (err) => {
    console.error('vibrateLong fail', err);
  },
  complete: (res) => {
    console.info('vibrateLong complete', res);
  }
});
```
