---
title: "如何处理PyCharm创建的Hypium工程报错：未解析的引用‘devicetest’"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-73
fileName: faqs-app-debugging-73
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试"
updated: "2026-10-27 03:15:05"
---
# 如何处理PyCharm创建的Hypium工程报错：未解析的引用‘devicetest’

#### 问题现象

Python已安装4个Hypium离线包，使用PyCharm创建的DevEco Testing Hypium工程报错，显示“未解析的引用'devicetest'”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/mW-dLVtTQhOU-LPHDAdezg/zh-cn_image_0000002628409430.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=26CBC0C9CCCE9CBC6517D84F90B8EB43006EDB5B16E1B9E2A395FD1081F59856)

#### 背景知识

- DevEco Testing Hypium是HarmonyOS平台的UI自动化测试框架，支持开发者使用Python语言为应用编写UI自动化测试脚本。
- Hypium安装对xdevice有依赖，优先安装xdevice。请参考安装向导。

#### 问题定位

查看当前创建项目Python解释器环境是否成功安装如下包：

xdevice；

xdevice-aosp；

xdevice-devicetest；

xdevice-ohos；

- 方式一：打开PyCharm点击“File”>“Settings”在“Project:YourProjectName”>“Python Interpreter”部分。查看已安装包如下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/xogcT4s1QEesaamZRsOnVw/zh-cn_image_0000002658808697.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DE671FDB6365778A137C6D623C55C6162D814B54947FB9B3BC828CB77C0648E)
- 方式二：在PyCharm中，打开Terminal（底部工具栏的Terminal图标）PyCharm会自动引导到当前虚拟环境。通过pip list命令方式查看已安装包如下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/p1f-NHl_Qiaz-2yGembd2Q/zh-cn_image_0000002628569336.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2CCC596BCAB5A8016A03AB24447193E9F3154B4BD5E03B8B2C5883F9C6780B6)

#### 分析结论

按照安装向导执行命令python -m pip install XXXX，xdevice包会被全局安装放置在Python安装目录下的Lib\site-packages文件夹中，未安装到当前项目配置的虚拟环境导致依赖引用未解析。

#### 修改建议

xdevice包需要安装到当前项目配置的虚拟环境中，才能解析引用‘devicetest’。

- 方式一：在当前项目配置的虚拟环境安装xdevice包。打开Terminal执行命令，以下版本号仅做示例，请以实际版本号为准：
  python -m pip install xdevice-5.0.7.200.tar.gz
  python -m pip install xdevice-devicetest-5.0.7.200.tar.gz
  python -m pip install xdevice-ohos-5.0.7.200.tar.gz
  python -m pip install hypium-5.0.7.200.tar.gz
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/J9yKT7mpQ-K-PH-mwxEwbQ/zh-cn_image_0000002658928655.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACC496562091C3B72BDF50A1AE9F8265C6F13CC1F2771822064467FEC8BE65E7)
- 方式二：切换已经安装xdevice包的虚拟环境。
  打开PyCharm点击“File” > “Settings”在“Project:YourProjectName” > “Python Interpreter”。右侧Python Interpreter下拉框中选择了已安装xdevice包的解释器，点击OK保存设置关闭窗口。PyCharm将会自动切换到选择的虚拟环境，并且所有包管理和运行配置都会基于这个新的解释器。
  此时命令行查看方式需要重启PyCharm。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/NH_0qOYTSu-XVsilATirmw/zh-cn_image_0000002628409432.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1DA7E61B816B8B3FFC1574436DC9051CC1D8534A970E0AFE235C6924D36BAC1)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/KhwwOVAARSqnIcvNinWpww/zh-cn_image_0000002658808699.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C54599DC962A580F29F6FD6A23DCA845A20DC1EAAD82FB89CB97AC66E91BB2C)

#### 常见FAQ

Q：如何卸载xdevice？

A：cmd执行命令：python -m pip uninstall hypium xdevice xdevice-devicetest xdevice-aosp xdevice-ohos -y
