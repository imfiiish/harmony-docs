---
title: "How does an application respond to loop mode switching commands from the media controller?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-avsession-1
fileName: faqs-avsession-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > AVSession"
updated: "2026-11-13 02:32:09"
---
# How does an application respond to loop mode switching commands from the media controller?

After creating an AVSession, the application must listen for loop mode changes to process control commands from the media controller. Currently, the system supports four fixed loop modes: shuffle, sequential playback, single loop, and playlist loop. The application obtains the loop mode in use from the callback. It can determine the next loop mode and set it to the AVSession.

**Reference**

[Setting the Loop Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-access-scene#implementing-loop-mode)
