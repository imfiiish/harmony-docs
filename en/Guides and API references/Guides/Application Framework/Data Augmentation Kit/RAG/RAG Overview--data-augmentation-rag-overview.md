---
title: "RAG Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/data-augmentation-rag-overview
fileName: data-augmentation-rag-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Data Augmentation Kit > RAG"
updated: "2026-12-02 11:49:50"
---
# RAG Overview

Retrieval-Augmented Generation (RAG) integrates intelligent retrieval and knowledge base technologies. It drives content generation through knowledge bases, offering strong interpretability and deep customization capabilities. Apps can quickly implement services such as knowledge Q&A and smart assistant by integrating the [RAG](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-rag-api) capability provided by Data Augmentation Kit. This kit also allows you to flexibly configure core parameters for RAG running through templates, enabling in-depth customization in the entire process.

The working principle is as follows: The LLM parses user queries, intelligently retrieves content from the knowledge base, and finally integrates the retrieval results to generate natural and smooth replies. The following uses the streaming knowledge Q&A scenario as an example to describe how to use RAG.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/i1P0FanMRh6WNsU-EP5k-A/en-us_image_0000002800109678.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=25A9A3B1745395DC38D3D5B64582E9B009A61CDC4FF22E739432F1BB67CD38AD)
