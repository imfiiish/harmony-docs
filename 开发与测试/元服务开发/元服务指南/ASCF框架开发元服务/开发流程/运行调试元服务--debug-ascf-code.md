---
title: "运行调试元服务"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/debug-ascf-code
fileName: debug-ascf-code
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 开发流程"
updated: "2026-11-27 07:14:39"
---
# 运行调试元服务

完成元服务开发后，开发者可以根据需要，选择使用以下其中一种方式运行元服务。

#### 使用本地真机运行元服务

在Phone和Tablet中运行HarmonyOS元服务的操作方法一致，可以采用USB连接方式或者无线调试的连接方式。

具体操作可参考[DevEco Studio操作指导-使用本地真机运行应用/元服务](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-run-device)。

#### 使用模拟器运行元服务

DevEco Studio提供了模拟器（Emulator），模拟器模拟了真实设备的基本功能，开发者可以更灵活、更高效地进行元服务开发和调试，提升开发体验与效率。

- 需使用5.1.1 Beta以上版本的DevEco Studio（下载地址）。
- 与真机相比，模拟器当前仅支持部分能力，具体可查阅模拟器与真机的差异。
- 如果运行报错，开发者可参考模拟器运行问题处理。

具体操作可参考[DevEco Studio操作指导-使用模拟器运行应用/元服务](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-run-emulator)。

#### 使用热重载功能进行调试

热重载是一种可以实时生效代码的功能。在DevEco Studio中启用热重载功能后，开发者对页面的 css/hxml/js/json 文件进行修改时，调试设备将自动应用更新内容，无需额外操作。大幅减少了重新编译和运行的时间，极大提升开发效率。

开发者也可以通过ASCF命令行工具直接启用热重载功能，详细信息请参阅[开启热重载](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/run-ascf-cli#开启热重载)。

#### 运行环境要求

使用热重载功能需满足以下条件：

- ASCF 运行时版本 ≥ 1.0.10
- ASCF ToolKit版本 ≥ 1.0.5
- ASCF Plugin版本 ≥ 1.0.4.303

#### 开启热重载

1. 连接设备，在DevEco Studio中选择元服务运行的设备。
2. 在“选择运行/调试配置”菜单中选择带 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/HMMa6Y6bSW2YhcVnjiA58w/zh-cn_image_0000002797159540.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9383D5870819122E22D64D8F442F0D48442C8AC2848E00D9169704AE07D74C8) 标志的entry，进入热重载模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/HtT8buWvQ4GZSCuPBgTK8A/zh-cn_image_0000002796999600.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=737D2C91502B5488909DBF5C2232B1B8EB2A57292F7D4B0BD3A7033285B4FB8F)
3. 点击运行热重载按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/Vq2DOVysQXSl6DSn6sXKyg/zh-cn_image_0000002825599507.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D6836C785E6CE45DA87BAD9EED099E64508F5A6ED1EE7D3F3F1C3DAC2036A86)，开启热重载功能。待热重载启动完成。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/jQejXhNaQSG5OVXGWpXf0A/zh-cn_image_0000002825519541.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=58F22F74D8887A750BA4C6A60E1223B654ADE15C5DC20D63CD41FDDE9C42BAC3)
4. 此时修改并保存css/hxml/js/json文件，可在设备中实时查看修改效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/O_Nu5dGaSCegdBE1IlfLhg/zh-cn_image_0000002797159542.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=07708D695C401C386E2BD03F8B89230D0E23419705FF3B524F771EAB87E9A0BF)
5. 点击停止按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/ggu2iZ37R9q1XaZDF1J5MQ/zh-cn_image_0000002796999602.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=334FE86377C76E5196B6382A33B502101AA907928AE5AF5B14EDC587AE6F2608)，停止热重载功能。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/tGBhtRJeQs6ObseBMl09Hw/zh-cn_image_0000002825599509.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B38AAB1E8B24698C72928D6ADC72149001C01E2A9953B15B95EC12BD55CD98F)

#### 调试运行ASCF源代码

ASCF框架运行时分为视图层（Webview），逻辑层（V8引擎），均支持本地调试。

#### 使用ASCF调试器

**版本限制：ASCF Plugin版本 ≥ 1.0.4.304**

DevEco Studio 6.0以下的版本，将在浏览器中打开调试页面。

1. 通过“视图-> 工具窗口-> ASCF 调试器”打开调试页面，也可以直接点击左下方工具窗口栏的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/ocQ37s1EREOwe7amk7Xo9w/zh-cn_image_0000002825519543.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB1E53D91F7B4033066042E176AAB0DD7B99B072888158AD141BDA0EE1B77126)（New UI）打开。对于DevEco Studio版本在6.0.0以下的用户，可以在下方工具窗口栏的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/CQABwWYUTBuzT-obWS5MHQ/zh-cn_image_0000002797159544.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=B467BC98B95B5B9C2B759AEF7DE3F51B22D5310CDB87E00620FB72FA804B9BF1)打开调试页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/nPD-LakYQveMhX5LB8HCWw/zh-cn_image_0000002796999604.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=889E877CBACCE74D40326A953E35870D8FAAB0F0BF19A5262B22B45A42C23FD6)
2. 在DevEco Studio运行元服务，详细参考：[使用本地真机运行元服务](#使用本地真机运行元服务)。
3. 调试分为：视图层（Webview）和逻辑层（V8引擎），详细参考：[调试运行ASCF源代码](#调试运行ascf源代码)。
  点击ASCF 调试器的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/FMePhAXGR0i0lt_l7k2JQw/zh-cn_image_0000002825599511.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=81802C4687816DE407772D902B5A732BDADE8F67337D36E51BFABF0EFFA30968)按钮，逻辑层（V8引擎）调试会在DevEco Studio中自动拉起，如下图所示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/6JJg_9aNRZexFAohAJOZGA/zh-cn_image_0000002825519545.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=61159DB5250B6BE506D4DE4F4C5099BB3B4BE1C6AD15987384AE31231DEDB92F)
  在浏览器中打开“chrome://inspect/#devices“，即可调试视图层（Webview）。
4. 点击ASCF 调试器的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/R9qSYZuwTOSc1aaRXMTthg/zh-cn_image_0000002797159546.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=F88FCE3A5BCD716A3B422081B07C95A1590E7660101FE18FA7183F5BE49EB6B4)按钮，可以停止调试。

#### 使用命令打开调试页面

调试ASCF项目模式下，在ASCF项目根目录下使用以下命令开启调试功能。

开启Webview调试和V8引擎调试：

```
ascf debugger start
```

执行命令成功后，根据日志提示，[在chrome浏览器上打开调试工具页面](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/web-debugging-with-devtools#在chrome浏览器上打开调试工具页面)。

浏览器直接打开V8引擎调试页面：

```
ascf debugger start -o
```

关闭Webview调试和V8引擎调试：

```
ascf debugger stop
```

单独开启Webview调试：

```
ascf debugger start-view
```

单独关闭Webview调试：

```
ascf debugger stop-view
```

单独开启V8引擎调试：

```
ascf debugger start-service
```

单独关闭V8引擎调试：

```
ascf debugger stop-service
```

查看当前调试开启状态：

```
ascf debugger status
```

#### 打开chrome调试页面

1. 当连接HarmonyOS 5.0及以上设备，ascf debugger start -ct hdc时，在电脑端Chrome浏览器地址栏中输入调试工具地址 chrome://inspect/#devices 并打开该页面。
  当连接HarmonyOS 4及以下设备，ascf debugger start -ct adb时，在日志搜索关键字start debug server url获取调试地址，在电脑端Chrome浏览器地址栏中输入调试地址并打开该页面。
2. 修改Chrome调试工具的配置。
  需要从本地的TCP 9222、TCP 9229端口发现被调试网页，所以请确保已勾选 "Discover network targets"。然后再进行网络配置。9222端口对应Webview调试窗口，9229端口对应V8引擎调试窗口。
  (1) 点击 "Configure" 按钮。
  (2) 在 "Target discovery settings" 中添加要监听的本地端口localhost:9222和localhost:9229。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/klGCU5SvTfmaAeuHfLmgrA/zh-cn_image_0000002796999606.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=25508BAE4C498B8DE24214934E0DBC500B15CD047AD214829F2563E729AC4723)

#### 网络调试

点开Chrome调试>点击Network控制板，面板展示的是has.download、has.upload、has.request、has.getImageInfo请求的资源。点击面板的请求，可以查看详细的网络请求信息。

当前仅支持HarmonyOS 4及以下设备网络调试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/WgnB26C5Sne97O_d_K2ICQ/zh-cn_image_0000002825599513.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=418D4EEE5729E726E76CBEFE4304F8F2D46C58517AB9EF13B496E8D9B0B45700)

#### 工具链调试功能支持参数

命令行工具调试功能参数，可以通过以下命令获取帮助：

```
ascf debugger start --help
```

**调试**

| 选项 | 作用 |
| --- | --- |
| --bundleName | 指定调试ASCF的包名。 例如： ascf debugger start --bundleName com.atomicservice.1234568789 |
| --open [chrome\|edge] | 浏览器打开V8引擎调试。支持指定chrome和edge。 |
| --deviceId | 当PC连接多台设备时，指定调试用设备。 例如： ascf debugger start --deviceId 123456789 可使用命令hdc list targets查询已连接的所有目标设备。 |
| -ct --connectorType | 设备调试工具类型，支持hdc/adb，默认hdc。当在HarmonyOS 4及以下设备上调试时，需要指定为adb。 |

如果暂不支持以上命令，请升级ASCF Toolkit至版本1.0.5及以上，或参考以下方式进行调试。

- Webview调试：开启方法请参考[使用Devtools工具调试前端页面](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/web-debugging-with-devtools)。
- V8引擎调试：在manifest.json中，设置debug=true会自动开启调试功能。支持在ascf.config.json配置 "ascfDebugger": "brk" 首行断点。
  支持手动开启V8引擎调试，本地执行 hdc fport tcp:9229 tcp:9225 后，访问 [http://localhost:9229/json](http://localhost:9229/json) 后，复制 devtoolsFrontendUrl 使用浏览器打开调试页面。

#### 启用调试异常

如果遇到开启调试失败问题（getDebugger[fport]error，默认[fport]为9222/9229），如果根据日志提示排查后仍无法解决，可能是因为当ASCFToolkit版本≤1.0.9时，用户电脑将localhost解析为ipv6地址，导致工具链无法正确检测到端口。可以升级ASCFToolkit到1.0.10及以上版本重试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/2r7UHrtaSVehiHTccoiS7w/zh-cn_image_0000002825519547.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7555DD4554FD19C32ED551979EDBF5616CD12925D5966B001C4338AC04CF0301)

#### 调试控制台（ASCF Console）

如果想要查看console API输出的日志内容和调用has接口的信息，可以在ascf.config.json中配置 {"enableDevtools": true}, 即可开启调试面板。

在页面上出现 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/zvKMy4sPRJeRKsbxolydxw/zh-cn_image_0000002797159548.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B0D078919ABEBF8E753E6E4856B595E1596789FEBA659B37E998C091194D04F) 即说明开启成功。

开启调试控制台可能会影响页面加载时长，生产阶段不建议开启。

调试控制台主要包括以下功能：

#### Console日志

- 实时显示console.log/info/warn/error记录；
- Filter框输入关键字已进行记录筛选；
- 使用分类标签All, Mark, Log, Errors, Warnings...等进行记录分类显示
- 长按记录可弹出操作项：
- 复制：将记录数据执行复制操作
- 取消置顶/置顶显示：将记录取消置顶/置顶显示，最多可置顶三条
- 取消留存/留存：留存是指将记录保留下来，使其不受清除
- 取消全部留存：取消所有留存的记录
- 取消标记/标记：标记就是将数据添加一个Mark的分类，可以通过筛选栏快速分类显示
- 取消全部标记：取消所有标记的记录

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/oRCGz1z1ShSRO_G2pPUw5A/zh-cn_image_0000002796999608.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB4FB3163FF24A5D51ECFB75FAEAD2E014C0FD35026859A381CE64CE7BCB444A)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/oy7x3uWUSPu95stshyEmkg/zh-cn_image_0000002825599515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD46E583FF47461F342D98A41EB728EAEB3388CEF573A06B566C7DE6191B69EA)

#### Api（接口调用和网络请求）

- 实时显示has对象下的相关 api 执行记录
- Filter框输入关键字已进行记录筛选
- 使用分类标签All, Mark, XHR...等进行记录分类显示
- 长按记录可弹出操作项：
- 复制：将记录数据执行复制操作，将其复制到剪切板
- 其他操作项含义与Console功能类似
- 点击条目可展示详情

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/gGoIIKaaTRag3ciYh87Zug/zh-cn_image_0000002825519549.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=D75664878CCB4E0BD8468F95762AF29B53C69C63C653FFE2DE7FFD1A59452266)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/dqswZ7R1R-2Uk1Le8JMJlA/zh-cn_image_0000002797159550.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=E205B0BE5F4052814D49E419F8BB3E5C883058766BBAC454545F8C3D5D398172)

#### Storage（本地存储）

- 显示 Storage 记录
- Filter框输入关键字已进行记录筛选
- 长按操作项含义与Console功能类似
- 点击条目后，再点击X按钮可将其删除
- 点击Filter框左侧的刷新按钮可刷新全部数据
- 点击条目显示详情

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/hBqJ60yIQF-M5GaYHiMAzg/zh-cn_image_0000002796999610.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B4673C8B6012337C073C598DE3C75F6CA9DFC74F12956230AD6E14F58BE7C9E)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/X4Yadr-kQy605lF5RBwfXQ/zh-cn_image_0000002825599517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9F6004433491354B06C54E2C01DD4B7B0C2EC1AEC8AF80D396C003A1E439B98)

#### 查看ASCF日志

在 DevEco 在底部找到 Log 面板，筛选你正在开发的应用，过滤关键字006F 或 ascf-app，观察是否有告警、错误。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/kkHlpnL0Q6yxJ28yYaCntA/zh-cn_image_0000002825519551.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9F7F12FF0703E41A6D6C75CB3F849BEC0FE1B25FD17DA9A5F274597E98E5DFF)

使用ASCF助手在VSCode中开发，查看开发者打印日志，请参考[打开日志](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#打开日志)。

如果报错中包含 xxx is not defined，可能是对应的 api 在元服务中还未实现，需要对接口做适配。

#### ASCF助手调试

1. 点击VSCode下方调试按钮，可以编译运行元服务并拉起调试页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/gEH5bqkkSzOO4ZkyF3TU9w/zh-cn_image_0000002797159552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B5CC12BCC4E32815D7B44C5EC44F8E552D6C969D780B47ED18F4887F3C32E63)
2. 调试分为：视图层（Webview）和逻辑层（V8引擎），详细参考：[调试运行ASCF源代码](#调试运行ascf源代码)。
  逻辑层（V8引擎）调试会在vscode中自动拉起，如下图所示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/r-J0QE0rSc21eNnyxoRRwQ/zh-cn_image_0000002796999612.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=D101D876A19D363E0521B80F6730A3FFA76F308262F8469A6D91B2FE010DC5DB)
  在浏览器中打开“chrome://inspect/#devices“，即可调试视图层（Webview）。
