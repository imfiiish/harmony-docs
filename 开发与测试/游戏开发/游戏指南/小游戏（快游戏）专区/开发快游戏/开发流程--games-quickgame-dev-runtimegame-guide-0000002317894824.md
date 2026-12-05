---
title: "开发流程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-dev-runtimegame-guide-0000002317894824
fileName: games-quickgame-dev-runtimegame-guide-0000002317894824
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏"
updated: "2026-10-26 08:58:16"
---
# 开发流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/U0z1TgM8TJ2tbopg0_dEFw/zh-cn_image_0000002784994817.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FC551E1014F1F0762325E5D92F621BC06B6EFCB10B8EA0E9359A604A0D6B7AB)

#### 准备

开发快游戏前需要完成一些准备工作，详情请参见[开发环境准备](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-environment-preparation-0000002351893453)。

#### 开发

#### 开发快游戏

在如下游戏引擎中根据实际业务开发快游戏。

| 游戏引擎 | 开发快游戏 |
| --- | --- |
| Cocos Creator | 开发快游戏请参考[Cocos Creator开发指南](https://docs.cocos.com/creator/2.4/manual/zh/getting-started/coding-setup.html)。 |
| LayaAir | 若LayaAir引擎版本**低于2.8.0版本**，开发快游戏请参考[在低于2.8.0版本的LayaAir引擎开发快游戏](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-other-engine-0000002317905700#section14279126767)。 若LayaAir引擎在**2.8.0及以上版本**，开发快游戏请参考[LayaAir开发指南](https://ldc2.layabox.com/doc/?language=zh&nav=zh-ts-1-2-0)。 |
| Egret | 若EgretLauncher版本大于等于1.2.1且引擎版本大于等于5.3.9，开发快游戏请参考官网的开发指南。 其它版本开发快游戏请参考[其它版本的Egret引擎开发快游戏](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-other-engine-0000002317905700#section27225211241)。 |

#### 补充必要能力

- 补充健康游戏忠告页面
  游戏在正式开始前，必须向玩家展示**健康游戏忠告**页面，可以在合适的地方插入自行设计的健康游戏忠告页面。
- 添加账号注销服务
  在游戏的业务代码中补充
  游戏账号注销
  的代码，允许用户删除华为账号和游戏数据之间的绑定关系，同时允许在游戏内重新创建角色。具体实现思路如下：
  1. 在游戏内提供类似注销账号的按钮。
  2. 用户点击按钮需弹出类似“注销账号会删除您当前华为账号下的游戏数据，请慎重操作”的提示文字。
  3. 用户第二次点击确认后，快游戏需删除与用户当前华为账号绑定的游戏数据，并自动退回至游戏开始页。
  4. 若用户重新用当前华为账号登录您的快游戏，请允许用户重新选区创角，并绑定新的游戏数据。
- 添加隐私政策提示
  在游戏的业务代码中补充**游戏隐私政策**的弹框页面或在登录页面添加**游戏隐私政策**复选框，在用户首次启动游戏时向用户提示隐私政策协议。具体实现功能如下：
  - 用户点击用户协议和隐私政策时可以跳转到具体隐私协议界面或网址。
  - 如果使用弹框提示隐私政策，用户点击弹框中的同意按钮即可进入游戏，退出游戏后再次进入时不显示该弹框；若用户点击弹框中的取消按钮，则会退出游戏。
  - 如果使用复选框提示隐私政策，用户第一次登录游戏时复选框需要为未勾选的状态，不勾选复选框直接登录会弹出未勾选的提示，勾选后才可以进入游戏。
  - 游戏登录成功后，请在游戏内调用localStorage.getItem对比最新版本的《用户协议》、《隐私声明》与用户已签署的是否一致。仅当用户未签署协议、或用户签署旧协议时，快游戏出示协议条款让用户手动签署。
  请确保使用的隐私政策网址内的游戏名称和开发者姓名与当前游戏信息一致。

#### 接入快游戏服务

接入华为提供的快游戏基础能力和开放服务，详情请参见[快游戏服务接入指导](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-service-access-0000002784906911)。

#### 打包

在游戏引擎中打包快游戏，详情请参见[打包快游戏](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-packing-0000002351893525)。

游戏测试完成确认无误后，需要在快游戏开发者工具内打包用于上架的正式版本，详情请参见[打包正式版本](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-tool-build-formal-0000002317894976)。

#### 调试

#### 快游戏调试

通过打断点的方式，在快游戏开发者工具分析、定位、修复游戏程序的错误、缺陷或异常行为，调试快游戏的步骤和方法请参见[快游戏调试](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-tool-debug-quickgame-0000002544859545)。

#### 性能分析

使用快游戏开发者工具内提供的可用于JavaScript性能分析的工具，帮助您在调试时全面地分析快游戏的JavaScript性能问题，并进行针对性优化，详情请参见[性能分析](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-tool-performance-analysis-0000002513339582)。

#### 测试快游戏

在手机端运行，并根据接入的华为服务逐一测试快游戏，确保快游戏没有错误和缺陷，详情请参见[测试快游戏](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-test-0000002317894896)。

#### 上架

#### 核准（备案）

快游戏必须完成核准（备案）后才能上架，详情请参见[快游戏核准（备案）指南](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-filing-guide-0000002318138840)。

#### 上架

为减少提交上架审核被驳回的概率请先完成[上架前自检](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-release-rules-0000002351933749)，检查通过后，再前往HarmonyOS 开发者中心[提交上架申请](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-app-release-0000002317894932)。

#### 运营

快游戏上架前后，您可以根据需要进行多种运营活动，详情请参见[运营快游戏](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-operation-0000002318054768)。
