---
title: "RAG Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/data-augmentation-glossary-rag
fileName: data-augmentation-glossary-rag
lang: en
section: "Guides and API references > Guides > Application Framework > Data Augmentation Kit > Data Augmentation Kit Glossary"
updated: "2026-12-02 11:49:50"
---
# RAG Glossary

This document describes the core terms involved in the RAG module of Data Augmentation Kit, which are sorted alphabetically.

#### C

#### Config

Configuration items of a RAG session, including three core properties: Large Language Model (LLM), retrievalConfig, and retrievalCondition.

#### K

#### knowledge base

Structured data storage formed after knowledge processing, including the vector database and inverted index database, providing retrieval support for RAG.

#### R

#### RunConfig

Streaming Q&A configuration items. [StreamType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-rag-api#streamtype) is used to specify the type of data (such as the thought process, reference source, and final answer) to be output in streaming mode.

#### runId

Unique identifier of a specific streaming Q&A in a session. It is used to cancel a specified Q&A task.

#### RetrievalConfig

Object for configuring knowledge base connection information in the RAG. It includes the channel configurations (channelConfigs) of the vector database and inverted index database, which determine the data source for retrieval.

#### RetrievalCondition

Object for configuring retrieval query and ranking policies in the RAG. It includes the retrieval target table (fromClause), recall fields (responseColumns), vector query conditions (vectorQuery), and reranking method (rerankMethod).

#### S

#### score

Rating of the answer returned by the RAG by the user. Value range: [1, 5], used for feedback and model optimization.

#### StreamType

Enumeration of the types of streaming Q&A output data. It includes THOUGHT (value 0), which indicates the thought process, REFERENCE (value 1), which indicates the reference source, and ANSWER (value 2), which indicates the final answer.
