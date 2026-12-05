---
title: "运维态高效处理Native泄漏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-native-leak-in-operation
fileName: bpta-native-leak-in-operation
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性分析 > 运维态稳定性分析 > 资源泄漏类问题分析"
updated: "2026-11-30 08:04:07"
---
# 运维态高效处理Native泄漏

#### 概述

Native泄漏是一种常见的泄漏类型。本文档主要介绍在运维态下如何利用应用质量管理（APMS）平台（[业务介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-introduction-0000002236333914)）完成Native泄漏的监控、分析、定位及修复全流程。

#### 运维态Native泄漏分析流程

#### 标准化排查流程

排查流程如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/famklN7pSFeBRAEzPbxY9Q/zh-cn_image_0000002645091436.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFD55F63366A53C35C8EF27FFBC3AC9763BDBBDE9587F81918E5F9D6EE2A88A8)

**排查步骤**

1. APMS故障预警配置：在APMS平台配置Native泄漏监控告警规则，设置监控时段、频率和触发条件。
2. 问题查看与聚类：通过故障预警或主动分析页面，筛选PSS_MEMORY（Proportional Set Size内存）和RSS_LEAK（Resident Set Size泄漏）类型的泄漏问题，查看Native泄漏趋势与TOP问题列表。
3. 根因定位与分析：分析故障模块、发生次数、影响设备数等关键信息，定位高优先级问题。查看问题详情，通过证据链、分配栈信息和符号表还原堆栈，深入分析泄漏原因。
4. 修复与验证闭环：根据修复建议优化代码，并验证修复效果，形成闭环。

具体排查操作步骤可参考：[APMS平台Native泄漏分析案例](#section14745785205)。

#### 指标监控与关键信息提取

**Native泄漏监控信息详情**

在故障分析页面中，APMS基于堆栈关键行对同类异常进行精准汇聚，将具有相同泄漏根因和主泄漏方法的异常报告自动聚合成同一类问题，并按照发生占比排序。开发者可查看应用的TOP问题列表，结合业务对问题进行描述，标记优先级与问题状态，优先处理未修复的高优先级问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/j-tlRlhDTxq1pRIo4fSa5A/zh-cn_image_0000002644931526.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=4ADC263435E0538A348FAD95AAEF5B0E7B6CFB28D56CFC56BAF626940BF29145)

**关键指标说明**

- 故障模块：发生泄漏的模块或组件，用于定位问题范围。
- 发生次数（占比）：泄漏问题发生的频率，帮助判断问题严重程度。
- 影响设备数（占比）：受影响的设备数量，评估问题影响面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/Zu5cuusaR4WvQj5wq0B3Rw/zh-cn_image_0000002675091233.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=69B1B5CF2CE01014A154661E0F2B1F92329FE043BCC3CB818616BA0D2A51039F)

**故障详情页关键信息提取**

故障详情页面可以通过证据链和堆栈信息进一步分析泄漏的原因。

- 证据链
  根据泄漏堆块的分配内存大小区分主次泄漏堆块。基于上述分析，平台将展示主次可疑泄漏方法详情以及对应的修复建议。排查优先从主泄漏堆块切入，核查主泄漏方法是否存在异常。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/NC_1BKT0R_OcH-utZlG2qw/zh-cn_image_0000002675011391.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0ABBD786F4237FF7856AE778711033CC03482D00C607EBC4595645DAA392053)
- 分配栈信息
  展示当前选中的泄漏堆块和泄漏方法对应的堆栈信息。通过堆栈分配详情、堆栈树分配和火焰树三种不同的形式展现，以便开发者更直观便捷地查看分配栈信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/fktXKT_RRCKl03LiRavu4Q/zh-cn_image_0000002645091438.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=900A1E40F1D332C6CB4792F5F127A516AE44ADAFF1DDB7DD6383ECEB6DB0469C)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/YR7iRq1vTbWme0vGrAMTfw/zh-cn_image_0000002644931528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F8FE717237A14406214E26BD6904F75774A358C9E31DE880F47A433903CB68A)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/rfqwEIKlTJWCIw46xvhQ_A/zh-cn_image_0000002675091235.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4164F4C9DFEA2BAB16D669C2779FEA9E030354258F434E07ABED22D2C255590)
- 还原堆栈（符号表上传）
  通过上传SourceMap或.so符号表文件（JS/Web场景上传SourceMap，Native场景上传.so符号表文件），可将混淆后的堆栈地址还原为可读的代码行号与函数名。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/uOCLXZdaS5enujZhQWuDHw/zh-cn_image_0000002675011393.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6F643FAF69CE08ED8654923411E8F082A9645D115DD73BD2573FADF48F86126)

#### APMS平台Native泄漏分析案例

#### 灰度任务创建

应用灰度特性是一种运维态功能，用于精准采集故障日志。开发者在端侧集成[应用灰度采集介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hiretrieval-intro)功能后，该应用可参与应用灰度活动。通过云端平台进行[灰度采集](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-gray-scale-collect-0000002619401669)，可圈选部分设备开启故障日志精准采集，帮助开发者快速定位故障。

#### APMS故障预警

可以在故障预警平台的告警规则页面，新建告警任务。结合实际业务场景，选择合适的监控时段、监控频率、告警触发条件及其他告警指标，其中Native泄漏对应的指标类型为MEMORY_LEAK。

建议配置以下告警规则：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/RaC3jHAITICXRhYkok8ISg/zh-cn_image_0000002645091440.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA1856A4B06DCD4399E7EA1C03598F9CB915541774AFED38193FAC0C05332B71)

配置告警规则后，当应用触发Native泄漏事件，设备会上报故障信息。系统开始收集后台数据，满足告警触发条件后，系统将发出预警。可参照下图步骤查看故障告警：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/LMXPqPJtTbKoM8ZaTozrlQ/zh-cn_image_0000002644931530.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE5AD1E18AB873E9E7D868F44BC94D476F960100ECAAD3D2DEAAAAB25DB2E9A2)

收到预警后，可点击“查看”进入故障指标页面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/3_2S4xkoTtGuI01-fgRXRw/zh-cn_image_0000002675091237.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=29366F5C20FAB755F5EE357982ED6FBADBC0DC2DA2332C29AA952A5FE4158A4E)

故障指标页面包含趋势分析、维度分布和TOP问题列表。开发者可以在界面设置不同的筛选条件对Native泄漏问题进行个性化分析。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/JRdPbJXfQUmC73W-Ou283Q/zh-cn_image_0000002675011395.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=696DD268E98175029AFC00F7C8943912886C0997D04E128D5C6241E994B37DBC)

点击TOP问题列表中的查看，可以进入问题详情页查看问题详情，进一步分析。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/vqhlaPpHQyGw6dhDIZsRGQ/zh-cn_image_0000002645091442.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=A91A5039B16569179E07D2924F1EF706112F18E6668354C2ECDA7D8B17681447)

开发者也可直接点击故障分析页面，通过条件筛选查看具体的TOP问题列表，点击查询按钮进入问题详情页进行进一步分析。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/_9oQpvWUQMyHLTWgsNpMng/zh-cn_image_0000002644931532.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE6A45BB501E47316B93FC61773FBCE4A416BDB91A94B2CEAED82A9C47EA1B8C)

#### 问题查看与聚类

**聚类规则说明**

平台根据以下规则进行问题聚类：

- 相同特征ID：将具有相同特征ID的问题聚合在一起。

**TOP根因聚类**

在问题列表中，每个问题都是同一类问题的汇总。APMS基于堆栈关键行进行准确的同类异常汇聚，将具有相同或相似泄漏堆栈的异常报告自动聚合成一个问题。开发者可点击“查看”进入问题详情页查看详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/bIDJdUJUSXeAFJsWHAqeHA/zh-cn_image_0000002675091239.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=906C298902BE12FE2A307FDCD448EF77B49C1C2A1C48CDE48DF1C545B50A0EB6)

#### 根因定位与分析

**基础信息定位**

点击问题列表中的某个问题进入详情页后，APMS将提供以下核心分析信息，帮助开发者高效定位根因。

问题概要：展示问题的核心身份信息，包括故障类型、故障模块，帮助开发者快速判断崩溃的基本属性。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/w03uRu23TpWu9LxKA4be4Q/zh-cn_image_0000002675011397.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E4219433D72D1FA4316BB09B43C44D9990BA2B3E71B7BC941115CFBEF9A7DEB)

聚类数据：基于堆栈关键行和过滤筛选跳转至聚类同类故障，帮助开发者评估问题的影响范围与严重程度。

分析报告：提供问题发生时的完整上下文，包括环境信息（设备型号、系统版本、ROM版本、前后台状态等）、堆栈信息、日志文件，并基于分析结果给出修复建议，辅助开发者高效完成问题排查与闭环。此处demo展示的故障模块是leak_thread。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/xm4NeBf7Q22rlwn1U0fxXg/zh-cn_image_0000002645091444.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E4D182C781DC14A6F0EE5C88BE28B2C20E69F176F092FDC0FD55B3CE34B314C)

**证据链分析**

证据链展示主泄漏和次泄漏具体方法位置。开发者可根据平台解析出的泄漏堆栈和故障原因，参照优化建议定位问题代码，完成修复与验证。

根据故障详情分析，可以看出规格为4096B的堆块为核心泄漏堆块，libanon.so为核心泄漏库，leak _thread为核心泄漏方法。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/x-8GTGKlRHGknkvygylpHw/zh-cn_image_0000002644931534.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3926EB588A5201250E1FAC13C3F3ACBFBCB5F306EFC58D9655C8B7C94892D17)

堆栈信息分析：三种形式（堆栈分配详情、堆栈树分配和火焰树）用于查看方法调用关系和疑似泄漏故障点。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/PWfBgfnqSn2vto1JdH3e4w/zh-cn_image_0000002675091241.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE72D983F0395B4B7A55D5848EEA93C183564CEB7314EA204A518F9253EBAA7C)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/ZgxXlqf_TwirimMvgoRBHQ/zh-cn_image_0000002675011401.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF0B626246A44CC5F1DFA182EA4F7317525BFE0FEEC8404CC271BF2C46B7C90C)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/2GCbzfWDSfGBysGtm_Qjww/zh-cn_image_0000002645091446.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=34FB48CFF8E835C4E9A748A6E7ACDA1D04B1FFF3916DEC888F2B2C7291190474)

**下钻分析**

下钻分析的核心逻辑是从一个汇总的指标或表象问题出发，将其拆分成多个组成部分，然后挑出最关键的线索继续向下拆分，不断重复这个过程，直到定位到具体的根因。平台会根据故障特征ID进行聚类并筛选TOP应用版本、系统版本以及设备型号。开发者可根据此重点关注问题高发的版本及设备，更精确的定位问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/OBn5EQZgQFGaZTXNg7g51g/zh-cn_image_0000002644931536.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6ACDDBEF37476A16A5C28D48AA75130CCE5C8F0A95517E204C01E73FFE6D36B)

#### 修复与验证闭环

**修复建议**

故障详情页面会提供修复建议，开发者可根据建议优化代码。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/2ZgB7sXaTDmx3M6wzZEE_A/zh-cn_image_0000002675091245.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=D27458DA51EBBE98B36B0641881880BA591D97D2C9125E73053F407FDCC29785)

**修复建议与闭环**

1. 修改问题之后，可以在分析页面对应的泄漏对象标记已修复，并关注新版本的崩溃数据。
2. 对比修复前后的问题发生率，确认修复是否有效。

**故障模式库**

故障模式库中会收录常见的Native泄漏事件，针对不同的Native泄漏事件提供最佳实践和修复方案，并且提供案例库，收录Native泄漏问题案例和解决过程。开发者可以根据故障匹配到对应的案例，更方便高效的优化问题。

#### 基于Operation Analyzer平台分析

Operation Analyzer是DevEco Studio的插件，通过该插件可查看应用故障数据，数据与APMS平台一致。

#### Operation Analyzer平台入口

打开DevEco Studio后，在左侧可看到Operation Analyzer图标，点击后选择应用，再点击资源泄漏即可查看该类故障数据。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/wh7Uzzj3RnKzu88js23GRw/zh-cn_image_0000002675011403.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=05A7B63043C712866896405957E49E25E6F6047BF650C80A3D7FA3E1D0310B80)

#### 问题分析

**Operation Analyzer平台问题查看**

开发者可自定义筛选条件筛选需要查看的问题，可点击功能列表下具体的问题进一步查看问题详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/d4h43gExRPqHyqNxXz6ang/zh-cn_image_0000002645091448.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A00D62C3A4DF019827B78658F0DE467975D14AEEE3B3DD4F00F6CD2D74589CC)

**Operation Analyzer平台问题详情**

平台的问题详情页同APMS平台功能相同，开发者可查看故障分析与修复建议排查问题。如果修复建议不能支撑解决问题，可进一步查看证据链、现场数据进行具体分析，符号表页签支持上传符号表，还原堆栈信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/YYH9mp6WS1-38pC1KmQF3w/zh-cn_image_0000002644931538.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F43E18C2F7BD18AEDB4F6B8ABCEAA7344BCC725F71F52D40C51D3B3F5E9BE78)

开发者也可以查看问题分布图表，定位问题高发的应用版本、设备型号与系统版本，辅助进一步分析。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/J-M8vwVlQ5mg6wPw2HiaKg/zh-cn_image_0000002675091247.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=5ACFC01ADA2281F979E232310AD6FDD163988A9FA80DF103FD5FEFA12C2CC317)

**Operation Analyzer关联离线符号表**

Operation Analyzer平台提供了堆栈还原的能力，可以通过上传符号表（.so/.map/.json文件）完成堆栈还原，辅助分析问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/W859RfvTRIi1k_OSfTdVtQ/zh-cn_image_0000002675011405.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=B63011CF4F6FEB0DBF0781AB4B55126A9B5220D9CA86F1157A710CF8DCF717DB)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/XEt3UFvLRNGegNKFogTddg/zh-cn_image_0000002645091450.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=30918295913080B7024C0927B3AE90D2DE5407CA3DB3F8F651418B7BEE25C150)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/tp4lLVZSTc6rOaSNvS-FSQ/zh-cn_image_0000002644931540.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E74491A0D169DB8AF1B2AD6A147E8098DE24A69ED1FE239A9997A23E362A190)

**Operation Analyzer关联代码**

堆栈还原后，Operation Analyzer平台可将故障处与项目代码相关联，点击故障处可跳转到对应源码中，可辅助开发者更高效的定位问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/AT4QTEAtRQeQ2IY1yCqoyg/zh-cn_image_0000002675091249.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=40CF718A516251E1C7DCB13F3CBA1D2EC35202D6E6DB56109F5373C5E80E0488)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/Z8lWBooiQf-5n09oHYBrbg/zh-cn_image_0000002675011407.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=9185153B3976EC698D7191D9B22555103D9895607F9762114DA537CE4F609DD8)

#### 问题修复

Operation Analyzer平台会给出泄漏堆块、泄漏函数与修复建议，开发者可根据修复建议修复问题代码。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/7Y7LRqpSSteRJ1xlUiRg7g/zh-cn_image_0000002645091452.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEEBD0EA84148024AC3F6A4E2FC04EFDD0A7FE0EC21B4F187AA58E45FBAEB20B)
