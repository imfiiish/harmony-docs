---
title: "CanvasRenderingContext2D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-components-canvas-canvasrenderingcontext2d
fileName: js-lite-components-canvas-canvasrenderingcontext2d
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Lite) > Canvas Components"
updated: "2026-12-02 11:59:33"
---
# CanvasRenderingContext2D

**CanvasRenderingContext2D** allows you to draw rectangles and text on a canvas.

- Since API version 23, the previewer has removed the 48 KB size limit on JS files. For API version 22 and earlier, the size of a JS file cannot exceed 48 KB.
- Due to the limited resources of lightweight devices, the canvas capability is not suitable for scenarios that require repeated drawing of graphics (such as a continuously rotating pointer or graphics whose positions keep changing). A large number of drawing instructions may cause insufficient memory, and therefore is not recommended. To implement rotation or translation of a component, use CSS animations. For details, see [Animation Styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-components-common-animation).

**Example**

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/AZ7L08t4Qp2DGjRF64rrrg/en-us_image_0000002800271812.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=C55950915A87EE4DB7ED28BD8E42EC1F9DDC96EE8A2562311B281805CB3F8C0A)

#### fillRect()

Fills a rectangle on the canvas.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| x | number | X-coordinate of the upper left corner of the rectangle. |
| y | number | Y-coordinate of the upper left corner of the rectangle. |
| width | number | Width of the rectangle. |
| height | number | Height of the rectangle. |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/JV6BAEqDQjabQakD8bcDRg/en-us_image_0000002800111878.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=743CF693230D75B5CEC0155F4EA7CFA48BB44A76FB6FBEF901909648340C7B6A)

```
ctx.fillRect(20, 20, 200, 150);
```

#### fillStyle

Sets the style to fill an area.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| color | <color> | Color used to fill the area |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/1mTqIV3aSIePo4Nxo00ycg/en-us_image_0000002828551767.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=67863CC4C3E5BF021E177638FE4F0A38E89A0F9F79BA44373590F442A01F7E32)

```
ctx.fillStyle = '#0000ff';
ctx.fillRect(20, 20, 150, 100);
```

#### strokeRect()

Draws a rectangle stroke on the canvas.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| x | number | X-coordinate of the upper left corner of the rectangle. |
| y | number | Y-coordinate of the upper left corner of the rectangle. |
| width | number | Width of the rectangle. |
| height | number | Height of the rectangle. |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/qNYCIam_QH-Jgu-MPDFkDg/en-us_image_0000002828671703.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD82D624B37FF1A42814B49D99B4B37DD53EA51FE70B5D893B4911C9B6326157)

```
ctx.strokeRect(30, 30, 200, 150);
```

#### fillText()

Draws filled text on the canvas.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| text | string | Text to draw. |
| x | number | X coordinate of the lower left corner of the text to be drawn. |
| y | number | Y coordinate of the lower left corner of the text to be drawn. |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/kwCGt_nbS6idJZJ4BgjJaQ/en-us_image_0000002800271814.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=65FC2F098FE1298C5074E684F537C7452813C14E9CD40E418ACF163270B67AEC)

```
ctx.font = '35px sans-serif';
ctx.fillText("Hello World!", 20, 60);
```

#### lineWidth

Sets the width of a line.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| lineWidth | number | Line width. |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/RJiJXJFUQWKyH9pr_AOg7Q/en-us_image_0000002800111880.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBEE802065811670FE175230C0611F89F0BBD8689469118D9B2E9B586392FF69)

```
ctx.lineWidth = 5;
ctx.strokeRect(25, 25, 85, 105);
```

#### strokeStyle

Sets the stroke style.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| color | <color> | Color of the stroke. |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/VU9HE_bGT2WRSQN8Iwu4JA/en-us_image_0000002828551769.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=A84C6F68794FA22DAF598C4A301062C0B19BEB9DE1D426EEC6A2FE3596A88608)

```
ctx.lineWidth = 10;
ctx.strokeStyle = '#0000ff';
ctx.strokeRect(25, 25, 155, 105);
```

#### stroke()5+

Draws a stroke.

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/i6aw4sLWTiSUrPlLSkblpA/en-us_image_0000002828671705.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=89E5547E114BDA2F91E66681CA4209115B12B0E3A06649BEBDDD02820136B33E)

```
ctx.moveTo(25, 25);
ctx.lineTo(25, 105);
ctx.strokeStyle = 'rgb(0,0,255)';
ctx.stroke();
```

#### beginPath()5+

Creates a drawing path.

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/hVzIBbwiSVGB2a5xpRxh3g/en-us_image_0000002800271816.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=15DF3109A57A35D8F1038310491B573155778B6A411BF575E0A55A56C2446D3B)

```
ctx.beginPath();
ctx.lineWidth = 6;
ctx.strokeStyle = '#0000ff';
ctx.moveTo(15, 80);
ctx.lineTo(280, 80);
ctx.stroke();
```

#### moveTo()5+

Moves a drawing path from the current position to a target position on the canvas.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| x | number | X-coordinate of the target position. |
| y | number | Y-coordinate of the target position. |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/_UBESSa4Ty6QfASqi9Iugw/en-us_image_0000002800111882.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FAEE51D4370FD4EA69E58A8A88CD3BDC103D887DCB05007191B947C643F8F25)

```
ctx.beginPath();
ctx.moveTo(10, 10);
ctx.lineTo(280, 160);
ctx.stroke();
```

#### lineTo()5+

Connects the current point to a target position using a straight line.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| x | number | X-coordinate of the target position. |
| y | number | Y-coordinate of the target position. |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/1-FhWb4DS4ODYBM46Vy0lA/en-us_image_0000002828551771.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D514253847EF5B50E575061E37994A80303CE9EF43DBDEF1492CF14CE861E05)

```
ctx.beginPath();
ctx.moveTo(10, 10);
ctx.lineTo(280, 160);
ctx.stroke();
```

#### closePath()5+

Draws a closed path.

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/OTVDcL0hSdya1-wkshl0aQ/en-us_image_0000002828671707.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=351289E640A86D0E0DC4E7F8DAEC382A6B8C61F655C2EAB6C9E4E21327AA896D)

```
ctx.beginPath();
ctx.moveTo(30, 30);
ctx.lineTo(110, 30);
ctx.lineTo(70, 90);
ctx.closePath();
ctx.stroke();
```

#### font

Font style.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| value | string | Font style. **sans-serif**, **serif**, and **monospace** are supported. The default value is **30px HYQiHei-65S**. |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/wkSztQcZSkKE4Ps8YoErOw/en-us_image_0000002800271818.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=C20F3021F3DD4EC7D3B46FE8DD08E8A4DC79D1ED1D9F478763856FC246EB76BC)

```
ctx.font = '30px sans-serif';
ctx.fillText("Hello World", 20, 60);
```

#### textAlign

Sets the text alignment mode.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| align | string | Available values are as follows: - **left** (default): The text is left-aligned. - **right**: The text is right-aligned. - **center**: The text is center-aligned. |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/1SXRWx6tRnOPbdWJBtyYDA/en-us_image_0000002800111884.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CC869B48D19C9BFB77505F2ECCD6D9E4A8A1875F71B426E9E84509ED33A332F)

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

Draws an arc on the canvas.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the center point of the arc, in vp. |
| y | number | Yes | Y coordinate of the center point of the arc, in vp. |
| radius | number | Yes | Radius of the arc, in vp. |
| startAngle | number | Yes | Start radian of the arc, in radians |
| endAngle | number | Yes | End radian of the arc, in radians. |
| anticlockwise | boolean | No | Whether to draw the arc counterclockwise. **true**: Draw the arc counterclockwise. **false**: Draw the arc clockwise. The default value is **false**. |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/HkeuyDIES6SisfrKRV2blA/en-us_image_0000002828551773.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=1470B12D2B2FB8DC5A5098DC8EAA6A30AFEEA61026071004BD8F4D42405D9E5D)

```
ctx.beginPath();
ctx.arc(100, 75, 50, 0, 6.28);
ctx.stroke();
```

#### rect()5+

Creates a rectangle on the canvas.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the upper left corner of the rectangle, in vp. |
| y | number | Yes | Y coordinate of the upper left corner of the rectangle, in vp. |
| width | number | Yes | Width of the rectangle, in vp. |
| height | number | Yes | Height of the rectangle, in vp. |

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/7nDfDWyqT3uExShneDfjXA/en-us_image_0000002828671709.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=175AF2A535BD08DC6513C952C53CCADA70A3F1F89250C99FEDB15024F74D3226)

```
ctx.rect(20, 20, 100, 100); // Create a 100*100 rectangle at (20, 20)
ctx.stroke(); // Draw it
```
