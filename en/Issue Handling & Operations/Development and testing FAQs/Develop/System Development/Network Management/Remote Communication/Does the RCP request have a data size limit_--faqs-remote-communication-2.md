---
title: "Does the RCP request have a data size limit?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-remote-communication-2
fileName: faqs-remote-communication-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Remote Communication"
updated: "2026-11-20 03:44:06"
---
# Does the RCP request have a data size limit?

By default, the maximum data volume in the [response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#response) of an RCP request is **50 MB**. If the data volume exceeds the limit, you are advised to receive the data in streaming mode using [onDataReceive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#ondatareceive) of [HttpEventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#httpeventshandler).

**Reference**

[response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#response)

[HttpEventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#httpeventshandler)

[onDataReceive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#ondatareceive)
