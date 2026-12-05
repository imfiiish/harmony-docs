---
title: "rcp请求是否有数据大小限制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-remote-communication-2
fileName: faqs-remote-communication-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 远场通信（Remote Communication）"
updated: "2026-10-27 03:22:18"
---
# rcp请求是否有数据大小限制

rcp请求默认情况下，[response](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-rcp#response)响应中最大数据量为50MB，超过此限制建议通过[HttpEventsHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-rcp#httpeventshandler)的[onDataReceive](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-rcp#ondatareceive)实现流式数据接收。

**参考链接**

[response](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-rcp#response)

[HttpEventsHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-rcp#httpeventshandler)

[onDataReceive](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-rcp#ondatareceive)
