---
title: "What is the multithreading model of the system?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-32
fileName: faqs-arkts-32
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:50"
---
# What is the multithreading model of the system?

TaskPool APIs support multithreading development. Resident time-consuming tasks can use worker threads, with a maximum limit of 64.

It is recommended that the FFRT thread pool be used on the native side, and the number of pthreads will not be affected.
