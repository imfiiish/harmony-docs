---
title: "CanvasRenderingContext2D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-canvasrenderingcontext2d
fileName: js-components-canvas-canvasrenderingcontext2d
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Canvas Components"
updated: "2026-12-02 11:59:31"
---
# CanvasRenderingContext2D

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

**CanvasRenderingContext2D** allows you to draw rectangles, text, images, and other objects on a [canvas component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-canvas).

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas1" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
  <input type="button" style="width: 180px; height: 60px;" value="handleClick" onclick="handleClick" />
  <input type="button" style="width: 180px; height: 60px;" value="antialias" onclick="antialias" />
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
  antialias() {
    const el = this.$refs.canvas1;
    const ctx = el.getContext('2d', { antialias: true });
    ctx.beginPath();
    ctx.arc(100, 75, 50, 0, 6.28);
    ctx.stroke();
  }
}
```

- Anti-aliasing disabled
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/g31GWVIPR8aVgQ7ViCCU6g/en-us_image_0000002828551557.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=2657091B202EECA0C696262D3A46A4D223B32B248EE7019AF3DD034A607015EC)
- Anti-aliasing enabled
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/lFaTQqmpRnCYFsrsJ4M4eg/en-us_image_0000002828671491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4C3147CE97998B75DBE055FA20FAD6A4E6271168CF5B98FA50C7B8708486534)

#### Properties

| Name | Type | Description |
| --- | --- | --- |
| [fillStyle](#fillstyle) | <color> \| [CanvasGradient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-canvasgradient) \| [CanvasPattern](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvaspattern) | Style used to fill an area. - When the type is **<color>**, this parameter indicates the color of the filling area. - When the type is **CanvasGradient**, this parameter indicates a gradient object, which is created using the **createLinearGradient()** method. - When the type is **CanvasPattern**, this parameter indicates a canvas pattern, which is created using the **createPattern()** method. If the value is out of the range, the color is set to black. |
| [lineWidth](#linewidth) | number | Line width. |
| [strokeStyle](#strokestyle) | <color> \| [CanvasGradient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-canvasgradient) \| [CanvasPattern](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvaspattern) | Stroke style. - If the type is <color>, the color used for the stroke is set. - When the type is **CanvasGradient**, this parameter indicates a gradient object, which is created using the **createLinearGradient()** method. - When the type is **CanvasPattern**, this parameter indicates a canvas pattern, which is created using the **createPattern()** method. |
| [lineCap](#linecap) | string | Style of the line endpoints. The options are as follows: - **butt**: The endpoints of the line are squared off. - **round**: The endpoints of the line are rounded. - **square**: The line endpoint ends with a square. In this style, a rectangle with the same length as the line segment thickness and half the width of the line segment thickness is added. Default value: butt |
| [lineJoin](#linejoin) | string | Style of the shape used to join line segments. The options are as follows: - **round**: The intersection is a sector, whose radius at the rounded corner is equal to the line width. - **bevel**: The intersection is a triangle. The rectangular corner of each line is independent. - **miter**: The intersection has a miter corner by extending the outside edges of the lines until they meet. You can view the effect of this attribute in **miterLimit**. Default value: **miter** |
| [miterLimit](#miterlimit) | number | Maximum miter length. The miter length is the distance between the inner corner and the outer corner where two lines meet. Default value: **10** |
| [font](#font) | string | Font style. Syntax: ctx.font="font-style font-weight font-size font-family"5+ - (Optional) **font-style**: font style. Available values are **normal** and **italic**. - (Optional) **font-weight**: font weight. Available values are as follows: **normal**, **bold**, **bolder**, **lighter**, **100**, **200**, **300**, **400**, **500**, **600**, **700**, **800**, **900**. - (Optional) **font-size**: font size and row height. The unit can only be pixels. - (Optional) **font-family**: font family. Available values are as follows: **sans-serif**, **serif**, **monospace**. Default value: **"normal normal 14px sans-serif"** |
| [textAlign](#textalign) | string | Text alignment mode. Available values are as follows: - **left**: The text is left-aligned. - **right**: The text is right-aligned. - **center**: The text is center-aligned. - **start**: The text is aligned with the start bound. - **end**: The text is aligned with the end bound. In the **ltr** layout mode, the value **start** equals **left**. In the **rtl** layout mode, the value **start** equals **right**. Default value: **left** |
| [textBaseline](#textbaseline) | string | Baseline alignment mode in text drawing. Available values are as follows: - **alphabetic**: The text baseline is the standard alphabetic baseline. - **top**: The text baseline is at the top of the text block. - **hanging**: The text baseline is the hanging baseline. - **middle**: The text baseline is in the middle of the text block. - **ideographic**: The text baseline is the ideographic baseline. If a character itself extends beyond the alphabetic baseline, the ideographic baseline is at the bottom of the character itself. - **bottom**: The text baseline is at the bottom of the text block. The difference from the ideographic baseline is that the ideographic baseline does not need to consider descenders. Default value: **alphabetic** |
| [globalAlpha](#globalalpha) | number | Alpha value. The value ranges from 0.0 (completely transparent) to 1.0 (completely opaque). If the set value is less than 0.0, **0.0** will be used. If the set value is greater than 1.0, **1.0** will be used. |
| [lineDashOffset](#linedashoffset) | number | Offset of the dashed line. The precision is float. Default value: **0.0**. |
| [globalCompositeOperation](#globalcompositeoperation) | string | Composition operation type. Available values are as follows: **source-over**, **source-atop**, **source-in**, **source-out**, **destination-over**, **destination-atop**, **destination-in**, **destination-out**, **lighter**, **copy**, and **xor**. For details, see [Operation types](#globalcompositeoperation). Default value: **source-over** |
| [shadowBlur](#shadowblur) | number | Blur level during shadow drawing. A larger value indicates a more blurred effect. The precision is float. Default value: **0.0**. |
| [shadowColor](#shadowcolor) | <color> | Shadow color when a shadow is drawn. |
| [shadowOffsetX](#shadowoffsetx) | number | Horizontal offset between the shadow and the original object when a shadow is drawn. |
| [shadowOffsetY](#shadowoffsety) | number | Vertical offset between the shadow and the original object when a shadow is drawn. |
| [imageSmoothingEnabled](#imagesmoothingenabled) | boolean | Whether to adjust the image smoothness during image drawing. The value **true** means to enable this feature, and **false** means the opposite. Default value: **true**. |

#### fillStyle

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.fillStyle = '#0000ff';
    ctx.fillRect(20, 20, 150, 100);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/6ry8a_IaRJymsGmXzctIRA/en-us_image_0000002800271600.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=00EE28C93611FAFC19E1EBBC97ED2C1D2BF8F060C2636F3C02FB9CBD523E378F)

#### lineWidth

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.lineWidth = 5;
    ctx.strokeRect(25, 25, 85, 105);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/3AQRo7BERuaCyMb3EQ4Y1g/en-us_image_0000002800111668.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A3A3A2A7D3F1C42797DBF989055D43744E2F11D96949A474AF2AAC4CAC87C06)

#### strokeStyle

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.lineWidth = 10;
    ctx.strokeStyle = '#0000ff';
    ctx.strokeRect(25, 25, 155, 105);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/TzNMsonFQRmEHRdTLunEog/en-us_image_0000002828551559.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=88D5E5B0142C37338798F55B945E6D14FB855CC820FEFCFE291C8EF3727D3D8F)

#### lineCap

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.lineWidth = 8;
    ctx.beginPath();
    ctx.lineCap = 'round';
    ctx.moveTo(30, 50);
    ctx.lineTo(220, 50);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/Y7153vZRTM6NkdLDMSKz1g/en-us_image_0000002828671493.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F7367449BA2D938C894709A99EB7AEB4FD558BD1474571BE4749D8D932B0ADB)

#### lineJoin

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.beginPath();
    ctx.lineWidth = 8;
    ctx.lineJoin = 'miter';
    ctx.moveTo(30, 30);
    ctx.lineTo(120, 60);
    ctx.lineTo(30, 110);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/L8-wMWsmSQKMkZCqopuRnA/en-us_image_0000002800271602.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4DC4F20E2E16D275607799D5086408A6E9BB8E6D856FC30FCE388EB83216F4A)

#### miterLimit

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.lineWidth = 14;
    ctx.lineJoin = 'miter';
    ctx.miterLimit = 3;
    ctx.moveTo(30, 30);
    ctx.lineTo(120, 60);
    ctx.lineTo(30, 70);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/4BWS52luQxCpsXvjeonQXA/en-us_image_0000002800111670.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B28D52E71B5F14F891224D2B17F7A07A967D4938BD5F87C4AA792652033D7D0)

#### font

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.font = '30px sans-serif';
    ctx.fillText("Hello World", 20, 60);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/uBhyfr6eSSy14SyzOh24Tg/en-us_image_0000002828551561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1593187D146103D0609FFCDA4F5081D06CCFC2380412A6FD96796E99062A7F6)

#### textAlign

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.strokeStyle = '#0000ff';
    ctx.moveTo(140, 10);
    ctx.lineTo(140, 160);
    ctx.stroke();
    ctx.font = '18px sans-serif';
    // Show the different textAlign values
    ctx.textAlign = 'start';
    ctx.fillText('textAlign=start', 140, 60);
    ctx.textAlign = 'end';
    ctx.fillText('textAlign=end', 140, 80);
    ctx.textAlign = 'left';
    ctx.fillText('textAlign=left', 140, 100);
    ctx.textAlign = 'center';
    ctx.fillText('textAlign=center',140, 120);
    ctx.textAlign = 'right';
    ctx.fillText('textAlign=right',140, 140);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/85ERn1Z-SFa3HEBbU6mjnQ/en-us_image_0000002828671495.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E1B2F007BC929D733F2C5552EF34AD0FF4053F72C5CE016B9A7F0B33BE8CB99)

#### textBaseline

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.strokeStyle = '#0000ff';
    ctx.moveTo(0, 120);
    ctx.lineTo(400, 120);
    ctx.stroke();
    ctx.font = '20px sans-serif';
    ctx.textBaseline = 'top';
    ctx.fillText('Top', 10, 120);
    ctx.textBaseline = 'bottom';
    ctx.fillText('Bottom', 55, 120);
    ctx.textBaseline = 'middle';
    ctx.fillText('Middle', 125, 120);
    ctx.textBaseline = 'alphabetic';
    ctx.fillText('Alphabetic', 195, 120);
    ctx.textBaseline = 'hanging';
    ctx.fillText('Hanging', 295, 120);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/1tk1phtjS8SSQqJx7ILZHw/en-us_image_0000002800271604.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7567F111E8ABC94FD6A05C8C958DA4031CC433213235C9140A29FB2B145BBA6)

#### globalAlpha

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.fillStyle = 'rgb(255,0,0)';
    ctx.fillRect(0, 0, 50, 50);
    ctx.globalAlpha = 0.4;
    ctx.fillStyle = 'rgb(0,0,255)';
    ctx.fillRect(50, 50, 50, 50);

  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/B_atOGwqRN6Wsj6dxI78GA/en-us_image_0000002800111672.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=E56BA2EA7E2AC3E6D079F177E287EFE93E435C266AE3B9C3E72DB549387C2437)

#### lineDashOffset

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.arc(100, 75, 50, 0, 6.28);
    ctx.setLineDash([10, 20]);
    ctx.lineDashOffset = 10.0;
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/N76L_QINT4a62MDUxxY3-A/en-us_image_0000002828551563.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6FE86DA06777343425C64F3DF3E79C3B345AE41E3DF5CF629918EFE40F5A911)

#### globalCompositeOperation

Type description.

| Value | Description |
| --- | --- |
| source-over | Displays the new drawing above the existing drawing. Default value. |
| source-atop | Draws new content on top of the existing content. |
| source-in | Displays the new drawing content on the existing drawing content. |
| source-out | Displays the new drawing content outside the existing drawing content. |
| destination-over | Displays the existing drawing content above the new drawing content. |
| destination-atop | Displays the existing drawing content on top of the new drawing content. |
| destination-in | Displays the existing drawing content in the new drawing content. |
| destination-out | Displays the existing drawing content outside the new drawing content. |
| lighter | Displays both the new drawing content and the existing drawing content. |
| copy | Displays the new drawing content and ignores the existing drawing content. |
| xor | Uses the XOR operation to blend the new drawing content with the existing drawing content. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.fillStyle = 'rgb(255,0,0)';
    ctx.fillRect(20, 20, 50, 50);
    ctx.globalCompositeOperation = 'source-over';
    ctx.fillStyle = 'rgb(0,0,255)';
    ctx.fillRect(50, 50, 50, 50);
    // Start drawing second example
    ctx.fillStyle = 'rgb(255,0,0)';
    ctx.fillRect(120, 20, 50, 50);
    ctx.globalCompositeOperation = 'destination-over';
    ctx.fillStyle = 'rgb(0,0,255)';
    ctx.fillRect(150, 50, 50, 50);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/khWpBqpFSJyhiWGFZzit2g/en-us_image_0000002828671497.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=D505F2015D0F8CC3838567774D3D1D51DD737CFAC39B2919107BF6479A4909A9)

In the above example, the blue rectangle represents the new drawing, and the red rectangle represents the existing drawing.

#### shadowBlur

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.shadowBlur = 30;
    ctx.shadowColor = 'rgb(0,0,0)';
    ctx.fillStyle = 'rgb(255,0,0)';
    ctx.fillRect(20, 20, 100, 80);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/PQlqaYQEQiO14eyf4YbWlg/en-us_image_0000002800271606.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=3105458986BA8F290DEB8A1A17BB6A5CD44D6FC8A839EE05EBFE4FAC5AE2090B)

#### shadowColor

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.shadowBlur = 30;
    ctx.shadowColor = 'rgb(0,0,255)';
    ctx.fillStyle = 'rgb(255,0,0)';
    ctx.fillRect(30, 30, 100, 100);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/OUAqgM1uTHi_GzW9jH0jug/en-us_image_0000002800111674.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=7180BD41350D59526DE8B26B322EDB824490248DAB0FB20564F925019A9BA363)

#### shadowOffsetX

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.shadowBlur = 10;
    ctx.shadowOffsetX = 20;
    ctx.shadowColor = 'rgb(0,0,0)';
    ctx.fillStyle = 'rgb(255,0,0)';
    ctx.fillRect(20, 20, 100, 80);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/yphio5riQVmG6qVH1UUQGg/en-us_image_0000002828551565.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCAFA6FBF243497465717D414C320214CD2DFC6E995D470353726075F01E1AB2)

#### shadowOffsetY

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.shadowBlur = 10;
    ctx.shadowOffsetY = 20;
    ctx.shadowColor = 'rgb(0,0,0)';
    ctx.fillStyle = 'rgb(255,0,0)';
    ctx.fillRect(30, 30, 100, 100);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/Lq77QF9mR2ebL0c6Czp10Q/en-us_image_0000002828671499.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A0560608EB37F5FCB91988B732A69CD4261D91061F7F8ECC03A1FC7881D10DF)

#### imageSmoothingEnabled

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var img = new Image();
    // Replace 'common/image/example.jpg' with the image resource file you use.
    img.src = 'common/image/example.jpg';
    img.onload = function() {
      ctx.imageSmoothingEnabled = false;
      ctx.drawImage(img, 0, 0, 400, 200);
    };
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/euFvM3UvRu61jmTGbyDsWw/en-us_image_0000002800271608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDE616191EA45DA9EC14B3E8B27C11829D8695D700136237008425669A125230)

#### Method

#### fillRect

fillRect(x: number, y: number, width:number, height: number): void

Fills a rectangle.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the upper left corner of the rectangle. Unit: vp. |
| y | number | Yes | Y coordinate of the upper left corner of the rectangle. Unit: vp. |
| width | number | Yes | Width of the rectangle. Unit: vp. |
| height | number | Yes | Height of the rectangle. Unit: vp. |

**Example**

```
  <!-- xxx.hml -->
  <div>
    <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
  </div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.fillRect(20, 20, 200, 150);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/rFZV1Q2rS7C4dl7zomwQeA/en-us_image_0000002800111676.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E8836C12A94DB924EB266CECEBFD27137E166BAFDB1CBF23487A40D07976C00)

#### clearRect

clearRect(x: number, y: number, width:number, height: number): void

Clears the content in a rectangle on the canvas.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X-coordinate of the upper left corner of the rectangle. Unit: vp. |
| y | number | Yes | Y-coordinate of the upper left corner of the rectangle. Unit: vp. |
| width | number | Yes | Width of the rectangle. Unit: vp. |
| height | number | Yes | Height of the rectangle. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.fillStyle = 'rgb(0,0,255)';
    ctx.fillRect(0, 0, 400, 200);
    ctx.clearRect(20, 20, 150, 100);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/LpJ2pYbTTLSJFGxc_8ApJA/en-us_image_0000002828551567.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=997F3FC0A53A0A4879ADE4A2B18388A7EE4F93C6576061FA441322232A451198)

#### strokeRect

strokeRect(x: number, y: number, width:number, height: number): void

Draws a rectangle stroke on the canvas. The rectangle's interior is not filled.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X-coordinate of the upper left corner of the rectangle. Unit: vp. |
| y | number | Yes | Y-coordinate of the upper left corner of the rectangle. Unit: vp. |
| width | number | Yes | Width of the rectangle. Unit: vp. |
| height | number | Yes | Height of the rectangle. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.strokeRect(30, 30, 200, 150);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/MZtL8GmFSYarfnhNXoAjgA/en-us_image_0000002828671501.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EC771DC195645A7E09FBA28F075F6E98C993E4256E3CEAB3E4D7E7F863FA0BA)

#### fillText

fillText(text: string, x: number, y: number): void

Draws filled text on the canvas.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text to draw. |
| x | number | Yes | X coordinate of the lower left corner of the text to be drawn. Unit: vp. |
| y | number | Yes | Y coordinate of the lower left corner of the text to be drawn. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.font = '35px sans-serif';
    ctx.fillText("Hello World!", 10, 60);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/3pmnwSY9SSiUTObDdIuDLQ/en-us_image_0000002800271610.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CA88A1BC930522CA83C4B2313616ACDDAFA3BD6D0752994DA8264B131BA075E)

#### strokeText

strokeText(text: string, x: number, y: number): void

Draws a text stroke on the canvas.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text to draw. |
| x | number | Yes | X coordinate of the lower left corner of the text to be drawn. Unit: vp. |
| y | number | Yes | Y coordinate of the lower left corner of the text to be drawn. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.font = '25px sans-serif';
    ctx.strokeText("Hello World!", 10, 60);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/kPlfFIthQrKkAhpNH4Xw7A/en-us_image_0000002800111678.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=A490FBBDF05F43022E36AEE59D08E2851E2F7333F2524B00084ED0C7BF4D5CFC)

#### measureText

measureText(text: string): TextMetrics

Returns a **TextMetrics** object used to obtain the width of specified text.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text to be measured. |

**Return value**

| Type | Description |
| --- | --- |
| TextMetrics | Object that contains the text width. You can obtain the width by **TextMetrics.width**. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.font = '20px sans-serif';
    var txt = 'Hello World';
    ctx.fillText("width:" + ctx.measureText(txt).width, 20, 60);
    ctx.fillText(txt, 20, 110);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/ftrR1YVqTSeikv6rL7tVdg/en-us_image_0000002828551569.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=984E488A54813C60EB359EAA00FC5456A0E9DB0D417CF2EC81E8D78DCD703416)

#### stroke

stroke(): void

Draws a stroke.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.moveTo(25, 25);
    ctx.lineTo(25, 250);
    ctx.lineWidth = 6;
    ctx.strokeStyle = 'rgb(0,0,255)';
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/5jKUffLWTgC1LFEAOmmQfw/en-us_image_0000002828671503.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=910CEED23B3176FEC1424DFDF2816D660EB84ACAD9D1839D99094E3E89A3A94F)

#### beginPath

beginPath(): void

Creates a drawing path.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; "></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.beginPath();
    ctx.lineWidth = 6;
    ctx.strokeStyle = '#0000ff';
    ctx.moveTo(15, 80);
    ctx.lineTo(280, 80);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/ZwE3kCahQTybgPuAFQpswQ/en-us_image_0000002800271612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DF26E7B9560BAD475E2778E48129B986F18C1EF1ABD0898DFE0D0AC96E2744F)

#### moveTo

moveTo(x: number, y: number): void

Moves a drawing path to a target position on the canvas.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the target position. Unit: vp. |
| y | number | Yes | Y coordinate of the target position. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.beginPath();
    ctx.moveTo(10, 10);
    ctx.lineTo(280, 160);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/_nbt55pQS9yviyu7AlEevQ/en-us_image_0000002800111680.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=23BEB3B7C11E8FA33ED6F94FE11D68D5A83FF64396E504E72CC4E97FB0BEC6D3)

#### lineTo

lineTo(x: number, y: number): void

Connects the current point to a target position using a straight line.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the target position. Unit: vp. |
| y | number | Yes | Y coordinate of the target position. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.beginPath();
    ctx.moveTo(10, 10);
    ctx.lineTo(280, 160);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/hVIiIuIlTEGanAEaO8M5bA/en-us_image_0000002828551571.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA92D95D39F6EEB3CDC70CAEE03CA604793D3A160B09F67E823C4709F4C17947)

#### closePath

closePath(): void

Draws a closed path.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.beginPath();
    ctx.moveTo(30, 30);
    ctx.lineTo(110, 30);
    ctx.lineTo(70, 90);
    ctx.closePath();
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/Hkkt9skURgucfKIR9gjtHQ/en-us_image_0000002828671505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=C09C507AF3DA83E4E5C01724D7DCE73CC92ED01A7A4F87668394AEA2345A5C66)

#### createPattern

createPattern(image: Image, repetition: string): Object

Creates a pattern for image filling based on a specified source image and repetition mode.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| image | Image | Yes | Image source object. For details, see [Image Object](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-image). |
| repetition | string | Yes | Repetition mode. The value can be **"repeat"**, **"repeat-x"**, **"repeat-y"**, or **"no-repeat"**. |

**Return value**

| Type | Description |
| --- | --- |
| Object | Pattern of image filling. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 1000px; height: 1000px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var img = new Image();
    // Replace 'common/images/example.jpg' with the image resource file required by the developer.
    img.src = 'common/images/example.jpg';
    var pat = ctx.createPattern(img, 'repeat');
    ctx.fillStyle = pat;
    ctx.fillRect(0, 0, 500, 500);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/MfsnWJsERt-9j8Q1fRoxWw/en-us_image_0000002800271614.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=691A642D3ABC1F7ACB2DC270CBB88C8A6BB915C681EA68757A21146BE636CAFF)

#### bezierCurveTo

bezierCurveTo(cp1x: number, cp1y: number, cp2x: number, cp2y: number, x: number, y: number): void

Creates a path for a cubic Bezier curve.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| cp1x | number | Yes | X coordinate of the first Bezier parameter. Unit: vp. |
| cp1y | number | Yes | Y coordinate of the first Bezier parameter. Unit: vp. |
| cp2x | number | Yes | X coordinate of the second Bezier parameter. Unit: vp. |
| cp2y | number | Yes | Y coordinate of the second Bezier parameter. Unit: vp. |
| x | number | Yes | X coordinate of the end point of the path. Unit: vp. |
| y | number | Yes | Y coordinate of the end point of the path. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.beginPath();
    ctx.moveTo(10, 10);
    ctx.bezierCurveTo(20, 100, 200, 100, 200, 20);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/KwCEARhJTLmNgRxvK5X-7A/en-us_image_0000002800111682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=11E3C3C70A815691F1804FE6CC73D989DB375F724E8FB33CC18B8357C3C1472B)

#### quadraticCurveTo

quadraticCurveTo(cpx: number, cpy: number, x: number, y: number): void

Create a path for a quadratic Bezier curve.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| cpx | number | Yes | X coordinate of the Bezier parameter. Unit: vp. |
| cpy | number | Yes | Y coordinate of the Bezier parameter. Unit: vp. |
| x | number | Yes | X coordinate of the end point of the path. Unit: vp. |
| y | number | Yes | Y coordinate of the end point of the path. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.beginPath();
    ctx.moveTo(20, 20);
    ctx.quadraticCurveTo(100, 100, 200, 20);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/GsduhHH9QFyLzaXSh2jtCw/en-us_image_0000002828551573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E9A8010D1A7993D6A760C301A858F82E7950C2D46449A450D867F24EC2C9711)

#### arc

arc(x: number, y: number, radius: number, startAngle: number, endAngle: number, counterclockwise?: boolean): void

Draws an arc on the canvas.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the arc center. Unit: vp. |
| y | number | Yes | Y coordinate of the arc center. Unit: vp. |
| radius | number | Yes | Radius of the arc. Unit: vp. |
| startAngle | number | Yes | Start angle of the arc. Unit: radian |
| endAngle | number | Yes | End angle of the arc. Unit: radian |
| counterclockwise | boolean | No | Whether to draw the arc counterclockwise. The value true indicates counterclockwise, and the value false indicates clockwise. Default value: **false**. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.beginPath();
    ctx.arc(100, 75, 50, 0, 6.28);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/S0aBX2nBQYWErEnwMnDYtg/en-us_image_0000002828671507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECD0F3E23AE5AE4611FAA84DF492477B914C80EB81F8DA194A863188AEA67EDF)

#### arcTo

arcTo(x1: number, y1: number, x2: number, y2: number, radius: number): void

Draws an arc based on the radius and points on the arc.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x1 | number | Yes | X coordinate of the first point that the arc passes through. Unit: vp. |
| y1 | number | Yes | Y coordinate of the first point that the arc passes through. Unit: vp. |
| x2 | number | Yes | X coordinate of the second point that the arc passes through. Unit: vp. |
| y2 | number | Yes | Y coordinate of the second point that the arc passes through. Unit: vp. |
| radius | number | Yes | Radius of the arc. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.moveTo(100, 20);
    ctx.arcTo(150, 20, 150, 70, 50); // Create an arc
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/n8bLWMBvSH-au4wAvknR8g/en-us_image_0000002800271616.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=BED3DD0CA20DCAC269EE9FA90CBE86F94D3C2EFDBB3C5C7C916CCD8DE2E90993)

#### ellipse

ellipse(x: number, y: number, radiusX: number, radiusY: number, rotation: number, startAngle: number, endAngle: number, counterclockwise?: number): void

Draws an ellipse in the specified rectangular region on the canvas.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the ellipse center. Unit: vp. |
| y | number | Yes | Y coordinate of the ellipse center. Unit: vp. |
| radiusX | number | Yes | Radius of the x axis of an ellipse. Unit: vp. |
| radiusY | number | Yes | Radius of the y axis of an ellipse. Unit: vp. |
| rotation | number | Yes | Rotation angle of the ellipse. Unit: radian |
| startAngle | number | Yes | Start angle of the ellipse. Unit: radian |
| endAngle | number | Yes | End angle of the ellipse. Unit: radian |
| counterclockwise | number | No | Whether to draw the ellipse counterclockwise. The value **0** indicates clockwise, and **1** indicates counterclockwise. Other values are processed as the default value. Default value: **0** |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.beginPath();
    ctx.ellipse(200, 200, 50, 100, Math.PI * 0.25, Math.PI * 0.5, Math.PI, 1);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/5WUf289jReyflFLA69mXFA/en-us_image_0000002800111684.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DB3DFF2CFFE6C2B3A8028AF712598EA892D392BD532C8C5AF20E394CE216CBB)

#### rect

rect(x: number, y: number, width: number, height: number): void

Creates a rectangle.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the upper left corner of a rectangle. Unit: vp. |
| y | number | Yes | Y coordinate of the upper left corner of a rectangle. Unit: vp. |
| width | number | Yes | Width of the rectangle. Unit: vp. |
| height | number | Yes | Height of the rectangle. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.rect(20, 20, 100, 100); // Create a 100*100 rectangle at (20, 20)
    ctx.stroke(); // Draw it
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/8fH_mO_qTfKEPIEnmvWAeg/en-us_image_0000002828551575.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF32A5ED7C8D1EA13150066D223172A90A0F6458B905C52A888E00A79D777DEC)

#### fill

fill(): void

Fills the area inside a closed path.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.rect(20, 20, 100, 100); // Create a 100*100 rectangle at (20, 20)
    ctx.fill(); // Draw it in default setting
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/yYB0JC09TIyfXL7z2Mk4aQ/en-us_image_0000002828671509.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=454B860D20B2E9C1946F033264D14129FE0C18B4D5F204FF71E1D09CC10FDC50)

#### clip

clip(): void

Sets the current path to a clipping path.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.rect(0, 0, 200, 200);
    ctx.stroke();
    ctx.clip();
    // Draw red rectangle after clip
    ctx.fillStyle = "rgb(255,0,0)";
    ctx.fillRect(0, 0, 150, 150);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/bh7RAe24R9eh04hckJin4g/en-us_image_0000002800271618.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=E284994E9E3D2EE04F4E1B4FF548D18A760D3E7EBECACBCD4AA61B5E1DEDFC38)

#### rotate

rotate(rotate: number): void

Rotates a canvas clockwise around its coordinate axes.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| rotate | number | Yes | Clockwise rotation angle in radians. The angle can be converted to radians using **Math.PI / 180**. Unit: radian |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.rotate(45 * Math.PI / 180); // Rotate the rectangle 45 degrees
    ctx.fillRect(70, 20, 50, 50);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/kFai53SiQGWkCEJqb5fo4g/en-us_image_0000002800111686.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C128558656909675B7AC3000DA3CF3409EBD1A9F505F7CCE3EC89D7E1EB58DA)

#### scale

scale(x: number, y: number): void

Scales a canvas based on scale factors.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | Horizontal scale value. |
| y | number | Yes | Vertical scale value. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.strokeRect(10, 10, 25, 25);
    ctx.scale(2, 2);// Scale to 200%
    ctx.strokeRect(10, 10, 25, 25);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/LazoHimTTKagfWz8P1sKpA/en-us_image_0000002828551577.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A1CF92BBD723400547ADABEF98DFA86690A0D9FA228401744BC825C1B81C20C)

#### transform

transform(scaleX: number, skewX: number, skewY: number, scaleY: number, translateX: number, translateY: number): void

Transforms a matrix. When a graph needs to be transformed, set the corresponding parameters of this transformation matrix, and multiply the coordinates of each vertex of the graph by this matrix to obtain the new vertex coordinates. Matrix transformation effects can be superimposed.

The following formulas calculate the coordinates of a transformed graph. **x** and **y** represent the coordinates before transformation, and **x'** and **y'** represent the coordinates after transformation.

- x' = scaleX * x + skewY * y + translateX
- y' = skewX * x + scaleY * y + translateY

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scaleX | number | Yes | Horizontal scale value. |
| skewX | number | Yes | Horizontal skew value. |
| skewY | number | Yes | Vertical skew value. |
| scaleY | number | Yes | Vertical scale value. |
| translateX | number | Yes | Horizontal movement value. Unit: vp. |
| translateY | number | Yes | Vertical movement value. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.fillStyle = 'rgb(0,0,0)';
    ctx.fillRect(0, 0, 100, 100);
    ctx.transform(1, 0.5, -0.5, 1, 10, 10);
    ctx.fillStyle = 'rgb(255,0,0)';
    ctx.fillRect(0, 0, 100, 100);
    ctx.transform(1, 0.5, -0.5, 1, 10, 10);
    ctx.fillStyle = 'rgb(0,0,255)';
    ctx.fillRect(0, 0, 100, 100);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/oOQWZlAFTY-PVsCRx0jckw/en-us_image_0000002828671511.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFF8D48FCD7E9ABF37ADD9148A119157F260081F5D93FD95D3A6009E77731497)

#### setTransform

setTransform(scaleX: number, skewX: number, skewY: number, scaleY: number, translateX: number, translateY: number): void

Resets the existing transformation matrix and creates a new transformation matrix by using the same parameters as the **transform()** API.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scaleX | number | Yes | Horizontal scale value. |
| skewX | number | Yes | Horizontal skew value. |
| skewY | number | Yes | Vertical skew value. |
| scaleY | number | Yes | Vertical scale value. |
| translateX | number | Yes | Horizontal movement value. Unit: vp. |
| translateY | number | Yes | Vertical movement value. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.fillStyle = 'rgb(255,0,0)';
    ctx.fillRect(0, 0, 100, 100);
    ctx.setTransform(1,0.5, -0.5, 1, 10, 10);
    ctx.fillStyle = 'rgb(0,0,255)';
    ctx.fillRect(0, 0, 100, 100);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/FrfVBX6gROSeVpypvCmwHw/en-us_image_0000002800271620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=4071C7E35AF6B72CCF337E23BD774D63C15703D5BD00EA681A98B80A7DD87AFC)

#### translate

translate(x: number, y: number): void

Moves the origin of the coordinate system.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | Horizontal translation value. Unit: vp. |
| y | number | Yes | Vertical translation value. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.fillRect(10, 10, 50, 50);
    ctx.translate(70, 70);
    ctx.fillRect(10, 10, 50, 50);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/DyNUp3w4R_WV4oDklzpifA/en-us_image_0000002800111688.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=00725205690710AB22E01D7FEF9AE9DBE66EDA7883E7FC48EA12D3DAEC06569A)

#### createPath2D

createPath2D(path?: Path2D): Path2D

Creates a **Path2D** object.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | Path2D | No | **Path2D** object. Default value: an empty **Path2D** object. |

**Return value**

| Type | Description |
| --- | --- |
| Path2D | Created [Path2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-path2d) object. |

#### createPath2D

createPath2D(cmds?: string): Path2D

Creates a **Path2D** object.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| cmds | string | No | Path description string in SVG. Default value: **""**. |

**Return value**

| Type | Description |
| --- | --- |
| Path2D | Created [Path2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-path2d) object. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var path1 = ctx.createPath2D();
    path1.moveTo(100, 100);
    path1.lineTo(200, 100);
    path1.lineTo(100, 200);
    path1.closePath();
    ctx.stroke(path1);
    var path2 = ctx.createPath2D("M150 150 L50 250 L250 250 Z");
    ctx.stroke(path2);
    var path3 = ctx.createPath2D(path2);
    ctx.stroke(path3);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/kSEsgO7fQ3OtaODeVZlRpw/en-us_image_0000002828551579.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=55233519DB13E7FC89750C17ECE2A4B6BF6E988225CACC474734BAE4B9650E23)

#### drawImage

drawImage(image: Image | PixelMap, sx: number, sy: number, sWidth: number, sHeight: number, dx: number, dy: number, dWidth: number, dHeight: number):void

Draws an image.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| image | Image \| PixelMap9+ | Yes | Image resource. For details, see [Image Object](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-image) or [PixelMap Object](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap). |
| sx | number | Yes | X coordinate of the upper left corner of the source image to be cropped. Unit: vp. |
| sy | number | Yes | Y coordinate of the upper left corner of the source image to be cropped. Unit: vp. |
| sWidth | number | Yes | Width of the source image to be cropped. Unit: vp. |
| sHeight | number | Yes | Height of the source image to be cropped. Unit: vp. |
| dx | number | Yes | X-coordinate of the upper left corner of the drawing area on the canvas. Unit: vp. |
| dy | number | Yes | Y-coordinate of the upper left corner of the drawing area on the canvas. Unit: vp. |
| dWidth | number | Yes | Width of the drawing area. Unit: vp. |
| dHeight | number | Yes | Height of the drawing area. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    var test = this.$refs.canvas;
    var ctx = test.getContext('2d');
    var img = new Image();
    // Replace 'common/image/test.jpg' with the image resource file you use.
    img.src = 'common/image/test.jpg';
    ctx.drawImage(img, 0, 0, 200, 200, 10, 10, 200, 200);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/6yce-8ndTAO2iNAns5ndxA/en-us_image_0000002828671513.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A46E62F03AF774F34FBEC92B4176F0C17BF071AF23B2F8627B4467BC153DB37)

#### restore

restore(): void

Restores the saved drawing context.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.restore();
  }
}
```

#### save

save(): void

Saves the current drawing context.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.save();
  }
}
```

#### createLinearGradient6+

createLinearGradient(x0: number, y0: number, x1: number, y1: number): CanvasGradient

Creates a linear gradient and returns a [CanvasGradient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-canvasgradient) object.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x0 | number | Yes | X coordinate of the start point. Unit: vp. |
| y0 | number | Yes | Y coordinate of the start point. Unit: vp. |
| x1 | number | Yes | X coordinate of the end point. Unit: vp. |
| y1 | number | Yes | Y coordinate of the end point. Unit: vp. |

**Return value**

| Type | Description |
| --- | --- |
| CanvasGradient | Created **CanvasGradient** object. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
  <input type="button" style="width: 180px; height: 60px;" value="fillStyle" onclick="handleClick" />
</div>
```

```
// xxx.js
export default {
  handleClick() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    // Linear gradient: start(50,0) end(300,100)
    var gradient = ctx.createLinearGradient(50,0, 300,100);
    // Add three color stops
    gradient.addColorStop(0.0, '#ff0000');
    gradient.addColorStop(0.5, '#ffffff');
    gradient.addColorStop(1.0, '#00ff00');
    // Set the fill style and draw a rectangle
    ctx.fillStyle = gradient;
    ctx.fillRect(0, 0, 500, 500);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/cxAQLRi0SPW41ZCtFA_G_w/en-us_image_0000002800271622.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A6631EC8AC309DA5BE03A87151C6F3E2E13BE18CBD0AAF7730B438090F2DF2B)

#### createRadialGradient6+

createRadialGradient(x0: number, y0: number, r0: number, x1: number, y1: number, r1: number): CanvasGradient

Creates a radial gradient and returns a [CanvasGradient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-canvasgradient) object.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x0 | number | Yes | X coordinate of the start circle. Unit: vp. |
| y0 | number | Yes | Y coordinate of the start circle. Unit: vp. |
| r0 | number | Yes | Radius of the start circle. The value must be a non-negative finite number. Unit: vp. |
| x1 | number | Yes | X coordinate of the end circle. Unit: vp. |
| y1 | number | Yes | Y coordinate of the end circle. Unit: vp. |
| r1 | number | Yes | Radius of the end circle. The value must be a non-negative finite number. Unit: vp. |

**Return value**

| Type | Description |
| --- | --- |
| CanvasGradient | Created **CanvasGradient** object. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
  <input type="button" style="width: 180px; height: 60px;" value="fillStyle" onclick="handleClick" />
</div>
```

```
// xxx.js
export default {
  handleClick() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    // Radial gradient: inner circle(200,200,r:50) outer circle(200,200,r:200)
    var gradient = ctx.createRadialGradient(200,200,50, 200,200,200);
    // Add three color stops
    gradient.addColorStop(0.0, '#ff0000');
    gradient.addColorStop(0.5, '#ffffff');
    gradient.addColorStop(1.0, '#00ff00');
    // Set the fill style and draw a rectangle
    ctx.fillStyle = gradient;
    ctx.fillRect(0, 0, 500, 500);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/epmTev4_QpmrARZITmEj0w/en-us_image_0000002800111690.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=65F00A81C5AF0431D663951443E61EFB20240D58043E9208B4EE22163D7753DE)

#### createImageData

createImageData(width: number, height: number): ImageData

Creates a new, blank, and specified-size ImageData object. For details, see [ImageData object](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-imagedata).

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| width | number | Yes | Width of the **ImageData** object. Unit: vp. |
| height | number | Yes | Height of the **ImageData** object. Unit: vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-imagedata) | Created **ImageData** object. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var imageData = ctx.createImageData(50, 100);  // Create ImageData with 50px width and 100px height
  }
}
```

#### createImageData

createImageData(imageData: ImageData): ImageData

Creates an **ImageData** object with the same width and height as the existing **ImageData** object, but does not copy the image data. For details, see [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-imagedata).

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| imageData | [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-imagedata) | Yes | **ImageData** object with the same width and height copied from the original **ImageData** object. |

**Return value**

| Type | Description |
| --- | --- |
| [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-imagedata) | Created **ImageData** object. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var imageData = ctx.createImageData(50, 100);  // Create ImageData with 50px width and 100px height
    var newImageData = ctx.createImageData(imageData);  // Create ImageData using the input imageData
  }
}
```

#### getImageData

getImageData(sx: number, sy: number, sw: number, sh: number): ImageData

Creates an [ImageData object](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-imagedata) based on the pixels in the specified area of the current canvas.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sx | number | Yes | X coordinate of the upper left corner of the area to be output. Unit: vp. |
| sy | number | Yes | Y coordinate of the upper left corner of the area to be output. Unit: vp. |
| sw | number | Yes | Width of the area to be output. Unit: vp. |
| sh | number | Yes | Height of the area to be output. Unit: vp. |

**Return value**

| Type | Description |
| --- | --- |
| [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-imagedata) | **ImageData** object that contains pixels in the specified area on the canvas. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas id="getImageData" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const test = this.$element('getImageData')
    const ctx = test.getContext('2d');
    var imageData = ctx.getImageData(0, 0, 280, 300);
  }
}
```

#### putImageData

putImageData(imageData: ImageData, dx: number, dy: number, dirtyX: number, dirtyY: number, dirtyWidth: number, dirtyHeight: number): void

Crops the image data and fills it into a new rectangle.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| imageData | [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-imagedata) | Yes | **ImageData** object with pixels to put onto the canvas. |
| dx | number | Yes | X-axis offset of the rectangular area on the canvas. Unit: vp. |
| dy | number | Yes | Y-axis offset of the rectangular area on the canvas. Unit: vp. |
| dirtyX | number | Yes | X-axis offset of the upper left corner of the rectangle cropping range in the source image data. Unit: vp. |
| dirtyY | number | Yes | Y-axis offset of the upper left corner of the rectangular area relative to that of the source image. Unit: vp. |
| dirtyWidth | number | Yes | Width of the rectangular area to crop the source image. Unit: vp. |
| dirtyHeight | number | Yes | Height of the rectangular area to crop the source image. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas id="putImageData" style="width: 200px; height: 150px; background-color: #D5D5D5;"></canvas>
</div>
```

```
//xxx.js
export default {
    onShow() {
        const test = this.$element('putImageData')
        const ctx = test.getContext('2d');
        var imgData = ctx.createImageData(100, 100);
        for (var i = 0; i < imgData.data.length; i += 4) {
            imgData.data[i + 0] = 39;
            imgData.data[i + 1] = 135;
            imgData.data[i + 2] = 217;
            imgData.data[i + 3] = 255;
        }
        ctx.putImageData(imgData, 10, 10, 0, 0, 100, 50);
    }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/IIvr0AtESNirNxDdbxgYdg/en-us_image_0000002828551581.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F593333A63479666FFE343ADD1C05B117BCC7CF09E6DF29FCC922C83E60BECD)

#### putImageData

putImageData(imageData: ImageData, dx: number, dy: number): void

Puts the **ImageData** onto a rectangular area on the canvas.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| imageData | [ImageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-imagedata) | Yes | **ImageData** object with pixels to put onto the canvas. |
| dx | number | Yes | X-axis offset of the rectangular area on the canvas. Unit: vp. |
| dy | number | Yes | Y-axis offset of the rectangular area on the canvas. Unit: vp. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas id="putImageData" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const test = this.$element('putImageData')
    const ctx = test.getContext('2d');
    var imgData = ctx.createImageData(100, 100);
    for (var i = 0; i < imgData.data.length; i += 4) {
      imgData.data[i + 0] = 255;
      imgData.data[i + 1] = 0;
      imgData.data[i + 2] = 0;
      imgData.data[i + 3] = 255;
  }
  ctx.putImageData(imgData, 10, 10);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/w2SpTqhKT5GWQMYSWl6Xpw/en-us_image_0000002828671515.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=429CD8CDAB81A327D59F56D8E130C3EF6E1DB3051C45CD89DBF7BCEA9878A03E)

#### getPixelMap9+

getPixelMap(sx: number, sy: number, sw: number, sh: number): PixelMap

Obtains the **PixelMap** object created with the pixels within the specified area on the canvas.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sx | number | Yes | X-coordinate of the upper left corner of the specified area. Unit: vp. |
| sy | number | Yes | Y-coordinate of the upper left corner of the specified area. Unit: vp. |
| sw | number | Yes | Width of the specified area. Unit: vp. |
| sh | number | Yes | Height of the specified area. Unit: vp. |

**Return value**

| Type | Description |
| --- | --- |
| [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | **PixelMap** object that contains pixels in the specified area on the canvas. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas id="canvasId" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const test = this.$element('canvasId')
    const ctx = test.getContext('2d');
    var pixelMap = ctx.getPixelMap(0, 0, 280, 300);
  }
}
```

#### setLineDash

setLineDash(segments: Array<number>): void

Sets the dash line style.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| segments | Array<number> | Yes | Array used to describe how line segments alternate and the spacing length. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.arc(100, 75, 50, 0, 6.28);
    ctx.setLineDash([10, 20]);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/Pj4AWRCtTeqITve1FHgrPw/en-us_image_0000002800271624.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD01DE30DAED36B58F0E15E025DC6CFCE61FE37C453D70985358F1738BA1B91B)

#### getLineDash

getLineDash(): Array<number>

Obtains the dash line style.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| Array<number> | Array that describes how line segments alternate and the spacing length. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 200px; height: 150px; "></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var info = ctx.getLineDash();
  }
}
```

#### transferFromImageBitmap7+

transferFromImageBitmap(bitmap: ImageBitmap): void

Displays the specified [ImageBitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-imagebitmap) object.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| bitmap | [ImageBitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-imagebitmap) | Yes | **ImageBitmap** object to display. |

**Example**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
</div>
```

```
//xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var canvas = this.$refs.canvas.getContext('2d');
    var offscreen = new OffscreenCanvas(500, 500);
    var offscreenCanvasCtx = offscreen.getContext("2d");
    offscreenCanvasCtx.fillRect(0, 0, 200, 200);

    var bitmap = offscreen.transferToImageBitmap();
    canvas.transferFromImageBitmap(bitmap);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/ioYjG_SqSrao7OaOljj_uw/en-us_image_0000002800111692.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=01B079F42BB177CCA58B76CB63263684F786D1AD07AF51CCAF7D8BBC04414655)
