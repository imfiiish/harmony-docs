---
title: "应用上架审核稳定性驳回日志获取问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/appgallery-kit-faq-0009
fileName: appgallery-kit-faq-0009
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 应用市场服务（AppGallery Kit） > 常见问题"
updated: "2026-11-11 06:52:21"
---
# 应用上架审核稳定性驳回日志获取问题排查

**Q：应用上架因为稳定性等原因审核被驳回，应用如何获取到被驳回原因的日志来定位问题，HarmonyOS是否提供用来检测应用稳定性的工具？**

A

：处理方式如下：

- 在互动中心查看是否有日志附件，若没有找到相关日志，可在互动中心召唤人工咨询处理应用审核问题。
- 使用Deveco Testing进行稳定性测试，根据稳定性测试日志定位问题。
- 使用云测试进行稳定性测试，提供长时间遍历测试及随机测试，以检测应用在华为手机上的崩溃、冻屏、内存泄漏、进程（线程）限制、文件资源限制等稳定性问题。
