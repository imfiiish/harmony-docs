---
title: "稳定性测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/stability-testing
fileName: stability-testing
lang: cn
section: "开发与测试 > 测试 > 应用测试 > 专项测试 > DevEco Testing"
updated: "2026-11-27 10:12:06"
---
# 稳定性测试

#### 稳定性基础质量测试

**稳定性基础质量测试：**根据应用稳定性建议，检测应用运行过程中是否存在应用崩溃、资源过载、内存泄漏等异常情况。

**创建任务**

进入DevEco Testing客户端，在左侧菜单栏选择“测试服务”找到“稳定性测试”，点击“稳定性基础质量测试”服务卡片，即进入任务创建界面。用户按需配置任务参数，点击创建任务即开始测试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/Tx7BkhRzQJeCh_72UuAeIQ/zh-cn_image_0000002663932205.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD4ED158BE110A5FB8D3834DCC40C44821FE2412DFC7933E79150BC06832DDBE)

任务名称：用于标识任务，工具会根据时间生成默认任务名，支持自定义修改。

备注信息：按需填写任务备注信息，便于快速筛选报告。

测试设备：选择一个待测设备和待测应用，系统版本支持 HarmonyOS 5.0及以上版本。

选择应用：可选择测试设备上已安装的应用；或安装新的应用，即在测试设备上安装新的应用包。

是否卸载应用：选择卸载应用后，测试时会进行卸载无残留检测，测试任务结束后将自动卸载被测应用。

是否开启多线程检测：打开后，系统支持检测应用多线程安全问题（例如：多个线程并发写入操作）。

是否开启[MemDebug](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-hwasan-detection#section10791454125320)模式：打开开关以后，会打开被测应用的内存越界检测开关，可以辅助发现和定位内存越界类问题。

**稳定性基础质量测试最佳测试时长建议设置为8****小时**。

**控件黑名单**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/HVqkMSMoSAaUK35HPS1RGg/zh-cn_image_0000002633693040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=69153FD4D04DF8D413D9B46D6FCAB325C4C20FB9AA78CDA155D49D30C83A56AB)

控件黑名单通过指定控件的关键字（控件感知语义或layout中控件text属性值）和控件Xpath进行正则匹配识别黑名单控件；黑名单控件在遍历中不会进行操作；屏蔽的黑名单控件在遍历过程中会在应用页面中置灰。

1、关键字：可以填写页面内可交互控件选框中的关键字，例如“购物车”、“我的订单”等。

2、XPath：可通过UIViewer工具或已有的遍历图谱文件获取控件的XPath，将展示对应XPath图片；XPath最大支持30个。

**1、关于控件黑名单中“XPath”信息也可以通过探索测试报告中的遍历地图获取**：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/iybThReCRqyTHejEopiQuQ/zh-cn_image_0000002664012247.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9EF59987F8BC26F126193D77B430E09EFB5F84819386D97B1978F19E94F32C9)

点击遍历地图中的关联线条；即可在右侧查看该跳转事件详情。

**指定入口（非必选项）：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/xfqEX4KXSPSZis692j2ptQ/zh-cn_image_0000002633693046.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7788AE4E093BA97F46A98F8416282DDA405505B8FB960A38E22016F6B089315)

1、DeepLink：可以选择DeepLink链接跳转至应用特定页面作为入口页。DeepLink可支持多个，每次触发随机跳转其中一个DeepLink。

2、入口切换策略：

按固定概率切换：根据设定的概率来决定是否切换入口，每次操作以指定的概率随机选择执行一个DeepLink跳转。

按固定周期切换：根据设定的周期来切换入口，固定时间周期随机选择执行一个DeepLink跳转。

**测试执行**

创建任务后，将会跳转到执行页，进入测试环境初始化阶段。待测试环境初始化完成，待测应用被启动。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/frYbZ6HdSI-vT_SuUWWdjg/zh-cn_image_0000002663932193.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEABCD130ABAE0965C94CB37C006B30BDD9B133791C9C27CE2D0D5F7E91637DA)

测试过程中，在测试页面可以看到测试进度、检测状态、实时投屏及执行日志。

**查看报告**

测试完成后，自动生成测试报告。报告包含任务信息、结果统计、检测规则。

任务信息中，可查看当前应用信息、任务执行时长及详细的环境参数（配置信息及环境信息），点击打开目录按钮支持导出 html 的报告文件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/zOzpjugdStal9g0WKmAWEw/zh-cn_image_0000002633693020.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=82BB9D4D17AF98EFD17D714FF1DEDF2251EAA14D0C072CBBA9B6BF00F88D8758)

测试概览中，包含结果统计及检测规则，可直观查看本次任务中，测试项检测结果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/LPYfJwdXTT-ZrRiY23vb8Q/zh-cn_image_0000002663932217.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D709AA093B569161F1EA0A88CADA2680D8617418A7D157283DE078FEE2835B2)

检测不通过或检测异常的规则项，点击查看详情即可查看异常问题详情，包含检测项概览、测试截图、问题列表。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/8wOE2_tUS-GbVfDSTM5J_w/zh-cn_image_0000002633533124.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB24317D212DEFB4609C0954C7CE0CCDBB76A7C029707D0FE1EAD5BAFFAF933E)

点击查看按钮，支持查看测试过程中的日志，用户可结合问题描述及日志详情进一步分析。

更多测试服务详情，请前往DevEco Testing客户端->测试服务->稳定性测试->稳定性基础质量测试->任务创建页->测试指南中查询。

更多应用稳定性体验优化建议及问题定位，请查阅：[应用稳定性体验建议](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/experience-suggestions-stability) 及 [CppCrash故障定位指导](https://developer.huawei.com/consumer/cn/doc/harmonyos-faqs/faq-stability-10)

#### 内存泄漏测试

#### 被测设备准备

- 系统版本支持 HarmonyOS 7.0及以上版本。
- 确保手机性能状态正常，包括网络连接通畅、非高温、非低电量（推荐>80%），以及其他可能对性能表现产生影响的变量。
- 取消各类锁屏密码，确保自动化能完成上滑解锁。
- 应用图标在桌面可见（自动化会翻页查找不同桌面，但不会打开文件夹）。
- 对待测应用进行必要的预置操作，包括权限授予、用户协议确认、账号登录等等，以保障自动化遍历可顺利进行。

#### 任务创建

**选择应用**

应用支持情况说明：

- 目前主要支持以下应用类型：
- ArkUI控件（含React Native框架开发）应用。
- 使用Flutter 3.7.12及之后版本开发的应用。
- 除以上支持的应用类型，浏览器类应用、纯 Web 开发的应用及其他三方自研框架的自定义控件暂不支持。
- 待测试应用包需要调试证书签名。

若应用具备监听截图并展示功能，建议在测试前关闭该功能模块，以避免干扰测试流程及影响测试数据准确性。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/J4LXoBseQ8ewvaDNHhS2Gg/zh-cn_image_0000002664012253.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B8C9F5D2ACDC50B2EAF6ADB88CFB278AD0EF57347C18F98ACEF2DD2382419A1)

**a.**选择已安装的应用

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/ePdKDmQnQMWq_LntDShzUQ/zh-cn_image_0000002633533118.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DF9C907D1FDBA3A8EE59158004E822F8F729E36503EB6F0C500F249B26C4CC0)

**b.**安装新的应用

点击按钮，在弹窗中选择应用安装包，支持.hap、.zip格式安装包。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/cSBUMk60TyaRkYxipmVPpw/zh-cn_image_0000002663932187.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7217B67B06906656041EE7B38149544D761D7B7BC34936AC761D3907E847A56)

**模式选择：**

- 自主遍历：服务可自主探索遍历应用。
- 自定义场景：需自行操作应用进行测试。

**是否录屏**：自定义场景模式下可选择是否录屏。开启录屏将保存全部场景录屏，关闭录屏则不保存录屏文件

**测试时长**：

自主遍历模式：应用内点击、滑动等操作的总执行时长，用户可根据需求自定义测试时长，默认为10小时，最小支持10分钟，最大10080分钟。预估每小时任务需要2G磁盘空间，磁盘空间不足时会给出提示信息。

自定义场景模式：应用场景执行总执行时长，用户可根据需求自定义测试时长，默认为1小时，最小支持10分钟，最大10080分钟。预估每小时任务需要2 GB磁盘空间，磁盘空间不足时会给出提示信息（同上）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/2SznRmYSRpur_EjpwnyMyQ/zh-cn_image_0000002633693050.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=15A79B7EC8612C62C2E340A0C6296C3910E3DC24FFE123B3DEE56F4299C87003)

**高级配置**

仅自主遍历模式支持高级配置，默认关闭。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/gfhXPBnMSUWGBUcreVz8ZQ/zh-cn_image_0000002664012259.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0258360A07ED2B98C0DEF5206E0B607A21866D68986C16D17AB848A6A29EFB1)

**控件黑名单：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/g85jhWTiRlaF5XdSJ7Pisw/zh-cn_image_0000002663932199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBE2EBA8F3D1F7698F338DFADFFB596D9D430AC30D1BB6A7F786D422D885C3F2)

通过指定控件的关键字（layout中控件text属性值）和控件XPath进行匹配，识别黑名单控件。黑名单控件在遍历过程中不会被操作。

图谱选择：根据所选应用选择在图谱管理工具中定义的图谱。

黑名单选择：根据所选图谱选择在图谱管理工具中定义的黑名单控件。

1、关键字：可以填写页面内可交互控件选框中的关键字，会有对应关键字图片展示。例如“购物车”、“影音娱乐”等；关键字最大支持30个。

2、XPath：可通过UIViewer工具或已有的遍历图谱文件获取控件的XPath，将展示对应XPath图片；XPath最大支持30个。

**指定入口：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/gGW4HCQ0S1O5U1t8BOlrhw/zh-cn_image_0000002633533142.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DF038BFDA52FE9D3304196E666D7834AF07649EA6DE59D9CF611B97FD6D26BC)

- DeepLink：可以选择DeepLink链接跳转至应用特定页面作为入口页。DeepLink可支持多个，每次触发随机跳转其中一个DeepLink。
- 入口切换策略：
  - 按固定概率切换：根据设定的概率来决定是否切换入口，每次操作以指定的概率随机选择执行一个DeepLink跳转。
  - 按固定周期切换：根据设定的周期来切换入口，固定时间周期按输入DeepLink顺序选择执行一个DeepLink跳转。

#### 任务执行

**自主遍历**：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/rvMMI0vBS9-r-9Q_3zWmlQ/zh-cn_image_0000002633533106.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EC7327E6A63E5D4DE57BC299A16787767A617D29FE8F1547CFD684AF0C773E1)

进度：实时显示任务的整体进度。

测试场景：实时显示当前操作的场景名称。

检测结果统计：实时统计测试过程中发现的内存泄漏问题。

日志：实时打印测试过程日志。

**自定义场景**：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/Og3LbiqZToWOqsAnTDWwRA/zh-cn_image_0000002633693056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C4D2052329B220B6A22D653ED850E287CE967E11C1AA4E1A15ED0D635D31BAF)

进度：实时显示任务的整体进度。

应用内存占用：实时监控并可视化应用内存的动态变化。

场景开始：定义监控场景名称和执行时长，点击场景开始按钮后，工具才会启动内存数据的抓取，在场景到达执行时间结束或手动结束场景后，分析内存问题。

调用信息：实时呈现各场景下的内存泄漏问题及其对应的代码调用栈。

日志：实时记录任务执行过程中的系统日志与操作反馈。

**操作详情**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/Fr3FiXaCSSisz8FIakWtyA/zh-cn_image_0000002633693048.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8A35D98122AF151E4958F545A88D17C3DF07D0740DC962B3A557E144A5A27BA)

场景开始：待环境初始化完成，用户可添加场景以启动测试流程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/7gRZdlNMRKKasfVnVMvd-A/zh-cn_image_0000002633533112.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BBD943AE1ED57F20D66054DC515C300B939D54E0B26F2BBDFF6CC2A38E8C95B)

场景结束：场景可按设定时间自动结束，或手动终止；结束后进入分析模式，允许用户继续添加后续场景。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/a9qBiXugSQGDUQv-Fu_3sQ/zh-cn_image_0000002633693026.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1D5A607D64B38782FF6260718D0DBD576F5C1968C59B4103608DC8E6688A784)

任务分析完成后可查看当前场景是否存在问题，不通过的场景将显示场景下内存增长最大的调用栈信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/sY5iFWBlRvutltCSoQ645Q/zh-cn_image_0000002664012241.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=57D6E46127426ED4BD2E12638C3BCDF4E2E588D7B8881019669C813965472343)

点击场景名称，可以看到场景下的所有问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/_3zeSz3HQkKigC3FsUuRdw/zh-cn_image_0000002664012269.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DC02767E04DC18E1420B53C90B3D19F6D8A74D5509F9382D98415EA53327DA1)

GC：按钮点击后，会执行hidumper --mem-jsheap pid --gc命令触发指定应用进程GC。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/0qluSUV5QqadHnQsqTQaBw/zh-cn_image_0000002633693032.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB333DBF4BF2096B90CC273D10E199CC57317A31EEBD86675912F2DD95E0BB94)

结束采集：点击按钮终止监控任务。系统将等待所有剩余场景的分析完成后，自动停止任务并生成最终报告。

#### 查看报告

基础信息

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/wjjllyDnR0CSstmO32se-A/zh-cn_image_0000002825190963.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9ED16E78A82B2D31E45570A2C3EA3B58149752ED7ED576A93FFE235F9D1F21DD)

- 任务数据：任务名称、开始时间、持续时间、执行人。
- 应用数据：应用包名、应用版本、API版本。
- 备注：备注信息支持自定义修改。
- 环境参数：支持查看任务下发的参数。
- 执行日志：支持查看任务执行过程中的日志，支持日志级别的筛选。
- 打开目录：点击打开任务数据文件夹。

**根据创建任务时的选择，自主遍历和自定义场景生成的报告有所区别。**

（1）自主遍历

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/DR3hkQ20Qf-yX82XlIXRIw/zh-cn_image_0000002796830942.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E9A6D5D30681244263CD5A922421B289134A10705E695F602B7B85032073883)

概览部分会展示本次的测试结论，包括如下部分：

- 遍历执行时长：本次测试遍历操作所使用的时长。
- 覆盖场景数：本次测试遍历过程中触发的场景数量。
- 问题场景数：存在内存泄漏问题的场景数量。
- 内存泄漏问题总数：内存泄漏问题总数。

（2）自定义场景

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/NfT5tqAWQH2Ea1HnFeAYjA/zh-cn_image_0000002796685574.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4015D2083900EE910DF30AEF35A051CE20503F8F9FC6B3C08AD12D0BB692D0D9)

概览部分会展示本次的测试结论，包括如下部分：

- 场景监控时长：本次测试所有场景使用时长。
- 覆盖场景数：本次测试监控过程中触发的场景数量。
- 问题场景数：存在内存泄漏问题的场景数量。
- 内存泄漏问题总数：内存泄漏问题总数。

点击覆盖场景数可查看所有场景详情，如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/RYl4L-LOQ0C0FJ-gvej2wQ/zh-cn_image_0000002825205551.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=665A1501517B8872068E4F37AE1281DBE229CC974F6D802CC34FDC77A8A758A8)

**测试截图**

在测试报告中可查看遍历过程中的各个场景的截图信息，自定义场景模式无截图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/APTrJf1zSWqsZpXLV9SW0g/zh-cn_image_0000002825270951.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=444DA8FEB6BE697995478E173302B62BB53CC17764E5B9CB8BE329197CE7629D)

**资源数据**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/uy-ZsOLYSKqgrqFcpWEHbw/zh-cn_image_0000002796671002.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=96B75325710CB1F30A415CCDC531739337A00DC24BF7D4535D075B0CCF51308B)

测试过程中内存指标的资源占用情况。

详情见文件： [HiSmartPerf Device-daemon端 - 基础采集](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/smartperf-guidelines#基础采集)

|  |  |
| --- | --- |
| 指标 | 说明 |
| TotalMem | 应用占用的整体物理内存 |
| GLMem | 应用占用的GPU内存 |
| GraphMem | 应用占用的图形内存 |
| ArkTsMem | 应用占用的ArkTs内存 |
| NativeMem | 应用占用的Native内存 |
| AnnoPageMem | 应用占用的匿名页内存 |
| FilePageMem | 应用占用的文件页内存 |
| AshMem | 应用占用的AshMem |
| StackMem | 进程用的栈内存 |
| AvailbleMem | 整机可用内存 |
| FreeMem | 整机空闲内存 |

#### 问题详情与分析指导

**1. 自主遍历**

当前自主遍历的问题详情分为两大类：ArkTS内存泄漏和通用内存泄漏。ArkTS泄漏包含**ArkUI组件/ArkTS对象泄漏**和**LocalHandle引用ArkTS对象泄漏**问题，通用内存泄漏包含Native，Kotlin和Kernel类型的泄漏检测。

**1.1 ArkTS内存泄漏**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/W42YDeCzTYi4IVnS7eDoyg/zh-cn_image_0000002825190965.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC857BBD54B90B0E230078C25A26CC007647E7B9AAFC3EE1C377CFA75D84951D)

对于**ArkUI****组件/ArkTS****对象泄漏**类型的内存泄漏，可直接查看问题对应的文件-代码行定位信息，点击定位日志可查看对应的rawheap快照，当前按应用过程中遍历的进程号区分rawheap，每个进程会聚类对应的rawheap快照：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/XAWLlRqlRNGl7r3dEV5vdw/zh-cn_image_0000002825425389.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=747651CA8554D6CA8E2D627281B619115387B9E8A7838168D11CD6538F8AC35A)

同时在定位日志下有和快照同名的rawheap快照分析目录，可以看到rawheap快照的分析报告：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/oqQrU1baSGOJBiRUQVd5jw/zh-cn_image_0000002797240442.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F29EF13C69FF2C776812E44BDA6DE7E87571A3E2FF57D33A805690BB66D64B9E)

分析报告中可以看到泄漏对象详情，以及引用链分析等信息：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/7zlMPw-TS3K_L6LSfyQswA/zh-cn_image_0000002825345575.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=06DD9F7A0A12E4CE6A71BDF2B365F0A372789F8F82203C81B7066C7F6A3282DE)

对于**LocalHandle****引用ArkTS****对象泄漏**类型的内存泄漏，可查看对应的native外部引用的调用栈定位信息，点击定位日志可查看对应的定位日志文件：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/vh36R1WhRiKT1v8KvDNTAw/zh-cn_image_0000002796830950.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A43BD0179D8EE81CF2BB6CAE4D149F470BC72E15F93532147D1DC8BC3C9CA52B)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/4OYONKY4Rz6sB9pjQBER0Q/zh-cn_image_0000002797065922.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E638B33A828296D43CCB74842857885DC2A4AE6F4E634E656E783DBFF1D1FD5)

**1.1.1 ArkTS内存泄漏分析指导**

更多ArkTS内存泄漏分析详情，可查看[ArkTS内存泄漏分析指导](https://developer.huawei.com/consumer/cn/forum/topic/0204228061478797352?fid=0109140870620153026)。

**1.2 通用内存泄漏**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/GmuGK286SUqg6MKAAYiZcg/zh-cn_image_0000002796852040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=C76ABD702D5235A34C10C5C8A783D5D2091D2C88D71E8450E68B63B4F468358D)

问题详情展示遍历测试过程中的发现的内存泄漏问题信息，整体呈现内容如下：

- 场景名称：内存泄漏时的场景名称。
- 场景截图：展示该场景的操作截图。
- 泄漏类型：出现泄漏问题的内存类型，当前支持的类型有：
  - Native Heap：NativeMem
  - Vulkan：GLMem
  - OpenGL ES：GLMem
  - OpenCL：GLMem
  - VM:ASHMem：AshMem，匿名共享内存
  - VM:ION：GraphMem，DMA内存分配数据
  - VM:others : 除ION、ASHMem、.so外的mmap类型数据
  - VM:.so：.so文件内存
  - ArkTS：ArkUI组件/ArkTS对象泄漏和LocalHandle引用ArkTS对象泄漏

- 内存增长大小：场景操作期间，应用的内存使用量的总增加量。
- So库文件：内存泄漏问题相关的调用堆栈信息。
- 文件/函数名：内存泄漏问题关联的栈顶函数名称。
- 调用方式：调用栈的调用任务类型，存在非异步栈、EventHandler异步任务、libuv异步任务、FFRT异步任务、TaskPool/Worker异步任务。
- 应用相关：分为系统调用栈与应用调用栈。
- 开始&结束时间：操作场景的开始时间点和结束时间点。
- 定位日志：点击打开按钮，自动打开该操作的数据文件夹，汇总当前操作的视频、截图等维测数据，协助用户进行问题定位。

**1.2.1 调用信息**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/23S1FjtwTriRhScH5lSdWg/zh-cn_image_0000002797451960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0F7B1EA07DFB9396B755E7D1AFDB31D4BD26BC79085C5B11228C566E42A36AA)

点击问题中的“文件/函数名”可展示问题详情：

- 操作序列：发生泄漏场景的操作序列和轮次，自定义场景模式不展示操作序列。
- 调用栈详情：发生泄漏的场景的内存增长信息和调用堆栈信息。
- 资源数据：表示该问题场景的内存资源数据信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/M1e1XEgZSZyoLPezEYuqrQ/zh-cn_image_0000002796696938.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=392179DDDBF7D7CFD3E3FB8D12623D97EB80D6E142FEA1C9117A280914CFA335)

**1.2.2 问题导出**

点击导出按钮可导出问题详情所有数据，自动打开文件夹，默认导出文件名为“问题列表”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/_ucFpKADRSa_YSe9fRI3hw/zh-cn_image_0000002797451016.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A671187D6CC3D22876B1304190F7EFDA15326938547C6991B0E13C13DD5A9FE4)

**1.2.3 通用内存泄漏分析指导**

更多通用内存泄漏分析详情，可查看[通用内存泄漏分析指导](https://developer.huawei.com/consumer/cn/forum/topic/0204223139430059948?fid=0109140870620153026)。

**2. 自定义场景**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/PmTtMETLTsOwSXOMEXP5wQ/zh-cn_image_0000002796845516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A13D347BB5C0141E6AA8DBE973B173F6CC629959DE9CBBAEA77FB3C27EB4C81A)

自定义场景模式下，会按监控的场景维度展示问题，包括每个场景的通过情况，以及内存增长的调用栈信息概览。

自定义场景仅会监控场景下的应用调用栈的内存增长情况，并将存在5MB以上内存增长的调用栈标记为不通过；通过的场景：显示内存增长大小Top5应用调用栈，如果没有应用调用栈，显示“暂无Top5应用调用栈”。

点击场景名称，可以看到场景内部，内存增长的应用调用栈详情，点击定位日志的打开按钮可查看相关维测信息，如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/OEMfYlFIQ4qQkb7RkrOMIQ/zh-cn_image_0000002796685578.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDED271CE9883F4514D56B1EF7135BB1EE04F85F2C3AFEB31E23EFA3304C502F)

当场景下没有应用相关的调用栈内存增长问题时，调用栈信息将显示为空：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/SxGuPobTRICvlCukFwwpzA/zh-cn_image_0000002825205553.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E8473C7D3DE4BC07B39E625823F97045FF9C658F880FCB6DC49D8DAAB9CBC244)

更多测试服务详情，请前往DevEco Testing客户端->测试服务->稳定性测试->内存泄漏测试->任务创建页->测试指南中查询。
