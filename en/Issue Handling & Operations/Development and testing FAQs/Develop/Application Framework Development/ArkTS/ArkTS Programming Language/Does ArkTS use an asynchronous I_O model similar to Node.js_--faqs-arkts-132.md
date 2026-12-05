---
title: "Does ArkTS use an asynchronous I/O model similar to Node.js?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-132
fileName: faqs-arkts-132
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:04"
---
# Does ArkTS use an asynchronous I/O model similar to Node.js?

Node.js uses the event loop system to process asynchronous operations and supports callback functions and promises. Similarly, ArkTS uses a coroutine-based asynchronous I/O mechanism, in which I/O events are distributed to I/O threads without blocking JS threads. Asynchronous operations can be processed using callback functions or Promise/async/await paradigm.
