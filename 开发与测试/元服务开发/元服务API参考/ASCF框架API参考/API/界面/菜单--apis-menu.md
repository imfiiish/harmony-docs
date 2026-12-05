---
title: "菜单"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/apis-menu
fileName: apis-menu
lang: cn
section: "开发与测试 > 元服务开发 > 元服务API参考 > ASCF框架API参考 > API > 界面"
updated: "2026-11-27 06:56:07"
---
# 菜单

#### has.getMenuButtonBoundingClientRect

has.getMenuButtonBoundingClientRect(): Object

获取菜单按钮（右上角胶囊按钮）的布局位置信息。坐标信息以屏幕左上角为原点。

布局信息包含了元服务menuBar的左右margin。

**起始版本：** 1.0.10

**约束与限制：**

当前接口在元服务被嵌入式运行时暂不支持使用，建议规避或替换类似功能接口。

**返回值：**

返回菜单按钮布局位置信息的Object对象，包括以下字段。

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| width | number | 宽度，单位：px。 |
| height | number | 高度，单位：px。 |
| top | number | 上边界坐标，单位：px。 |
| right | number | 右边界坐标，单位：px。 |
| bottom | number | 下边界坐标，单位：px。 |
| left | number | 左边界坐标，单位：px。 |

**示例：**

```
const res = has.getMenuButtonBoundingClientRect();
console.info(res.width);
console.info(res.height);
console.info(res.top);
console.info(res.right);
console.info(res.bottom);
console.info(res.left);
```
