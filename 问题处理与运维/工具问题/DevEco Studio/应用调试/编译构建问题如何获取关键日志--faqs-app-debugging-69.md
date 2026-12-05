---
title: "编译构建问题如何获取关键日志"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-69
fileName: faqs-app-debugging-69
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试"
updated: "2026-10-27 03:15:04"
---
# 编译构建问题如何获取关键日志

#### 问题现象

在日常开发过程中，会经常使用IDE开发运行项目，也会碰到很多与IDE编译构建相关的问题和报错，那么如何收集信息来定位问题原因？

#### 背景知识

- hvigor-config.json5文件主要包含以下内容：
  - 指定当前工程的开发态构建工具版本号、构建任务和脚本的依赖版本等。
  - 指定构建工具的相关能力，包括日志级别、执行策略等。
  - 指定构建的运行时node的相关配置参数，以及其他传递给构建脚本的额外参数等。
- 守护进程是作为后台进程运行而不是在交互式用户的直接控制下运行的计算机程序。Hvigor守护进程是一个持续存在的后台进程，可以减少运行构建所需的时间。
- Build Analyzer是一款用于分析和优化项目构建过程的工具，它可以帮助开发者可视化地分析和排查构建过程中的性能和内存问题。

#### 解决方案

Build窗口中编译报错

：

1. 首先获取IDE版本、SDK版本（编译工具链版本，与hvigor强相关）、hvigor版本，以及hvigor-config.json5配置信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/7AS4yUWSQiWBpAffWAJZxw/zh-cn_image_0000002628569314.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=35978F80C1BD1986D0F609FEE0F06FA6A629BC9E19D42917E7560613B02C460D)
2. 将stacktrace设置为true，并重新编译，详见步骤3。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/nA1Wr7ISS-KYM9UAlU8qwg/zh-cn_image_0000002658928629.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=3796BFD04E8E30DE4FDAE760ACB5DE69EF5A8E08835469AAA01AC09DD996F877)
3. 再次编译，给出Build窗口的编译报错信息（含堆栈）。需要完整的包含报错堆栈上下文的完整构建日志（最好是构建报错完整txt文本）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/k3Qp-UXoTtCZT2xoAxHkQQ/zh-cn_image_0000002628409408.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=77D9B27BA61A6DC08BF92488BFB338BEA4D3D978EE79D05BCD2B39B67561CA28)

daemon类问题

：

1. 获取hvigor版本，需要hvigor-config.json5截图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/fDveDiG-Q1O81oAsI4JkdA/zh-cn_image_0000002658808677.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=11D6336A68A9668BBB7110CC24335C501F2D36F562095C4B176CA7C7C3A7888D)
2. 在Build窗口获取daemon日志。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/iT70I3IZRLOKIMB9qws2Jw/zh-cn_image_0000002628569316.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A8368821DFAF06EB0225601C8103A56FF47C14065F795F359200565C7CC9440)
  如果出现上图报错给出了daemon具体地方，获取该daemon日志即可，如果没出现需要复现问题并重新获取daemon日志。如下获取路径为：C:\Users\xxxxx\.hvigor\daemon\log\5.19.0。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/bOFRlkxjTZSb3LBJ9F_Iag/zh-cn_image_0000002658928631.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AA20F57BF3DD68BD1CF7DBA78557D14D5C4DD58560715E9E0ECDF686EED9C80)
3. 获取idea.log的日志。点击IDE上方选项：Help->Show Log in Explorer。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/3WrtA5VtTh6mVf4qT0UhNw/zh-cn_image_0000002628409410.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BE33DE2608C6D91E3D07AD23502D34417AE72DF4E08A089A0044170A63A1BCF)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/XBWdb3M-TD6qLhjcMcqq4Q/zh-cn_image_0000002658808679.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F3DC39A34B3E8BECDE3326728E60EDA46F995D436B05775FEE859636B18B9BB)

构建耗时问题

：

1. 获取IDE和hvigor版本。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/nCMTCAINQpGsMpI2KhRgbw/zh-cn_image_0000002628569318.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=20D7F4DB76668E126186824587E327163982522229F2D696BC48D90EFB82E052)
2. 勾选高级模式，并重新构建工程获取新的分析日志。在Settings中搜索Hvigor，勾选Use build analysis mode，选择verbose（旧版本）/advanced（新版本）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/xen2eUULRR22M30P3vlW6Q/zh-cn_image_0000002658928633.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD822CEBFA3195BAF9886AE138B8F046EAEFE6874FA888852339651D66A4B949)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/e3YmIcp1SUC_TUTo2L4P_A/zh-cn_image_0000002628409412.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F83A8D2704ACA2DF7448EC3D302FAE0E5A187C54E3CE47E48E45625DA68C9DF4)
3. 找到耗时久的任务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/BLjhJVTOTGS3iAO2sOaZRA/zh-cn_image_0000002658808681.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=429638070B65EB3A8FAECE622EFD387FC1D929293E300E727E583459BBDBE5BB)
4. 一直展开，找到耗时最久的几个小任务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/biU7tx-aTWKGDB0TpDcP6g/zh-cn_image_0000002628569320.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B884D01A4D79B0824431AEBE134523EA3065829E3A96734A14ADBF094CC01CD)
5. 最后获取report.json（最好找到此次编译的report.json），点击右上角导出按钮，导出report。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/x6StFFM7QDaL1vUOtmwS2Q/zh-cn_image_0000002658928637.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=33521B08F8851912EE80CBDDE8C872198C7D02FAE85C3DC649F2A5CB362C525A)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/VXcbmZHLQiOOGWVfxyJrGA/zh-cn_image_0000002628409414.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A81E38964FB7ACE544C4D8DD73B3B187A9667186541FBCD3081815A49D08AC2)

#### 常见FAQ

Q：IDE编译项目报错构建信息较多，如何快速定位报错信息？

A：在IDE的Build中搜索“hvigor ERROR”可快速定位到hvigor构建的相关报错信息。

Q：IDE编译的错误信息在build Output输出窗口中会淹没在warning信息，如何快速过滤出来？

A：Build Output下的左边第二个open Build Analyzer下的Tasks，可以点击Error看到具体的报错。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/D6dWsN1WSxmhBNkLOJfLBA/zh-cn_image_0000002658808683.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=20BEB693A2A7DADC52328DA38A09329FD6239AB7AF5F904E5F5FDA894E4475EF)

#### 总结

大部分问题可以通过分析日志发现问题根因，还有部分问题需要结合运行场景和条件进行分析，在收集日志时还需要注意：

- 日志时效性：设备重启后部分日志可能丢失，建议发现问题后立即导出分析。
- 混淆工程：Release包崩溃需通过IDE反混淆工具还原符号表，确保可关联源码。
