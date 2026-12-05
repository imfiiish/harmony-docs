---
title: "测试报告中，用例执行详情为红色，且无数据是什么原因"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-scenario-based-performance-test-13
fileName: faqs-scenario-based-performance-test-13
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 专项测试 > 场景化性能测试"
updated: "2026-10-27 03:15:31"
---
# 测试报告中，用例执行详情为红色，且无数据是什么原因

报告中用例详情表头为红色，表示用例未能成功执行。可以点击报告右上角的执行日志查看具体的错误信息。常见的失败原因包括：用例抛出未捕获的异常、待测应用未安装、设备断开连接等。建议先在PyCharm中运行和调试脚本，确保脚本能够顺利执行，然后再使用DevEco Testing进行正式测试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/6frGtCrFRWytNbY3xQKfYQ/zh-cn_image_0000002624478982.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC02679E1C73CA754A91785B715F159CA55B8CB5D14EF985E560CBBE62887B50)
