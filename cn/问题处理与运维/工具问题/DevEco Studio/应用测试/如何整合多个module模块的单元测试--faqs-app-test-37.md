---
title: "如何整合多个module模块的单元测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-37
fileName: faqs-app-test-37
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:15:04"
---
# 如何整合多个module模块的单元测试

#### 问题现象

在开发多module模块项目时，如果多个模块均开发单元测试，如何将不同模块的单元测试进行汇总执行，达到快速验证的效果。

#### 背景知识

[Local Test](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-local-test)：测试用例存放在Test测试目录下，不需要运行在设备或模拟器上。Local Test支持ArkTS语言，仅支持Stage模型，不支持测试C/C++方法及系统API。

#### 解决方案

如果要联合多个Local Test进行集中测试验证，需要创建Compound并关联上所有的Local Test测试用例，直接运行Compound即可对所有的Local Test进行测试验证：

1. 在工具栏主菜单点击Run->Edit Configurations。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/157zENrIQc-cM0VpSeWB5g/zh-cn_image_0000002675023655.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8D03EEDF2225B1BCFB292B22C35BEA8AB5A316080D9A39964DDEED661CE5D42)
2. 点击Add New Configuration，即左上角的+，选择Local Test，给所有要测试的模块创建LocalTest。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/XloFEZvoTQ-zK8RcsxGBZA/zh-cn_image_0000002644943828.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F256E3B4F10C6544B160F03F9E65C165F6BE1F66BF75A9C62E781181BC48C201)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/oaoOUuu5S_6N9foPrA1bAQ/zh-cn_image_0000002675103535.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF066CB231AE9AF68EC72AB0773FF87E14E5540F06A1D525F0E15883E9D224EF)
3. 点击Add New Configuration，即左上角的+，选择Compound，创建Compound复合类型将多个子SDK的所有单元测试都加进去，之后再点击应用，点击确认。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/rS0UOT_oRZqY495HS8aovw/zh-cn_image_0000002675103933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDC264BB6872A238FE22538B3D70A673E8C4059B583205685E252AA6935EC9BE)
4. 选中刚才编辑好的复合类型名称，点击运行即可执行整合的单元测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/6ttIRHkOT7CfgaT2kpTh1Q/zh-cn_image_0000002645104202.png?HW-CC-KV=V1&HW-CC-Date=20261205T121405Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADB661B91BA5F5293B654F25EBE3D44CEA4252CDAD7ACEB9169001C7753504E0)

#### 常见FAQ

Q：单元测试报告，是否支持输出lcov.info格式文件，或者可以转化为lcov.info格式？

A：单元测试报告目前只有html+json格式。

Q：多个module如何进行单元测试，测试代码希望能够复用？

A：多个module按照正常用例编写，测试代码如果不涉及mock，按照正常重构方法进行提取。
