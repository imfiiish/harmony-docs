---
title: "导入DevEco Testing的检测报告进行诊断"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-app-analyzer-testing
fileName: ide-app-analyzer-testing
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 应用与元服务体检"
updated: "2026-11-28 01:33:58"
---
# 导入DevEco Testing的检测报告进行诊断

从DevEco Studio 6.0.0 Beta3版本开始，支持在DevEco Testing中进行性能相关测试生成检测报告后，导入到AppAnalyzer进行诊断和分析，获得可能的故障原因并生成体检报告。

#### 前置操作

体检前，请先在DevEco Testing中测试并导出检测报告，具体操作方式请参考[性能基础质量测试](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/performance-testing#section12324184817324)或[场景化性能测试](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/performance-testing#section8642101711299)。

#### 进行体检

由于DevEco Testing和AppAnalyzer在检测能力、检测方法以及场景识别上存在差异，所以通过DevEco Testing检测并导入AppAnalyzer诊断和直接通过AppAnalyzer检测并诊断，检测和诊断结果会出现不一致的情况。

#### DevEco Studio 6.0.1 Beta1及以上版本

1. 点击菜单栏Tools > AppAnalyzer，打开AppAnalyzer页面，点击底部History，点击右上角的Import > Testing Report，根据界面提示，确保即将导入的检测报告满足相关要求。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/GM6dJRI-Ry2h0dJKT4ZEDw/zh-cn_image_0000002793022926.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=E978CC94B1280FA82801B2D49B42017E3F17E94DF67B64479AE82579B5CA2171)
2. 选择从DevEco Testing导出的报告（zip文件），点击OK后，等待AppAnalyzer导入数据并对问题进行诊断分析。AppAnalyzer仅支持对DevEco Testing中的部分指标进行诊断，具体请参考检测指标。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/P6_6xnjcT9GtuciB1AfeqQ/zh-cn_image_0000002821742863.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=350D9D6EFF179B792EA905B12FFA1E4AFA4FE1010E7893AEFBCC588DB277CD07)
3. 诊断完成后，查看测试报告如下。
  - 源文件、调优文件（包含trace文件和调用栈文件）或snapshot文件、时间戳等：点击源文件可跳转到问题源码，点击调优文件或snapshot文件支持直接拉起性能分析工具Profiler并导入性能检测的问题数据进行调优分析，点击时间戳可以打开Profiler并定位到问题发生的时间范围。
  - 分析文档：点击链接可跳转至官网文档，参考文档对检测出来的问题进行分析。
  - 优化建议：针对可能的故障原因，给出对应的最佳实践，点击链接可跳转至官网文档。
  从DevEco Studio 6.0.2 Beta1版本开始，如果在体检中遇到问题，可点击报告右上角的**User Feedback**向我们反馈。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/AEHuHhEJQYOp-hwS_tksKA/zh-cn_image_0000002821822863.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=F02C96D3193631DA39A3CCA53032A2612CFF3F7699E30DEB59D7EF89F6FD62F7)

#### DevEco Studio 6.0.1 Beta1以下版本

1. 点击菜单栏Tools > AppAnalyzer，打开AppAnalyzer页面，点击底部历史记录按钮，进入历史记录页面。
2. 点击右上角的检测报告导入按钮，首次测试时，请根据AppAnalyzer的指引，下载Python及三方库，并根据界面提示，确保即将导入的检测报告满足相关要求。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/ybgO41eYRpmUzWjdk0SYRw/zh-cn_image_0000002793022920.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8F84FE33C156A441899C00B6CE1164B47123E09AEBC2ABBF3056D4EC1C148C3)
3. 选择从DevEco Testing导出的报告（zip文件），点击确认后，等待AppAnalyzer导入数据并对问题进行诊断分析。AppAnalyzer仅支持对DevEco Testing中的部分指标进行诊断，具体请参考检测指标。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/06P-YN3kSeyN7S_q5BVc2w/zh-cn_image_0000002821742865.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E2000FEB80E868B91501281C50C1925768EE9FBD2CB3C5F3F05B614723F3A10)
4. 诊断完成后，查看测试结果如下。
  - 测试报告：测试结果的汇总信息，点击详情链接可跳转到对应场景的详情报告。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/fjFkfjFLT6qQ57218JEDCQ/zh-cn_image_0000002821742857.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FB091DC93BA39EFEFB66F4825F47B64B12F16EE3D6048AB2E5F76BEA34DACBD)
  - 详情报告：给出详细的测试结果、可能的故障原因和对应的优化建议。
    - 开始/结束页面、时间戳、调优文件（包含trace文件和调用栈文件）或snapshot文件等：点击开始/结束页面可跳转到问题源码，点击时间戳可以打开性能分析工具Profiler并定位到问题发生的时间范围，点击调优文件或snapshot文件支持直接拉起Profiler并导入性能检测的问题数据进行调优分析。
    - 分析文档：点击链接可跳转至官网文档，参考文档对检测出来的问题进行分析。
    - 优化建议：针对可能的故障原因，给出对应的最佳实践，点击链接可跳转至官网文档。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/kJmkvzztS0OGedTOzNcWGg/zh-cn_image_0000002792862960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=B18E665FE6E02044E5466CAC56F4DD1127E7D717C2F5322E91B1B01F3C1CA708)
  由于DevEco Testing和AppAnalyzer在检测能力、检测方法以及场景识别上存在差异，所以通过DevEco Testing检测并导入AppAnalyzer诊断和直接通过AppAnalyzer检测并诊断，检测和诊断结果会出现不一致的情况。

#### 检测指标

AppAnalyzer会将DevEco Testing测试用例的操作归类为以下场景，仅支持对部分指标进行诊断，具体如下。

| 场景 | 检测指标 |
| --- | --- |
| 页面间转场 | 点击响应时延 |
| 点击完成时延 |  |
| 转场卡顿率 |  |
| 页面滑动 | 滑动响应时延 |
| 滑动卡顿率 |  |
| 冷启动 | 完成时延 |
| 页面内转场 | 滑动响应时延 |
| 点击响应时延 |  |
| 点击完成时延 |  |
| 滑动卡顿率 |  |
| 起播时延 |  |
