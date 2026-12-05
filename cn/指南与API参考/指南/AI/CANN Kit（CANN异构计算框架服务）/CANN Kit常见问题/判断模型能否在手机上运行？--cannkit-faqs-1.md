---
title: "判断模型能否在手机上运行？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-faqs-1
fileName: cannkit-faqs-1
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > CANN Kit常见问题"
updated: "2026-11-30 07:03:56"
---
# 判断模型能否在手机上运行？

通过调用接口[HMS_HiAICompatibility_CheckFromFile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cannkit#hms_hiaicompatibility_checkfromfile)或者[HMS_HiAICompatibility_CheckFromBuffer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cannkit#hms_hiaicompatibility_checkfrombuffer)，传入编译后的模型文件或者模型buffer，如果返回“HIAI_COMPATIBILITY_COMPATIBLE”表示兼容性检查通过，模型可以在手机上运行。
