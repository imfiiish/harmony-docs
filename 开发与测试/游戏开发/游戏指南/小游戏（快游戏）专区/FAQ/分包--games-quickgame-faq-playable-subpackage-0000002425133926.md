---
title: "分包"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-faq-playable-subpackage-0000002425133926
fileName: games-quickgame-faq-playable-subpackage-0000002425133926
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > FAQ"
updated: "2026-10-26 08:58:22"
---
# 分包

#### 快游戏分包加载时，偶现分包加载不成功，如何处理？

如果所有分包加载不成功，请检查分包配置是否正确，详细参见“[分包加载](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-subpackage-0000002317894828)” 。

如果是部分分包加载不成功，请考虑加载性能的问题，建议不要连续加载多个分包，分包加载之间增加延时。

#### 如何使用快游戏开发者工具进行试玩调试？

1. 在电脑上安装最新版本快游戏开发者工具（版本号大于等于15.0.2）。
2. 运行含试玩分包的主包项目，在运行主界面点击右上角四个点，在弹出的下拉框内查看最右边的试玩调试按钮，点击可以进入试玩分包。如果未出现试玩调试按钮，请检查试玩分包配置，当试玩分包配置错误时不会出现该按钮。

#### 如何制作试玩分包？

建议使用游戏引擎发布Web版本，生成只含单个HTML的游戏文件，双击本地浏览器打开验证是否可玩。

#### 试玩分包如何合入主包中？

试玩分包需要合入主包中，每次发布时必须随主包一起发布上架。目前有2种将试玩分包合入主包的方式可供选择。第一种是使用快游戏开发者工具，在项目目录中新建试玩分包目录，将试玩分包HTML拷贝到当前项目目录中的试玩分包目录内，并配置manifest.json中试玩分包的参数，然后构建正式RPK包。第二种是直接在支持配置分包的游戏引擎下配置分包，在构建时可直接导入第一种方式内配置好的manifest.json参数进行构建。

#### 华为快游戏分包报错，提示“run root entry script error”或“can not find root script”

**问题现象**

快游戏调用qg.loadSubpackage接口下载rpk中的分包时报错，提示“run root entry script error”或“can not find root script”。

**问题定位**

1. 看分包路径：分包路径从当前工程根目录开始算起，例如您的分包在根目录下的文件夹A中，则该分包的resource应声明为："resource":"A"。检查分包代码中路径正确。
2. 看分包要求：分包要求对应分包固定加载resource指定目录下的game.js（分包入口文件，必须存在）。检查发现，是game.js有问题导致的上述报错。

**解决方案**

请排查以下几点：

1. 对应分包下的game.js必须存在，并且是可执行的。
2. game.js内容不能为空，否则分包下载时会进入失败回调，提示“run root entry script error”。
3. game.js代码编译不能出错，否则分包下载时会进入失败回调，提示“can not find root script”。

#### 华为快游戏分包无进度条回调

**问题现象**

快游戏调用qg.loadSubpackage接口下载rpk中的分包后，调用onprogress监听下载进度，发现无法打印onprogress回调进度。引擎日志信息如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/7w-taG8NSv-OhqHFvlnQPw/zh-cn_image_0000002757795986.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=C65F2F3A870AF01AD4F65732F7812D165982D8C1E9B2928A9BFAFBC182E85678)

**问题定位**

关于分包无进度条回调，有以下三种情况：

1. 本地rpk未分包。
  如果manifest.json文件中没有声明subpackages字段，说明rpk未分包。则无分包下载过程，无进度条回调。
2. 本地rpk分包，在本地加载器运行。
  本地rpk没有拆包过程，分包代码存在于完整的rpk软件包中，无需进行分包下载，所以无进度条回调。
3. 本地rpk分包，上架后，由华为服务器根据rpk的manifest配置，拆成一个主包和多个分包。
  玩家在快应用中心首次打开的是rpk的主包，进入应用主界面。当进入不同场景时，会触发分包场景，下载当前场景对应的分包代码。
  如果单个分包过小，网络环境良好时下载速度过快，在onProgressUpdate接口未回调成功前就下载完成，则不会触发进度条回调。

**解决方案**

按照[要求](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-subpackage-0000002317894828)分包，上架后由华为服务器进行拆包，且单个分包足够大（建议在1mb以上），则会正常触发进度条回调。引擎日志信息如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/wojj2BcJQPWd8f5gRaVa2g/zh-cn_image_0000002787354763.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=C37D34EEA8ECC13A1FF08C7F19D3BB864B95D49A525BD769052D1CC2396B6BF5)

#### 快游戏中使用分包无法加载资源

**问题现象**

使用egret打包开发的快游戏，不使用华为分包加载时，游戏正常运行；使用分包加载时，游戏无法加载资源。

分包代码如下：

```
console.log("开始加载分包代码");
  var sysInfo = qg.getSystemInfoSync();
  var obj = {};
  if (typeof qg.loadSubpackage == "function") {
    var subTask2 = qg.loadSubpackage({
      // manifest.json中配置的子包包名
      subpackage: "stage2",
      // 子包加载成功回调
      success: function () {
        console.log("加载分包2成功!");
      },
      fail: function () {
        console.log("加载分包2失败"), callback2(false);
      }
    })
    subTask2.onprogress = function callback(res) { 
      console.log("进入onprogress,function",progback);
      if (typeof progback == "function") {
        console.log("onprogress2" + JSON.stringify(res));
        progback(res, 2);
      }
    }
    setTimeout(() => {
      var subTask1 = qg.loadSubpackage({
        // manifest.json中配置的子包包名
        subpackage: "stage1",
        // 子包加载成功回调
        success: function (res) {
          console.log("加载分包1成功!");
        },
        fail: function (res) {
          console.log("加载分包1失败"), callback2(false);
        }
      })
      subTask1.onprogress = function callback(res) {
        if (typeof progback == "function") {
          console.log("onprogress1" + JSON.stringify(res));
          progback(res, 1);
        }
      }
    }, 200);
}
```

下载分包完成后，加载分包内资源代码如下：

```
else if (this.currDate.type == LoadingType.TYPE_6) {//加载皮肤
  let theme = new eui.Theme(this.currDate.url,LoadingManager.$stage);
  theme.addEventListener(eui.UIEvent.COMPLETE,this.__onThemeLoadComplete,this);
}
```

游戏运行现象和日志显示：分包代码下载成功，加载分包内资源没有进入成功回调，无法加载资源。

```
07-06 16:31:08.508 I/jsLog   ( 9097): enter---subpackage
07-06 16:31:08.510 I/jsLog   ( 9097): 5 0 undefined
07-06 16:31:08.558 I/jsLog   ( 9097): _onLoadSubpackageFinished
07-06 16:31:08.558 I/jsLog   ( 9097): 加载分包2成功!
07-06 16:31:08.721 I/jsLog   ( 9097): enter---subpackage
07-06 16:31:08.773 I/jsLog   ( 9097): _onLoadSubpackageFinished
07-06 16:31:08.774 I/jsLog   ( 9097): 加载分包1成功!
07-06 16:31:08.924 I/jsLog   ( 9097): enter---subpackage
07-06 16:31:08.977 I/jsLog   ( 9097): _onLoadSubpackageFinished
07-06 16:31:08.977 I/jsLog   ( 9097): 加载分包3成功!
07-06 16:31:09.124 I/jsLog   ( 9097): enter---subpackage
07-06 16:31:09.175 I/jsLog   ( 9097): _onLoadSubpackageFinished
07-06 16:31:09.175 I/jsLog   ( 9097): 加载分包4成功!
07-06 16:31:09.317 I/jsLog   ( 9097): enter---subpackage
07-06 16:31:09.375 I/jsLog   ( 9097): _onLoadSubpackageFinished
07-06 16:31:09.375 I/jsLog   ( 9097): 加载分包5成功!
07-06 16:31:09.375 I/jsLog   ( 9097): 加载代码完成
07-06 16:31:09.376 I/jsLog   ( 9097): ---------加载皮肤----------------- [object Object]
07-06 16:31:09.380 I/jsLog   ( 9097): ---------加载皮肤currData----------------- resource/default.thm.json
07-06 16:31:09.380 I/jsLog   ( 9097): ---------加载皮肤LoadingManager.$stage----------------- [object Object]
07-06 16:31:09.380 I/jsLog   ( 9097): 6 3 undefined
```

**问题定位**

1. 游戏未使用分包前，能正常运行，说明分包资源本身没有问题，和加载资源代码本身也没有关系。
2. 分析如上日志，分包都正常下载，但是加载资源没有成功，由此我们需要抓取logcat详细日志作进一步分析。
  如下日志显示：分包下载的js代码均不在app的包里，后面又出现“filePath is invalid”，据此猜测系统进程没有读取到这些js代码，初步判断加载失败和引用代码路径有关。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/DpII2gceTPupOAd0_DnOtQ/zh-cn_image_0000002787234965.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=9177AB2F8DD9BB3C60E2DA535039876AD0C965288DED4537E38A175227B4C167)
3. 排查rpk中对分包代码的引用。
  分包体如下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/D-x0gsPYSVaLdVsI6WRuzA/zh-cn_image_0000002757636102.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=04C13B631B2EAA8AE44508E58AB07101947CF2FF57729482B455BEBC8DBC097B)
  分包入口game.js代码如下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/qiuTMg1-SZas22Ln7Kz1yg/zh-cn_image_0000002757795988.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=754C71F193EBD8244A97D944F165C228A16D6C4B0AAD64F7C8F4B21E1A5E789B)
  最终问题定位为game.js中代码引用路径出错。

**解决方案**

game.js在引入分包的其他js文件时，js路径需从当前根目录算起。

例如：项目目录下stage1分包里有game.js和main.js，那么game.js引入main.js时，需写成require('stage1/main.js')。

**总结**

分包问题，我们可以从分包代码qg.loadSubpackage、分包本身资源文件、加载分包代码和其引用代码来分析。结合相应报错日志，从而一步步找到出错点。
