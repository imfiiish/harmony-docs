---
title: "测试快游戏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-test-0000002317894896
fileName: games-quickgame-runtime-test-0000002317894896
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 打包测试"
updated: "2026-10-29 02:18:13"
---
# 测试快游戏

#### 运行快游戏

#### 方式一：快游戏开发者工具

支持连接手机后在快游戏开发者工具中运行快游戏。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/9Xg8IF1kSSyNf49q72YoXg/zh-cn_image_0000002787190651.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=775F526BA2B0D71911425360FFEBEA5C027EE8352CA218864588E52542296DB6)

#### 方式二：adb命令

HarmonyOS 5.0及以上系统不支持使用adb命令的方式测试快游戏。

支持adb命令将RPK包体PUSH到手机上，步骤如下：

1. 使用数据线连接手机和PC机。
2. 在命令行窗口输入如下命令，将RPK文件PUSH到手机。
  ```
  // RPK文件在手机的保存路径，例如sdcard/a，若没有指定路径将自动新建路径文件夹
  adb push [直接拖拽RPK文件至命令行窗口将自动生成RK文件的路径] [RPK文件在手机的保存路径]
  ```
3. 在手机中打开快应用加载器，点击右上角“+”，从文件路径中选择RPK文件，即可在手机上打开并运行快游戏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/eAMsWguVSBqzHgw8OL3Kcw/zh-cn_image_0000002787310463.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=53B13FF74622BAF195FB3C983B05BED4F04F9964D0197AA5FC9320CE4FABEBD0)

#### 功能测试

需要逐一测试接入的快游戏服务，下表提供了部分测试用例供您参考。

| 快游戏能力 | 测试用例 | 预期效果 | 说明 |
| --- | --- | --- | --- |
| 游戏登录 | 使用成年实名华为账号登录游戏。 | 可以正常登录，并展示华为登录欢迎栏，欢迎栏仅展示一次。 | - |
| 打开已登录华为账号的快游戏。 | 屏幕顶部自动下拉显示展示欢迎语，之后慢慢消失。 |  |  |
| 支付 | 检查应用内商品展示的价格、币种与实际拉起的华为收银台价格、币种。 | 展示的价格与实际拉起华为收银台的价格和币种保持一致。 | 若游戏需使用沙盒支付功能，请创建测试账号，详情请参见[沙盒测试](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-iap-public-0000002317894840)。 |
| 检查createPurchaseIntent接口传入的商品ID、商品类型与在HarmonyOS 开发者中心创建的商品ID、商品类型。 | 接口传入的商品ID、商品类型与HarmonyOS 开发者中心保持一致。 |  |  |
| 登录华为账号后进行游戏内支付。 | 支付成功，弹出支付成功订单页面，且用户收到已支付商品。 |  |  |
| 支付成功后，在订单页面结束游戏进程（不点击“知道了”），再次进入游戏。 | 商品可以正常到账，没有掉单。 |  |  |
| 检查如下异常场景下进行消耗型商品的补单处理： 快游戏启动时。支付接口返回错误码**-1**和**60051**时。 | 异常场景下及时补单。 |  |  |
| 广告 | 参考[官网自测项](https://developer.huawei.com/consumer/cn/doc/distribution/monetize/ceshiyanzhengjishangxian-0000001085219714#section19766143473016)测试接入的广告能力。 | 所有自测项通过测试。 | 测试阶段使用**测试ID**。 |
