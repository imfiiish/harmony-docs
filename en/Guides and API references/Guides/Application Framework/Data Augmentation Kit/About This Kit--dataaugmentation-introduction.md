---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataaugmentation-introduction
fileName: dataaugmentation-introduction
lang: en
section: "Guides and API references > Guides > Application Framework > Data Augmentation Kit"
updated: "2026-12-02 11:49:42"
---
# About This Kit

Data Augmentation Kit provides the knowledge base, knowledge retrieval, retrieval-augmented generation (RAG), and on-device question & answer (Q&A) model capabilities to build a personalized intelligent data platform, delivering personalized intelligent experience.

#### Capabilities

Data Augmentation Kit provides the following capabilities:

- [RAG](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/data-augmentation-rag-overview): The kit provides a natural language processing technology that combines retrieval and generation techniques. It dynamically retrieves relevant information from external knowledge bases to assist in generating more accurate and reliable text content. Its core objective is to address the limitations of traditional generation models that rely on static knowledge, by integrating real-time knowledge retrieval with flexible content generation.
- [Intelligent data retrieval](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataaugmentation-retrieval): The kit provides a knowledge retrieval framework based on multi-channel recall and re-ranking. In addition to traditional text retrieval based on inverted indexes, the kit also provides semantic retrieval based on vector indexes.
- [On-device Q&A model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataaugmentation-localchatmodel): The kit provides methods for accessing on-device models for Q&A, and uses AI Model Manager to connect to large language models (LLMs) to answer user questions within the device.

#### Highlights

#### RAG

- Real-time knowledge: The knowledge base can be dynamically updated without retraining the model, making it suitable for domains with frequent changes, such as news and policies.
- Enhanced reliability: The generated content is based on retrieval results, reducing model hallucinations (fabricated information) and supporting answer traceability.
- Flexible adaptation: A model can quickly switch between knowledge bases in different domains, reducing cross-scenario deployment costs.
- Long-tail question coverage: External knowledge bases are used to supplement the knowledge of niche domains on which the model has not been trained.

#### Intelligent Data Retrieval

- Intelligent data construction: App data is processed and converted into knowledge, and the knowledge is stored in storage engines such as inverted index databases, vector databases, and graph databases.
- Intelligent data retrieval: This kit supports complex data retrieval scenarios such as condition-based filtering and semantic understanding for integrated queries across various data types (such as images and text) or databases. Intelligent data retrieval is implemented in two phases: multi-channel recall and re-ranking.
- RAG-based knowledge Q&A: This kit combines retrieval and generation techniques to dynamically retrieve information from external knowledge bases, improving the accuracy of LLMs in answering questions and reducing hallucinations (fabricated information).

#### Accessing the On-Device Q&A Model

- An app can choose to use the on-device Q&A model, which ensures that data processing is performed locally to effectively protect user privacy.

#### Basic Concept

- LLM: an artificial intelligence (AI) model based on deep learning. It masters language rules through training on massive text data and can understand and generate human languages.
- Chunk: a logical or structural unit formed by splitting text during knowledge processing. Currently, a single chunk contains a default of 3072 characters (where one character refers to either one Chinese character or one English letter).
- Recall: a method of using a specific strategy or algorithm to quickly filter the candidate result set from massive data.

#### Constraints

#### Supported Countries/Regions

Currently, this kit is available only in the Chinese mainland.

#### Supported Devices

This kit is applicable to the following devices:

| Capability | Constraint |
| --- | --- |
| RAG | PC/2-in-1 device |
| Intelligent data retrieval | Phone, PC/2-in-1 device, and tablet |
| On-device Q&A model | PC/2-in-1 device |

#### Emulator Support

This kit is not supported on the Emulator.
