---
title: "其他开发问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-faq-others-0000002425293774
fileName: games-quickgame-faq-others-0000002425293774
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > FAQ"
updated: "2026-10-26 08:58:26"
---
# 其他开发问题

#### 快游戏保存快捷方式到桌面，图标显示为快应用默认图标，而非快游戏自身图标，如何处理？

检查manifest里的icon参数路径和文件名是否为快游戏图标的信息。

#### 快游戏支持云调试&云测试吗？

支持。详细内容参见“[云调试开发文档](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-clouddebug-introduction-0000001057034023)”和“[云测试开发文档](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agc-cloudtest-introduction-0000001083002880)”。

#### 快游戏require引入js时，报module is not defined？

快游戏引擎是使用的V8 JavaScript虚拟机的标准，不支持Node.js中的module.export标准。

#### 快游戏支持游戏引擎图片资源的哪些格式？

目前仅支持etc1，s3tc，pvrtc。

#### 快游戏如何适配刘海屏？

游戏画面需要正常填充刘海屏区域，但刘海屏区域不要放按键或者文字，避免用户无法点击、阅读。

#### 如何在外部应用中引导玩家进入华为快游戏？

可以通过deeplink方式拉起华为快游戏。

#### 调用deeplink引导到快游戏，如果快游戏下架了，deeplink链接还可以打开游戏吗？

不可以，会出现应用不在服务区或者已下架之类的提示。

#### 快游戏有提供屏幕横竖屏切换的API吗？

暂时没有，当前只能通过在manifest文件中预设orientation属性控制，支持三种属性：

- portrait：竖屏
- landscape：横屏
- auto(1070+)：随系统横竖屏设置（受系统自动旋转开关的控制）

#### 华为快游戏无法调起键盘，定位是input标签的blur()方法报错了，报错提示“E/jswrapper: ERROR: Uncaught TypeError: this._inputElement.blur is not a function”，如何处理？

要使用原生的键盘接口，需要适配华为的键盘接口即[qg.showKeyboard](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-keyboard-0000002366156876#section816150185312)。

#### 快游戏引入第三方库例如protobuf时，在require库时报gameThirdScriptError错误，如何处理？

**问题定位**

出现此错误，可能包含Function("return this")();这类代码，游戏引擎为了安全性默认禁用此类代码。

**解决方案**

建议修改js代码。除了protobuf，如下三方库也存在类似代码，如果引入需要一起修改。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/Nve0vOsSRKa0p_RLYZkL1A/zh-cn_image_0000002757636268.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=90559DC836F26D7C826AAE8965AE8C9EB1D381A1022CE7DD998682811F1AC4DF)

#### 快游戏加载资源场景，运行时卡屏报错

**问题现象**

快游戏加载资源场景，运行时出现如下错误信息：

initWithImageFile:/storage/emulated/0/Android/data/com.huawei.fastapp.dev/files/fastappEngine/games/xxx.jpg failed!

**问题定位**

报错是由于手机目录 /Android/data/com.huawei.fastapp.dev/files/fastappEngine/games 下不存在该图片，而此手机目录 /Android/data/com.huawei.fastapp.dev/files/fastappEngine 中以游戏包名命名的文件夹下出现该图片资源，将该图片放到games下对应文件夹内，游戏运行正常。

这是因为在账号登录前，游戏预加载了下一个场景的资源，资源存放在目录 /Android/data/com.huawei.fastapp.dev/files/fastappEngine/“游戏包名” 下；登录之后，资源会存在 /Android/data/com.huawei.fastapp.dev/files/fastappEngine/games 下。

**解决方案**

游戏打包时，首屏资源要打在rpk包里，不要预加载下一个场景资源，也不要加载远程资源，账号登录后再加载。

**总结**

该案例对临时缓存数据也适用。

手机目录Android/data/com.huawei.fastapp.dev/cache/fastappEngine下存放游戏临时缓存数据。

华为账号登录也会在临时数据中做数据隔离处理，具体存放位置是在fastappEngine下，如果文件夹是以“包名”命名的文件夹则是登录前的数据，如果是games文件夹则是登录后的数据，相互之间不能访问。

#### 如何实现快游戏强制更新

快游戏从打开到更新的流程如下：

1. 拉起游戏进程。
  用户从华为手机应用市场或者桌面图标等入口启动快游戏时，会启动进程。
2. 检测是否存在新版本。
  每次打开任何一个快应用，快应用中心都会查询该应用是否为首次打开，非首次打开的应用需要检查是否存在新版本。
  如果返回应用的最新版本信息，则立即标记该应用为优先更新。
3. 弹出版本更新提示框。
  1. 快游戏运行过程中，当收到步骤2的更新信息后，会直接弹出版本更新提示框。
  2. 点击进入新版本按钮，会结束当前游戏进程，重启游戏。
  3. 在重启进程中打开该游戏，这样就确保再次打开时，强制进入最新版本。
  如下是在拉起快游戏，进入游戏的过程中出现的版本更新提示框，玩家必须选择新版本才可以进入游戏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/-PRGNAsIRhKU7cv1qt_eUA/zh-cn_image_0000002757796156.png?HW-CC-KV=V1&HW-CC-Date=20261205T121339Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C07DFCD44A32A50F2ACF3DF113915C631C9B9867E02DA3A210CCFAC23D5B95D)

- 游戏是在运行的时候，强制弹出版本更新提示框，弹框返回速度取决于更新接口查询返回结果的快慢。
- 需要检查游戏新版本是否正式上架华为应用市场，特别是设置了定时上架的情况。如果审核通过时间早于定时时间，会按照定时时间来上架。
