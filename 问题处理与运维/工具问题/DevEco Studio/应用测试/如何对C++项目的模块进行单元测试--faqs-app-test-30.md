---
title: "如何对C++项目的模块进行单元测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-30
fileName: faqs-app-test-30
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:14:59"
---
# 如何对C++项目的模块进行单元测试

#### 问题现象

创建一个Native C++项目，新建一个HSP模块，如何对此模块进行单元测试呢？

#### 解决方案

从DevEco Studio 6.0.0 Beta5版本开始，支持[测试C++代码](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-instrument-test#section1617524564017)，由于C++的测试so无法直接在设备上运行，需要通过[Node-API](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/napi-introduction)的方式拉起，即通过ArkTS/JS语言拉起C/C++测试用例。

- 创建Native C++工程：在DevEco Studio中New > Create Project，选择Native C++模板，点击Next，选择API版本，设置好工程名称，点击Finish，创建得到新工程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/qADZuNK8SYuPIpO1tIcfuQ/zh-cn_image_0000002628569516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=228F91DBE15DBA1061DBD80EB799E9357AB8B05874074FD5EB66D97CCFB9FC17)
- 创建HSP模块：鼠标移到工程目录顶部，单击鼠标右键，选择New > Module，选择Shared Library，并在“Configure New Module”页面中输入模块名，图中为library，启用“Enable native”选项。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/bf9KlmFRTYKGmZPNHLpDDA/zh-cn_image_0000002658928839.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=1702E4A13F9553BACCDC9CAADD61AFFB22A5C6742794A48B69EAE6FC41359545)
- 在HSP模块library中进行C++测试，参考测试C++代码，鼠标右键单击工程目录“\library\src\ohosTest”目录，选择New > C/C++ File(Napi)，在ohosTest下生成cpp测试目录，在工程目录“\library\src\ohosTest\ets\test”下实现单元测试代码。
