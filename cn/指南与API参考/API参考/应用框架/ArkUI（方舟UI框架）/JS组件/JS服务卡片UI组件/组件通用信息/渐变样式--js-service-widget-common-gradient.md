---
title: "渐变样式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-service-widget-common-gradient
fileName: js-service-widget-common-gradient
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > JS组件 > JS服务卡片UI组件 > 组件通用信息"
updated: "2026-11-30 07:23:42"
---
# 渐变样式

组件普遍支持在style或css中设置渐变样式，可以平稳过渡两个或多个指定的颜色。

从API version 8开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。

开发框架支持线性渐变 (linear-gradient)和重复线性渐变 (repeating-linear-gradient)两种渐变效果。

#### 线性渐变/重复线性渐变

使用渐变样式，需要定义过渡方向和过渡颜色。

#### 过渡方向

通过direction或者angle指定过渡方向。

- direction：进行方向渐变。
- angle：进行角度渐变。

```
background: linear-gradient(direction/angle, color, color, ...);
background: repeating-linear-gradient(direction/angle, color, color, ...);
```

#### 过渡颜色

支持以下四种方式：#ff0000、#ffff0000、rgb(255, 0, 0)、rgba(255, 0, 0, 1)，需要指定至少两种颜色。

**参数：**

| 名称 | 类型 | 默认值 | 必填 | 描述 |
| --- | --- | --- | --- | --- |
| direction | to <side-or-corner> <side-or-corner> = [left \| right] \|\| [top \| bottom] | to bottom (由上到下渐变) | 否 | 指定过渡方向，如：to left (从右向左渐变) ，或者to bottom right (从左上角到右下角)。 |
| angle | <deg> | 180deg | 否 | 指定过渡方向，以元素几何中心为坐标原点，水平方向为X轴，angle指定了渐变线与Y轴的夹角(顺时针方向)。 |
| color | <color> [<length>\|<percentage>] | - | 是 | 定义使用渐变样式区域内颜色的渐变效果。 |

**示例：**

1. 默认渐变方向为从上向下渐变。
  ```
  #gradient {
    height: 300px;
    width: 600px;
    /* 从顶部开始向底部由红色向绿色渐变 */
    background: linear-gradient(red, #00ff00);
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/e06BTqEGSvq0YW1EFy5RiA/zh-cn_image_0000002798154352.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D61A035BC07F84564FA00A16E197BBA243FCA0EA020F0BA723FBE5A6E1C1EA6)
2. 45度夹角渐变。
  ```
  /* 45度夹角，从红色渐变到绿色 */
  background: linear-gradient(45deg, rgb(255, 0, 0),rgb(0, 255, 0));
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/57XbThXMRQacQkl97ko8Cw/zh-cn_image_0000002797994422.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=76DEE4C3AD9269AA4B26FE26DAB437D62A131938FB473C05D334D5DC7BDCED5D)
3. 设置方向从左向右渐变。
  ```
  /* 从左向右渐变，在距离左边90px和距离左边360px (600*0.6) 之间270px宽度形成渐变 */
  background: linear-gradient(to right, rgb(255, 0, 0) 90px, rgb(0, 255, 0) 60%);
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/g2Z_LSwbRcGBhROlsiDPzQ/zh-cn_image_0000002826634293.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=18658D23B390B4444EC7A7F2D6BA8ABCF5B7324441A66EA2BD3B663B3D95D81B)
4. 重复渐变。
  ```
  /* 从左向右重复渐变，重复渐变区域30vp（60-30）透明度0.5 */
  background: repeating-linear-gradient(to right, rgba(255, 255, 0, 1) 30vp,rgba(0, 0, 255, .5) 60vp);
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/iOKezz7ITm6xHB5w5Is1uw/zh-cn_image_0000002826514353.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A1586AB78872A4F33B802EACB0EEC9643ADB0740097ACEF8B6D475BEE07B089)
