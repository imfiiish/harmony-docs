---
title: "DevEco Testing Hypium中的UiViewer使用中的常见问题和解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-31
fileName: faqs-app-test-31
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:15:00"
---
# DevEco Testing Hypium中的UiViewer使用中的常见问题和解决方案

#### 问题现象

使用[DevEco Testing Hypium](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/hypium-python-guidelines#section16890204264419)插件展开UiViewer功能面板，提示“获取视频流失败，请重新选择设备进入”，如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/s26j0tLHQZuFbAWR67LecA/zh-cn_image_0000002628409626.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=34B0597DE1EA4465DB4178115988721976C856623C0224A58C0F8C8BD270A268)

#### 背景知识

PyCharm界面右侧栏的toolWindow区域可见UiViewer标签，点击后展开UiViewer面板。UiViewer功能目前分为4个界面：设备选择界面、单设备控件查看界面、单设备投屏界面、双设备投屏界面。详情请参考[安装向导](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/hypium-python-guidelines#section191615399595)的UiViewer功能模块。

#### 问题定位

- 查看插件版本是否为Hypium的新版本。
  打开PyCharm的settings->Plugins查看版本号。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/NeZhfpSeS8Gn5-0UTKeFJQ/zh-cn_image_0000002658808885.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=39E3B5D57CBFABA5A3F9EC138F9C6AF76A3392507AAB13A96CB8E9AA19D3B75E)
- 查看设备视频流设置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/Ds9dy1sPTeemERTYi5zM5w/zh-cn_image_0000002628569518.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=296B3D4EF328B499B6B5AA276B1D07E010A80994C7A16E54249BBD7E0DCDEB25)

#### 分析结论

- 插件版本未更新，导致投屏失败。
- 无法获取设备视频流。

#### 修改建议

- 更新当前插件版本为适配Hypium新版本。
  访问华为开发者联盟官网下载[DevEco Testing Hypium安装包](https://developer.huawei.com/consumer/cn/download/deveco-testing-hypium)，下载解压后找到其中的hypium-5.0.7.200.zip(请以实际版本号为准)。DevEco Testing Hypium离线安装包请参考[安装向导](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/hypium-python-guidelines#section191615399595)的安装包离线安装模块。
- 使用视频流投屏模式设置。
  将PyCharm的settings->DevEco Testing Hypium->UiViewer的是否使用视频流投屏模式设置为否，再重新使用插件进行手机投屏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/AlJw-0kzTIySxkay_Lmbpw/zh-cn_image_0000002658928841.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9A6C39157ABC83BA726A82CD4DF7DB258146275D71926598E342187D6BE83CF)

#### 常见FAQ

Q：PyCharm专业版使用DevEco Testing Hypium时，UiViewer无法看到设备如何解决？

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/cAkDrxQNSDiUXsTBkiWs9w/zh-cn_image_0000002628409628.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=89E3681CEEB85665CBB5701285B0B70244059BA60DBE2B4FF3B6BC455DF6CA28)

A：检查系统环境变量[OHOS_HDC_SERVER_PORT](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc#ohos_hdc_server_port)：如果电脑的8710端口已经被使用或希望使用其他端口，可以通过添加环境变量OHOS_HDC_SERVER_PORT到系统环境变量中来修改服务器进程启动时监听的端口号，设置完之后重启PyCharm。
