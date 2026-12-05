---
title: "元服务初始化会报错：resourceManager of undefined"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-88
fileName: faqs-technology-88
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:28"
---
# 元服务初始化会报错：resourceManager of undefined

#### 问题现象

在进行元服务开发时，新建初始工程或启动元服务后，DevEco Studio的HiLog控制台中会出现连续的错误或警告日志，核心报错信息如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/TC3EbYwtQx2MDD1kIAuWgw/zh-cn_image_0000002658797845.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=064CF9F06F0B04A619CBF31FB33D20F3AA6313FDE76AB375350D7B8D05E72546)

同时，日志中通常会伴随多条底层状态同步的回调打印（如setCustomCallback notifyBgColor、setCustomCallback notifyMenuSafeArea等）。

#### 解决方案

此现象在早期版本中呈现为Error级别日志，在6.0商业发行版本中已降级为Warn级别。该现象仅体现为控制台日志打印，完全不影响元服务的界面渲染、编译构建与实际业务运行。

此日志为底层框架在特定生命周期下的异步时序问题，并非业务代码缺陷，开发者无需关注此日志，直接忽略即可。
