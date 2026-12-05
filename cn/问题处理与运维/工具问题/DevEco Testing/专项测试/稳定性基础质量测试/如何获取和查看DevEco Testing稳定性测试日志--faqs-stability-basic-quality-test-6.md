---
title: "如何获取和查看DevEco Testing稳定性测试日志"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-stability-basic-quality-test-6
fileName: faqs-stability-basic-quality-test-6
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 专项测试 > 稳定性基础质量测试"
updated: "2026-10-27 03:15:30"
---
# 如何获取和查看DevEco Testing稳定性测试日志

#### 问题现象

使用DevEco Testing进行稳定性测试，执行完成后如何获取和查看稳定性测试日志？

#### 解决方案

[稳定性基础质量测试](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/stability-testing#section1661194962815)日志存在于hilog和faultlog日志中，其中faultlog为Crash时的堆栈日志，hilog是这整个运行过程中的全量日志。

1. 稳定性测试获取日志途径：
  - 稳定性测试报告中检测异常项，详细日志点击查看，如图所示：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/SrUMt-5MQ8uBWv1UHgcjrg/zh-cn_image_0000002632552628.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EF9FA19B99865D3167D86494936F89135C83D12E46F7EC1F04D5E53C1ECBD07)
  - 日志详情-定位日志，点击查看，跳转到对应日志，如图所示：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/IGm9SlumTD-pjrY15bDL8g/zh-cn_image_0000002663031767.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=64B767F1595DB0BE8D7766A3C74D06B65BA9E0FD1C4081E8B716DDC7B7A980F9)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/JZuzQuoETNOI-rtZOmes5A/zh-cn_image_0000002662871817.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F570C6FB876C55FD817B6020FB5C31E246D991B420624452364A995D4C595C0)
  - DevEco Testing稳定性测试，发生内存泄漏，如需获取profiler日志，需要执行测试前在“开发者选项”中打开“系统资源泄漏日志”开关（打开或关闭开关均需重启设备），参考订阅资源泄漏事件。
2. 稳定性日志分析：
  稳定性分析将稳定性划分为地址越界、资源泄漏、应用冻屏（AppFreeze）和应用崩溃四大类。分析方法可参考文档[稳定性分析](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-analysis)。
