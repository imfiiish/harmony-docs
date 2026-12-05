---
title: "RAG概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/data-augmentation-rag-overview
fileName: data-augmentation-rag-overview
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Data Augmentation Kit（数据增强服务） > RAG"
updated: "2026-11-30 07:09:43"
---
# RAG概述

RAG（Retrieval-Augmented Generation，检索增强生成）融合了智能检索与知识库技术，通过知识库驱动内容生成，具备强大的可解释性和深度定制能力。应用可通过接入Data Augmentation Kit提供的[RAG](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataaugmentation-rag-api)能力，快速实现知识问答、智慧助手等业务场景。本模块还支持通过模板灵活配置RAG运行的核心参数，实现全流程的深度定制。

其工作原理为：请求大语言模型解析用户问题，智能检索知识库内容，最终由大模型融合检索结果并生成自然流畅的回复。下文将以流式的知识问答场景为例，详细说明RAG的使用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/h-xJl9QYTHyFAMiKn2Mhzg/zh-cn_image_0000002798151860.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACFC9148EC70D6B11D9B6729C73414EF1F2C0CC720CB7AABAED645CB2F0B0BC1)
