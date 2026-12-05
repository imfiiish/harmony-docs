---
title: "如何将HAR（静态共享包）转为HSP（动态共享包）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-project-management-7
fileName: faqs-project-management-7
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 工程管理"
updated: "2026-10-27 03:14:40"
---
# 如何将HAR（静态共享包）转为HSP（动态共享包）

[HAR](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/har-package)转换成[HSP](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/in-app-hsp)可参考如下步骤：

1. 新建一个HSP，将HAR包拷贝到lib目录，并在HSP的oh-package.json5文件的dependencies下配置HAR包。
  ```
  "dependencies": {
    "myhar": "file:./lib/myHar.har" // MyHar.Har path: oh-package.json5 file in the same directory as the lib folder
  },
  ```
2. 在HSP的Index.ets中直接导出HAR内容。
  ```
  export * as myhar from 'myhar';
  ```
3. 最后编译该HSP。
