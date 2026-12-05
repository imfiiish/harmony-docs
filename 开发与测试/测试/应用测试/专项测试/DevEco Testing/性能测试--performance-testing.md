---
title: "性能测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/performance-testing
fileName: performance-testing
lang: cn
section: "开发与测试 > 测试 > 应用测试 > 专项测试 > DevEco Testing"
updated: "2026-08-28 06:54:27"
---
# 性能测试

#### 性能基础质量测试

**性能基础质量测试：**基于应用性能测试标准，提供了一套包含智能遍历算法和性能指标分析的解决方案，用于评估应用性能。该测试服务通过模拟用户操作行为，对应用进行长时间、高频次的页面遍历，实时采集性能数据，并生成全面、专业的测试报告。

应用的设计、开发及测试过程中推荐参考[应用性能体验建议](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/performance-experience-suggestions)。

**服务使用场景：**

用户在进行整包性能评估测试时，可以使用本服务通过指定应用启动次数与遍历操作时长，对应用进行性能测试。

**检测能力**：

性能基础质量测试提供了响应时延、完成时延、卡顿、音视频和黑白块五大类性能指标的检测能力，具体如下：

|  |  |  |  |
| --- | --- | --- | --- |
| **指标类型** | **指标名称** | **单位** | **指标说明** |
| 响应时延 | 点击响应时延 | 毫秒 | 时间起点：点击离手； 时间终点：界面发生变化。 |
| 响应时延 | 滑动响应时延 | 毫秒 | 时间起点：手指滑动； 时间终点：界面发生变化。 |
| 完成时延 | 加载完成时延 | 毫秒 | 时间起点：应用首页铺满全屏； 时间终点：应用首页所有占位符加载完成。 |
| 完成时延 | 点击完成时延 | 毫秒 | 时间起点：点击离手； 时间终点：转场页面所有占位符加载完成。 |
| 卡顿 | 最大丢帧 | 次 | 动效时间内，连续丢失的最大帧数。 |
| 卡顿 | 卡顿率 | 毫秒/秒 | 动效时间内，累计丢帧时间/动效时长。 |
| 音视频 | 起播时延 | 毫秒 | 时间起点：点击或滑动离手； 时间终点：视频播放首帧。 |
| 音视频 | 视频卡顿 | 次 | 视频播放过程中的卡顿情况，卡顿时长大于100ms视为1次卡顿。 |
| 黑白块 | 启动白屏时长 | 毫秒 | 时间起点：启动动效开始； 时间终点：启动过程中白屏消失。 |
| 黑白块 | 滑动占位符加载指数 | 毫秒/秒 | 页面滑动过程中占位符存在的累计时间。 |

**创建任务**

打开DevEco Testing客户端-测试服务-性能测试-性能基础质量测试卡片，在任务创建界面按需配置任务参数，点击创建任务后开始测试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/cA59viPgQGGASzrcGBNdEw/zh-cn_image_0000002663932283.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3855E5932D1B5D9391B1DD61848FF9F6DD6648D858397F67B1BA35694608F80)

性能基础质量测试支持选择已安装的应用，或选择待测应用的安装包后进行测试。

应用支持情况说明：

- 冷启动测试：支持所有应用。
- 应用内操作测试：遍历目前主要支持以下应用类型：
  - ArkUI控件（含ReactNative框架开发）应用。
  - 使用Flutter3.7.12及之后版本开发的应用。
  - 除以上支持的应用类型，其他三方自研框架的自定义控件暂不支持。

（1）已安装的应用

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/FqI6YRV8TuCo4mZy9iClyg/zh-cn_image_0000002716047331.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EAC844BD382B5E08457D9C4BDD3EA1777C92419EBE58B5BBC3C4E3D4DB47100)

（2）安装新的应用

点击按钮，在弹窗中选择应用安装包，支持.hap、.zip格式安装包。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/0cyuObpHTZeyn8zKBWjNgQ/zh-cn_image_0000002633693128.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=07D7F003E26F8C800EADF2473B7DE5D272EE5EB1723A25AA602674F71DD64DB5)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/qoqO5PjaSO6iutEOKLkQoA/zh-cn_image_0000002633533206.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=08812944B8B81817D0B352424EED66EB59D6E39F91A93DE39E9828C936F06134)

**启动测试次数**

执行冷启动操作的次数，自动化测试过程中会重复执行应用冷启动和退出操作，用来评估应用启动的性能。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/GDd1IUaLS4W2p7w4C3Ii7g/zh-cn_image_0000002633693130.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=745A73BD2509B92D31B73608C0FBBA423468F075C202C1A9A6F7D1F301DB240D)

**遍历时长**

应用内点击、滑动等操作的总执行时长，用户可根据需求自定义遍历时长，默认为1小时，最大支持120分钟。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/6J34F3eZQ-qKzu3OrRuuIw/zh-cn_image_0000002663932295.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=24CF24564142DAF3F1C59CC7FE9E02050E703B74771904F30CA56E5BB3EA3DF8)

**高级配置**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/FoUIzmuuS_WitXBmr50hFg/zh-cn_image_0000002633533208.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9068C3D5CF030D4101A1F478A0460C429CA2A55B3A61BC578AA82C2A870BD1D)

**检测标准**

检测基于用户体验分为三个标准，分别为：

- 极优体验：操作体验快速、流畅，发现更多的性能体验问题（磁盘空间占用会增加)，可选项。
- 较好体验：操作体验良好，发现可感知的性能体验问题，默认选项。
- 一般体验：操作体验较差，发现感知明显的性能体验问题，需重点关注，默认选项。

**指标监控**

自动化遍历执行过程中，被测设备的系统资源指标项采集，当前支持采集CPU、内存、温度、网络、GPU、存储和电量，固定采集CPU和内存，用户自行选择是否采集其他指标项。

**其他配置**

- 后台负载测试：开启后会在自动化遍历结束后，让应用进入后台，采集应用在后台状态下的CPU负载和内存占用，默认采集。
- 保存全部数据：开启后会保存自动化测试过程中产生的所有视频、trace、图片等数据，关闭后只保存影响体验操作的步骤数据。
- 生成IDE分析文件：开启后会将报告中的性能问题压缩打包，压缩包可导入 DevEco Studio 的体检工具，进行问题诊断并给出修改建议。

**测试执行**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/11RoRsokQoinBabIFaHnyw/zh-cn_image_0000002633533220.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4209E6D64F47C476F083E26F6ECF809539F9D3C877DCC62AF45E5D2FBBBEDD61)

**①：**实时显示任务的整体进度。

**②/③****：**实时显示每个用例的执行状态和分析状态。

**④：**实时打印任务执行时的日志。

**查看报告**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/sCzLoG8IQRCZacQ1eUU-EA/zh-cn_image_0000002664012357.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=99661F8234D1AE3D9C7441C6119009FC1BC72F8E6BD2C90B624F30411B9B3373)

**基础信息**

- 任务数据：任务名称、开始时间、持续时间、执行人。
- 应用数据：应用包名、应用版本、API版本。
- 备注：备注信息支持自定义修改。
- 环境参数：支持查看任务下发的参数以及被测设备的详细信息。
- 执行日志：支持查看任务执行过程中的日志，支持日志级别的筛选。
- 打开目录：点击打开任务数据文件夹。

**整体评估**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/_YhVcjTBTVWkWdPOII5-OQ/zh-cn_image_0000002664012333.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0809873F0DAB8848FAA107733AA9E9842D644840F692145B4D87133E24E12F2)

整体评估报告部分会展示本次的测试结论，包括如下部分：

- 测试结论：描述本次测试的结论，包括遍历时长、执行操作次数、发现问题数。
- 报告对比：一键跳转到性能测试报告对比工具，从概览、指标达标率等多维度进行报告对比。
- 性能报告自动分析：一键跳转到性能报告自动分析服务，对该报告中发现的问题进行自动分析。
- 导出IDE体检文件：支持生成体检文件导入到DevEco Studio中进行问题分析定位。详细操作指导请查看导入DevEco Testing的检测报告进行诊断。
- 问题分布环形图：呈现本次任务发现的总问题数以及各指标性能问题的分布情况。
- 操作类型和问题表单：统计遍历过程中，启动、点击、滑动、观看的操作次数，以及对应指标发现的问题数。
- 一般体验：为了帮助提前识别可能影响应用日常使用的性能体验问题，将所有体验问题进行过滤，聚焦于明显影响用户体验的严重问题，问题数会比所有体验问题少。
- 较好体验和极优体验：为了追求极致性能体验，这两种体验问题的标准比一般体验的标准更严格，上报的问题也会更多，用户可以根据实际情况解决问题。

整体评估表格中的红色数字表示当前体验标准下的问题次数，支持点击查看问题步骤列表。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/ed9tvyviRlqLhphJKcGF9A/zh-cn_image_0000002633533218.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FB815B0AA5716F8362C08A21BDDCE87CEABB705753CEE4E31F70060414918CC)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/ZGx-1OxvSSO--nIOutkBIQ/zh-cn_image_0000002663932303.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=51520F380A6BBB007B6FFA52334491E45CEE837F7E4E16B8E29517E8EA741103)

- 维测数据：点击打开按钮，自动打开该操作的数据文件夹，汇总当前操作的trace、视频、图片等维测数据，协助用户进行问题定位。
- 查看详情：点击展开按钮，呈现该操作的帧图片集，点击视频时间数字，能直接定位到具体的图片。

**遍历统计**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/NomRgPuhSdezEO2zu4BsuQ/zh-cn_image_0000002633693140.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4065A33868B5B837F337075687A86A036101C818E7A6A374375AC93F28F1029)

**遍历统计会展示应用遍历过程中的操作步骤信息，包括如下信息：**

- 遍历时长：用户在任务创建时指定的遍历时间。
- 启动次数：用户在任务创建时指定的启动测试次数。
- 点击次数：应用遍历过程中，点击操作的总次数。
- 滑动次数：应用遍历过程中，滑动操作的总次数。
- 观看视频：应用遍历过程中，观看视频操作的总次数。
- 图片列表：展示遍历的操作过程。

**资源数据**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/sP94EK7QQwutOB46USnLQw/zh-cn_image_0000002633693122.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1527AA4DEA51D324E253FD899DEB4D3F8886402AD45103BCE17C6DD5F29D9C94)

资源数据报告部分呈现的是应用在遍历过程中的资源占用情况。

- CPU和内存占用是默认采集，GPU、网络、电量和温度为可选项，可在任务创建页面“高级配置”中勾选。
- 后台CPU和内存的测试需要在任务创建页面打开“后台负载测试”开关，检测应用在后台时，CPU和内存资源的占用情况。
- 峰值步骤：展示当前系统资源指标的最大值，点击可跳转至对应的步骤详情。

**操作详情**

操作详情展示遍历测试过程中的操作步骤信息，整体呈现内容如下所示：

- 应用启动测试：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/atdsBXtXRHuz2fObw9iY_A/zh-cn_image_0000002664012339.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D33C1EDDAEB8046770C5425C054AB812F875A098EF90567B36926F046D4DDBD)

展示应用启动测试的步骤信息，包括操作前后截图、测试数据以及维测数据。

操作前&操作后：展示该步骤操作前后的设备截图。

指标项：展示应用启动过程的指标检测结果信息，如果测试值超标，字体标红显示，支持点击查看问题详情。若不涉及，则显示”-”。

维测数据：点击打开按钮，自动打开该操作的数据文件夹，汇总当前操作的trace、视频、图片等维测数据，协助用户进行问题定位。若该步骤所有测试数据都达到标准，则不展示打开按钮。

- 应用内遍历测试：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/83yEGndZQXukV8l_BOqB-g/zh-cn_image_0000002664012351.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E57A0F361259DC4698435CDD66107B7F2CEBFB3B3AD91AEDE7883B48835F448)

展示应用内进行遍历操作的步骤信息，包括操作前后截图、测试数据以及维测数据。

操作前&操作后：展示该步骤操作前后的设备截图。

指标项：展示应用启动过程的指标检测结果信息，如果测试值超标，字体标红显示，支持点击查看问题详情。若不涉及，则显示”-”。

维测数据：点击打开按钮，自动打开该操作的数据文件夹，汇总当前操作的trace、视频、图片等维测数据，协助用户进行问题定位。若该步骤所有测试数据都达到标准，则不展示打开按钮。

- 异常指标信息查看：

对于超标的检测结果，可以通过点击超标项，查看该步骤的详细信息，展示内容如下图所示（以响应时延为例）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/07P4iVc-QSWcyH7ar8qbGw/zh-cn_image_0000002663932281.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E58CD9FA945AD34283F2140A01BA6374A003983832E62643695F962EC3554CF)

测试值：表示该步骤的响应时延测试值。

开始时间：表示用户从122这一帧开始操作。

结束时间：表示应用UI在255这一帧开始响应。

图片组：逐帧展示该步骤的操作视频。

**问题定位定界**

**维测数据**

点击打开按钮跳转到问题步骤对应的资源文件目录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/580CejMkRqiKqQfaSiBEvg/zh-cn_image_0000002633693124.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CFFA10AEF4D12E1B3497F84F2A22F3D40CF2901559A213043876AB6C8308952)

用户可查看步骤执行全过程的图片和视频，如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/Or9AdXx5TKCvFV9uFL_a2A/zh-cn_image_0000002664012349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D52C5C30CCCE9FBDB26FBB7C0BE69367E81C84049C951C3F27DDBA305FA4AEC1)

**perfdata数据**

可使用[DevEco Studio](https://developer.huawei.com/consumer/cn/download/deveco-studio) 5.0.3.300及以上版本中的场景化调优工具DevEco Profiler打开及查看该文件，内含步骤执行过程中的trace打点和调用栈信息，也可使用压缩软件解压为单个的trace文件和调用栈文件，解压后的文件可使用[SmartPerf](https://gitcode.com/openharmony/developtools_smartperf_host)工具打开。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/H8ziMBdaQnyP9C3leCJSFw/zh-cn_image_0000002664012343.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=068E61850F2D5ED9BC32EF29538BC4CE431DA3319E24D4E3B309121021897740)

更多测试服务详情，请前往DevEco Testing客户端->测试服务->性能测试->性能基础质量测试->任务创建页->测试指南中查询。

更多应用性能优化建议及问题定位，请查阅：[应用性能体验建议](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/performance-experience-suggestions) 及 [最佳实践-性能-性能场景优化案例](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-scenario-performance-optimization)。

#### 场景化性能测试

**服务说明**

场景化性能测试服务提供了一套包含自动化脚本执行和性能指标分析的解决方案，涵盖响应时延、完成时延、卡顿、音视频和黑白块五大类性能指标的检测。

应用的设计、开发及测试过程中推荐参考[应用性能体验建议](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/performance-overview)。

**服务使用场景**

支持一键式测试应用的关键场景和核心路径的性能体验。通过任务报告，用户可查看关键场景上的多维度性能指标表现，精准识别性能体验问题。

**场景化性能测试的性能指标检测能力****与性能基础质量测试一致；详情请查看[性能基础质量测试](#section12324184817324)。**

**脚本写作**

请参考[自定义性能脚本测试（基于Python)](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/hypium-perf-python-guidelines)。

**任务创建：**

打开DevEco Testing客户端-测试服务-性能测试-场景化性能测试卡片，在任务创建界面按需配置任务参数，点击创建任务后开始测试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/W81AOkEgSl2jbWTOKRb5RQ/zh-cn_image_0000002663932275.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=46AF5A057F3740A86AF9A3875306E4DF624D1E260FCF2F0D107869467F691822)

**配置项说明**

**执行轮次**

用例可重复执行多轮提升测试结果的可靠性，最多测试10轮。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/L6jFfgEhTcK5DFZnjNjCAA/zh-cn_image_0000002633693120.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1C78D873029FB38C39C3EBC1210638AA6F46A3889C378AB44CEE143A0D895EF)

**用例工程路径**

存放自动化用例的工程路径。

如果已有用例脚本，可点击创建工程模板，将脚本文件存放到工程根目录的testcases目录下，用例工程路径请选择工程根目录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/BjPYn19iTaWPeJfw1GZ-JQ/zh-cn_image_0000002633693136.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB5EB1A46D6421EFB68B7F33254E9A671E1046FC95F6BF52E6B06EDCF4917B3A)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/RXgT4jC3RaS2iYONqbL6_A/zh-cn_image_0000002664012345.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=248935B33F10961F315B8CFDF620FCF1F0D5F5A8DAA1DDC1DB7FFFC00E695BD3)

**高级配置**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/Bdcu4SkETB2qRRC4D_cMeA/zh-cn_image_0000002663932291.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=02F4D80CDE3F25301E686898F483A1CBD85A7F9D59540C0BBBD780823B8A01B8)

**检测标准、****指标监控**

与性能基础质量测试一致，可点击[性能基础质量测试](#section12324184817324)查看。

**其他配置**

保存全部数据：开启后会保存自动化测试过程中产生的所有视频、trace、图片等数据，关闭后只保存影响体验操作的步骤数据。

生成IDE分析文件：开启后会将报告中的性能问题压缩打包，压缩包可导入 DevEco Studio 的体检工具，进行问题诊断并给出修改建议。

**任务执行**

所有用例按照顺序和轮次依次执行，并行分析；任务完成后，会自动生成报告页面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/vfxZksGrTE-Fp4Y8anp_uQ/zh-cn_image_0000002663932285.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=59ED91D703DF73C785F5E7A8C4FE18C91F329843B2EFF4BC84D7E72D234E254D)

①：实时显示任务的整体进度。

②/③：实时显示每个用例的执行状态和分析状态。

④：实时打印任务执行时的日志。

**查看报告**

测试完成后，自动生成测试报告。报告包含基础信息、整体评估、资源数据、用例详情等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/H3FxDKg-SX2453JECR_r5A/zh-cn_image_0000002664012335.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A50161D7AD3DD42F5260474E371BABB2F9B627CFDD6DEC08E29198BC9323165)

**基础信息**

任务信息：任务名称、工程路径、开始时间、持续时间、执行人。

备注：备注信息支持自定义修改。

环境参数：支持查看任务下发的参数以及被测设备的详细信息。

执行日志：支持查看任务执行过程中的日志，支持日志级别的筛选。

打开目录：点击打开任务数据文件夹。

**整体评估**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/bO-kdTEZSxee2MgRoqZAgA/zh-cn_image_0000002633533224.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=314E6048C87B1457AB8CE339D6055E96188197F3B1F3160FEEABCE04883E1B97)

整体评估包括如下部分：

- 测试结论：描述本次测试的结论，包括执行用例个数、轮数、操作次数及发现问题数。
- 报告对比：一键跳转到报告对比工具，从概览、指标优劣化、用例对比详情等多维度进行报告对比。
- 性能报告自动分析：一键跳转到性能报告自动分析服务，对该报告中发现的问题进行自动分析。
- 导出IDE体检文件：支持生成体检文件导入到DevEco Studio中进行问题分析定位。详细操作指导请查看导入DevEco Testing的检测报告进行诊断。
- 问题分布环形图：呈现本次任务发现的总问题数以及各指标性能问题的分布情况。
- 用户场景和问题分布表单：执行状态表示用例场景多轮执行的状态，用例场景展示的是脚本中定义的场景用例名称，后面几列为对应指标发现的问题数。
- 一般体验：为了帮助提前识别可能影响应用日常使用的性能体验问题，将所有体验问题进行过滤，聚焦于明显影响用户体验的严重问题，问题数会比所有体验问题少。
- 较好体验和极优体验：为了追求极致性能体验，这两种体验问题的标准比一般体验的标准更严格，上报的问题也会更多，用户可以根据实际情况对应用进行优化。

**执行状态共有如下几种：**

- 成功：用例所有轮次均执行成功。
- 部分成功：用例部分轮次执行成功，部分轮次失败或者未执行。
- 失败：用例无成功执行轮次。
- 未执行：用例未执行。

整体评估表格中的红色数字是当前体验标准下的问题次数，支持点击查看问题步骤列表：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/RlJWcFwhQYuDd5cPeUBpvg/zh-cn_image_0000002663932279.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=00A48F735D198FE7C38E1A0E6431C1A8E016F6468F2568E73985FB6C90D05B83)

展开后呈现问题的详细信息：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/O00P_cjnTR6HoOSNdr6S2g/zh-cn_image_0000002633533212.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=379EBF4F8EBD4B2F4C0E03911D7C5CC012C87C0FDF0EB66DAB59F61863B0C93D)

维测数据：点击打开按钮，自动打开该操作的数据文件夹，汇总当前操作的trace、视频、图片等维测数据，协助用户进行问题定位。

查看详情：点击展开按钮，呈现该操作的帧图片集，点击视频时间数字，能直接定位到具体的图片。

**资源数据**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/Svec7mfnTbOTIxE47r7uMw/zh-cn_image_0000002664012337.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=60627A2D3931A80232EC8C9FFDF6308B582705A5BEDD722D9BD4932513653535)

资源数据报告部分呈现的是应用在遍历过程中的资源占用情况。

- CPU和内存占用是默认采集，GPU、网络、电量和温度为可选项，可在任务创建页面“高级配置”中勾选。
- 峰值步骤：展示的是当前系统资源指标的最大值，点击可跳转至对应的步骤详情。

**用例详情**

用例详情会展示用例的执行轮次和执行步骤的信息，整体呈现内容如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/BBsdrHncSTaVp4sohwg05A/zh-cn_image_0000002633533216.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=583F42ED23E5DC92853251E1145607B6EDF6A7BE06F73A3078086DBCB2816FE2)

OH_XXXX：代表用例名称，由脚本进行指定。

用例资源数据： 统计该用例在执行过程中采集到的CPU，内存等资源数据，并针对改用例进行数据汇总计算。

测试步骤：展示用例的步骤信息，默认展示该步骤在多轮测试中的测试数据，对于超过标准的测试值，数据标红显示，支持点击查看问题详情。对于该操作不涉及的指标，显示“-”。

点击步骤左侧的箭头，展开该步骤的详细轮次信息，如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/sQoErGHrQWOXRvtmPAUPFA/zh-cn_image_0000002633693126.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C20DF381FA328E9F3C4AF3FE541B140F36B6D238F0F1968CBCAACE684225A13)

操作前&操作后：展示该步骤操作前后的信息，用户可以通过前后截图了解操作的场景。

指标项：展示每轮的指标检测结果信息，如果测试值超标，字体标红显示，支持点击查看问题详情。若不涉及，则显示“-”。

维测数据：点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/svLc1XKWSpKYacus9OdlCQ/zh-cn_image_0000002664012355.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0E4F81C8FE1C2DE2F903BD2DA38DA6AA4CE22501E889D95AC30FA57AC19BEBD) 按钮，自动打开该操作的数据文件夹，汇总当前操作的trace、视频、图片等维测数据，协助用户进行问题定位。若该步骤所有测试数据都达到标准，则不会出现该按钮。

对于超标的检测结果，可以通过点击超标项，查看该步骤的详细信息，展示内容如下图所示（以滑动占位符加载指数详情为例）：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/VtfeHlPmTTGBIQ93X9lKJQ/zh-cn_image_0000002633533222.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=311BB9818393BEC63CB0B9FB5F93465C1012326249AB1278324F0E3CF2C3AFA4)

开始时间：从3299这一帧开始，页面中出现占位符。

结束时间：在3465这一帧，占位符全部都加载完成。

图片组：逐帧展示该步骤的操作视频。

**问题定位定界**

**维测数据**

点击打开按钮可以跳转到问题步骤对应的资源文件目录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/83koR05nSx-MXE7naD9_AQ/zh-cn_image_0000002663932289.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=14D066024F500F562D2E6A9EC4B5DF289341199AB3AE6874A3DB0B4BF5BAB554)

测试步骤执行全过程的图片和视频如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/N1DConn6R0mf2P7KLsL4Lw/zh-cn_image_0000002663932297.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=C96B2FC04A630C200E4323BEC0C6652343455AD5930BDC45E4001B4CD78A9652)

**perfdata****数据**

可使用[DevEco Studio](https://developer.huawei.com/consumer/cn/download/deveco-studio) 5.0.3.300及以上版本中的场景化调优工具DevEco Profiler打开及查看该文件，内含步骤执行过程中的trace打点和调用栈信息，也可使用压缩软件解压为单个的trace文件和调用栈文件，解压后的文件可使用[SmartPerf](https://gitcode.com/openharmony/developtools_smartperf_host)工具打开。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/j5auyQWDT9-zm6LQ0gd4og/zh-cn_image_0000002664012353.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABF951FD381776CE98A56933370334CE15C7EAB0CF9DEB857D2B115B4FB11E71)

更多场景化性能测试报告解读及常见问题，请前往DevEco Testing客户端->测试服务->性能测试->场景化性能测试->任务创建页->测试指南中查询。

更多应用性能优化建议及问题定位，请查阅：[应用性能体验建议](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/performance-experience-suggestions) 及 [最佳实践-性能-性能场景优化案例](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-scenario-performance-optimization)。

#### 性能指标监控测试

**性能指标监控测试：**为用户提供指定业务场景性能测试能力，选择待测应用后手动操作应用，输出测试过程中应用和整机的性能指标数据。

**任务创建**

打开DevEco Testing客户端-测试服务-性能测试-性能指标监控测试卡片，在任务创建界面按需配置任务参数，点击创建任务后开始测试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/KSW4ZoXpQ6Gv4WA5t_Ruhg/zh-cn_image_0000002633533210.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B84694AB2D925887B2B4A33A3C403F97B8ADE31E7863A869318279728372514)

任务名称：用于标识任务，根据时间生成默认任务名，支持自定义任务名称。

备注信息：按需填写任务备注信息，便于快速筛选报告。

测试设备：选择待测设备，待测设备的系统版本建议使用 HarmonyOS 5.0及以上版本。

选择应用：选择已安装在测试设备上的应用或安装新的应用。

指标监控：固定采集CPU和内存，用户自行选择是否采集其他指标项。

参数配置完成后，点击创建任务按钮开始测试。

**测试执行**

创建任务后，跳转到执行页，执行测试环境初始化操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/lIOMu_LSQN-43JrKQGpfPw/zh-cn_image_0000002633533214.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7D48480170A78047CF2385321AB6B412F87D695F39F0ED5F730AF7E3C27F3B4)

等待测试环境初始化完成后，待测应用启动，自动跳转至监控页面，并启动监控，在手工测试场景准备好后，点击右上角的开始图标按钮，出现“开始采集”标识线，开始统计分析数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/8y7k1iT2R-q9ncJprN9AqA/zh-cn_image_0000002664012359.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=7163D2C926483D1FDEE34640C4F0CC6DC684DD7947CDFA8FAE2FE58A05B84E80)

开始采集后，点击开始图标右侧的“记录”图标，可标识场景，并提示“场景开始”。待测场景结束后，再次点击，完成标识场景。概览中单独计算被标识的场景数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/bLsvVtJhR7-QWjpzfJyKYg/zh-cn_image_0000002633693138.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=04A106713CF7C5CFE3963C1B609D2CA77C84EAE09B58F0CDDE630C277A4F79AE)

在测试过程中，可随时点击“采集 trace”按钮，采集连续30 秒的 trace 信息，单次任务只保留最近10 个 trace 文件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/47JwZjihRXyxfDI1kMbGxQ/zh-cn_image_0000002663932293.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=25E017546B419C8FE71DBEDCAFC6603960740E8CD5CEB13F7897B7691CF48897)

结束采集。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/INQc0Iu4SL22AB0i0cT7EA/zh-cn_image_0000002664012347.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD425E1404C3A3266DA9AA03B999D6599412533897B3CB014023124B4FC2D848)

**查看报告**

测试报告包括：基本信息、环境参数、执行日志，打开目录及指标数据。

指标数据：包括 FPS、设备 CPU/GPU 的频率、负载监控等信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/9Y7HfhTvTd6-PNAyuk6W3Q/zh-cn_image_0000002633693134.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=75F6FC97171BFEE35F3F051D51258A35492BECAEC46240C8B08D0E8387F7353D)

指标数据介绍：

FPS：应用界面每秒刷新次数。

帧间隔：两帧画面刷新时间的间隔。帧间隔应保持稳定，并与应用帧率负相关。当帧间隔过大时， 设备会出现卡顿现象。

CPU 频率：各个 CPU 核心的实时频率。在 ARM 架构下，相同规格的核心实时频率一致（即大、中、小核分别具有不同的实时频率，但相同的核心的实时频率一致）。

内存占用：应用及整机的各个内存指标测试数据。

GPU 频率：GPU 核心的实时频率。

GPU 负载：GPU 的当前负载。

温度：设备的壳温，前壳温，后壳温，soc 温度。

网络速率：应用测试过程中的网络上下行速率。

Trace：可以通过报告底部的"打开Trace文件"按钮跳转到trace文件目录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/TrjFSgRcQay5mzvzJ7KUDA/zh-cn_image_0000002663932277.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A7A983A0807E07659DECD3DE02FC827C8708D0F939440D7E2EA97DDDB544BEE)

更多测试服务详情，请前往DevEco Testing客户端->测试服务->性能测试->性能指标监控测试->任务创建页->测试指南中查询。
