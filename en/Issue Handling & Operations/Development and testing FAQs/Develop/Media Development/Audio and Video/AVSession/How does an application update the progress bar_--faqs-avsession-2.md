---
title: "How does an application update the progress bar?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-avsession-2
fileName: faqs-avsession-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > AVSession"
updated: "2026-05-15 01:46:48"
---
# How does an application update the progress bar?

If an application expects to display and control the playback progress in the media controller, it must set the resource duration to the AVSession and register a callback for seek commands to respond to the progress control from the media controller. An application can update the progress bar when the playback speed or status changes, thereby conserving system resources.

**Reference**

[Performing Progress Control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-access-scene#performing-progress-control)
