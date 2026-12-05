---
title: "测试结束后hilog日志一栏显示“-”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-regression-test-16
fileName: faqs-regression-test-16
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 回归测试"
updated: "2026-10-27 03:15:28"
---
# 测试结束后hilog日志一栏显示“-”

用户手动停止任务后，Hypium进程会直接关闭，不会生成hilog。如果任务正常结束时缺少hilog，请确认test包中config文件夹下的user_config.xml文件中的devicelog参数设置为ON。如果没有，请添加该参数，重新打包即可解决。
