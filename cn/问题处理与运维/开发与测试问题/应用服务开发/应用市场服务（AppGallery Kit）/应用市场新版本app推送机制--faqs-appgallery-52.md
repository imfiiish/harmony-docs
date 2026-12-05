---
title: "应用市场新版本app推送机制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-appgallery-52
fileName: faqs-appgallery-52
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 应用市场服务（AppGallery Kit）"
updated: "2026-10-27 03:02:34"
---
# 应用市场新版本app推送机制

#### 问题现象

应用市场有更新且应用没有启动就会更新，这个更新检测是拉还是推，如果是推，推送机制是什么？

#### 解决方案

应用市场会根据设备网络情况、电量等因素，在闲时给开了自动更新的设备进行应用更新。通过任务机制触发拉取更新，并非对所有设备同时主动推送更新。
