---
title: "如何对指定的页面进行压测"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-exploration-test-10
fileName: faqs-app-exploration-test-10
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 探索测试 > 应用探索测试"
updated: "2026-10-27 03:15:31"
---
# 如何对指定的页面进行压测

#### 问题现象

如果希望对指定的页面进行稳定性测试或者压力测试，那么具体该如何操作呢？

#### 背景知识

[DevEco Testing](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/deveco-testing)是一款专项集成测试工具，提供了多项测试能力，支持一键执行测试任务，同时提供了测试报告和分析，辅助开发者发现应用和产品问题，提升应用质量。

#### 解决方案

1. 已完成DevEco Testing的下载和安装。
2. 打开DevEco Testing工具，点击实用工具->应用图谱管理工具->创建图谱->空白图谱，填写图谱名、选择设备和应用包名，点击创建图谱。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/Wzvd6g_fQDScOH0n7-Twnw/zh-cn_image_0000002628563138.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3CAB7209463B5D3C4E9A26A703F9ECAEC79672C8B831F3B7E526A5B6B87E7E7)
3. 点击新增特性按钮，输入特性名称和特性描述（非必填），点击提交按钮；选择已有特性，点击新建场景路径按钮，设置场景名称，选择投屏设备，点击窗口中的“+”号添加步骤，选择通过屏幕录制添加，通过在左侧投屏设备的区域内，执行点击、滑动或者右键弹窗输入文本动作，添加相应的场景步骤，点击保存按钮完成场景创建。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/522VCZVmTIahgxGZntcoLg/zh-cn_image_0000002658922461.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=B23D7525E8DC75BF6052454AB8284E08E6A6FC8F5DC01B2D2D663CB8BD6A5BE1)
4. 点击调试，查看实际执行页面与图谱指定路径是否一致。如果不一致，可以进行场景路径编辑。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/wLTjRRirSe6fK_I7NT05gQ/zh-cn_image_0000002628403248.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B94E8A5C4BA5E7C2A357D70BC4B4A32F57631F123ED1CA2909C43093E154241)
5. 点击DevEco Testing工具的探索测试->应用探索测试->创建任务->选择测试设备、选择应用、定义测试时长->模式类型选择“场景压测”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/Pa6sf6B5RRuh8cuzL2nonQ/zh-cn_image_0000002658802513.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=846550C07C79E1008F20F9BDF7388D12747894B84FE090A7B54C4A531EC82038)
