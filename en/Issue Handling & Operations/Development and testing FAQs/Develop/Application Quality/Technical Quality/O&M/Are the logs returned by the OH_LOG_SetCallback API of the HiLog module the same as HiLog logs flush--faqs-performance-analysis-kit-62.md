---
title: "Are the logs returned by the OH_LOG_SetCallback API of the HiLog module the same as HiLog logs flushed to disk by the system?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-62
fileName: faqs-performance-analysis-kit-62
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:58"
---
# Are the logs returned by the OH_LOG_SetCallback API of the HiLog module the same as HiLog logs flushed to disk by the system?

The **OH_LOG_SetCallback** API returns all logs in the application running process that are specified by the log output level. The returned logs are not controlled by the system threshold mechanism.

HiLog logs flushed to disk by the system are the logs of all system processes that specified by the log output level, including the logs of the application running process listened for by the **OH_LOG_SetCallback** API. The logs flushed to disk are controlled by the system threshold mechanism, and the logs that exceed the threshold cannot be exported or saved.

Therefore, the number of logs returned by **OH_LOG_SetCallback** must be greater than or equal to the number of application logs flushed to disk.
