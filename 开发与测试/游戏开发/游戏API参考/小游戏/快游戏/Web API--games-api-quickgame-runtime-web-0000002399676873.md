---
title: "Web API"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-web-0000002399676873
fileName: games-api-quickgame-runtime-web-0000002399676873
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏"
updated: "2026-10-26 08:59:36"
---
# Web API

华为快游戏为基于 JavaScript 虚拟机的脚本运行环境，为了方便适配浏览器平台的游戏在 快游戏平台上运行，提供了一些游戏常用的 Web 标准的 JavaScript API，这类 API 在快游戏上的使用方式和 Web 环境中保持一致。

#### Document

华为快游戏通过Adapter的方式模拟实现了有限 Document API ，以方便 Web 游戏适配。

#### 属性

| 全局文档对象 | 属性名称 | 说明 |
| --- | --- | --- |
| document | readyState | 文档的加载状态。 |
| visibilityState | document的可见性。 |  |
| documentElement | 文档对象(document)的根元素。 |  |
| hidden | 布尔值，表示是(true)否(false)隐藏。 |  |
| location | 一个location对象，文档的url相关的信息。 |  |
| head | 当前文档中的head元素。 |  |
| body | 当前文档中的body元素。 |  |
| scripts | 当前文档中所有script元素的集合。 |  |

#### 方法

| 方法 | 描述 |
| --- | --- |
| [createElementNS(namespaceURI, qualifiedName, options)](#section524502425411) | 创建一个具有指定的命名空间URI和限定名称的元素 |
| [createElement(tagName)](#section149084372564) | 创建一个具有指定类型的元素。 |
| [getElementById(id)](#section102991846135918) | 获取一个匹配特定ID的元素。 |
| [getElementsByTagName(tagName)](#section846818448114) | 获取一个包括所有给定标签名称的元素的HTML集合。 |
| [getElementsByName(tagName)](#section17652104612214) | 根据给定的name获取相对应的列表集合。 |
| [querySelector(query)](#section18880114910311) | 获取文档中与指定选择器或选择器组匹配的第一个html元素。 |
| [querySelectorAll(query)](#section816843014417) | 返回与指定的选择器组匹配的文档中的元素列表。 |
| [createTextNode()](#section660214615614) | 创建一个新的文本节点。 |
| [window[type] createEvent(type)](#section47811047873) | 创建一个指定类型的事件。 |

#### HTMLElement createElementNS(namespaceURI, qualifiedName, options)

- 描述
  创建一个具有指定的命名空间URI和限定名称的元素。
- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | namespaceURI | string | M | 指定与元素相关联的命名空间的URI。 |
  | qualifiedName | string | M | 指定要创建的元素的类型。 |
  | options | object | O | 可选参数（不支持）。 |
- 返回值
  返回新元素。

- 示例代码
  ```
  document.createElementNS("https://www.w3.org/1999/xhtml", "a");
  ```

#### HTMLElement createElement(tagName)

- 描述
  创建一个具有指定类型的元素。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | tagName | string | M | 指定要创建的元素类型。 |
- 返回值
  返回新元素。

- 示例代码
  ```
  this.canvas = document.createElement('canvas');
  ```

#### HTMLElement getElementById(id)

- 描述
  获取一个匹配特定ID的元素。
  快游戏环境默认提供绘制图像的主 Canvas ID 为 'canvas'，可以通过这个对象获取 WebGL 上下文。
  ```
  let canvas = document.getElementById('canvas');
  let ctx = canvas.getContext('webgl');
  ```

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | id | string | M | 所要查找的元素的唯一ID，大小写敏感。 |
- 返回值
  特定ID的元素。
- 示例代码
  ```
  this.canvas = document.getElementById('canvas');
  ```

#### HTMLElement getElementsByTagName(tagName)

- 描述
  获取一个包括所有给定标签名称的元素的HTML集合。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | tagName | string | M | 标签名称。 |
- 返回值
  包括所有给定标签名称的元素的HTML集合。

#### HTMLElement getElementsByName(tagName)

- 描述
  根据给定的name获取相对应的列表集合。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | tagName | string | M | 标签名称。 |
- 返回值
  给定标签名称的对应的列表集合。

#### HTMLElement querySelector(query)

- 描述
  获取文档中与指定选择器或选择器组匹配的第一个html元素。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | query | string | M | 包含一个或多个要匹配的选择器的DOM字符串。 |
- 返回值
  与指定选择器或选择器组匹配的第一个HTML元素。

#### HTMLElement querySelectorAll(query)

- 描述
  返回与指定的选择器组匹配的文档中的元素列表。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | query | string | M | 包含一个或多个要匹配的选择器的DOM字符串。 |
- 返回值
  与指定的选择器组匹配的元素列表。

#### HTMLElement createTextNode()

- 描述
  创建一个新的文本节点。

- 返回值
  新的文本元素。

#### window[type] createEvent(type)

- 描述
  创建一个指定类型的事件。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | type | string | M | 要创建的事件类型。 |
- 返回值
  创建的Event对象。

#### LocalStorage

快游戏实现了标准的 Web Local Storage 功能，详细内容请参见 “[Local Storage API 参考文档](https://developer.mozilla.org/en-US/docs/Web/API/Storage/LocalStorage)”。

#### 限制

1. 数据缓存的总大小限制为10MB。
2. 单次存入缓存中的数据大小限制为1MB。
3. 使用Local Storage前，请确保华为账号已登录成功。

数据缓存并不能写入10个大小为 1MB 的数据，因为数据缓存中数据 key 和表结构也要占用一部分存储空间，所以最多只能写入9个 1MB 大小的数据，写入第10个时会因超出存储大小限制而失败。

#### 方法

| 方法 | 描述 |
| --- | --- |
| [window.localStorage.setItem(keyName, keyValue)](#section18322811284) | 修改应用数据库存储的内容。 |
| [window.localStorage.getItem(keyName)](#section18301823888) | 读取应用数据库存储的内容。 |
| [window.localStorage.removeItem(keyName)](#section438910425816) | 删除应用数据库存储的内容。 |
| [window.localStorage.clear()](#section51501981996) | 清空应用数据库存储的内容。 |

#### window.localStorage.setItem(keyName, keyValue)

- 描述
  修改应用数据库存储的内容。
- 参数说明
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | keyName | string | M | 索引 |
  | keyValue | string | M | 值 |
- 示例代码
  ```
  function populateStorage() {  
        localStorage.setItem('bgcolor', 'red');
        localStorage.setItem('font', 'Helvetica');  
        localStorage.setItem('image', 'myCat.png');
  }
  ```

#### window.localStorage.getItem(keyName)

- 描述
  读取应用数据库存储的内容。
- 参数说明
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | keyName | string | M | 索引 |
- 示例代码
  ```
  function setStyles() {  
         const currentColor = localStorage.getItem('bgcolor');  
         const currentFont = localStorage.getItem('font');  
         const currentImage = localStorage.getItem('image');   
         document.getElementById('bgcolor').value = currentColor;  
         document.getElementById('font').value = currentFont;  
         document.getElementById('image').value = currentImage;   
         htmlElem.style.backgroundColor = `#${currentColor}`;  
         pElem.style.fontFamily = currentFont;  imgElem.setAttribute('src', currentImage);
  }
  ```

#### window.localStorage.removeItem(keyName)

- 描述
  删除应用数据库存储的内容。
- 参数说明
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | keyName | string | M | 索引 |
- 示例代码
  ```
  function populateStorage() {  
        localStorage.setItem('bgcolor', 'red');  
        localStorage.setItem('font', 'Helvetica');  
        localStorage.setItem('image', 'myCat.png');   
        localStorage.removeItem('image');
  }
  ```

#### window.localStorage.clear()

- 描述
  清空应用数据库存储的内容。
- 示例代码
  ```
  function populateStorage() {  
        localStorage.setItem('bgcolor', 'red');  
        localStorage.setItem('font', 'Helvetica');  
        localStorage.setItem('image', 'myCat.png');   
        localStorage.clear();
  }
  ```

#### Canvas 2D

快游戏实现的 Canvas 2D API 非常有限，目的只是为了支持离屏渲染文字和线段。如需使用首先需要创建离屏 Canvas 对象(let canvas = document.createElement('canvas');）,然后需要指定宽和高，以分配绘图 buffer，通过“canvas.width = 100; canvas.height = 100;”来设置宽和高。

#### 属性

| 属性名称 | 描述 |
| --- | --- |
| width | 用于设置 canvas 宽，即绘图 buffer 宽。 |
| height | 用于设置 canvas 高，即绘图 buffer 高。 |
| lineWidth | 线段宽度。当获取属性值时，它可以返回当前的值（默认值是1.0 ）。当给属性赋值时，0、 负数、 Infinity 和 NaN 都会被忽略；除此之外，都会被赋予一个新值。 |
| font | 配置范例:"oblique small-caps 18px Arial" 字体样式。绘制文字时，当前字体样式的属性。默认字体是 Arial，字体大小 30。 font-weight属性不支持数值设置(1 ~ 1000)。line-height：属性不支持。 canvas支持的绘制字体都是单行绘制，设置行高对字体的显示没有影响，无需支持。 |
| textAlign | 水平对齐，有效值： left：文本左对齐right: 文本右对齐center：文本水平居中 |
| textBaseline | 垂直对齐，有效值： top：文本上对齐bottom：文本水平居中middle：文本垂直居中 |
| fillStyle | 填充颜色，调用 API fillText 绘制字体时，使用此颜色填充字体（实心）。 |
| strokeStyle | 画笔颜色，调用 API strokeText 绘制字体时，使用此颜色绘制字体边框（空心） |

#### 方法

| 方法 | 描述 |
| --- | --- |
| [void beginPath()](#section2663628151813) | 清空子路径列表开始一个新路径。 |
| [void moveTo(x, y)](#section138863270212) | 移动子路径的起始点。 |
| [void closePath()](#section12462125192212) | 从当前点返回到当前子路径起始点。 |
| [void quadraticCurveTo(cpx, cpy, x, y)](#section95506319235) | 创建二次贝塞尔曲线。 |
| [void stroke()](#section425082272418) | 绘制当前路径。 |
| [void fill()](#section16131143952411) | 填充当前的绘图(路径)。 |
| [void rect(x, y, width, height)](#section106949211253) | 创建矩形。 |
| [void clearRect(x, y, width, height)](#section17612104112613) | 清空矩形区域，设置指定矩形区域内（ 以点 (x, y) 为起点，范围是(width, height) ）所有像素变成透明，并擦除之前绘制的所有内容。 |
| [void fillRect(x, y, width, height)](#section6848122142710) | 绘制填充矩形，默认的填充颜色是黑色。 |
| [TextMetrics measureText(text)](#section1525273710284) | 测量文本的尺寸，返回文本的尺寸信息。 |
| [void strokeText(text, x, y [, maxWidth])](#section5792454103014) | 在指定位置绘制文本。 |
| [void fillText(text, x, y [, maxWidth])](#section20747451163217) | 填充文本，绘制的字体为实心字体。 |
| [void scale(scalewidth, scaleheight)](#section20913710338) | 缩放当前绘图至更大或更小。 |
| [void rotate(angle)](#section7668729356) | 旋转当前的绘图。 |
| [void translate(x, y)](#section12511856193515) | 重新映射画布上的 (0,0) 位置。 |
| [void transform(a, b, c, d, e, f)](#section11138549362) | 替换当前的变换矩阵。 |
| [void resetTransform()](#section537511173814) | 把当前的变换矩阵重置为单位矩阵。 |
| [void save()](#section79452553817) | 将当前环境状态保存到堆栈。 |
| [void restore()](#section152311650183817) | 弹出堆栈栈顶的环境状态，将上下文恢复到该状态。 |
| [ImageData createImageData(width, height)](#section367951612398) | 快游戏实现了标准的 Web API createImageData 功能，详细内容请参见 “[createImageData API 参考文档](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createImageData)”。 |
| [ImageData createImageData(imagedata)](#section367951612398) | 快游戏实现了标准的 Web API createImageData 功能，详细内容请参见 “[createImageData API 参考文档](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createImageData)”。 |
| [ImageData getImageData(x,y,width,height)](#section181121050194018) | 快游戏实现了标准的 Web API getImageData 功能，详细内容请参见 “[getImageData API 参考文档](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/getImageData)”。 |
| [void putImageData(imagedata, dx, dy)](#section582233924117) | 快游戏实现了标准的 Web API putImageData 功能，详细内容请参见 “[putImageData API 参考文档](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/putImageData)”。 |
| [void putImageData(imagedata, dx, dy, dirtyX, dirtyY, dirtyWidth, dirtyHeight)](#section582233924117) | 快游戏实现了标准的 Web API putImageData 功能，详细内容请参见 “[putImageData API 参考文档](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/putImageData)”。 |

#### void beginPath()

- 描述
  清空子路径列表开始一个新路径。

- 示例代码
  ```
  let canvas = document.createElement('canvas');
  //设置画布宽和高为100
  canvas.width = 100;
  canvas.height = 100;
  let ctx = canvas.getContext('2d');
  ctx.strokeStyle = "rgb(255,0,0)";
  //在画布填充颜色
  ctx.lineWidth = canvas.height;
  ctx.beginPath();
  ctx.moveTo(0, 0);
  ctx.lineTo(canvas.width, 0);
  ctx.lineTo(canvas.width, canvas.height);
  ctx.lineTo(0, canvas.height);
  ctx.stroke();
  ```

#### void moveTo(x, y)

- 描述
  移动子路径的起始点。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | x | number | M | 点的x轴坐标。 |
  | y | number | M | 点的y轴坐标。 |

#### void closePath()

- 描述
  从当前点返回到当前子路径起始点。

#### void quadraticCurveTo(cpx, cpy, x, y)

- 描述
  创建二次贝塞尔曲线。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | cpx | number | M | 贝塞尔控制点的x轴坐标。 |
  | cpy | number | M | 贝塞尔控制点的y轴坐标。 |
  | x | number | M | 结束点的x轴坐标。 |
  | y | number | M | 结束点的y轴坐标。 |

#### void stroke()

- 描述
  绘制当前路径。

#### void fill()

- 描述
  填充当前的绘图(路径)。

#### void rect(x, y, width, height)

**描述**

创建矩形。

| 类型 | 名称 | 说明 |
| --- | --- | --- |
| 参数 | x | 矩形起点的 x 轴坐标。 |
| y | 矩形起点的 y 轴坐标。 |  |
| width | 矩形的宽度。 |  |
| height | 矩形的高度。 |  |

#### void clearRect(x, y, width, height)

- 描述
  清空矩形区域，设置指定矩形区域内（ 以点 (x, y) 为起点，范围是(width, height) ）所有像素变成透明，并擦除之前绘制的所有内容。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | x | number | M | 矩形起点的x轴坐标。 |
  | y | number | M | 矩形起点的y轴坐标。 |
  | width | number | M | 矩形的宽度。 |
  | height | number | M | 矩形的高度。 |

- 示例代码
  ```
  let canvas = this.canvas;
  let ctx = canvas.getContext('2d');
  ctx.clearRect(canvas.width / 2 - 75, canvas.height / 2 - 50, 150, 100);
  ctx.stroke();
  ```

#### void fillRect(x, y, width, height)

- 描述
  绘制填充矩形，默认的填充颜色是黑色。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | x | number | M | 矩形起点的x轴坐标。 |
  | y | number | M | 矩形起点的y轴坐标。 |
  | width | number | M | 矩形的宽度。 |
  | height | number | M | 矩形的高度。 |

- 示例代码
  ```
  var ctx = canvas2d.getContext("2d");
  ctx.fillStyle ="rgba(255,255,255,0.5)";
  ctx.fillRect(0, 0, 256, 1);
  ```

#### TextMetrics measureText(text)

- 描述
  测量文本的尺寸，返回文本的尺寸信息。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | text | string | M | 需要测量的文本。 |
- 返回值
  TextMetrics对象（目前只计算了字体的宽度）。

#### void strokeText(text, x, y [, maxWidth])

- 描述
  在指定位置绘制文本。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | text |  | M | 使用当前的font，textAlign和textBaseline对文本进行渲染。 |
  | x | number | M | 文本起点的x轴坐标。 |
  | y | number | M | 文本起点的y轴坐标。 |
  | maxWidth | number | O | 绘制的最大宽度。如果指定了值，并且经过计算字符串的值比最大宽度还要宽，字体为了适应会水平缩放或者使用小号的字体。 |

#### void fillText(text, x, y [, maxWidth])

- 描述
  填充文本，绘制的字体为实心字体。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | text |  | M | 使用当前的font，textAlign和textBaseline对文本进行渲染。 |
  | x | number | M | 文本起点的x轴坐标。 |
  | y | number | M | 文本起点的y轴坐标。 |
  | maxWidth | number | O | 绘制的最大宽度。如果指定了值，并且经过计算字符串的值比最大宽度还要宽，字体为了适应会水平缩放或者使用小号的字体。 |

#### void scale(scalewidth, scaleheight)

- 描述
  缩放当前绘图至更大或更小。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | scalewidth | number | M | 缩放当前绘图的宽度（1=100%，0.5=50%，2=200%，依次类推）。 |
  | scaleheight | number | M | 缩放当前绘图的高度（1=100%，0.5=50%，2=200%，依次类推）。 |

#### void rotate(angle)

- 描述
  旋转当前的绘图。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | angle | number | M | 旋转角度，以弧度计。如需将角度转换为弧度，请使用degrees * Math.PI/180公式进行计算。 |

#### void translate(x, y)

- 描述
  重新映射画布上的 (0,0) 位置。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | x | number | M | 添加到水平坐标（x）上的值。 |
  | y | number | M | 添加到垂直坐标（y）上的值。 |

#### void transform(a, b, c, d, e, f)

- 描述
  替换当前的变换矩阵。

- 参数
  | 参数 | 类型 | 必选(M)/可选(O) | 说明 |
  | --- | --- | --- | --- |
  | a | number | M | 水平缩放绘图。 |
  | b | number | M | 水平倾斜绘图。 |
  | c | number | M | 垂直倾斜绘图。 |
  | d | number | M | 垂直缩放绘图。 |
  | e | number | M | 水平移动绘图。 |
  | f | number | M | 垂直移动绘图。 |

#### void resetTransform()

- 描述
  把当前的变换矩阵重置为单位矩阵。

#### void save()

- 描述
  将当前环境状态保存到堆栈。

#### void restore()

- 描述
  弹出堆栈栈顶的环境状态，将上下文恢复到该状态。

#### ImageData createImageData(width, height) 和 ImageData createImageData(imagedata)

- 描述
  快游戏实现了标准的 Web API createImageData 功能，详细内容请参见 “[createImageData API 参考文档](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createImageData)”。

- 示例代码
  ```
  let imageData = this._context.createImageData(canvas.width, canvas.height / 2);
  for (let i = 0; i < canvas.width; i += 1) {
      for (let j = 0; j < canvas.height / 2; j += 1) {
          let index = (j * canvas.width + i) * 4;
          imageData.data[index + 0] = i % 255;
          imageData.data[index + 1] = (i + j) % 255;
          imageData.data[index + 2] = j % 255;
          imageData.data[index + 3] = 255;
      }
  }
  ```

#### ImageData getImageData(x,y,width,height)

- 描述
  快游戏实现了标准的 Web API getImageData 功能，详细内容请参见 “[getImageData API 参考文档](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/getImageData)”。

#### void putImageData(imagedata, dx, dy) 和 void putImageData(imagedata, dx, dy, dirtyX, dirtyY, dirtyWidth, dirtyHeight)

- 描述
  快游戏实现了标准的 Web API putImageData 功能，详细内容请参见 “[putImageData API 参考文档](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/putImageData)”。

#### 触摸事件

快游戏实现了标准的 Web API Touch 功能，详细内容请参见 “[触摸事件 API 参考文档](https://developer.mozilla.org/en-US/docs/Web/API/Touch)”。

**Touch事件不支持的属性**

- screenX
- screenY

全屏游戏时, screenX 和 screenY 的值等于 clientX 和 clientY。
