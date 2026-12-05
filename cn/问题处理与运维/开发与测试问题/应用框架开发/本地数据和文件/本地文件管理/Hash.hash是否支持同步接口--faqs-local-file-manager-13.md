---
title: "Hash.hash是否支持同步接口"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-13
fileName: faqs-local-file-manager-13
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:14"
---
# Hash.hash是否支持同步接口

**解决措施**

[@ohos.file.hash](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-hash)提供文件哈希处理能力。

其中的[Hash.hash](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-hash#hashhash)方法为异步方法，目前不支持同步方法。若需实现同步逻辑，可将该方法的调用放在回调函数中。
