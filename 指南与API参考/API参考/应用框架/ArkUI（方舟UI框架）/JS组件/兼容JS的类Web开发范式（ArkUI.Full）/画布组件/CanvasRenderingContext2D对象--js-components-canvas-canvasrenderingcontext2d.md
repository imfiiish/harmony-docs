---
title: "CanvasRenderingContext2D对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-canvasrenderingcontext2d
fileName: js-components-canvas-canvasrenderingcontext2d
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > JS组件 > 兼容JS的类Web开发范式（ArkUI.Full） > 画布组件"
updated: "2026-11-30 07:23:03"
---
# CanvasRenderingContext2D对象

从API version 4开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。

使用CanvasRenderingContext2D在[canvas组件](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-canvas)上进行绘制，绘制对象可以是矩形、文本、图片等。

**示例：**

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

- 示意图（关闭抗锯齿）
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/aAFk35VFSg2pJhx-55NmIQ/zh-cn_image_0000002826634067.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=4461F9173923E32FD45174F0C099F305705B7AACF384D7EF80FDC96544B1181E)
- 示意图（开启抗锯齿）
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/LU7SZ9qzTF68OtyT8586Iw/zh-cn_image_0000002826514129.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=D579DC5AB115514CAF1F4FFF93BF5642F553325AC2270167F1986F110522FC5A)

#### 属性

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| [fillStyle](#fillstyle) | <color> \| [CanvasGradient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-canvasgradient) \| [CanvasPattern](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-components-canvas-canvaspattern) | 指定绘制的填充色。 - 类型为<color>时，表示设置填充区域的颜色。 - 类型为CanvasGradient时，表示渐变对象，使用 createLinearGradient()方法创建。 - 类型为CanvasPattern时，使用 createPattern()方法创建。 超出取值范围填充为黑色。 |
| [lineWidth](#linewidth) | number | 设置绘制线条的宽度。 |
| [strokeStyle](#strokestyle) | <color> \| [CanvasGradient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-canvasgradient) \| [CanvasPattern](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-components-canvas-canvaspattern) | 设置描边的颜色。 - 类型为<color>时，表示设置描边使用的颜色。 - 类型为CanvasGradient时，表示渐变对象，使用 createLinearGradient()方法创建。 - 类型为CanvasPattern时，使用 createPattern()方法创建。 |
| [lineCap](#linecap) | string | 指定线端点的样式，可选值为： - butt：线端点以方形结束。 - round：线端点以圆形结束。 - square：线端点以方形结束，该样式下会增加一个长度和线段厚度相同，宽度是线段厚度一半的矩形。 默认值：butt |
| [lineJoin](#linejoin) | string | 指定线段间相交的交点样式，可选值为： - round：在线段相连处绘制一个扇形，扇形的圆角半径是线段的宽度。 - bevel：在线段相连处使用三角形为底填充， 每个部分矩形拐角独立。 - miter：在相连部分的外边缘处进行延伸，使其相交于一点，形成一个菱形区域，该属性可以通过设置miterLimit属性展现效果。 默认值：miter |
| [miterLimit](#miterlimit) | number | 设置斜接面限制值，该值指定了线条相交处内角和外角的距离。 默认值：10 |
| [font](#font) | string | 设置文本绘制中的字体样式。 语法：ctx.font="font-style font-weight font-size font-family"5+ - font-style(可选)，用于指定字体样式，支持如下几种样式：normal, italic。 - font-weight(可选)，用于指定字体的粗细，支持如下几种类型：normal, bold, bolder, lighter, 100, 200, 300, 400, 500, 600, 700, 800, 900。 - font-size(可选)，指定字号和行高，单位只支持px。 - font-family(可选)，指定字体系列，支持如下几种类型：sans-serif, serif, monospace。 默认值："normal normal 14px sans-serif" |
| [textAlign](#textalign) | string | 设置文本绘制中的文本对齐方式，可选值为： - left：文本左对齐。 - right：文本右对齐。 - center：文本居中对齐。 - start：文本对齐界线开始的地方。 - end：文本对齐界线结束的地方。 ltr布局模式下start和left一致，rtl布局模式下start和right一致。 默认值：left |
| [textBaseline](#textbaseline) | string | 设置文本绘制中的基线对齐方式，可选值为： - alphabetic：文本基线是标准的字母基线。 - top：文本基线在文本块的顶部。 - hanging：文本基线是悬挂基线。 - middle：文本基线在文本块的中间。 - ideographic：文字基线是表意字基线；如果字符本身超出了alphabetic 基线，那么ideographic基线位置在字符本身的底部。 - bottom：文本基线在文本块的底部。 与 ideographic 基线的区别在于 ideographic 基线不需要考虑下行字母。 默认值： alphabetic |
| [globalAlpha](#globalalpha) | number | 设置透明度。 范围为[0.0, 1.0]，0.0为完全透明，1.0为完全不透明。若给定值小于0.0，则取值0.0；若给定值大于1.0，则取值1.0。 |
| [lineDashOffset](#linedashoffset) | number | 设置画布的虚线偏移量，精度为float。 默认值：0.0 |
| [globalCompositeOperation](#globalcompositeoperation) | string | 设置合成操作的方式。类型字段可选值有source-over，source-atop，source-in，source-out，destination-over，destination-atop，destination-in，destination-out，lighter，copy，xor。具体请参考[类型字段说明](#globalcompositeoperation)。 默认值：source-over |
| [shadowBlur](#shadowblur) | number | 设置绘制阴影时的模糊级别，值越大越模糊，精度为float。 默认值：0.0 |
| [shadowColor](#shadowcolor) | <color> | 设置绘制阴影时的阴影颜色。 |
| [shadowOffsetX](#shadowoffsetx) | number | 设置绘制阴影时和原有对象的水平偏移值。 |
| [shadowOffsetY](#shadowoffsety) | number | 设置绘制阴影时和原有对象的垂直偏移值。 |
| [imageSmoothingEnabled](#imagesmoothingenabled) | boolean | 用于设置绘制图片时是否进行图像平滑度调整，true为启用，false为不启用。 默认值：true |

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/r98j3-0xS1GOzJbb3iF3Rg/zh-cn_image_0000002798154130.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=3836F7ED7CD60B5606D56A4D3A692CB057FD8E6BEA77B7E399E0978631BB3617)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/fkAVjT-dQ3KDhT89Bvk3zQ/zh-cn_image_0000002797994202.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BC9C8ED15675A4527ACE087BB9C76445AF92AF60FE06825130409925021F821)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/d8oEq5gNSqusW0wyplaEAg/zh-cn_image_0000002826634069.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=63D0F4C4E76DE621C11CD9981B2E636596AD0AE1A4E144B6C1EFFAF15C0F554B)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/z3LZB1FcT8u_FlkhtSUBGA/zh-cn_image_0000002826514131.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DC436E982BFC0A848F0313D7BAF0B025814396DDF26B89F9CF18768621EB903)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/p-TmOnZYSQOXBY_DZBEA9A/zh-cn_image_0000002798154132.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AB88FDAE3D40D38A8CAF6CAACC47227F0A2C00CEFD270403E73E604F6AB78FB)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/R9ODJJ_ATe-jR9UCk8_MyQ/zh-cn_image_0000002797994204.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6E18077596A79706D17433D7E0A864B5B19BA5E4BC41244734917B289876B7A)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/QG39tJ0kT7GoLtRTOAV0WQ/zh-cn_image_0000002826634071.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=C418C4BF3D2829399996D75C54045D6FD36E2A8A7253DB5A5142A6FB20C2A384)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/VbtyRRgkRXa-GhoxESStQg/zh-cn_image_0000002826514133.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6101A19315330363315722EC8AF43991CF967B386A53787FF740D24A14B686E)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/J9Odn5QGS-CE-4-_OR6Dhg/zh-cn_image_0000002798154134.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3A636671CA27C799352C42D2820B45BC8CC1606ECDCCEDD49116040E816E647)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/uVgDh1g-TEO0diDIy30UUw/zh-cn_image_0000002797994206.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=04D25F5586DA5308D0014B762A5E6F91221646EC90238F65D6B3C2D0B280BD41)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/tQjToWh_RKuRs6KZZ0Y-8g/zh-cn_image_0000002826634073.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F4DE9E9934970998D93D6120F02E5518F15669C7937E63621A6886F13475F79)

#### globalCompositeOperation

类型字段说明。

| 值 | 描述 |
| --- | --- |
| source-over | 在现有绘制内容上显示新绘制内容，属于默认值。 |
| source-atop | 在现有绘制内容顶部显示新绘制内容。 |
| source-in | 在现有绘制内容中显示新绘制内容。 |
| source-out | 在现有绘制内容之外显示新绘制内容。 |
| destination-over | 在新绘制内容上方显示现有绘制内容。 |
| destination-atop | 在新绘制内容顶部显示现有绘制内容。 |
| destination-in | 在新绘制内容中显示现有绘制内容。 |
| destination-out | 在新绘制内容外显示现有绘制内容。 |
| lighter | 显示新绘制内容和现有绘制内容。 |
| copy | 显示新绘制内容而忽略现有绘制内容。 |
| xor | 使用异或操作对新绘制内容与现有绘制内容进行融合。 |

**示例：**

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/Biwufrd8TJGl2IJfsJVgQQ/zh-cn_image_0000002826514135.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=E63892C0D0A2A7CA99C91DC847037E1C59D50341D450D39C9DC08D916EFC3D86)

示例中，新绘制内容是蓝色矩形，现有绘制内容是红色矩形。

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/_mmVCNgxQGuQRdPIZwjc0g/zh-cn_image_0000002798154136.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F119B56376DC1D4D53D377E6EE4F2DC810936873E9CB9EBEC623A84596EC73A)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/d8fGg3QDSuytFkiq-OlXSQ/zh-cn_image_0000002797994208.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=B62723F04CBD3C11131DA5C6DACDAB64529AD955729F16B00E8DC1A6E547E3EF)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/VMV5NG_ORTOB3gpLE_9sWg/zh-cn_image_0000002826634075.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4AA5BD815BEF46F80985000E7302CE5293B3A659346E3865C52CA3612716B21)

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/CkbbC6R4QaWOPyhmj_V3IQ/zh-cn_image_0000002826514137.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CC218F99E973A0DB45B0DAB91E72EEE60CC0828EDD0CE227E85E0CEFC6C5624)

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
    // 'common/image/example.jpg'需要替换为开发者所需的图像资源文件
    img.src = 'common/image/example.jpg';
    img.onload = function() {
      ctx.imageSmoothingEnabled = false;
      ctx.drawImage(img, 0, 0, 400, 200);
    };
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/tNrxKwdyQMW0vcUVYj5fWw/zh-cn_image_0000002798154138.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=136387B92E1C6259D2186860AD69340CBA14FE8B760EE75D68C1244C0AAE5FB6)

#### 方法

#### fillRect

fillRect(x: number, y: number, width:number, height: number): void

填充一个矩形。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x | number | 是 | 指定矩形左上角点的x坐标。 单位：vp |
| y | number | 是 | 指定矩形左上角点的y坐标。 单位：vp |
| width | number | 是 | 指定矩形的宽度。 单位：vp |
| height | number | 是 | 指定矩形的高度。 单位：vp |

**示例：**

```
  <!-- xxx.hml -->
  <div>
    <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
  </div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.fillRect(20, 20, 200, 150);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/1QVGiXE6SdK8m3Hthqc4Ew/zh-cn_image_0000002797994210.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4DD50E7EB8644BF116B90AE51CF330F942B9D28BF919C97F09AC8D0462BCC67)

#### clearRect

clearRect(x: number, y: number, width:number, height: number): void

删除指定区域内的绘制内容。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x | number | 是 | 指定矩形上的左上角x坐标。 单位：vp |
| y | number | 是 | 指定矩形上的左上角y坐标。 单位：vp |
| width | number | 是 | 指定矩形的宽度。 单位：vp |
| height | number | 是 | 指定矩形的高度。 单位：vp |

**示例：**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.fillStyle = 'rgb(0,0,255)';
    ctx.fillRect(100, 100, 200, 200);
    ctx.clearRect(110, 110, 80, 50);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/TmSUO4cCT8-HxVayN4v33g/zh-cn_image_0000002826634077.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=6502E5E99629B567DDB99D2FB88CEA92D7C54EA1C5477EC413F95879C955A524)

#### strokeRect

strokeRect(x: number, y: number, width:number, height: number): void

绘制具有边框的矩形，矩形内部不填充。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x | number | 是 | 指定矩形的左上角x坐标。 单位：vp |
| y | number | 是 | 指定矩形的左上角y坐标。 单位：vp |
| width | number | 是 | 指定矩形的宽度。 单位：vp |
| height | number | 是 | 指定矩形的高度。 单位：vp |

**示例：**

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
    ctx.strokeRect(100, 100, 200, 150);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/oOkTYjWQQ2uR2UYX33dfpQ/zh-cn_image_0000002826514139.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=371EC20A73E806811A23C1D1C24C8E391E799E10F5D523523B5AA779EE3523B7)

#### fillText

fillText(text: string, x: number, y: number): void

绘制填充类文本。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| text | string | 是 | 需要绘制的文本内容。 |
| x | number | 是 | 需要绘制的文本的左下角x坐标。 单位：vp |
| y | number | 是 | 需要绘制的文本的左下角y坐标。 单位：vp |

**示例：**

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
    ctx.font = '35px sans-serif';
    ctx.fillText("Hello World!", 10, 60);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/Z2DN1anlRNOfGJHp1kMUgA/zh-cn_image_0000002798154140.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DDF2B9971F98B4CD67A1D5524D537FE4DAA00D1548E6F2AE7DEA4F94F12B00A)

#### strokeText

strokeText(text: string, x: number, y: number): void

绘制描边类文本。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| text | string | 是 | 需要绘制的文本内容。 |
| x | number | 是 | 需要绘制的文本的左下角x坐标。 单位：vp |
| y | number | 是 | 需要绘制的文本的左下角y坐标。 单位：vp |

**示例：**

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
    ctx.font = '25px sans-serif';
    ctx.strokeText("Hello World!", 10, 60);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/e65ayt8_RTm1HYRJt3PLCA/zh-cn_image_0000002797994212.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B91F08684FB3CD1DA5DA21F75B2143936D4A69A4FECA5AF4379A205570A81A0)

#### measureText

measureText(text: string): TextMetrics

该方法返回一个文本测算的对象，通过该对象可以获取指定文本的宽度值。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| text | string | 是 | 需要进行测量的文本。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| TextMetrics | 包含指定字体的宽度，该宽度可以通过TextMetrics.width来获取。 |

**示例：**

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
    ctx.font = '20px sans-serif';
    var txt = 'Hello World';
    ctx.fillText("width:" + ctx.measureText(txt).width, 20, 60);
    ctx.fillText(txt, 20, 110);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/7dd-uMOxTFy6_wRIGe0pTw/zh-cn_image_0000002826634079.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=F75E38FF5D089763866A8EB6BED9E99BA945494B9F34B4D0C206C9E936422179)

#### stroke

stroke(): void

进行边框绘制操作。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**示例：**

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
    ctx.moveTo(25, 25);
    ctx.lineTo(25, 250);
    ctx.lineWidth = 6;
    ctx.strokeStyle = 'rgb(0,0,255)';
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/S5ELm-pORpq4PBxkWb0SBQ/zh-cn_image_0000002826514141.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C45DA52A34C907A8EE63D7641CF28D2DEFD5D223C730D4AC58CD4623219D0C7)

#### beginPath

beginPath(): void

创建一个新的绘制路径。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**示例：**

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
    ctx.beginPath();
    ctx.lineWidth = 6;
    ctx.strokeStyle = '#0000ff';
    ctx.moveTo(15, 80);
    ctx.lineTo(280, 80);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/05rgDcD4RB2Nme2FlyORPQ/zh-cn_image_0000002798154142.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C55B52DBC9AE329FE1605BCA1CAEF357C640C63A22006A7BA7433515AAB3B96)

#### moveTo

moveTo(x: number, y: number): void

路径从当前点移动到指定点。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x | number | 是 | 指定位置的x坐标。 单位：vp |
| y | number | 是 | 指定位置的y坐标。 单位：vp |

**示例：**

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
    ctx.moveTo(10, 10);
    ctx.lineTo(280, 160);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/HcQmAIFRQL6FHoZbDMqVAA/zh-cn_image_0000002797994214.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0E43EDB05CC4EE74AE3AE36D553D7AADECB4021FB47267E8DD30CF265A69BF9)

#### lineTo

lineTo(x: number, y: number): void

从当前点到指定点进行路径连接。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x | number | 是 | 指定位置的x坐标。 单位：vp |
| y | number | 是 | 指定位置的y坐标。 单位：vp |

**示例：**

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
    ctx.moveTo(10, 10);
    ctx.lineTo(280, 160);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/yozey8S7Q2qxU1Y4J_vS-A/zh-cn_image_0000002826634081.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1B64D1D59C3459D11B79186256ABC9A58F2EC23D237B3C520A26C23B97061EC)

#### closePath

closePath(): void

结束当前路径形成一个封闭路径。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**示例：**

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
    ctx.beginPath();
    ctx.moveTo(30, 30);
    ctx.lineTo(110, 30);
    ctx.lineTo(70, 90);
    ctx.closePath();
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/Z3Xvl8w1QKm7_wcGmE4ZuA/zh-cn_image_0000002826514143.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=576D3DF36E38968336C5A9FA16B0344316E70DFD9E1EFB78190B7E8A191EDF47)

#### createPattern

createPattern(image: Image, repetition: string): Object

通过指定图像和重复方式创建图片填充的模板。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| image | Image | 是 | 图源对象，具体参考[Image对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-image)。 |
| repetition | string | 是 | 设置图像重复的方式，取值为：'repeat'、'repeat-x'、 'repeat-y'、'no-repeat'。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| Object | 指定图像填充的Pattern对象。 |

**示例：**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 1000px; height: 1000px;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var img = new Image();
    // 'common/images/example.jpg'需要替换为开发者所需的图像资源文件
    img.src = 'common/images/example.jpg';
    var pat = ctx.createPattern(img, 'repeat');
    ctx.fillStyle = pat;
    ctx.fillRect(0, 0, 500, 500);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/bQdhR8FqSMCgawcOjgzLPw/zh-cn_image_0000002798154144.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=F903083444057CD94EF62B4372EE236E19E1493A793334FC3B6321FA0875A2F4)

#### bezierCurveTo

bezierCurveTo(cp1x: number, cp1y: number, cp2x: number, cp2y: number, x: number, y: number): void

创建三次贝塞尔曲线的路径。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| cp1x | number | 是 | 第一个贝塞尔参数的x坐标值。 单位：vp |
| cp1y | number | 是 | 第一个贝塞尔参数的y坐标值。 单位：vp |
| cp2x | number | 是 | 第二个贝塞尔参数的x坐标值。 单位：vp |
| cp2y | number | 是 | 第二个贝塞尔参数的y坐标值。 单位：vp |
| x | number | 是 | 路径结束时的x坐标值。 单位：vp |
| y | number | 是 | 路径结束时的y坐标值。 单位：vp |

**示例：**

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
    ctx.beginPath();
    ctx.moveTo(10, 10);
    ctx.bezierCurveTo(20, 100, 200, 100, 200, 20);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/UaIT4blZTRSzMKk1AZrbjg/zh-cn_image_0000002797994216.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DC164A84927EB88B5C92FFDCB77EFDD47076A04A492EB30B44DCA812580B251)

#### quadraticCurveTo

quadraticCurveTo(cpx: number, cpy: number, x: number, y: number): void

创建二次贝塞尔曲线的路径。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| cpx | number | 是 | 贝塞尔参数的x坐标值。 单位：vp |
| cpy | number | 是 | 贝塞尔参数的y坐标值。 单位：vp |
| x | number | 是 | 路径结束时的x坐标值。 单位：vp |
| y | number | 是 | 路径结束时的y坐标值。 单位：vp |

**示例：**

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
    ctx.moveTo(20, 20);
    ctx.quadraticCurveTo(100, 100, 200, 20);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/kVCLVaxNTuqWAFocbnMg9w/zh-cn_image_0000002826634083.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D439D1BBE00FC2FBEA2A5225BD01D51BFFD6CA8BA646BFAFBFE1A0761A10A5F)

#### arc

arc(x: number, y: number, radius: number, startAngle: number, endAngle: number, counterclockwise?: boolean): void

绘制弧线路径。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x | number | 是 | 弧线圆心的x坐标值。 单位：vp |
| y | number | 是 | 弧线圆心的y坐标值。 单位：vp |
| radius | number | 是 | 弧线的圆半径。 单位：vp |
| startAngle | number | 是 | 弧线的起始弧度。 单位：弧度 |
| endAngle | number | 是 | 弧线的终止弧度。 单位：弧度 |
| counterclockwise | boolean | 否 | 是否逆时针绘制圆弧，true为逆时针，false为顺时针。 默认值：false |

**示例：**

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
    ctx.beginPath();
    ctx.arc(100, 75, 50, 0, 6.28);
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/p3xjJ5oKQMyWoxVUui6d5g/zh-cn_image_0000002826514145.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=03445DEC8B26D90E0356316A0A0A3E997E3315DE0FDB220C625B68E66906FEB1)

#### arcTo

arcTo(x1: number, y1: number, x2: number, y2: number, radius: number): void

依据圆弧经过的点和圆弧半径创建圆弧路径。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x1 | number | 是 | 圆弧经过的第一个点的x坐标值。 单位：vp |
| y1 | number | 是 | 圆弧经过的第一个点的y坐标值。 单位：vp |
| x2 | number | 是 | 圆弧经过的第二个点的x坐标值。 单位：vp |
| y2 | number | 是 | 圆弧经过的第二个点的y坐标值。 单位：vp |
| radius | number | 是 | 圆弧的圆半径值。 单位：vp |

**示例：**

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
    ctx.moveTo(100, 20);
    ctx.arcTo(150, 20, 150, 70, 50); // Create an arc
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/96e02iWAQN-TCP61xKxG3w/zh-cn_image_0000002798154146.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=5ECAB817EF87BEAC7DD78D90FAE1789F7082BA9B744F023C9AB96516600DAF2A)

#### ellipse

ellipse(x: number, y: number, radiusX: number, radiusY: number, rotation: number, startAngle: number, endAngle: number, counterclockwise?: number): void

在规定的矩形区域绘制一个椭圆。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x | number | 是 | 椭圆圆心的x轴坐标。 单位：vp |
| y | number | 是 | 椭圆圆心的y轴坐标。 单位：vp |
| radiusX | number | 是 | 椭圆x轴的半径长度。 单位：vp |
| radiusY | number | 是 | 椭圆y轴的半径长度。 单位：vp |
| rotation | number | 是 | 椭圆的旋转角度。 单位：弧度 |
| startAngle | number | 是 | 椭圆绘制的起始点角度。 单位：弧度 |
| endAngle | number | 是 | 椭圆绘制的结束点角度。 单位：弧度 |
| counterclockwise | number | 否 | 是否以逆时针方向绘制椭圆，0为顺时针，1为逆时针。其它数值均按默认值处理。 默认值：0 |

**示例：**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/_Lry6tSIQDmO4NzUtJedTw/zh-cn_image_0000002797994218.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=444BCFC8B13B8E5AD20E5B6E7A9CF21224F111654A3E2A7847853D7E1FB29B01)

#### rect

rect(x: number, y: number, width: number, height: number): void

创建矩形路径。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x | number | 是 | 指定矩形的左上角x坐标值。 单位：vp |
| y | number | 是 | 指定矩形的左上角y坐标值。 单位：vp |
| width | number | 是 | 指定矩形的宽度。 单位：vp |
| height | number | 是 | 指定矩形的高度。 单位：vp |

**示例：**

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
    ctx.rect(20, 20, 100, 100); // Create a 100*100 rectangle at (20, 20)
    ctx.stroke(); // Draw it
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/291mNkHzQ7aZLQO2kT-CCg/zh-cn_image_0000002826634085.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A6BB07B4D0B93B4A56C1D5899D5F196F85ED51797BA7927546C3916A42BBD84)

#### fill

fill(): void

对封闭路径进行填充。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**示例：**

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
    ctx.rect(20, 20, 100, 100); // Create a 100*100 rectangle at (20, 20)
    ctx.fill(); // Draw it in default setting
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/RJb4oCwUT52kSpnLXzQjDw/zh-cn_image_0000002826514147.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=75134567343F52CADABA2DCBFDF732B8BFF05C6DCA7E98EE09A3229FACF3600E)

#### clip

clip(): void

设置当前路径为剪切路径。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**示例：**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    ctx.rect(100, 100, 200, 200);
    ctx.stroke();
    ctx.clip();
    // Draw red rectangle after clip
    ctx.fillStyle = "rgb(255,0,0)";
    ctx.fillRect(100, 100, 150, 150);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/9dA43_FvQ36gChINi6HnuA/zh-cn_image_0000002798154148.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B07D265DEC78FC6B4F76DC03A2C1C2650F86164D008EB5D0698255EBB1EF188)

#### rotate

rotate(rotate: number): void

针对当前坐标轴进行顺时针旋转。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| rotate | number | 是 | 设置顺时针旋转的弧度值，可以通过Math.PI / 180将角度转换为弧度值。 单位：弧度 |

**示例：**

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
    ctx.rotate(45 * Math.PI / 180); // Rotate the rectangle 45 degrees
    ctx.fillRect(70, 20, 50, 50);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/7IH7904qTkqaNiAJBBRMKA/zh-cn_image_0000002797994220.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=502F5530DC6F8047E89CEE07B7B2EEA3CF46C2435D0ADB78C21C738D562C6B35)

#### scale

scale(x: number, y: number): void

设置canvas画布的缩放变换属性，后续的绘制操作将按照缩放比例进行缩放。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x | number | 是 | 设置水平方向的缩放值。 |
| y | number | 是 | 设置垂直方向的缩放值。 |

**示例：**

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
    ctx.strokeRect(10, 10, 25, 25);
    ctx.scale(2, 2);// Scale to 200%
    ctx.strokeRect(10, 10, 25, 25);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/zJceYsOMSdK1DafnwwOE8w/zh-cn_image_0000002826634087.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C20D2C045E42729512010679DA25EC554AC774312992019C18D603EE599F7B7)

#### transform

transform(scaleX: number, skewX: number, skewY: number, scaleY: number, translateX: number, translateY: number): void

transform方法对应一个变换矩阵，当需要对一个图形进行变换的时候，只要设置此变换矩阵相应的参数，对图形的各个顶点的坐标分别乘以这个矩阵，就能得到新的顶点的坐标。矩阵变换效果可叠加。

变换后的坐标计算方式（x和y为变换前坐标，x'和y'为变换后坐标）：

- x' = scaleX * x + skewY * y + translateX
- y' = skewX * x + scaleY * y + translateY

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| scaleX | number | 是 | 指定水平缩放值。 |
| skewX | number | 是 | 指定水平倾斜值。 |
| skewY | number | 是 | 指定垂直倾斜值。 |
| scaleY | number | 是 | 指定垂直缩放值。 |
| translateX | number | 是 | 指定水平移动值。 单位：vp |
| translateY | number | 是 | 指定垂直移动值。 单位：vp |

**示例：**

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/1LGjWDHbTH21hJO1_siB7Q/zh-cn_image_0000002826514149.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3EECE5D41E3BD49B985F9DF6D7969E8BEB17A555AA638724E53AA85272C8836)

#### setTransform

setTransform(scaleX: number, skewX: number, skewY: number, scaleY: number, translateX: number, translateY: number): void

setTransform方法使用的参数和transform()方法相同，但setTransform()方法会重置现有的变换矩阵并创建新的变换矩阵。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| scaleX | number | 是 | 指定水平缩放值。 |
| skewX | number | 是 | 指定水平倾斜值。 |
| skewY | number | 是 | 指定垂直倾斜值。 |
| scaleY | number | 是 | 指定垂直缩放值。 |
| translateX | number | 是 | 指定水平移动值。 单位：vp |
| translateY | number | 是 | 指定垂直移动值。 单位：vp |

**示例：**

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
    ctx.fillStyle = 'rgb(255,0,0)';
    ctx.fillRect(0, 0, 100, 100);
    ctx.setTransform(1,0.5, -0.5, 1, 10, 10);
    ctx.fillStyle = 'rgb(0,0,255)';
    ctx.fillRect(0, 0, 100, 100);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/RNq2i3q5TC6En4SH8eYmTg/zh-cn_image_0000002798154150.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE88E6185D60FCD45CEF340EF41D49FB4D74BF036676D26638AB038564AFB70A)

#### translate

translate(x: number, y: number): void

移动当前坐标系的原点。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x | number | 是 | 设置水平平移量。 单位：vp |
| y | number | 是 | 设置竖直平移量。 单位：vp |

**示例：**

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
    ctx.fillRect(10, 10, 50, 50);
    ctx.translate(70, 70);
    ctx.fillRect(10, 10, 50, 50);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/40E8eKa_Q7qylKJNUjvBkg/zh-cn_image_0000002797994222.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=71612C5330E90C7B4471547855017868DF9C1A667C590DE7D77E5F54F959ECBA)

#### createPath2D

createPath2D(path?: Path2D): Path2D

创建一个Path2D对象。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| path | Path2D | 否 | Path2D对象。 默认值：空的Path2D对象。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| Path2D | 返回创建的[Path2D对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-path2d)。 |

#### createPath2D

createPath2D(cmds?: string): Path2D

创建一个Path2D对象。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| cmds | string | 否 | SVG的Path描述字符串。 默认值：""。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| Path2D | 返回创建的[Path2D对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-path2d)。 |

**示例：**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/8hQwZ2eFTdubl1BSI-25Gg/zh-cn_image_0000002826634089.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B681D73D5B1B0E317AF4217B32B733CF3008E6F6171C9C341DB2385F282E038)

#### drawImage

drawImage(image: Image | PixelMap, sx: number, sy: number, sWidth: number, sHeight: number, dx: number, dy: number, dWidth: number, dHeight: number):void

进行图像绘制。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| image | Image \| PixelMap9+ | 是 | 图片资源，请参考[Image对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-image) 或[PixelMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-pixelmap)对象。 |
| sx | number | 是 | 裁切源图像时距离源图像左上角的x坐标值。 单位：vp |
| sy | number | 是 | 裁切源图像时距离源图像左上角的y坐标值。 单位：vp |
| sWidth | number | 是 | 裁切源图像时需要裁切的宽度。 单位：vp |
| sHeight | number | 是 | 裁切源图像时需要裁切的高度。 单位：vp |
| dx | number | 是 | 绘制区域左上角在x轴的位置。 单位：vp |
| dy | number | 是 | 绘制区域左上角在y 轴的位置。 单位：vp |
| dWidth | number | 是 | 绘制区域的宽度。 单位：vp |
| dHeight | number | 是 | 绘制区域的高度。 单位：vp |

**示例：**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    var test = this.$refs.canvas;
    var ctx = test.getContext('2d');
    var img = new Image();
    // 'common/image/test.jpg'需要替换为开发者所需的图像资源文件
    img.src = 'common/image/test.jpg';
    ctx.drawImage(img, 0, 0, 200, 200, 10, 10, 200, 200);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/V2mL4s_kSgSrppOB9wDk0w/zh-cn_image_0000002826514153.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CA425D13F99AA8C0AF0AB49ABCD4CECB150101322C90968A2A2237C1725D57F)

#### restore

restore(): void

对保存的绘图上下文进行恢复。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**示例：**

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
    ctx.restore();
  }
}
```

#### save

save(): void

对当前的绘图上下文进行保存。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**示例：**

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
    ctx.save();
  }
}
```

#### createLinearGradient6+

createLinearGradient(x0: number, y0: number, x1: number, y1: number): CanvasGradient

创建一个线性渐变色，返回[CanvasGradient对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-canvasgradient)。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x0 | number | 是 | 起点的x轴坐标。 单位：vp |
| y0 | number | 是 | 起点的y轴坐标。 单位：vp |
| x1 | number | 是 | 终点的x轴坐标。 单位：vp |
| y1 | number | 是 | 终点的y轴坐标。 单位：vp |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| CanvasGradient | 返回创建的CanvasGradient对象。 |

**示例：**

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/nbACDkcSSV-lIF59kc8Ueg/zh-cn_image_0000002798154152.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6094F50F3E9783D7F8B381F3F3A62B2B0642750FD76CF10DC93AFFC74502713)

#### createRadialGradient6+

createRadialGradient(x0: number, y0: number, r0: number, x1: number, y1: number, r1: number): CanvasGradient

创建一个径向渐变色，返回[CanvasGradient对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-canvasgradient)。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| x0 | number | 是 | 起始圆的x轴坐标。 单位：vp |
| y0 | number | 是 | 起始圆的y轴坐标。 单位：vp |
| r0 | number | 是 | 起始圆的半径。必须是非负且有限的。 单位：vp |
| x1 | number | 是 | 终点圆的x轴坐标。 单位：vp |
| y1 | number | 是 | 终点圆的y轴坐标。 单位：vp |
| r1 | number | 是 | 终点圆的半径。必须为非负且有限的。 单位：vp |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| CanvasGradient | 返回创建的CanvasGradient对象。 |

**示例：**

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/FpzgVlPdTgisXG9_KJY74g/zh-cn_image_0000002797994224.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6A603DBB3C4E0C97D954E5ED5168E1C405CDF645C5958D2624B2F16A3D5004C)

#### createImageData

createImageData(width: number, height: number): ImageData

创建新的、空白的、指定大小的ImageData对象，请参考[ImageData对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-imagedata)。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| width | number | 是 | ImageData的宽度。 单位：vp |
| height | number | 是 | ImageData的高度。 单位：vp |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [ImageData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-imagedata) | 返回创建的ImageData对象。 |

**示例：**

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
    var imageData = ctx.createImageData(50, 100);  // Create ImageData with 50px width and 100px height
  }
}
```

#### createImageData

createImageData(imageData: ImageData): ImageData

根据一个现有的ImageData对象，重新创建一个宽、高相同但不会复制图像数据的ImageData对象，请参考[ImageData对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-imagedata)。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| imageData | [ImageData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-imagedata) | 是 | 复制现有的ImageData对象。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [ImageData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-imagedata) | 返回创建的ImageData对象。 |

**示例：**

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
    var imageData = ctx.createImageData(50, 100);  // Create ImageData with 50px width and 100px height
    var newImageData = ctx.createImageData(imageData);  // Create ImageData using the input imageData
  }
}
```

#### getImageData

getImageData(sx: number, sy: number, sw: number, sh: number): ImageData

以当前canvas指定区域内的像素创建[ImageData对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-imagedata)。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| sx | number | 是 | 需要输出的区域的左上角x坐标。 单位：vp |
| sy | number | 是 | 需要输出的区域的左上角y坐标。 单位：vp |
| sw | number | 是 | 需要输出的区域的宽度。 单位：vp |
| sh | number | 是 | 需要输出的区域的高度。 单位：vp |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [ImageData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-imagedata) | 返回包含指定区域像素的ImageData对象。 |

**示例：**

```
<!-- xxx.hml -->
<div>
  <canvas id="getImageData" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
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

使用ImageData数据裁剪后填充至新的矩形区域。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| imageData | [ImageData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-imagedata) | 是 | 包含像素值的ImageData对象。 |
| dx | number | 是 | 填充区域在x轴方向的偏移量。 单位：vp |
| dy | number | 是 | 填充区域在y轴方向的偏移量。 单位：vp |
| dirtyX | number | 是 | 源图像数据矩形裁切范围左上角距离源图像左上角的x轴偏移量。 单位：vp |
| dirtyY | number | 是 | 源图像数据矩形裁切范围左上角距离源图像左上角的y轴偏移量。 单位：vp |
| dirtyWidth | number | 是 | 源图像数据矩形裁切范围的宽度。 单位：vp |
| dirtyHeight | number | 是 | 源图像数据矩形裁切范围的高度。 单位：vp |

**示例：**

```
<!-- xxx.hml -->
<div>
  <canvas id="putImageData" style="width: 200px; height: 150px; background-color: #D5D5D5;"></canvas>
</div>
```

```
// xxx.js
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/_XEv-oJnQ9qG6urtgUdmYg/zh-cn_image_0000002826634091.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4FF32248E3ADB8AA1310A73A9556A5DB0F5560E764A4349395E58AEA247F924)

#### putImageData

putImageData(imageData: ImageData, dx: number, dy: number): void

使用ImageData数据填充新的矩形区域。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| imageData | [ImageData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-imagedata) | 是 | 包含像素值的ImageData对象。 |
| dx | number | 是 | 填充区域在x轴方向的偏移量。 单位：vp |
| dy | number | 是 | 填充区域在y轴方向的偏移量。 单位：vp |

**示例：**

```
<!-- xxx.hml -->
<div>
  <canvas id="putImageData" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/tcYK-55SRK6Ow8vk-r6keg/zh-cn_image_0000002826514155.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C95EA7A8BB0BD14C9BFC27CD1F93037C4CE600A6EB97371B6D9771A3721D5E0)

#### getPixelMap9+

getPixelMap(sx: number, sy: number, sw: number, sh: number): PixelMap

获取用当前canvas指定区域内的像素创建的PixelMap对象。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| sx | number | 是 | 指定区域的左上角x坐标。 单位：vp |
| sy | number | 是 | 指定区域的左上角y坐标。 单位：vp |
| sw | number | 是 | 指定区域的宽度。 单位：vp |
| sh | number | 是 | 指定区域的高度。 单位：vp |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [PixelMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-pixelmap) | 返回包含指定区域像素的PixelMap对象。 |

**示例：**

```
<!-- xxx.hml -->
<div>
  <canvas id="canvasId" style="width: 200px; height: 150px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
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

设置画布的虚线样式。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| segments | Array<number> | 是 | 作为数组用来描述线段如何交替和间距长度。 |

**示例：**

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
    ctx.stroke();
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/m81sow1tQRS9hrG36JozUQ/zh-cn_image_0000002798154154.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=81BCA41C571288FE8DA91D006D0606BBAD9B7A90F2D1E379B486B7CB0072641D)

#### getLineDash

getLineDash(): Array<number>

获得当前画布的虚线样式。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**返回值：**

| 类型 | 说明 |
| --- | --- |
| Array<number> | 返回数组，该数组用来描述线段如何交替和间距长度。 |

**示例：**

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
    var info = ctx.getLineDash();
  }
}
```

#### transferFromImageBitmap7+

transferFromImageBitmap(bitmap: ImageBitmap): void

显示给定的[ImageBitmap对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-imagebitmap)。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| bitmap | [ImageBitmap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-imagebitmap) | 是 | 待显示的ImageBitmap对象。 |

**示例：**

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/eA5Mnq5tQ_e_FejErm7voQ/zh-cn_image_0000002797994226.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=F06F27D139280D1ED211B836F7344846D13AA01E6570885BC6115609D4D50120)
