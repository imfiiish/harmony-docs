---
title: "故障分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-appfreeze-fault-analysis-0000002608180245
fileName: agc-help-apms-appfreeze-fault-analysis-0000002608180245
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 应用冻屏"
updated: "2026-10-09 13:46:59"
---
# 故障分析

应用冻屏涵盖应用主线程超时、应用输入响应超时两类问题，主页面提供问题列表及趋势分析等功能；问题列表页面提供全方位的故障筛选能力，支持应用版本、系统版本、机型、时间等维度过滤能力；同时提供应用冻屏率、应用冻屏次数、应用冻屏设备数的趋势分析能力；Top问题列表基于故障特征进行聚合，默认基于故障发生次数排序；TOP耗时函数通过采样栈日志聚合出高频业务函数，方便开发者聚焦头部问题快速提升应用质量。

#### 问题筛选

在应用冻屏的问题列表中支持多维度的筛选能力，主要支持以下过滤功能：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/noJEp3T4ToS9ZFXEh16Yhw/zh-cn_image_0000002748609055.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=F09B9AD1021DDD66B88AEC77416C6EACCA33E0EEB4890A52F27F696C34A29B4B)

以下为应用冻屏故障图表对应的筛选条件说明：

| 筛选条件 | 说明 |
| --- | --- |
| 应用版本 | 应用的版本号 |
| 系统版本 | 应用运行的系统版本 |
| 设备型号 | 设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro” |
| 时间范围 | 筛选数据的时间段，支持以下数据聚合粒度： 天：最长跨度30天，时间支持按天调整小时：最长跨度7天，时间支持按小时调整分钟：最长跨度2天，时间支持按分钟调整 |
| 系统发布类型 | 鸿蒙OS系统的发布类型，候选值如下： Canary：早期预览版本Beta：公开发布的测试版本Release：正式发布版本 |
| ROM版本 | 设备终端当前运行的操作系统固件版本 |
| 故障原因 | 应用冻屏的故障原因分类 |
| 进程名称 | 应用的运行时的进程名称 |
| 应用在前台 | 故障发生时，应用是否处于前台 |
| 故障指纹 | 用于识别和汇聚同类应用冻屏问题的唯一标识 |

#### 趋势分析

提供应用冻屏率、应用冻屏次数、应用冻屏设备数的趋势分析能力，鼠标移动到折线时展示对应时间的故障数据，当前支持天级数据查看。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/d8g23hlWTCCZcH48XQqgKw/zh-cn_image_0000002748609059.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8DAFE3CB5EC965EDA99CBA7B3C6DC82453DE9B924D9384160D83A0E243475AD)

#### 应用冻屏信息详情

#### TOP问题列表

在时间范围与筛选维度的条件下，所有应用冻屏日志按照问题摘要进行聚合，展示了故障特征ID、问题定界、故障模块、冻屏类型、发生次数(占比)、影响设备(占比)、起止版本，同时支持查看问题详情；支持翻页每页10条聚合故障，聚合结果展示内容具体说明如下：

- 问题特征ID：基于故障类型、错误类型、故障模块维度信息进行哈希生成特征ID，用于问题聚合。
- 问题定界：基于故障模块及专家规则分析给出问题定界结论，初步定界为应用问题或系统问题。
- 冻屏类型：目前支持应用主线程卡死超时、应用输入响应超时两类问题。
- 故障模块：给出问题的关键堆栈或问题原因，一般为应用的业务堆栈。
- 发生次数：指定筛选条件下同一聚合根因的问题出现的次数。
- 影响设备：指定筛选条件下同一聚合根因的问题出现的设备数。
- 起止版本：给出该问题最早出现的版本及最后出现的版本，方便开发者识别是否为新增问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/nAcc1lqeS1GGle0XOVmD3g/zh-cn_image_0000002719089076.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=8315FB4A488845F7C105447887F2FD2108CCE89FA004D7DC4B28C012D24CFA4E)

#### TOP耗时函数

通过采样栈聚合出耗时业务函数，开发者针对该函数进行性能优化可以减少整体卡死问题的出现概率，快速降低故障数；展示了耗时函数的函数名(文件名)、故障出现次数、采样栈调用次数、总耗时、最大耗时等信息，同时支持查看对应的问题列表。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/4clRngFSS4OiYb7lgOuubQ/zh-cn_image_0000002719089078.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FD3BB7140AF3EFB508274FBADB4AE26C99280DE8322FD08D48A660BA81D413B)

#### 问题详情

#### 问题概要

给出该类问题的聚合信息，包括问题特征ID、错误类型和故障模块。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/MIBIDogKQtam9YbN-BXOcQ/zh-cn_image_0000002718929152.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=037A4CC20F5A85EB3ADE80A9D5A6BDAFCFE8D5803AEAB3A231F36A93E38815A5)

#### 筛选条件

问题详情页面支持与故障分析页面相同的过滤筛选能力，用户点击聚合列表查看问题时，默认携带父页面的过滤条件；同时支持在详情页面进行条件修改(基于问题特征ID为必要条件)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/r6pFPtcHRX2lJz2An-dxwg/zh-cn_image_0000002748609065.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=B77B3A5C7B134F159C6FEE2FC36868560CFADD600E54D24E11C3F99DFF8C6C87)

#### 问题列表

聚合问题列表按时间排序(最近)，包含故障发生时间、应用版本、ROM版本信息，点击该问题右侧展示问题的详细信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/l52_aAzLScO3fXCp23LExw/zh-cn_image_0000002719089080.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAC81DB1D510060C3D6C1BC56F9C0915DD696EBFAB6437DE0744CB592F37DF4F)

#### 分析报告

分析报告展示该问题的基础信息，包括故障时间、应用版本、系统版本、设备型号等，同时给出故障详情，故障详情中包含分析概要、证据链、现场数据及采样栈日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/CTBIpdXDT52l9BQjLFsJQA/zh-cn_image_0000002719089082.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=2998E0EF926BA76909814C3795BC38C7AF7CC90E50E64399CAEF35366FBC4E8E)

#### 证据链

证据链综合展示故障卡死的相关信息，如可用内存异常、执行任务耗时长等内容，点击“查看详情”可快速跳转查看更多信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/HNhdA2BsQDm6nXdkJAP21g/zh-cn_image_0000002719089072.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F4C53264CCFDE0BEF7B32B4F8EEC5C42D3718B58D3D361A713DFE3B4FA60B90)

#### 现场数据

#### 堆栈信息

堆栈信息默认展示应用主进程的堆栈，如果有通信链，点击通信链上的进程可以切换查看不同进程的堆栈。对除故障线程和主线程外的其他线程，按同名或同类型统计聚类了线程，默认收起点击后可展开。

堆栈默认展示原始堆栈，点击还原堆栈根据提示上传符号表后，即可看到还原后的堆栈。默认只展开第一个线程的堆栈，通过展开堆栈可以快速展开和收起当前页的堆栈。默认收起系统堆栈，点击展开系统堆栈可以快速展开和收起当前页的系统堆栈。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/r4sjWYQLSlOLXDQwiJ__iA/zh-cn_image_0000002748609061.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBFB3B63270EBC9F086684DDF5D06C761077CD62065A328DA27D44AAC8F91932)

#### 页面跟踪

页面跟踪给出应用崩溃前用户页面操作的流程，默认保留前条记录，开发者可通过“[调用SDK接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#appcrashpolicy24)”实现所有页面切换的记录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/x2Gz97HRRyurlOwHv8A0tQ/zh-cn_image_0000002718929154.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AEC9A5DA8622D4A8BE5428340B66A8994DD0687AD05694F7A87AA703D01DF09)

#### 采样栈日志

#### 火焰图

为了让用户高效聚焦到采样栈日志特征，平台对采集到的原始日志进行聚合处理，即从根节点开始统计每一层栈出现的次数，并生成了火焰图，由于调用栈采集的为连续时间内的执行情况，因此按照栈底往上，将相邻相同的帧进行合并，便可以将调用栈作为调用树，其中每个节点表示对应方法的执行耗时。默认展示原始堆栈，并通过颜色可以方便的区分系统函数及应用函数，用户重点查看红色标识的出错函数。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/9GRuMVxcS1azNfbIAjPzpA/zh-cn_image_0000002718929162.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EEEA8F38C48B74FDB1200C67FB7D93A6E966E9AE5AB30D3DE38887F43633E0E)
