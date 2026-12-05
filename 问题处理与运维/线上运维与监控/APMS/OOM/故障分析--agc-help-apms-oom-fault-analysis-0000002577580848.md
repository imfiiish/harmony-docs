---
title: "故障分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-oom-fault-analysis-0000002577580848
fileName: agc-help-apms-oom-fault-analysis-0000002577580848
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > OOM"
updated: "2026-10-09 13:46:59"
---
# 故障分析

OOM通常指应用向ArkTS虚拟机申请内存时，系统检测出内存超过一定阈值进而导致的异常退出。

主页面提供问题列表及趋势分析等功能；问题列表页面提供全方位的故障筛选能力，支持应用版本、系统版本、机型、时间等维度过滤能力；同时提供OOM率、OOM次数、OOM设备数的趋势分析能力；Top问题列表基于故障特征进行聚合，提供多个维度的聚合列表，默认基于故障发生次数排序，方便开发者聚焦头部问题快速提升应用质量。

#### 问题筛选

在OOM的问题列表中支持多维度的问题筛选能力，主要支持以下的条件过滤：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/dITNvxkMRzyj4k5k3_6B3g/zh-cn_image_0000002718930096.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF02D30319E5276FA5DDE139A47612BE11815B160628F30A28E2F4295C5A7404)

以下为OOM故障图表对应的筛选条件说明：

| 筛选条件 | 说明 |
| --- | --- |
| 应用版本 | 应用的版本号 |
| 系统版本 | 应用运行的系统版本 |
| 设备型号 | 设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro” |
| 时间范围 | 筛选数据的时间段，支持以下数据聚合粒度： 天：最长跨度30天，时间支持按天调整小时：最长跨度7天，时间支持按小时调整分钟：最长跨度2天，时间支持按分钟调整 |
| 系统发布类型 | 鸿蒙OS系统的发布类型，候选值如下： Canary：早期预览版本Beta：公开发布的测试版本Release：正式发布版本 |
| ROM版本 | 应用适配的系统版本 |
| 故障原因 | 应用故障原因分类 |
| 进程名称 | 应用的运行时的进程名称 |
| 应用在前台 | 故障发生时，应用是否处于前台 |
| 故障指纹 | 系统侧基于故障特征生成的ID，非唯一主键，可以用于辅助查询相似问题。 |

#### 趋势分析

提供OOM率、OOM次数、OOM设备数的趋势分析能力，鼠标移动到折线时展示对应时间的故障数据，当前支持天级数据查看。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/8WDD_jupTzqmZXkMF2iD_Q/zh-cn_image_0000002719090016.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEEA14A9612DA7DC797DBA163068200BD797461A3653B57CDF9E958FFA634C2C)

#### 崩溃信息详情

#### TOP问题列表

在时间范围与筛选维度的条件下，所有崩溃日志按照崩溃摘要进行聚合，展示了故障特征ID、问题定界、故障类型、错误类型、故障模块、发生次数(占比)、影响设备(占比)，分配内存大小，同时支持查看问题详情，问题备注及状态处理，每页10条翻页，聚合结果展示内容具体说明如下：

- 问题特征ID：基于故障类型、错误类型、故障模块维度信息进行哈希生成特征ID，用于问题聚合。
- 问题定界：基于故障模块及专家规则分析给出问题定界结论，初步定界为应用问题或系统问题。
- 故障类型：崩溃类问题包含JS_ERROR和CPP_CRASH两大类异常。
- 错误类型：应用出现崩溃问题时reason中返回的异常信号，如SIGSEGV 是内存访问违规的“死刑判决”信号。
- 故障模块：给出问题的关键堆栈或问题原因，一般为应用的业务堆栈。
- 发生次数：指定筛选条件下同一聚合根因的问题出现的次数。
- 影响设备：指定筛选条件下同一聚合根因的问题出现的设备数。
- 分配内存大小：基于根因聚合后提前最后分配的内存，取聚合后最大值作为该问题的分配内存，关注一次性分配内存较大的问题。
- 起止版本：给出该问题最早出现的版本及最后出现的版本，方便开发者识别是否为新增问题。
- 问题状态：用户可以给聚合的问题设置处理状态，包括“未处理”，“已忽略”，“处理中”，“已修复”。
- 优先级：设置问题的优先级，包括“高”，“中”，“低”。
- 问题备注：针对问题进行备注描述。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/6gKXjdbTQA-Thb7M-ZkHqA/zh-cn_image_0000002748529921.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=42D93E8301EFD685BF9A6FFB733B7DC0D0164DEDD47E06AC62636E462AA2C8D1)

#### 问题详情

#### 问题概要

给出该类问题的聚合信息，包括问题特征ID、错误类型、异常描述和故障模块。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/-RlTYTUAQea0UT9jlyNMSw/zh-cn_image_0000002718930102.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D89373EE64561AA031450E2CC1F7ACE94EDF9FC15EBA68B28780A2F5D27975C)

#### 筛选条件

问题详情页面支持与故障分析页面相同的过滤筛选能力，用户点击聚合列表查看问题时，默认携带父页面的过滤条件；同时支持在详情页面进行条件修改(基于问题特征ID为必要条件)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/0ApTM-AwRLOv_Tb4xo1kAw/zh-cn_image_0000002719090018.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6D06AAFB54CBA968166BE37908C7846FB98E727C03BA025BE412DAEF1E6C129)

#### 问题列表

聚合问题列表按时间排序(最近)，包含故障发生时间、应用版本、ROM版本信息，点击该问题右侧展示问题的详细信息，每页展示10条数据，支持翻页功能。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/oS4vnSKFT9WAQX2NDI3vBg/zh-cn_image_0000002748609999.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3A5351FA43E20D12158C83E8B77D15B9FBCE8FF5526F0FEEC2E801843E09B90)

#### 分析报告

分析报告展示该问题的基础信息，包括故障时间、应用版本、系统版本、设备型号等，同时给出故障详情，故障详情中包含崩溃原因、修复建议、堆栈信息及现场数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/qMH-aliSTU6siVsPUVWhAw/zh-cn_image_0000002748610001.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=209BD6CF119643E478992181F6F2F771FFB547AB5F60A84FF386CCD67E8C51F4)

#### 堆栈信息

堆栈信息详细展示当前崩溃问题堆栈，是分析解决崩溃问题最直接的信息。原始堆栈经过结构化处理，FFRT等相似线程进行聚合，同时支持对每个线程堆栈进行展开及收起，开发者聚焦在故障线程的堆栈进行分析定位；通过颜色标识应用函数及系统函数，同时支持线程名称、Tid、函数名搜索。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/oSSVstRATcWnGpzz8BDpaw/zh-cn_image_0000002748529919.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=53BC50135E81243602EA95B238A7FB0D299AC1EA92F2692CAAAE11ABD0DB053D)

#### 现场数据

页面跟踪

页面跟踪给出了应用崩溃前用户页面操作的流程，默认保留前条记录，开发者可“[通过调用SDK接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#appcrashpolicy24)”实现所有页面切换的记录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/CWVVpA7JSvqamen3HtTsqA/zh-cn_image_0000002719090014.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAB3E0BE432A49287AA7640E5C330A4090F31DDA6DBEAA97644DCFC0EE918767)
