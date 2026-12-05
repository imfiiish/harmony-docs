---
title: "CanvasRenderingContext2D对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-lite-components-canvas-canvasrenderingcontext2d
fileName: js-lite-components-canvas-canvasrenderingcontext2d
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > JS组件 > 兼容JS的类Web开发范式（ArkUI.Lite） > 画布组件"
updated: "2026-11-30 07:23:04"
---
# CanvasRenderingContext2D对象

使用CanvasRenderingContext2D在canvas画布组件上进行绘制，绘制对象可以是矩形、文本。

- 从API版本23开始，预览器已取消JS文件48KB的大小限制。对于API版本22及之前，JS文件大小不能超过48KB。
- 由于轻量级设备的资源受限，canvas能力不适用于需要进行重复绘制图形的场景（如不断旋转的指针、不断变幻位置的图形），大量的绘制指令会导致内存不足问题，不建议使用。如需实现组件的旋转或平移效果，可使用CSS动画，具体请参见[动画样式](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-lite-components-common-animation)。

**示例：**

```
<!-- xxx.hml -->
<div>
    <canvas ref="canvas1" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
    <input type="button" style="width: 180px; height: 60px;" value="fillStyle" onclick="handleClick" />
</div>
```

```
// xxx.js
export default {
  handleClick() {
    const el = this.$refs.canvas1;
    const ctx = el.getContext('2d');
    ctx.beginPath();
    ctx.arc(100, 75, 50, 0, 6.28);
    ctx.stroke();
  },
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/-SUc7ZNkRDmawiPmKUi2sQ/zh-cn_image_0000002798154344.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD6A5E6C73CA2E79831AEA8E5B8666E99EA8EED4EF164A193C0F7EF4B6DB0A0F)

#### fillRect()

填充一个矩形。

**参数：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | number | 指定矩形左上角点的x坐标。 |
| y | number | 指定矩形左上角点的y坐标。 |
| width | number | 指定矩形的宽度。 |
| height | number | 指定矩形的高度。 |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/RZpfJ9-0RWq1sJIeHL7dVQ/zh-cn_image_0000002797994414.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=F57B6C6DD7EFD7186A10924DCDA66F89D7BFEA242BD478062F655B3FB49AB42B)

```
ctx.fillRect(20, 20, 200, 150);
```

#### fillStyle

指定绘制的填充色。

**参数：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| color | <color> | 设置填充区域的颜色。 |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/45nhu56BRt6CxFGHG0etLA/zh-cn_image_0000002826634285.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AC5F92948DFDF6CA1A2DFC544AB2103BEDEBE6B17C0285F12DC3D3B01B7D740)

```
ctx.fillStyle = '#0000ff';
ctx.fillRect(20, 20, 150, 100);
```

#### strokeRect()

绘制具有边框的矩形，矩形内部不填充。

**参数：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | number | 指定矩形的左上角x坐标。 |
| y | number | 指定矩形的左上角y坐标。 |
| width | number | 指定矩形的宽度。 |
| height | number | 指定矩形的高度。 |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/4cf9X_i9TiCh14xo5Kf-wQ/zh-cn_image_0000002826514345.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=578771B4D3394C6F7D1CB20D7AD18BBFC17108B988AD86515194AECF8880FEA6)

```
ctx.strokeRect(30, 30, 200, 150);
```

#### fillText()

绘制填充类文本。

**参数：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| text | string | 需要绘制的文本内容。 |
| x | number | 需要绘制的文本的左下角x坐标。 |
| y | number | 需要绘制的文本的左下角y坐标。 |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/Fgpo1qLQQ1e6x9QiO-1KgA/zh-cn_image_0000002798154346.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=900E0EB7F0E3A9D911E21CBAECA189E239D8C277D08D82FDF72DABC17FA59A47)

```
ctx.font = '35px sans-serif';
ctx.fillText("Hello World!", 20, 60);
```

#### lineWidth

指定绘制线条的宽度值。

**参数：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| lineWidth | number | 设置绘制线条的宽度。 |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/AHQL6V11R0m_HxkbE3JZHQ/zh-cn_image_0000002797994416.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAC7A2270618C1333D0E0259EABD961B9F2DACDB870B4BC79A3F1C548B296AC5)

```
ctx.lineWidth = 5;
ctx.strokeRect(25, 25, 85, 105);
```

#### strokeStyle

设置描边的颜色。

**参数：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| color | <color> | 指定描边使用的颜色 |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/EkOOQsisSDm194TRO78jng/zh-cn_image_0000002826634287.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD89ED745BF241522BD8FE134EE5D15074BA83E64AF825A51EFC52E8D8BE94C7)

```
ctx.lineWidth = 10;
ctx.strokeStyle = '#0000ff';
ctx.strokeRect(25, 25, 155, 105);
```

#### stroke()5+

进行边框绘制操作。

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/RPaRC7HRTiWhbtopf4OT8Q/zh-cn_image_0000002826514347.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=95252C5039DBC039D455CBA5B70EAF4A04C1A3204765BF6E984EFC400D5DEB47)

```
ctx.moveTo(25, 25);
ctx.lineTo(25, 105);
ctx.strokeStyle = 'rgb(0,0,255)';
ctx.stroke();
```

#### beginPath()5+

创建一个新的绘制路径。

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/_QfwCVGwToOrA4_4tFRMug/zh-cn_image_0000002798154348.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=E364593160D964E10F4377196E7C01C9C21D2FF8A9B64A3B61A1E11306E0113C)

```
ctx.beginPath();
ctx.lineWidth = 6;
ctx.strokeStyle = '#0000ff';
ctx.moveTo(15, 80);
ctx.lineTo(280, 80);
ctx.stroke();
```

#### moveTo()5+

路径从当前点移动到指定点。

**参数：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | number | 指定位置的x坐标。 |
| y | number | 指定位置的y坐标。 |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/Ok4A4sLyTPiyrDfpnNp7zQ/zh-cn_image_0000002797994418.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=711E98F086C47010D77E73C5C0A5445BBCCA70D4381CB927DFF9606A0D9077BF)

```
ctx.beginPath();
ctx.moveTo(10, 10);
ctx.lineTo(280, 160);
ctx.stroke();
```

#### lineTo()5+

从当前点到指定点进行路径连接。

**参数：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | number | 指定位置的x坐标。 |
| y | number | 指定位置的y坐标。 |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/8NBCmrRQSuyaOQ3QT9WELQ/zh-cn_image_0000002826634289.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFAAAC7ADB8EB7E7B28FA1C637FE82324BAB203FEB5D7393C6B5D256C0B251D8)

```
ctx.beginPath();
ctx.moveTo(10, 10);
ctx.lineTo(280, 160);
ctx.stroke();
```

#### closePath()5+

结束当前路径形成一个封闭路径。

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/80ESElfBTcqArShB5ubQDA/zh-cn_image_0000002826514349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A35124929640B49F0BCC85383ACBD4FAC3C9AC308B71D48CD33D75FB6BF7513)

```
ctx.beginPath();
ctx.moveTo(30, 30);
ctx.lineTo(110, 30);
ctx.lineTo(70, 90);
ctx.closePath();
ctx.stroke();
```

#### font

设置文本绘制中的字体样式。

**参数：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| value | string | 字体样式支持：sans-serif, serif, monospace，该属性默认值为30px HYQiHei-65S。 |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/slmkdN_6Tqa7-ghGvI2hNQ/zh-cn_image_0000002798154350.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=23CAFBAFAF0EB7BF5428B0C8ECD97FB62343EB60CB3CAD5E5A2B35238B816A58)

```
ctx.font = '30px sans-serif';
ctx.fillText("Hello World", 20, 60);
```

#### textAlign

设置文本绘制中的文本对齐方式。

**参数：**

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| align | string | 可选值为： - left（默认）：文本左对齐； - right：文本右对齐； - center：文本居中对齐； |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/1eGbgyCdRkaVp0O3zeoBIQ/zh-cn_image_0000002797994420.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B2A7A1A7BD8AD1D70540B468B592219B96D8D6B591A21B92546E22C986CDF25)

```
ctx.strokeStyle = '#0000ff';
ctx.moveTo(140, 10);
ctx.lineTo(140, 160);
ctx.stroke();

ctx.font = '18px sans-serif';

// Show the different textAlign values
ctx.textAlign = 'left';
ctx.fillText('textAlign=left', 140, 100);
ctx.textAlign = 'center';
ctx.fillText('textAlign=center',140, 120);
ctx.textAlign = 'right';
ctx.fillText('textAlign=right',140, 140);
```

#### arc()5+

绘制弧线路径。

**参数：**

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| x | number | 是 | 弧线圆心的x坐标值，单位：vp。 |
| y | number | 是 | 弧线圆心的y坐标值，单位：vp。 |
| radius | number | 是 | 弧线的圆半径，单位：vp。 |
| startAngle | number | 是 | 弧线的起始弧度，单位：弧度。 |
| endAngle | number | 是 | 弧线的终止弧度，单位：弧度。 |
| anticlockwise | boolean | 否 | 是否逆时针绘制圆弧。 true：逆时针方向绘制弧线。 false：顺时针方向绘制弧线。 默认值：false。 |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/WhMH2FmYRim6tpMA7qU8UA/zh-cn_image_0000002826634291.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=257E737B448691827EE93AC5DAC45A213CD18428615CFC19A5C43D29DA697D68)

```
ctx.beginPath();
ctx.arc(100, 75, 50, 0, 6.28);
ctx.stroke();
```

#### rect()5+

创建矩形路径。

**参数：**

| 参数 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| x | number | 是 | 指定矩形的左上角x坐标值，单位：vp。 |
| y | number | 是 | 指定矩形的左上角y坐标值，单位：vp。 |
| width | number | 是 | 指定矩形的宽度，单位：vp。 |
| height | number | 是 | 指定矩形的高度，单位：vp。 |

**示例：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/hKzDIN0WSgOthVIYnizmHw/zh-cn_image_0000002826514351.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFB364B7F1EF52686DF1054152B5F907F4F79A451713FD4912D3128BE9C343BD)

```
ctx.rect(20, 20, 100, 100); // Create a 100*100 rectangle at (20, 20)
ctx.stroke(); // Draw it
```
