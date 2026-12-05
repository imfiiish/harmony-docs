---
title: "运维态高效处理应用崩溃"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-app-crash-in-operation
fileName: bpta-app-crash-in-operation
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性分析 > 运维态稳定性分析 > 应用崩溃类问题分析"
updated: "2026-11-30 08:03:45"
---
# 运维态高效处理应用崩溃

#### 概述

应用崩溃是应用性能优化的重要问题，本文介绍在运维态下如何通过应用质量管理（APMS）平台（[业务介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-introduction-0000002236333914)）对应用崩溃事件进行标准化排查、分析、定位和修复的闭环流程。

#### 运维态应用崩溃分析流程

#### 标准化排查流程

排查流程如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/gBQG8IFfQj2Eipqk2m-2jw/zh-cn_image_0000002644931502.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AC35C2F93BF72A2051A8A794531599928862EA4D981CA5705FE130C34A96973)

**排查步骤**

1. 在APMS平台配置应用崩溃监控告警规则，设置监控时段、频率和触发条件。
2. 通过故障预警或故障指标页面，筛选崩溃问题。
3. 分析发生次数、影响设备数等关键信息，定位TOP问题。
4. 通过堆栈深入分析崩溃原因。
5. 根据修复建议优化代码，并验证修复效果，形成闭环。

#### 指标监控与关键信息提取

**故障分析页面总览**

进入故障分析界面，设置不同的筛选条件对崩溃问题进行个性化分析。筛选条件设置完成后点击“查询”，即可查看指定时间范围和条件下三类指标数据的变化趋势，包括崩溃率、崩溃次数、崩溃设备数。（可按照提示步骤1、2、3操作）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/RJyg7H1vR9S-lyaXXH2PtQ/zh-cn_image_0000002675091209.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=30340EBE690E41D9151B3745DC8DA88E54640D58DC6AE836279EDF93F49CC822)

**关键信息提取**

在异常分析区域界面，也可以设置不同的筛选条件查看指定时间范围和条件下的三类指标数据，包括崩溃率、崩溃次数、崩溃设备数。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/ay-SemKoT7qrlLqPgKqR4w/zh-cn_image_0000002675011367.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2487B0281A9FFAF2350EE1B20F9B2D4FABEC557119482DD77292000A1CCC683)

**关键指标说明**

- 故障模块：发生崩溃的模块或组件，用于定位问题范围。
- 发生次数（占比）：崩溃问题发生的频率，帮助判断问题严重程度。
- 影响设备数（占比）：受影响的设备数量，评估问题影响面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/WT4zj87WSfKJ79f8OLO9gQ/zh-cn_image_0000002645091416.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D3B7B36876BB977EFE4CFA1815A90C469A0695FF713B022802A4F96F92A5629)

#### APMS平台应用崩溃问题分析案例

#### APMS故障预警

**告警总览**

点击告警总览列表可展示指定时间段内的所有告警概览，点击“查看”可查看该告警的详细信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/MTfP2VygSmaGjEhd7n5siQ/zh-cn_image_0000002644931504.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=60F3D3F14CBBCEBCDC78BE3FEE23F8DB00BE50BA9F11AD7C9AE372DC8A255536)

**告警规则配置**

点击告警规则配置，开发者可以根据需要进行告警规则配置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/1uyzx4MbQuypaAKp2IvtIQ/zh-cn_image_0000002675112215.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A3578FE23F722F495F1F8C206E86AA21D76BF05D9539415F93E9F072A018284)

#### 问题查看与聚类

在问题列表中，每个问题都是同一类问题的汇总。APMS基于堆栈关键行进行准确的同类异常汇聚，将具有相同或相似崩溃堆栈的异常报告自动聚合成一个问题。

**聚类规则**

- 相同根因类型：将具有相同故障根因的问题聚合在一起。
- 相同故障模块：同一模块的崩溃问题会被归类。

**TOP问题查看**

进入故障分析界面，筛选崩溃问题状态，设置不同的筛选条件（如问题定界、崩溃类型、故障模块、发生次数、影响设备数等）对崩溃问题进行个性化分析。筛选条件设置完成后即可查看指定时间范围和条件下的三类指标数据的变化趋势，包括崩溃率、崩溃次数、崩溃设备数。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/aYA4SCauT1al7SZGze54tw/zh-cn_image_0000002675011369.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A8610306FD1979C9CA36056B07CABE7363C5CF9B9DC0A42D92893CEBD8E1437)

#### 根因定位与分析

**基础定位信息**

- 故障分析页面总览
  点击问题列表中的某个问题进入详情页后，APMS将提供以下核心分析信息：错误类型、故障模块、故障详情、堆栈信息、现场数据、符号表等，帮助开发者快速判断崩溃的基本属性和高效定位根因。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/JaO4fVb4R0GKCCyu9eB7hQ/zh-cn_image_0000002645091418.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=12857443D8272F707F8F9D126FEA6BEEA6AB495C71C0351CA36F176DA5921081)
- 聚类数据
  基于堆栈关键行和过滤筛选跳转聚类同类故障，帮助开发者评估问题的影响范围与严重程度。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/hWEJtVJvQVqDjSnGlp-DDg/zh-cn_image_0000002644931506.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=D13A43C839BD59D49DA7CA1569437796565A63D22FC0A064A1B4399EC13CFC18)

**AI分析**

平台提供了AI分析日志的功能，会解析问题堆栈，并给出问题根因以及修复建议，协助开发者处理问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/GLPSCIzHQ_-oxC7IXQqXFA/zh-cn_image_0000002675091213.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=F340DD044AF83C93D50BA970A6278C37B66D79680B45841EC05B1EAA92EB834E)

**下钻分析**

下钻分析（Drill-down）是一种从汇总的宏观数据出发，沿着特定维度层次逐步深入到更详细、更细颗粒度的数据层面，以探究数据变化原因、定位业务问题的分析方法。核心逻辑是将一个汇总的指标或表象问题，拆分成多个组成部分，然后挑出最关键的线索继续向下拆分，不断重复这个过程，直到定位到具体的根因。平台会根据聚类id或pathname（函数/so路径名称）进行聚类并筛选TOP应用版本、系统版本以及设备型号。开发者可据此重点关注问题高发的版本及设备，更精确的定位问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/bMuGNPcgSK20EIHCLFQO6w/zh-cn_image_0000002675011371.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9AF7FE3BD71AC8E345417E30AF8BC217524CBD123C308E6EBDD6AD49FE6F565)

#### 修复建议验证与闭环

**分析报告**

提供问题发生时的完整上下文，包括环境信息（设备型号、系统版本、应用版本、前后台状态等）、堆栈信息、日志文件，并基于分析结果给出修复建议，辅助开发者高效完成问题排查与闭环。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/crtY3CDCSiaiwWcD2PxVBQ/zh-cn_image_0000002645091420.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6802E6A895E8953164F530E84E5D619C4AC6FA58192B08D0D8EE66B4F21F093)

**修复建议**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/Gzb6ubJtSk2udCTcVyFZtw/zh-cn_image_0000002644931508.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B14A199EB0D6350DE81B1854C33A1361B9B0B4A11C0EA268BC4C1D9D70155D6)

**故障模式库**

故障模式库中会收录常见的应用崩溃事件，针对不同的崩溃事件提供最佳实践和修复方案，并提供案例库，收录崩溃问题案例和解决过程。开发者可以根据故障匹配到对应的案例，更方便高效的优化问题。

#### 基于Operation Analyzer平台分析

Operation Analyzer平台是指DevEco Studio的Operation Analyzer 插件。在DevEco Studio上可以通过此插件查看到应用对应的故障数据，数据和APMS平台上一致，开发者在DevEco Studio上也可以使用相同的方式分析运维态的崩溃问题。

#### Operation Analyzer平台入口

打开DevEco Studio后，在左侧可看到Operation Analyzer图标，点击后选择应用，再点击应用崩溃即可查看该类故障数据，具体操作如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/2Hzq4P5qSsm1Y3-J3mPl3A/zh-cn_image_0000002675091215.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=50763A0B2725B412EA30231A6E9FA1824CA82B0EAA35BDFFAE50FEAC3527AC85)

如果左侧没有出现Operation Analyzer平台图标，也可通过上方导航栏的视图窗口进入。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/yWbSV5lxQH2MhTcdFqgHSw/zh-cn_image_0000002675011375.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=48F6929453611092A3AD264BC8243BB522FBBB129CAB0A36DCD07A9889BD4BAB)

#### 问题分析

**Operation Analyzer平台问题查看**

开发者可自定义筛选条件筛选需要查看的问题，可点击列表下具体的问题进一步查看问题详情。基本的操作步骤如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/gUor8zN4SBSHU09quEMVyg/zh-cn_image_0000002645091422.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E904CF2ABD1805D68872F4EA31F875DFDC1832B7C90A47753C9DCF1317BFAB1)

**Operation Analyzer平台问题详情**

平台的问题详情页同APMS平台功能相同，开发者可查看故障分析与修复建议排查问题。如果修复建议不能支撑解决问题，可进一步查看堆栈信息、上下文数据、符号表进行具体分析。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/g3ofRlHPQ3evJJKU7tmC6A/zh-cn_image_0000002644931510.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=796E24DF71B00D05759FDD7E53B78DC591A72379597A4B8D9FD8A17A3DF4AA98)

开发者也可以查看问题分布图表，定位问题高发的应用版本、设备型号与系统版本，辅助进一步分析。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/F5imTxaKSwSROoUj_uknqQ/zh-cn_image_0000002675091217.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0BE02D2558BBBD9FC69C8B3E1930E4C99167F24BE27B27F3236A30D654814E3)

**Operation Analyzer关联离线符号表**

Operation Analyzer平台提供了堆栈还原（通过符号表将堆栈地址转换为可读的函数名和行号）的能力，可以通过上传符号表（.so/.map/.json文件）完成堆栈还原（已有符号表则不需要上传），辅助分析问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/-Rku3An7Tk2fNcGlix1b5A/zh-cn_image_0000002675011377.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=646A49085C162D65472B1FD3FB2343DEE3A4A506707C96FAB61B9BDB080BBC5F)

上传符号表步骤如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/TFQ-p_vDRwyFIfOTAeMWrw/zh-cn_image_0000002645091424.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=6943FC70025C4AB789DBE80FDB9DA5379CE778A598D2FA97F724C5B421938E3C)

**Operation Analyzer关联代码**

堆栈还原后，Operation Analyzer平台可将故障处与项目代码相关联，点击故障处可跳转到对应源码中，可辅助开发者更高效的定位问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/DwRLjYCGQpSfqBIGvXuq-w/zh-cn_image_0000002644931512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CCE7323561D16763A54BCAA5772AA3DF784F8D9410C40287D735ED021934039)

查看故障处源码步骤如图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/uu6YCptDSHit74JuvYLEmQ/zh-cn_image_0000002675091221.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=63123F00866813E9C6A2E6764EAD722A9DE8CBB1CF31D35BF82A7CC1CC3D7341)

#### 问题修复

Operation Analyzer平台会给出故障分析与修复建议，开发者可根据修复建议修复问题代码（Best Practices为问题定位指导链接）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/RsrHrwiZRc2nLTku1aGugQ/zh-cn_image_0000002675011379.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D4684EC09780A039BBEA1977576B4BA333D114AF9DCFE6B24B72B5AFDF477F4)
