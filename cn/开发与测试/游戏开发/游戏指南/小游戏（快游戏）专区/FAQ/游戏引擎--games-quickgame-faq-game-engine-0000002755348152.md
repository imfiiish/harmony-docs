---
title: "游戏引擎"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-faq-game-engine-0000002755348152
fileName: games-quickgame-faq-game-engine-0000002755348152
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > FAQ"
updated: "2026-10-26 08:58:25"
---
# 游戏引擎

#### Egret引擎

#### 使用Egret引擎开发的华为快游戏在华为加载器中点击图片无反应，如何处理？

**问题定位**

Egret引擎开发的游戏默认采用 showAll 模式，图片显示时，上下两边会有黑边，点击事件需要加上上下黑边的高度才能被触发。

**解决方案**

建议把 showAll 模式修改为 fixedWidth模式，去掉图片上下黑白，就可以解决问题。

#### Egret引擎的快游戏如何设置屏幕的缩放模式？

Egret 目前支持的模式有：showAll, noScale, noBorder, exactFit, fixedWidth, fixedHeight, fixedNarrow, fixedWide。

以设置fixedWidth为例，有两种设置方式：

- 在index.html文件中设置 data-scale-mode="fixedWidth"
- 在需要设置缩放模式页面代码中设置 this.stage.scaleMode=egret.StageScaleMode.fixedWidth;

#### Egret引擎的快游戏如何开启WebGL渲染？

Egret引擎默认的渲染模式是canvas，从 Egret Engine 2D 3.0.6 开始可以自由开启 WebGL 渲染模式，设置方式如下：

在项目根目录找到index.html，将renderMode设置为webgl。

```
egret.runEgret({renderMode:"webgl"});
```

如果不指定任何参数，则使用canvas渲染。

#### Egret引擎的快游戏如何使用遮罩显示对象？

从Egret 2.5 版本开始提供了不规则遮罩的功能，可以通过将一个显示对象用作遮罩来创建一个孔洞，透过该孔洞使另一个显示对象的内容可见。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/svRmFISlSN6C8BwNy-uguw/zh-cn_image_0000002757795992.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=A65A3117865F27B5C7C8CE0274EC081902FFB6F3140CC9A5A263BB5BBBF54D16)

示例图中100*100的红色正方形和半径为25像素的蓝色圆，红色正方形被蓝色圆遮罩，由于被遮罩的对象显示在用作遮罩对象的全部不透明区域之内，所以显示的正方形部分只是由圆完整部分覆盖的那部分，即遮罩后只有红色圆可见。

详细实现代码如下：

```
//将maskSprite设置为mySprite的遮罩
mySprite.mask = maskSprite;
//画一个红色的正方形
 var square:egret.Shape = new egret.Shape();
 square.graphics.beginFill(0xff0000);
 square.graphics.drawRect(0,0,100,100);
 square.graphics.endFill();
 this.addChild(square);
//画一个蓝色的圆形
var circle:egret.Shape = new egret.Shape();
circle.graphics.beginFill(0x0000ff);
circle.graphics.drawCircle(25,25,25);
circle.graphics.endFill();
this.addChild(circle);
square.mask = circle;
```

用作遮罩的显示对象可设置动画、动态调整大小。

遮罩显示对象不一定要添加到显示列表中。但是，如果希望在缩放舞台时也缩放遮罩对象，或者希望支持用户与遮罩对象的交互（如调整大小），则必须将遮罩对象添加到显示列表中。

#### Egret一键发布华为快游戏时如何调整游戏的横竖屏设置？

在Egret项目的index.html里，把data-orientation改成landscape是横屏，默认是portrait竖屏。

#### Egret快游戏如何实现加载文本和二进制文件？

Egret 加载资源主要使用 egret.HttpRequest 类。该类封装了XMLHttpRequest（XHR）对象，用于与服务器交互。通过 XMLHttpRequest 可以在不刷新页面的情况下请求特定的URL，获取数据。

HttpRequest对象最核心的方法就是 open() 和 send() 。 open() 方法接收该请求所要访问的URL。作为可选项还可以传入加载方式，这个参数通常用 HttpMethod 取常量，默认是最常用的 GET 方式。

在加载完成时，通过 HttpRequest 对象的 response 属性来获取返回的数据。

加载静态文件，分为两种类型：文本和二进制数据。加载静态文件的特点是可以进行进度跟踪。

- 加载文本
  加载文本数据的方法如下：
  ```
  var url = "resource/config/description.json";
  var  request:egret.HttpRequest = new egret.HttpRequest();
  var respHandler = function( evt:egret.Event ):void{
     switch ( evt.type ){
         case egret.Event.COMPLETE:
             var request:egret.HttpRequest = evt.currentTarget;
             console.log( "respHandler:n", request.response );
             break;
         case egret.IOErrorEvent.IO_ERROR:
             console.log( "respHandler io error" );
             break;
     }
  }
  var progressHandler = function( evt:egret.ProgressEvent ):void{
     console.log( "progress:", evt.bytesLoaded, evt.bytesTotal );
  }
  request.once( egret.Event.COMPLETE, respHandler, null);
  request.once( egret.IOErrorEvent.IO_ERROR, respHandler, null);
  request.once( egret.ProgressEvent.PROGRESS, progressHandler, null);
  request.open( url, egret.HttpMethod.GET ); 
  request.send( );
  ```
  HttpRequest 默认的加载类型是 TEXT ，因此不需要专门设定。
  需要侦听的主要事件是 COMPLETE ，从COMPLETE事件中获取数据。
  要考虑意外的情况，在 IO_ERROR 事件中处理数据加载异常的情况。
  加载进度事件是 ProgressEvent.PROGRESS，在加载内容较大的资源时比较有用。
- 加载二进制
  加载二进制数据的方法如下：
  ```
  var url = "resource/assets/egret_icon.png";
  var  request:egret.HttpRequest = new egret.HttpRequest();
  request.responseType = egret.HttpResponseType.ARRAY_BUFFER;
  var respHandler = function( evt:egret.Event ):void {
     switch ( evt.type ){
         case egret.Event.COMPLETE:
             var request:egret.HttpRequest = evt.currentTarget;
             var ab:ArrayBuffer = request.response;
             console.log( "respHandler:n", ab.byteLength );
             break;
         case egret.IOErrorEvent.IO_ERROR:
             console.log( "respHandler io error" );
             break;
     }
  }
  request.once( egret.Event.COMPLETE, respHandler, null);
  request.once( egret.IOErrorEvent.IO_ERROR, respHandler, null);
  request.open( url, egret.HttpMethod.GET );
  request.send( );
  ```
  加载二进制数据，先设置 HttpRequest 的加载类型为 ARRAY_BUFFER。
  数据加载完成后可从 response 属性获取 ArrayBuffer 对象，即可进行进一步读取操作。

#### Egret快游戏如何实现矩形碰撞检测和像素碰撞检测？

碰撞检测是判断显示对象是否与一点相交，以下是两种碰撞检测的方式：

- 矩形碰撞检测：判断显示对象的包围盒是否与一点相交。
- 像素碰撞检测：判断显示对象的图案（非透明区域）是否与一点相交。

Egret 提供 hitTestPoint() 方法进行碰撞检测。

- 矩形碰撞检测的用法为：
  ```
  var isHit:boolean = shp.hitTestPoint( x: number, y:number );
  ```
- 像素碰撞检查的用法为：
  ```
  var isHit:boolean = shp.hitTestPoint( x: number, y:number, true:boolean );
  ```

shp 是待检测的显示对象，(x, y)是待检测的点的位置，相比于矩形碰撞检测，像素碰撞检测增加了第三个参数 true ，表示使用像素碰撞检测。

示例代码如下：

```
class HitTest extends egret.DisplayObjectContainer
{
   public constructor()
   {
       super();
       this.addEventListener(egret.Event.ADDED_TO_STAGE,this.onAddToStage,this);
   }
   private onAddToStage(event:egret.Event)
   {
       this.drawText();
       var shp:egret.Shape = new egret.Shape();
       //定义显示对象的图案
       shp.graphics.beginFill( 0xff0000 );
       shp.graphics.drawCircle( 0, 0, 20);
       shp.graphics.endFill();
       //定义显示对象的包围盒
       shp.width = 100;
       shp.height = 100;
       this.addChild( shp );
       //矩形碰撞检测和像素碰撞检测实现，二者取一
       //矩形碰撞检测
       var isHit:boolean = shp.hitTestPoint( 25, 25 );
       //像素碰撞检测
       //var isHit:boolean = shp.hitTestPoint( 25, 25, true );
       this.infoText.text = "isHit: " + isHit;
   }
   private infoText:egret.TextField;
   private drawText()
   {
       this.infoText = new egret.TextField();
       this.infoText.y = 200;
       this.infoText.text = "isHit: ";
       this.addChild( this.infoText );
   }
}
```

编译调试后，效果如下图：

|  |  |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/TPHSHuHZS2yyjMvE88v4gg/zh-cn_image_0000002787354769.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9891186E392306EE716E1EFB10817200BC0811C0848C01F1F04460130CB09A5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/bWL7I4zJQJe9L1ueFB4FrQ/zh-cn_image_0000002787234971.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A3B41CA9DA13A367FEFCA96838DE74693C3E66A5A2E2EA0B9DFB6B20AE9D05F) |
| 矩形碰撞检测：文本中返回碰撞的结果，显示为 true，表示发生了碰撞。 | 像素碰撞检测：文本中返回碰撞的结果，显示为 false，表示没有发生碰撞。 |

1. 该点并未与红色圆形直接相交，而是与红色圆形的包围盒相交。
2. 大量使用像素碰撞检测，会消耗更多的性能。

#### Laya引擎

#### 如何使用LayaAir IDE实现快游戏的分包与加载？

1. 在LayaAir IDE发布设置处，勾选“设置分包”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/dpv-J7KGTJeoWSlX20Ml7w/zh-cn_image_0000002757636108.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=C68810CC6780E756D41B48DCCB4E0D9F4A8D9DF7F437C7631850CD95962418B7)
2. 点击“分包选项”，在如下页面设置分包名和对应的分包文件夹。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/nypAo1PVQrC6c9g7tsW_HA/zh-cn_image_0000002757795994.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=59E852D606BFEC92A7738E20E856406006DAAEE007A09804FD1665BE6464302B)
3. 在manifest.json文件中，声明subpackages分包字段，格式如下：
  ```
  subpackages:[
    {
      "name":"subpackageName1",//对应分包名
      "resource":"subpackagePath1"//对应分包文件夹
    },
    {
      "name":"subpackageName2", //对应分包名
      "resource":"subpackagePath2"//对应分包文件夹
    }
  ]
  ```
  手动分包时，配置resource最后以“/” 结尾，同时对应分包文件夹下需要有game.js文件。
4. 使用分包，示例代码如下：
  ```
  var task = qg.loadSubpackage({
    subpackage:'subpackageName1', 
    success : function () {
        console.log("loadSubpackage success" );
    }, 
    fail:function(){
        console.log("loadSubpackage fail");
    }, 
    complete:function() {
        console.log("loadSubpackage complete");
    }
  });
  task.onprogress(
      callback(res) {
        console.log("onProgress" + JSON.stringify(res)); 
      }
  );
  ```

#### LayaAir IDE如何清除缓存问题？

1. 在IDE导航的帮助菜单里点击“打开编辑器本地缓存”，如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/SUtJUVEKQIiHqxPQdZ7miQ/zh-cn_image_0000002787354771.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F1FD55825B05D6562761FE59A003D5048CB20CA99D92ACBFA513AACAAD50C3E)
2. 打开缓存资源的目录，如下图所示。如果是布局问题需要清除缓存，则删除layout目录。如果无法确定问题，也可以删除所有目录和文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/44D0zeFzQPKtQ_GH5E0IWg/zh-cn_image_0000002787234973.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=31DA3CF6B13A6B50B6C2A552B81DCFC8DE90F862D390DE71F1324269FC9E5064)

#### 在Laya引擎中，无法移除Dialog遮罩层，如何处理？

可以有两种方式实现：

- 直接使用Laya.Dialog.manager.maskLayer.removeself()进行遮罩层的移除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/Y11W8ZvkRluKA5AHskrMvg/zh-cn_image_0000002757636110.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=96BCC2FD77DD3262638145B59E2B652846CD77D02B5799732A7568520A7E060E)
- 如果自己调用close方法，则需要将close中的第二个showEffect的布尔值设为false，否则将无法进行close()方法中的判断效果，从而造成关闭无效，或第二次启用无效的问题。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/c1u1x_onR8G5VF-darLOww/zh-cn_image_0000002757795996.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1C2FE22980C7D74ED45FCC7FF2065705292A8FDC50C7781DAF2109CC1B11A98)

#### LayaAir开发的快游戏如何生成签名指纹？

1. 访问 Laya官网，获取用于华为快游戏编译的LayaAir IDE。
2. 打开LayaAir IDE，创建项目后，菜单选择“项目 > 发布”。
3. 在发布页面，“发布平台”下拉框选择“华为快游戏”，如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/C5-jeARMQmaONg36QZ_Iag/zh-cn_image_0000002787354773.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE0B780008B1CE3C6A208CB949C46ADC0884F2384C2A82939C40DC298EA86A98)
4. 点击“生成release签名”，所有信息需填写为英文，“国家”需填写所处国家的国家码，比如中国填写CN，美国填写US。填写完成后点击“发布”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/uYKeO-4LRGul7K-rfp5-WA/zh-cn_image_0000002787234975.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=2448011AB0FBF1A589E2E3E53B3EF4DFA656BEF43C4B1526F731783E20166F5A)
5. 点击发布后，LayaAir IDE会生成签名文件，并放置到Laya项目根目录sign/release文件夹中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/bENvfQ1aTZelsAPAQGcMDw/zh-cn_image_0000002757636112.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=77B8B008C46B67FB6A8CCCAE3045C9746535785E9C61436268E986507C9FB863)
6. 返回发布界面，点击“打印签名证书指纹”，可以查看生成的证书指纹，如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/LUmeWNJSQR6oeqO93ET_VQ/zh-cn_image_0000002757795998.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DB3D079723A6DD834BC61028C5E58AE0C8988D656002E4CEDE9F4D57EE55A66)

#### laya游戏打包成华为快游戏无法满屏

**问题现象**

laya游戏打包成华为快游戏后，出现游戏屏幕无法满屏的情况，如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/--_a1yrLQO-UWxPdonDsbA/zh-cn_image_0000002787354775.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B26B1E9DE8F5D70B31D8E5C0492A30C44FF7473A4F4B5E947B34FF6A8513DE4)

**问题定位**

出现此问题一般可能是打包前没有修改屏幕适配的代码，或者采用的适配方式没有根据屏幕灵活修改。

**解决方案**

首先确认当前游戏的屏幕设计模式scaleMode，一般打包前需要针对不同模式做一些全屏适配的操作。当前主流设计模式有exactfit，fixedwidth，fixedheight三种。

- exactfit：强行拉伸全屏模式，该模式下，画布宽高与舞台宽高会等于游戏设计宽高。完全不考虑设计时比例强行缩放至逻辑宽高全屏。该模式简单来说，不需要开发者做额外适配，能保证在任何机型下都可以全屏显示。缺点是当手机物理宽高与设计宽高比例不同时，会拉伸变形。
- fixedwidth：保宽适配模式，适用于竖屏游戏。画布宽和舞台宽会等于设计宽。但画布高和舞台高会按照物理宽与设计宽比例进行缩放改变。由于宽度是完全等比显示的，开发者只需要调整高度，可以通过相对布局的属性（top和bottom），把背景拉到全屏显示。
- fixedheight：保高适配模式，适用于横屏游戏。画布高和舞台高等于设计高。画布宽和舞台宽会按照物理高与设计高的比例进行缩放后改变。由于高度是完全等比显示的，开发者只需要调整宽度，可以通过相对布局的属性（left和right），把背景拉到全屏显示。

针对以上几种scaleMode，打包华为快游戏时，针对不同的laya版本分别有不同的屏幕适配方法。

- laya.1.x
  在huawei-adapter.js中提供了适配方法，开发者只需要引入huawei-adapter.js，然后在游戏入口处code.js文件中Laya.init后面添加屏幕适配代码，重新定义游戏舞台和设计宽高。
  ```
  window.getAdapterInfo = function (config) {
      let scaleX = 1;
      let scaleY = 1;
      let vw = window.innerWidth;
      let vh = window.innerHeight;
      let w = config.width;
      let h = config.height;
      config.scaleMode = config.scaleMode.toLowerCase();
      switch (config.scaleMode) {
          case "exactfit":
              scaleX = vw / w;
              scaleY = vh / h;
              break;
          case "fixedwidth":
              scaleX = scaleY = vw / w;
              break;
      }
      return {
          scaleX: scaleX,
          scaleY: scaleY,
          w: w,
          h: h,
          vw: vw,
          vh: vh,
          rw: w * scaleX,
          rh: h * scaleY
      };
  };
  Laya.init(600, 400, WebGL);// 600 400 需要修改成游戏的设计尺寸
  Laya.stage.scaleMode = "exactfit";//exactfit只是示例值，需要修改为本身游戏中的值
  //屏幕适配
  if(typeof getAdapterInfo !== "undefined"){
     var stage = Laya.stage;
     var info = getAdapterInfo({width:600, height:400, scaleMode:"exactfit"});// 600 400 需要修改成游戏的设计尺寸
     stage.designWidth = info.w;
     stage.designHeight = info.h;
     stage.width = info.rw;
     stage.height = info.rh;
     stage.scale(info.scaleX, info.scaleY);
   }
  //屏幕适配结束
  ```
- laya.2.0~laya2.8.0
  在bundle.js文件中程序入口后面添加屏幕适配代码，示例代码如下：
  ```
  //程序入口
  //根据IDE设置初始化引擎
  if (window["Laya3D"]) Laya3D.init(GameConfig.width, GameConfig.height);
  else Laya.init(GameConfig.width, GameConfig.height, Laya["WebGL"]);
  Laya["Physics"] && Laya["Physics"].enable();
  Laya["DebugPanel"] && Laya["DebugPanel"].enable();
  Laya.stage.scaleMode = GameConfig.scaleMode;
  Laya.stage.screenMode = GameConfig.screenMode;
  Laya.stage.alignV = GameConfig.alignV;
  Laya.stage.alignH = GameConfig.alignH;
  //屏幕适配
  if (typeof getAdapterInfo !== "undefined") {
  var stage = Laya.stage;
  var info = getAdapterInfo({ width: GameConfig.width, height: GameConfig.height, scaleMode: GameConfig.scaleMode });
    //注意：其中 GameConfig.width 和 GameConfig.height 为该demo中设置游戏的宽和高，请根据实际项目填写
  stage.designWidth = info.w;
  stage.designHeight = info.h;
  stage.width = info.rw;
  stage.height = info.rh;
  stage.scale(info.scaleX, info.scaleY);
  }
  //屏幕适配结束
  ```

如果以上方式都无法适配游戏屏幕，在laya2.0以上版本可以通过开启视网膜画布适配方式来调整游戏屏幕适配，示例代码如下：

```
//程序入口
//根据IDE设置初始化引擎
if (window["Laya3D"]) Laya3D.init(GameConfig.width, GameConfig.height);
else Laya.init(GameConfig.width, GameConfig.height, Laya["WebGL"]);
Laya["Physics"] && Laya["Physics"].enable();
Laya["DebugPanel"] && Laya["DebugPanel"].enable();
Laya.stage.scaleMode = GameConfig.scaleMode;
Laya.stage.screenMode = GameConfig.screenMode;
Laya.stage.alignV = GameConfig.alignV;
Laya.stage.alignH = GameConfig.alignH;
//屏幕适配
if(typeof qg !== 'undefined'){ 
    Laya.stage.useRetinalCanvas = true; 
}
//屏幕适配结束
```

适配后，游戏正常全屏的效果如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/0M5-hBa6RL6mQLUWSuwUSQ/zh-cn_image_0000002787234977.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=360F7F0B984B18EC6B5B88975313964EFDC9CCE7B457DCDF0BBF113CB5DD8B88)

#### Cocos引擎

#### Cocos快游戏如何处理全局系统事件？

全局系统事件是指与节点树不相关的各种全局事件，由 cc.systemEvent 来统一派发 ，目前支持了以下事件：

- 键盘事件
- 设备重力传感事件

除此之外，鼠标事件与触摸事件请参见“ [节点系统事件](https://docs.cocos.com/creator/3.8/manual/zh/engine/event/event-node.html)”。

目前已经不建议直接使用 cc.eventManager 来注册任何事件，cc.eventManager 的用法也不保证持续性，有可能随时被修改。

键盘、设备重力传感器此类全局事件是通过函数 cc.systemEvent.on(type, callback, target) 注册的。

可选的 type 类型有:

- cc.SystemEvent.EventType.KEY_DOWN （键盘按下）
- cc.SystemEvent.EventType.KEY_UP （键盘释放）
- cc.SystemEvent.EventType.DEVICEMOTION （设备重力传感）

**实现键盘事件**

事件监听器的类型设置cc.SystemEvent.EventType.KEY_DOWN或者cc.SystemEvent.EventType.KEY_UP。

事件触发后的回调函数：自定义回调函数callback(event)。

回调参数：[KeyCode](https://docs.cocos.com/creator/api/zh/classes/Event.EventKeyboard.html) 和 [Event](https://docs.cocos.com/creator/api/zh/classes/Event.html)。

实现的示例代码如下：

```
cc.Class({
    extends: cc.Component,
    onLoad: function () {
        // add key down and key up event
        cc.systemEvent.on(cc.SystemEvent.EventType.KEY_DOWN, this.onKeyDown, this);
        cc.systemEvent.on(cc.SystemEvent.EventType.KEY_UP, this.onKeyUp, this);
    },
    onDestroy () {
        cc.systemEvent.off(cc.SystemEvent.EventType.KEY_DOWN, this.onKeyDown, this);
        cc.systemEvent.off(cc.SystemEvent.EventType.KEY_UP, this.onKeyUp, this);
    },
    onKeyDown: function (event) {
        switch(event.keyCode) {
            case cc.macro.KEY.a:
                console.log('Press a key');
                break;
        }
    },
    onKeyUp: function (event) {
        switch(event.keyCode) {
            case cc.macro.KEY.a:
                console.log('release a key');
                break;
        }
    }
});
```

**实现设备重力传感事件**

事件监听器的类型设置cc.SystemEvent.EventType.DEVICEMOTION。

事件触发后的回调函数：自定义回调函数callback(event)。

回调参数：[Event](https://docs.cocos.com/creator/api/zh/classes/Event.html)。

实现的示例代码如下：

```
cc.Class({
    extends: cc.Component,
    onLoad () {
        // open Accelerometer
        cc.systemEvent.setAccelerometerEnabled(true);
        cc.systemEvent.on(cc.SystemEvent.EventType.DEVICEMOTION, this.onDeviceMotionEvent, this);
    },
    onDestroy () {
        cc.systemEvent.off(cc.SystemEvent.EventType.DEVICEMOTION, this.onDeviceMotionEvent, this);
    },
    onDeviceMotionEvent (event) {
        cc.log(event.acc.x + "   " + event.acc.y);
    },
});
```

#### Cocos快游戏如何使用计时器 schedule？

Cocos Creator 为组件提供了方便的计时器schedule，这个计时器源自于 Cocos2d-x 中的 cc.Scheduler，Cocos Creator 中适配了基于组件的使用方式。

相比 setTimeout 和 setInterval，schedule更强大灵活，和组件也结合得更好。

下面是组件中所有关于计时器schedule的具体使用方式。

- schedule (函数, interval) ：每隔interval秒启动一次计时器。
  示例代码如下：
  ```
  component.schedule(function() {
  // 这里的 this 指向 component
  this.doSomething();
  }, 5);
  ```
- schedule(函数, interval, repeat, delay)：在delay秒后开始计时，每interval秒执行一次回调，执行 repeat + 1 次。
  示例代码如下：
  ```
  // 以秒为单位的时间间隔
  var interval = 5;
  // 重复次数
  var repeat = 3;
  // 开始延时
  var delay = 10;
  component.schedule(function() {
  // 这里的 this 指向 component
  this.doSomething();
  }, interval, repeat, delay);
  ```
- scheduleOnce(函数, interval)：在interval秒后执行一次回调，然后就停止计时。
  示例代码如下：
  ```
  component.scheduleOnce(function() {
       // 这里的 this 指向 component
       this.doSomething();
   }, 2);
  ```
- unschedule (函数)：取消单个计时器。
  示例代码如下：
  ```
  this.count = 0;
  this.callback = function () {
       if (this.count === 5) {
           //使用回调函数本身，在第6次执行回调时取消这个计时器。
           this.unschedule(this.callback);
       }
       this.doSomething();
       this.count++;
   }
   component.schedule(this.callback, 1);
  ```
- unscheduleAllCallbacks()：取消这个组件的所有计时器。
  示例代码如下：
  ```
  this.unscheduleAllCallbacks();
  ```

组件的计时器调用回调时，会将回调的 this 指定为组件本身，因此回调中可以直接使用 this。

#### Cocos引擎如何加载远程资源

**问题现象**

使用Cocos引擎工具远程加载图片时，以jpg，png等结尾的图片地址均可以正常加载，但是图片地址没有后缀时加载报错，手动加上其他后缀又请求不到图片。

**问题定位**

当前的 Cocos Creator 支持加载远程资源，开发者可以直接使用 cc.assetManager.loadRemote 方法。具体可参见官网中[loadRemote方法](https://docs.cocos.com/creator/api/zh/classes/AssetManager.html#loadremote)的详细介绍。

该接口有三个参数，url是String类型的远程资源的地址，options是可选的对象参数，用于手动指定加载资源的类型，onComplete是加载完成后触发的回调函数。

**解决方案**

加载报错，可能是传参问题，建议使用如下代码加载图片资源：

```
loadPics(){  
    var remoteUrl= "https://sf6-be-pack.pglstatp-toutiao.com/obj/ad.union.api/06d885572f1c64092678bf6cbadb281b"
    cc.assetManager.loadRemote(remoteUrl,{ext:".png"},(err, texture)=>{
        console.log("err"+err);
        var spriteFrame=new cc.SpriteFrame(texture);
        this.sprite_node.getComponent(cc.Sprite).spriteFrame=spriteFrame;
        this.sprite_node.active=true;
    });
},
```
