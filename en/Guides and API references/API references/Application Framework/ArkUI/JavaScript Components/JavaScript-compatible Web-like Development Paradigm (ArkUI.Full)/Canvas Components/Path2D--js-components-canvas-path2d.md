---
title: "Path2D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-path2d
fileName: js-components-canvas-path2d
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Canvas Components"
updated: "2026-12-02 12:00:00"
---
# Path2D

**Path2D** allows you to describe a path through an existing path. This path can be drawn through the [stroke](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-canvasrenderingcontext2d#stroke) API of **Canvas**.

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

#### addPath

addPath(path: Path2D): void

Adds a path to this path.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| path | Path2D | Path object to be added to the current path. |

**Example**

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
    var path1 = ctx.createPath2D("M250 150 L150 350 L350 350 Z");
    var path2 = ctx.createPath2D();
    path2.addPath(path1);
    ctx.stroke(path2);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/HAQ-pJWdQAux5xwsI8-aqw/en-us_image_0000002800271626.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CC668D27E0F59F4401DA1B9D5B9F093D54889347508E918D668550B3F53DEE3)

#### setTransform

setTransform(scaleX: number, skewX: number, skewY: number, scaleY: number, translateX: number, translateY: number): void

Sets the path transformation matrix.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| scaleX | number | Scale ratio of the x-axis. |
| skewX | number | Skew angle of the x-axis. |
| skewY | number | Skew angle of the y-axis. |
| scaleY | number | Scale ratio of the y-axis. |
| translateX | number | Translation distance along the x-axis. |
| translateY | number | Translation distance along the y-axis. |

**Example**

```
<!-- xxx.hml -->
<div>
    <canvas ref="canvas" style="width: 300px; height: 250px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var path = ctx.createPath2D("M250 150 L150 350 L350 350 Z");
    path.setTransform(0.8, 0, 0, 0.4, 0, 0);
    ctx.stroke(path);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/QEVNnovkR-KqiOHLP8KYIw/en-us_image_0000002800111694.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D7DE11ACBAEC5A82BA7B0DEAFA191BED12E5D5949D24948D705238B5E1072BD)

#### closePath

closePath(): void

Moves the current point of the path back to the start point of the path, and draws a straight line between the current point and the start point. If the shape has already been closed or has only one point, this method does nothing.

**Example**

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
    var path = ctx.createPath2D();
    path.moveTo(200, 100);
    path.lineTo(300, 100);
    path.lineTo(200, 200);
    path.closePath();
    ctx.stroke(path);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/yRyj8Rc_RyyfSCZXwzikmw/en-us_image_0000002828551585.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=E74CDD32D746C53E5DC1CFD3C18837027E40BE45C03D6A79660CC6A898F69B85)

#### moveTo

moveTo(x: number, y: number): void

Moves the current coordinate point of the path to the target point, without drawing a line during the movement.

**Parameters**

| Parameter | Type | Description |
| --- | --- | --- |
| x | number | X-coordinate of the target point. |
| y | number | Y-coordinate of the target point. |

**Example**

```
<!-- xxx.hml -->
<div>
    <canvas ref="canvas" style="width: 300px; height: 250px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var path = ctx.createPath2D();
    path.moveTo(50, 100);
    path.lineTo(250, 100);
    path.lineTo(150, 200);
    path.closePath();
    ctx.stroke(path);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/789b7slQQaKTvfGXy60LTw/en-us_image_0000002828671519.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDAFB9C6DB290A24B3325D01D02076E0071EE33B10FCE5CD3DB67B5F10D4EED9)

#### lineTo

lineTo(x: number, y: number): void

Draws a straight line from the current point to the target point.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| x | number | X-coordinate of the target point. |
| y | number | Y-coordinate of the target point. |

**Example**

```
<!-- xxx.hml -->
<div>
    <canvas ref="canvas" style="width: 400px; height: 450px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var path = ctx.createPath2D();
    path.moveTo(100, 100);
    path.lineTo(100, 200);
    path.lineTo(200, 200);
    path.lineTo(200, 100);
    path.closePath();
    ctx.stroke(path);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/bAlKwfecTLinrC7x7efU9g/en-us_image_0000002800271628.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=06603E3EC96DBB9E4CDB977B92945A572597B13E4E810492942DCF31FEF694BD)

#### bezierCurveTo

bezierCurveTo(cp1x: number, cp1y: number, cp2x: number, cp2y: number, x: number, y: number): void

Draws a cubic bezier curve on the canvas.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| cp1x | number | X-coordinate of the first parameter of the bezier curve. |
| cp1y | number | Y-coordinate of the first parameter of the bezier curve. |
| cp2x | number | X-coordinate of the second parameter of the bezier curve. |
| cp2y | number | Y-coordinate of the second parameter of the bezier curve. |
| x | number | X-coordinate of the end point on the bezier curve. |
| y | number | Y-coordinate of the end point on the bezier curve. |

**Example**

```
<!-- xxx.hml -->
<div>
    <canvas ref="canvas" style="width: 300px; height: 250px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var path = ctx.createPath2D();
    path.moveTo(10, 10);
    path.bezierCurveTo(20, 100, 200, 100, 200, 20);
    ctx.stroke(path);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/PIqdilRcSc-srhTvPOHraA/en-us_image_0000002800111696.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F3187BDBAB3029EF7C6377F7A8DD665F6D54E1033BA36AA4343D936BA601657)

#### quadraticCurveTo

quadraticCurveTo(cpx: number, cpy: number, x: number, y: number): void

Draws a quadratic Bezier curve on the canvas.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| cpx | number | X-coordinate of the Bezier curve parameter. |
| cpy | number | Y-coordinate of the Bezier curve parameter. |
| x | number | X-coordinate of the end point on the Bezier curve. |
| y | number | Y-coordinate of the end point on the Bezier curve. |

**Example**

```
<!-- xxx.hml -->
<div>
    <canvas ref="canvas" style="width: 300px; height: 250px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var path = ctx.createPath2D();
    path.moveTo(10, 10);
    path.quadraticCurveTo(100, 100, 200, 20);
    ctx.stroke(path);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/XLUQ5esVT_CxCvJ-jINhUA/en-us_image_0000002828551587.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=39B0F4B52E43C2EAC6360AC06E96AF7119C51FD3AA3A8A0173B96CB4BE8A3B32)

#### arc

arc(x: number, y: number, radius: number, startAngle: number, endAngle: number, counterclockwise?: boolean): void

Draws an arc on the canvas.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X-coordinate of the center point of the arc. |
| y | number | Yes | Y-coordinate of the center point of the arc. |
| radius | number | Yes | Radius of the arc. |
| startAngle | number | Yes | Start radian of the arc. |
| endAngle | number | Yes | End radian of the arc. |
| counterclockwise | boolean | No | Whether to draw the arc counterclockwise. The value **true** means counterclockwise, and **false** means clockwise. Default value: **false**. |

**Example**

```
<!-- xxx.hml -->
<div>
    <canvas ref="canvas" style="width: 300px; height: 250px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var path = ctx.createPath2D();
    path.arc(100, 75, 50, 0, 6.28);
    ctx.stroke(path);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/vG7tjqsyQBWMqYe6Xf6z8Q/en-us_image_0000002828671521.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7B6F3189906B0E50C74C45B8C3291DCC917A233F182FDBA576B5605892FA7D5)

#### arcTo

arcTo(x1: number, y1: number, x2: number, y2: number, radius: number): void

Creates an arc path based on the arc control point and arc radius.

**Parameters**

| Parameter | Type | Description |
| --- | --- | --- |
| x1 | number | X-axis coordinate of the first point of the arc control. |
| y1 | number | Y-axis coordinate of the first point of the arc control. |
| x2 | number | X-axis coordinate of the second point of the arc control. |
| y2 | number | Y-axis coordinate of the second point of the arc control. |
| radius | number | Radius of the arc. |

**Example**

```
<!-- xxx.hml -->
<div>
    <canvas ref="canvas" style="width: 300px; height: 250px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var path = ctx.createPath2D();
    path.arcTo(150, 20, 150, 70, 50);
    ctx.stroke(path);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/Vbw9OPGUR925OEhH9tRung/en-us_image_0000002800271630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=330C253753335C6360A1AE1B1759CF97281AC66E040146FF7176BFDC42E020D3)

#### ellipse

ellipse(x: number, y: number, radiusX: number, radiusY: number, rotation: number, startAngle: number, endAngle: number, counterclockwise?: number): void

Draws an ellipse in the specified area.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X-coordinate of the ellipse center. |
| y | number | Yes | Y-coordinate of the ellipse center. |
| radiusX | number | Yes | Ellipse radius on the x-axis. |
| radiusY | number | Yes | Ellipse radius on the y-axis. |
| rotation | number | Yes | Rotation angle of the ellipse, in radians. |
| startAngle | number | Yes | Angle of the start point for drawing the ellipse, in radians. |
| endAngle | number | Yes | Angle of the end point for drawing the ellipse, in radians. |
| counterclockwise | number | No | Whether to draw the ellipse counterclockwise. The value **0** means clockwise, and **1** means counterclockwise. Other values are treated as the default. The default value is **0**. |

**Example**

```
<!-- xxx.hml -->
<div>
    <canvas ref="canvas" style="width: 500px; height: 450px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var path = ctx.createPath2D();
    path.ellipse(200, 200, 50, 100, Math.PI * 0.25, Math.PI * 0.5, Math.PI, 1);
    ctx.stroke(path);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/cUMnbgZySOGKmKWz19WCCg/en-us_image_0000002800111698.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=2167FA8D0843BE6838AB6D4341F54287834936B08DA2692AEA455C1E92F11F9F)

#### rect

rect(x: number, y: number, width: number, height: number): void

Creates a rectangle on the canvas.

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| x | number | X-coordinate of the upper left corner of the rectangle. |
| y | number | Y-coordinate of the upper left corner of the rectangle. |
| width | number | Width of the rectangle. |
| height | number | Height of the rectangle. |

**Example**

```
<!-- xxx.hml -->
<div>
    <canvas ref="canvas" style="width: 500px; height: 450px; background-color: #ffff00;"></canvas>
</div>
```

```
// xxx.js
export default {
  onShow() {
    const el = this.$refs.canvas;
    const ctx = el.getContext('2d');
    var path = ctx.createPath2D();
    path.rect(20, 20, 100, 100);
    ctx.stroke(path);
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/8qO5QYzwSDem8gkIOmqkRg/en-us_image_0000002828551589.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA93C3E001CEE4F6C840EE074E9B4FBF9DD6EC0B7856F892AEFD3C5F9927DEEE)
