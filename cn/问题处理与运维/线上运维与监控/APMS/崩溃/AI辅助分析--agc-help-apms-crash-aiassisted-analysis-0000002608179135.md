---
title: "AI辅助分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-crash-aiassisted-analysis-0000002608179135
fileName: agc-help-apms-crash-aiassisted-analysis-0000002608179135
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 崩溃"
updated: "2026-10-09 13:47:02"
---
# AI辅助分析

AI分析与传统日志分析的核心区别在于传统分析是基于规则和模式匹配的方式给出问题分析结果及定界，而AI辅助分析利用大模型的推理能力，引用历史故障知识库和业界通用知识库，对故障日志进行推理和分析，将使用者从繁重、重复的日志筛选中解放出来，精力聚焦于问题的解决方案上。

1. 应用崩溃是高频的问题，大部分问题可能基于崩溃栈就能直接定位，但遇到类似空指针、地址越界、多线程及调用系统接口异常等问题往往无很好的方案定位，目前崩溃类问题中CPP_CRASH问题提供了AI分析能力，可以通过点击故障中的“AI分析”按钮在右侧弹出会话窗口获取到相应的分析结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/ZNU6WdMGSjmbAAz02b2X2g/zh-cn_image_0000002718929900.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=18E541D673866923A43425882621E5C6ABF8C5F28B9935ED8DDC59B818470AEB)
2. 以流式方式持续输出AI分析的结果，由浅到深逐步分析故障的根因给出相关的分析结果，包含【故障基本信息】、【根因分析】、【三级根因定位】、【证据链】、【根本原因】、【根因模块】、【修复建议】分析模块，使用者可以逐步掌握该类型的分析过程及关键点。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/xoYlpYfNTpu8ArB8DHRHww/zh-cn_image_0000002748609799.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8A7AEFCC29B8D73085297BD4017D335BDF40CC624C9765796AB94C2657203F8)
3. AI分析会结合鸿蒙系统的故障知识库给出对应的故障根因、根因模块和修复建议，使用者可以根据修复建议结合自身工程源码进行问题修复。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/bgMQ9K4ASsW0uHgt2P9_YA/zh-cn_image_0000002748529723.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=409ACB921AAC22126483740EAF01AD2B69D7BAF78E5B9B0D9695B8E560C2C289)
4. 使用结束后，通过点击空白处或右侧的“x”按钮能够关闭该对话框。
