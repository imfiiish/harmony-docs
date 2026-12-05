---
title: "故障分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-resourceleak-fault-analysis-0000002577660984
fileName: agc-help-apms-resourceleak-fault-analysis-0000002577660984
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 资源泄漏"
updated: "2026-10-09 13:47:00"
---
# 故障分析

资源泄漏目前支持ArkTS内存泄漏，Native内存泄漏、FD泄漏及GPU泄漏，系统检测出内存超过一定阈值进而导致的异常退出，并上报事件及对应的日志。

主页面提供问题列表及趋势分析等功能；问题列表页面提供全方位的故障筛选能力，支持应用版本、系统版本、机型、时间等维度过滤能力；同时提供OOM率、OOM次数、OOM设备数的趋势分析能力；Top问题列表基于故障特征进行聚合，提供多个维度的聚合列表，默认基于故障发生次数排序，方便开发者聚焦头部问题快速提升应用质量。

#### 问题筛选

在资源泄漏问题列表中支持多个维度问题筛选能力，主要如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/OMa0aWpISyGaUZSbKOtFLQ/zh-cn_image_0000002718929436.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C2BBBDF0DADB20DF76F39DCD71107F5AAFA3206BC6AB5160806BE5FC9CE437E)

以下为资源泄漏故障图表对应的筛选条件说明：

| 筛选条件 | 说明 |
| --- | --- |
| 应用版本 | 应用的版本号 |
| 系统版本 | 应用运行的系统版本 |
| 设备型号 | 设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro” |
| 时间范围 | 筛选数据的时间段，支持以下数据聚合粒度： 天：最长跨度30天，时间支持按天调整小时：最长跨度7天，时间支持按小时调整分钟：最长跨度2天，时间支持按分钟调整 |
| 系统发布类型 | 鸿蒙OS系统的发布类型，候选值如下： Canary：早期预览版本Beta：公开发布的测试版本Release：正式发布版本 |
| ROM版本 | 设备终端当前运行的操作系统固件版本 |
| 泄漏类型 | 泄漏的分类类型，候选值如下： MEMORY_LEAK：内存泄漏PSS_MEMORY：Native内存泄漏S_LEAK： JS内存泄漏RSS_LEAK：进程实际占用物理内存泄漏GPU_LEAK：GPU内存泄漏GPU_RSS_LEAK：RSS中GPU部分内存泄漏KERNEL_MEMORY：内核内存泄漏 FD_LEAK：句柄泄漏THREAD_LEAK：线程泄漏 |

- 当前只支持ArkTS泄漏、Native泄漏、GPU泄漏及FD泄漏的问题分析。
- 由于泄漏问题依赖对应日志分析，但端侧日志上报存在限制，可能可分析的故障数少于故障事件数。

#### 趋势分析

提供泄漏率、泄漏次数、泄漏设备数的趋势分析能力，鼠标移动到折线时展示对应时间的故障数据，支持分钟级、小时级和天级数据查看。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/3EPaKhqPS2aWiZAG0lmHHQ/zh-cn_image_0000002748529265.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D69D44775D6BFEFD61B7927D6CCB9A32E3B7BD9206B76F2B2175E36FB200548)

#### 资源泄漏信息详情

#### TOP问题列表

在时间范围与筛选维度的条件下，所有崩溃日志按照崩溃摘要进行聚合，展示了故障特征ID、问题定界、泄漏类型、故障模块、发生次数(占比)、影响设备(占比)，最大泄漏数，同时支持查看问题详情，问题备注及状态处理，默认每页10条翻页，聚合结果展示内容具体说明如下：

- 问题特征ID：基于故障类型、错误类型、故障模块维度信息进行哈希生成特征ID，用于问题聚合。
- 问题定界：基于故障模块及专家规则分析给出问题定界结论，初步定界为应用问题或系统问题。
- 泄漏类型：泄漏问题的分类类型，包括JS_LEAK、PSS_MEMORY、GPU_LEAK和FD_LEAK。
- 故障模块：给出问题的关键堆栈或问题原因，一般为应用的业务堆栈。
- 发生次数：指定筛选条件下同一聚合根因的问题出现的次数。
- 影响设备：指定筛选条件下同一聚合根因的问题出现的设备数。
- 最大泄漏数：该类问题最大的泄漏数量，JS_LEAK、GPU_LEAK、MEMORY_LEAK为内存申请次数，FD_LEAK为文件句柄数。
- 问题状态：用户可以给聚合的问题设置处理状态，包括“未处理”，“已忽略”，“处理中”，“已修复”。
- 优先级：设置问题的优先级，包括“高”，“中”，“低”。
- 问题备注：针对问题进行备注描述。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/BjfzAjLDS4Sodl9aqYsCUw/zh-cn_image_0000002748529279.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EA79C6D7369EB5B7BB8A7186C160FE3EAC596EA265B80DB591A08DAB9B737B1)

#### 问题详情

#### 问题概要

给出该类问题的聚合信息，包括问题特征ID、泄漏类型和故障模块。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/K1HMKgYERH6K19xA_mfyrQ/zh-cn_image_0000002719089350.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=896182040DF11DA6528BC9472218F9086F2CEA3243A655769F2F41C7BE56AB55)

#### 筛选条件

问题详情页面支持与故障分析页面相同的过滤筛选能力，用户点击聚合列表查看问题时，默认携带父页面的过滤条件；同时支持在详情页面进行条件修改(基于问题特征ID为必要条件)，同时支持灰度任务ID过滤。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/faWV7c0OTNS3IIhMTOQpXQ/zh-cn_image_0000002719089366.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=04A17D222467EC12A97DC21C565DC86122544CFB5DB835A172F2348C01E3214F)

#### 问题列表

聚合问题列表按时间排序(最近)，包含故障发生时间、应用版本、ROM版本信息，点击该问题右侧展示问题的详细信息，每页展示10条数据，支持翻页功能。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/Ccsa9sc_QX2QQuneMm9vcQ/zh-cn_image_0000002748529257.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CB9D0811CEE076CB8C4A144862CA959283B9074A26442008A59A9EFC11C68C6)

#### 分析报告

分析报告展示该问题的基础信息，包括故障时间、应用版本、系统版本、设备型号等，同时给出故障详情，故障详情中包含崩溃原因、修复建议、堆栈信息及现场数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/Wae7_HvsS4CPnqiAgT0eFA/zh-cn_image_0000002748609319.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F18020A962093BB6140C74436493FE8D12587644BC67BB329F5AB24464CF178)

#### 证据链

#### ArkTS内存泄漏

**泄漏对象**：分析平台分析出最有可能泄漏的对象，这些对象往往RetainedSize异常的大，或者数量异常的多。点击不同的泄漏对象卡片可切换查看不同的内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/itUVtrksRrqrhDs29RxQFA/zh-cn_image_0000002718929450.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=116648491079C99180BDA5AF305D3CBC71DA121353626D4E05A13390517C8F7B)

**持有链分布**：泄漏对象可能被不同的对象持有在不同的路径中，分析平台按照路径聚类泄漏对象持有链。点击不同的持有链卡片可切换查看不同的内容。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/KJoXgnECQmazbeIXMzAtWg/zh-cn_image_0000002719089344.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=654BB5CE1D96179D2D124B733D0FDB167F293762CF5160653B22744702506DC0)

**泄漏说明**：针对每个根据聚类的持有链，标注关键对象对泄漏对象的持有关系。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/H6wOvIAtThe1wYnfkzW0cQ/zh-cn_image_0000002748609361.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A20DEF288BDA34B28EB31F36DF83C07E18C06B83910DB7E82886FDA852FB55B5)

**修复建议**：结合专家经验和官网指南，根据当前样例的根因总结归纳出的问题排查或修复方向。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/gU9-SyIXRjaOHhDcY7JQvQ/zh-cn_image_0000002748529253.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4AE8A1B9239CE094838C9783CE6952D7F6C7B0F2B8C0B62141218E0BC23A3B3)

**持有链分布**：根据对象名称和分类各自聚类快照中的各种对象，展示每种对象各自的数量和RetainedSize等信息。点击某个对象实体，可以查看其关联对象。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/tkt2RCuQRLO9E3u5k88Etg/zh-cn_image_0000002718929444.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=B191947A491C4F9AD075AA6683FEB4770218E742EDD628339070AA0895A6CBC0)

**关联对象**：关联对象列表展示内存快照间的对象持有关系，体现泄漏对象被哪些对象持有。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/v4GunxN9QkGwOFjMJSUkaQ/zh-cn_image_0000002718929418.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8080E89B918BD4CA8D90CB91CE98B3D8B57AE3A06D49D35522108CCF2956A430)

#### Native泄漏

Native泄漏基于堆块分配大小进行聚合，通过累计堆块分配的内存从大到小排序，超越指定阈值后识别为疑似泄漏对象，可能存在多个疑似泄漏对象。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/2hx6j58RRwG3Y3HhUPdBWw/zh-cn_image_0000002718929430.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBB55AE0D80C17DAC89E8D78765E109A7F8BE3B9AEDA48C267036106C9BA31BB)

点击泄漏对象后默认给出主泄漏方法，由于基于30分钟的采样分配堆栈，故可能存在期间无新增分配调用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/lBEPS_gwR9iXDg8jHL4Uew/zh-cn_image_0000002748609339.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8494555ECD0A0BB1E681F8161E1AB4798F33718B2E746FB54CE0602FFC242C4)

分配栈信息给出了完整的调用链，方便开发者查看，支持以堆栈分配详情、堆栈树分配、火焰图三种方式展示：

- 堆栈分配详情
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/Jvj_yPAYQkWXf3jrjBfPLg/zh-cn_image_0000002718929452.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B81FA1D708C7219B7AAE2EC9B7E635037C74091C87D35D4C335B090541B2113)
- 堆栈树分配
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/oSyF3mQcTLOnBAz1oLKwMA/zh-cn_image_0000002718929462.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FFFC3231C02EA38556664450525D218B465CE5283671D50F092585C9BBBC009)
- 火焰图
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/uNaN0VZmTUOVq16hlN6wqw/zh-cn_image_0000002748529247.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=02D410CD878A36DD3C4D72B84B21D7037F621E49EE014B51FEDA4C4335A1569C)

#### 现场数据

内存占比会通过饼图及柱状图的形式显示Native堆的占比情况。PSS（Proportional Set Size）指的是进程实际占用的物理内存总量，计算方式为：将共享内存按使用该内存的进程数量进行分摊后，再将其与进程私有内存相加。SWAP PSS是鸿蒙（HarmonyOS）内存分析中的一个关键指标，用于衡量进程在交换分区（SWAP）中占用的实际物理内存大小。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/-GBdy5v_RYqoJ8S3sKx1MQ/zh-cn_image_0000002748609349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=58568418FB550FD07D29A9B1D3F043742F062CAA560DECD99A3227B769CFF1D9)
