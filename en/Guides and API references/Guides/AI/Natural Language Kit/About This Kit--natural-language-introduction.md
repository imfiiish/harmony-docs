---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/natural-language-introduction
fileName: natural-language-introduction
lang: en
section: "Guides and API references > Guides > AI > Natural Language Kit"
updated: "2026-12-02 11:46:37"
---
# About This Kit

Natural Language Kit provides multiple basic capabilities related to text semantic understanding, helping you better process and analyze text data. To be specific, this kit implements the following functions:

1. Word segmentation: Divides a piece of text into independent word units to identify each word in a sentence. This is a basic step for natural language processing, laying a foundation for subsequent tasks such as semantic analysis and information extraction.
2. Entity extraction: Identifies text entities with specific meanings, such as persons' names, place names, dates and times, digits, mobile numbers, and email addresses. These entities play an important role in many scenarios, for example, information retrieval, knowledge graph construction, and intelligent Q&A.

You can use the preceding capabilities to develop various intelligent apps based on their own service scenarios to achieve business goals.

#### Constraints

#### Supported Devices

Phones, tablets, and PCs/2-in-1 devices.

#### Supported Country/Region

Currently, this kit is available only in the Chinese mainland.

#### Constraints on Capabilities

| AI Capability | Constraint |
| --- | --- |
| Word segmentation | - Supported languages: simplified Chinese, English within a Chinese context, and traditional Chinese - Text length: no more than 1,000 characters |
| Entity extraction | - Supported languages: simplified Chinese, English within a Chinese context, and traditional Chinese - Supported entities: time, location, email address, courier number, flight number, person's name, mobile number, website link, verification code, and certificate number - Text length: no more than 1,000 characters |

**Note:**

Natural Language Kit allows concurrent access of multiple apps, but one app can call an API only once at a time. If a process attempts to call an API multiple times in the same process at a time, an error indicating that the system is busy is returned (error code: 1011200002). If different processes attempt to call the same API at the same time, only one of them will succeed, and other processes will wait in a queue.

#### Emulator Support

This kit is not supported on emulators.
