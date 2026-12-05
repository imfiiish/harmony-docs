---
title: "Hypium连接设备提示“选中设备中包含不兼容的设备”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-22
fileName: faqs-app-test-22
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:14:52"
---
# Hypium连接设备提示“选中设备中包含不兼容的设备”

#### 问题现象

手机连接上电脑，执行hdc list targets可以识别到设备，但使用Hypium的UiViewer功能时提示“选中设备中包含不兼容的设备！”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/YBafNj5cRz-puDHeYniSTw/zh-cn_image_0000002658928763.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD0A7ECA3C9951D9EFCAF91D7FADA5729B00D5E5B699170A33C34DBDA39D4FAC)

#### 背景知识

[DevEco Testing Hypium](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/hypium-python-guidelines#section16890204264419)插件中内置了UiViewer功能，能够对设备当前页面的控件元素进行解析并展示。UiViewer功能目前分为4个界面：设备选择界面、单设备控件查看界面、单设备投屏界面、双设备投屏界面。

#### 问题定位

- 检查hdc、Hypium插件、设备驱动程序已正确安装。执行hdc list targets查看设备是否能够被正确识别。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/KBIRs2x4Q5uHZdtJ06cS7g/zh-cn_image_0000002658808817.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=3637CC48C0A30E3ED3EF307A644DC8C5E3FEBCB75505389BDE9000F9B7333554)
- 执行hdc shell uitest --version命令，查看版本号是否大于4.1.4.0。如下图显示的4.0.4.0版本不支持UiViewer查看设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/_3Y_D9R2TTC_EHLO3VAJUA/zh-cn_image_0000002628409550.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2492D4E03694C22D6258F0840B9F652F8E207248EB26B9E3EC1B9A0044D91330)
- 执行hdc -v命令，查看版本号是否在3.0.0及以上。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/bmGy_gzTQLm6Eqw8bYavIg/zh-cn_image_0000002628569448.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9430AE0208E412F90913C006022E4ED25EA1F71750F0C75E02FF0115F56C7D0)
- 检查Hypium插件是否为6.0.0 Release及以上版本：打开Pycharm，点击File -> Settings -> Plugins进行查看。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/9u90FW_mRwmuqfGq-itYJQ/zh-cn_image_0000002658928765.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF578DAF724D6822DD4A47E206424E17D493104389A35C58075F247CFFB5D39E)

#### 分析结论

Hypium连接设备提示“选中设备中包含不兼容的设备”可能有以下原因：

- uitest版本小于4.1.4.0。
- hdc版本在3.0.0及以下。
- Hypium插件未升级到6.0.0 Release及以上版本。

#### 修改建议

- 查看获取到系统uitest的版本结果，如果小于4.1.4.0版本，需要升级手机系统，手机设置页面检查更新，具体版本请查看各版本支持设备型号清单。如遇版本无法升级，可以新建工单进行申请。手机系统升级对应IDE也需要升级，IDE和手机ROM需要配套使用。详情请参考HarmonyOS套件配套信息所有HarmonyOS版本。
- 查看获取到hdc的版本结果，如果低于3.0.0版本，需要参考环境准备的内容进行hdc版本的升级。
- Hypium插件需要升级到6.0.0 Release及以上版本，访问华为开发者联盟官网下载DevEco Testing Hypium安装包。
- 确认以上信息已修改后，请重新授权连接设备，查看UiViewer页面查看设备、DevEco Testing投屏功能是否可以正常使用。

#### 常见FAQ

Q：DevEco Testing Hypium调试脚本时，报错：ohos.exception.OHOSRpcPortNotFindError: [Environment-0303026] BIN(ABC) RPC listening。

A：需要使用HarmonyOS 5.0及以上版本。
