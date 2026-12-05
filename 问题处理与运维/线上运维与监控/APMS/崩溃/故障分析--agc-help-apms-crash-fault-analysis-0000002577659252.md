---
title: "故障分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-crash-fault-analysis-0000002577659252
fileName: agc-help-apms-crash-fault-analysis-0000002577659252
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 崩溃"
updated: "2026-10-09 13:46:58"
---
# 故障分析

崩溃涵盖CPP CRASH、JS ERROR两类问题，主页面提供问题列表及趋势分析等功能；问题列表页面提供全方位的故障筛选能力，支持应用版本、系统版本、机型、时间等维度过滤能力；同时提供崩溃率、崩溃次数、崩溃设备数的趋势分析能力；Top问题列表基于故障特征进行聚合，提供多个维度的聚合列表，默认基于故障发生次数排序，方便开发者聚焦头部问题快速提升应用质量。

#### 问题筛选

在崩溃的问题列表中支持多维度的问题筛选能力，支持以下过滤条件：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/-j7z_GAnT8iDh6ysm2eeQA/zh-cn_image_0000002718929620.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1463AC6241A8AE7E433AE48D8DE89B271C0BB82859437CB5BB22E81FE18D082)

以下为崩溃故障图表对应的筛选条件说明：

| 筛选条件 | 说明 |
| --- | --- |
| 应用版本 | 应用的版本号 |
| 系统版本 | 应用运行的系统版本 |
| 设备型号 | 设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro” |
| 时间范围 | 筛选数据的时间段，支持以下数据聚合粒度： 天：最长跨度30天，时间支持按天调整小时：最长跨度7天，时间支持按小时调整分钟：最长跨度2天，时间支持按分钟调整 |
| 系统发布类型 | 鸿蒙OS系统的发布类型，候选值如下： Canary：早期预览版本Beta：公开发布的测试版本Release：正式发布版本 |
| ROM版本 | 设备终端当前运行的操作系统固件版本 |
| 进程名称 | 应用的运行时的进程名称 |
| 应用在前台 | 故障发生时，应用是否处于前台 |
| 崩溃类型 | 崩溃的类型，可选值为：CPP_CRASH、JS_ERROR |
| 故障指纹 | 系统侧基于故障特征生成的ID，非唯一主键，可以用于辅助查询相似问题。 |

#### 趋势分析

提供崩溃率、崩溃次数、崩溃设备数的趋势分析能力，鼠标移动到折线时展示对应时间的故障数据。当前支持按天粒度查看数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/eneTq5c_QzGY9Rwj3Suvsw/zh-cn_image_0000002748609525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A29D9C48610B3499B2C7456BB28A820B5A171C0704F8667430A168670426AF6)

#### 崩溃信息详情

#### TOP问题列表

在时间范围与筛选维度的条件下，所有崩溃日志按照崩溃摘要进行聚合，展示了故障特征ID、问题定界、故障类型、错误类型、故障模块、发生次数(占比)、影响设备(占比)，同时支持查看问题详情、支持翻页每页10条聚合故障，聚合结果展示内容具体说明如下：

- 问题特征ID：基于故障类型、错误类型、故障模块维度信息进行哈希生成特征ID，用于问题聚合。
- 问题定界：基于故障模块及专家规则分析给出问题定界结论，初步定界为应用问题或系统问题。
- 故障类型：崩溃类问题包含JS_ERROR和CPP_CRASH两大类异常。
- 错误类型：应用出现崩溃问题时reason中返回的异常信号，如SIGSEGV全称Segmentation Violation（段错误），表示程序试图访问未映射的内存地址。
- 故障模块：给出问题的关键堆栈或问题原因，一般为应用的业务堆栈。
- 发生次数：指定筛选条件下同一聚合根因的问题出现的次数。
- 影响设备：指定筛选条件下同一聚合根因的问题出现的设备数。
- 起止版本：给出该问题最早出现的版本及最后出现的版本，方便开发者识别是否为新增问题。
- 问题状态：用户可以给聚合的问题设置处理状态，包括“未处理”，“已忽略”，“处理中”，“已修复”。
- 优先级：设置问题的优先级，包括“高”，“中”，“低”。
- 问题备注：针对问题进行备注描述。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/EKMyMIJmQm2EBv4D2nN4vA/zh-cn_image_0000002719089540.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=21AF858429E49213C140016118DD3140E1469A4D39FCEF55EA7FDC5190143FFC)

#### 问题详情

#### 问题概要

给出该类问题的聚合信息，包括问题特征ID、[错误类型](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cppcrash-guidelines#系统处理的崩溃信号)、异常描述和故障模块。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/3kZVUYitTKiMIEK-NogPjw/zh-cn_image_0000002748609517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF1422A837D70EF35CEB986C4A7C2743F5AEE8418281052719D7CF9B5D321429)

#### 筛选条件

问题详情页面支持与故障分析页面相同的过滤筛选能力，用户点击聚合列表查看问题时，默认携带父页面的过滤条件；同时支持在详情页面进行条件修改(基于问题特征ID为必要条件)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/GpNba3g_SEi19NxWEZ3QZw/zh-cn_image_0000002719089534.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=88E2DADF3A563284DD9C4290C14699839A01D0B48C219F74F70F49850A44951F)

#### 问题列表

聚合问题列表按时间排序(最近)，包含故障发生时间、应用版本、ROM版本信息，点击该问题右侧展示问题的详细信息，每页展示10条数据，支持翻页功能。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/JJNEB4DIT8Waudfym3Mf3A/zh-cn_image_0000002718929626.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AA1F7B605ABC15A23333BD5E5CA9163B622565541E375C144926485261090F6)

#### 分析报告

分析报告展示故障问题的基础信息，涵盖故障时间、应用版本、系统版本、设备型号等内容；同时提供故障详情，包含崩溃原因、修复建议、堆栈信息及现场数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/m2pdXBamR9KjydZL50ni6Q/zh-cn_image_0000002718929618.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AA590E0AB66B9780DBAA4FA5675E9759E2E378C282E9769A182ACED1C89B9C6)

#### 堆栈信息

堆栈信息详细展示当前崩溃问题的调用堆栈，是分析和解决崩溃问题最直接的依据。原始堆栈经过结构化处理，对 FFRT 等相似线程做聚合处理；同时支持各线程堆栈的展开与收起，方便开发者聚焦故障线程堆栈进行分析定位。页面通过颜色标识应用函数与系统函数，支持按线程名称、Tid、函数名进行搜索。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/Omh3NH4oTuut3Dg1htE8_g/zh-cn_image_0000002719089538.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B09522C4297567B9AB4935AC6453B5D38892D59B52B9705C14F7EDF91993DAE)

#### 现场数据

#### 栈地址空间

程序运行时，操作系统会在计算机内存中为其分配独立内存空间，并将该空间划分为代码区、数据区、堆区、栈区等不同区域。栈地址空间可展示栈相关内存分配信息，点击展开即可查看完整详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/lJJh9D-bR-6wgIDh1Afqqw/zh-cn_image_0000002748609521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC6E07233F9AA4C539BFAA784E4A134E99D53B7B3655FC0A3C23FE2CC293CA5B)

#### 寄存器信息

寄存器信息展示故障崩溃时的寄存器现场内容，包含寄存器、寄存器地址、寄存器内存值、附近地址内存值、内存段文件名等信息，可用于分析空指针及对象异常类问题；支持按寄存器地址、内存段文件名过滤数据，每页展示 10 条信息并支持翻页操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/gLhcP5X_Rg2oKdi1beYRbA/zh-cn_image_0000002748529435.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=41CA63F335EF1153154D966DB4CFB59B2F31B81032A02CD12DD169155719281D)

#### FD信息

FD信息展示崩溃发生时的FD使用状态，包含当前已使用 FD 数、当前未使用 FD 数、单进程最大可使用FD数，并按照FD类型、数量、占比进行分类。FD 详情中展示具体被打开的FD资源路径，同时在尾部标识指向该路径的FD个数。开发者可利用FD信息辅助排查问题，识别崩溃发生时打开数量过多的FD类型，便于针对性优化整改。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/qpWVSBceQX-xzd1MJr4UHQ/zh-cn_image_0000002748529443.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=96BE33AB8B25ED211C0937F39A4512541962A2D2752B4BEBD0386C2C905A3271)

#### 页面跟踪

页面跟踪可还原应用崩溃前的用户页面操作链路，默认保留最近 20 条操作记录；开发者可通过“[调用SDK接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#appcrashpolicy24)” ，实现全量页面切换行为的完整记录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/rE7c68hnQA-36QSkkOU5kw/zh-cn_image_0000002718929624.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FC43A390AB11066B8A19C23C09F4FD302D35DC4075EE0F781E5DE11C28918BC)

#### 符号表

支持自动识别当前问题对应的应用版本，用户可针对该版本上传符号表（如 SourceMap、debug SO、namecache 等）。系统默认展示已上传的符号表信息，并支持下载与删除。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/CVtkK2liRlu3rWyv1P4KgA/zh-cn_image_0000002748529447.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=4240BB228B4D2DD320998974370A879FE7EB6A555B82FCD4C39DE184BC3E4F3D)

点击“上传符号表”按钮可上传其他符号表。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/7B2vS_YBTi2BIQXYHBWj5g/zh-cn_image_0000002719089536.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=B16DE8A8C34DF30B0FDF95E4DFEE5AD4C0170C642C958A7E859F77DF32C0EBD3)

符号表上传失败请先参考“[FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-faq-0000002271373129#section181581949184719)”自排查。
