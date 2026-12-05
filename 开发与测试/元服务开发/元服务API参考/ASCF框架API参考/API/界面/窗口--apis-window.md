---
title: "窗口"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/apis-window
fileName: apis-window
lang: cn
section: "开发与测试 > 元服务开发 > 元服务API参考 > ASCF框架API参考 > API > 界面"
updated: "2026-11-27 06:56:08"
---
# 窗口

#### has.onWindowResize

has.onWindowResize(function callback)

监听窗口尺寸变化事件。

**起始版本：** 1.0.14

**约束与限制：**

当前接口在元服务被嵌入式运行时暂不支持使用，建议规避或替换类似功能接口。

**参数：**

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| callback | function | 是 | 窗口尺寸变化事件的监听函数。 |

**callback返回值：**

返回窗口尺寸信息的Object类型，包括以下字段。

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| size | Object | 窗口尺寸信息。 |

**size具体字段：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| windowWidth | number | 变化后的窗口宽度，单位：px。 |
| windowHeight | number | 变化后的窗口高度，单位：px。 |

**示例：**

```
has.onWindowResize((res) => {
  console.info('onWindowResize', res);
});
```

#### has.offWindowResize

has.offWindowResize(function callback)

移除监听窗口尺寸变化事件。

**起始版本：** 1.0.14

**约束与限制：**

当前接口在元服务被嵌入式运行时暂不支持使用，建议规避或替换类似功能接口。

**参数：**

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| callback | function | 否 | onWindowResize传入的监听函数。不传此参数则移除所有监听函数。 |

**示例：**

```
const callback = (res) => {
  console.info('onWindowResize', res);
};
has.onWindowResize(callback);
has.offWindowResize(callback);
```
