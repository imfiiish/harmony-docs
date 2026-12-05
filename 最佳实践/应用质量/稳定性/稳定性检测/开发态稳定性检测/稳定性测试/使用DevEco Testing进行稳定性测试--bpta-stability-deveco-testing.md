---
title: "使用DevEco Testing进行稳定性测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-deveco-testing
fileName: bpta-stability-deveco-testing
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性检测 > 开发态稳定性检测 > 稳定性测试"
updated: "2026-11-30 08:03:37"
---
# 使用DevEco Testing进行稳定性测试

本文介绍DevEco Testing为HarmonyOS NEXT应用开发者提供的稳定性测试服务，涵盖稳定性基础质量测试和应用探索测试。稳定性基础质量测试依据HarmonyOS NEXT稳定性测试建议，提供应用稳定性基础检测能力，帮助开发者快速上手稳定性测试。应用探索测试采用基于专家经验的智能遍历方法，驱动测试高效执行，构建应用专属测试模型，帮助开发者有效识别应用故障。

**图1** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/DwIIeMQ6TFig5XKWFR1LxQ/zh-cn_image_0000002792090977.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=96E7868A5035A276A51179547147F7CA6D7F0232033FD9241259E36AB65A0720)

#### 稳定性基础质量测试

**稳定性基础质量测试：**根据应用稳定性建议，检测应用运行过程中是否存在应用崩溃、资源过载、内存泄漏等异常情况。

**创建任务**

进入DevEco Testing客户端，在左侧菜单栏选择“测试服务”，点击“稳定性基础质量测试”服务卡片，即进入任务创建界面。按需配置任务参数，点击创建任务即开始测试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/Sh6aDX8lQW-lmb9AmLZR4g/zh-cn_image_0000002475040597.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FCA0EB0C5357F1404DF9198B0B4790A80F31BD5029D0DD1DEFEECA9340B9A93)

任务名称：用于标识任务，工具会根据时间生成默认任务名，支持自定义修改。

备注信息：按需填写任务备注信息，便于快速筛选报告。

测试设备：选择一个待测设备和待测应用。系统版本支持 HarmonyOS 6.0 及以上版本。

选择应用：可选择测试设备上已安装的应用；或安装新的应用，即在测试设备上安装新的应用包。

是否卸载应用：选择卸载应用后，测试时会进行卸载无残留检测，测试任务结束后将自动卸载被测应用。

是否开启多线程检测：打开后，系统支持检测应用多线程安全问题（例如：多个线程并发写入操作）。

是否开启[配置HWASan](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-hwasan-detection#section10791454125320)时同步开启的MemDebug模式：打开开关以后，会打开被测应用的内存越界检测开关，可以辅助发现和定位内存越界类问题。

**稳定性基础质量测试最佳测试时长建议设置为8****小时。**

**测试执行**

创建任务后，将会跳转到执行页，进入测试环境初始化阶段。待测试环境初始化完成，待测应用被启动。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/jlRamre2SiqVUafZsEnKIw/zh-cn_image_0000002475126385.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=5ADED1C617A8A530FDBBBB0B8B1CCD2F5CC6EB350FFFAE95841B4200FAC14577)

测试过程中，在测试页面可以看到测试进度、检测状态、实时投屏及执行日志。

**查看报告**

测试完成后，自动生成测试报告。报告包含任务信息、结果统计、检测规则。

任务信息中，可查看当前应用信息、任务执行时长及详细的环境参数（配置信息及环境信息），点击打开目录按钮支持导出HTML的报告文件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/P_xhb3TKTyir2w4n6wpl-w/zh-cn_image_0000002475127285.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA6EF08B97EB50656B15DEAF844170E8DD70ABEB2D82BD648B025278CE954BC5)

测试概览中，包含结果统计及检测规则，可直观查看本次任务中，测试项检测结果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/nzJMM3UgTLGV4ClTfqW5ig/zh-cn_image_0000002441728014.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=17C909871F3304D3162455F0BAA82B3D0E672C3D4A43C0CE976B537B61678BCA)检测不通过或检测异常的规则项，点击查看详情即可查看异常问题详情，包含检测项概览、测试截图、问题列表。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/2O-WjUVsSlSCx0Ve820r7Q/zh-cn_image_0000002475048409.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C2FADC3674C3A77DDBAFA7F22F959FDC636A65D9C6D133E4A8DEF7FEBF2EA91)点击查看按钮，支持查看测试过程中的日志，用户可结合问题描述及日志详情进一步分析。

更多测试服务详情，请前往DevEco Testing客户端->专项测试->稳定性基础质量测试->任务创建页->测试指南中查询。

更多应用稳定性体验优化建议及问题定位，请查阅：[应用稳定性体验建议](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/experience-suggestions-stability)及[CppCrash问题定位](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/stability-kit-troubleshooting-0008)。

#### 其他专项测试

请参考：[其他测试服务](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/other-test)。

#### 探索测试

请参考：[内存泄漏测试](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/stability-testing#section1896912152183)。
