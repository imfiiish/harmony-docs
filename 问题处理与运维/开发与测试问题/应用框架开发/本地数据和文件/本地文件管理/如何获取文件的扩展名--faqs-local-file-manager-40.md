---
title: "如何获取文件的扩展名"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-40
fileName: faqs-local-file-manager-40
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:19"
---
# 如何获取文件的扩展名

可以使用[fileIo.listFile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-fs#fileiolistfile)接口获取文件夹目录下的文件列表，该接口的返回值为文件名称数组，通过获取到的文件名进行字符串的处理来获取文件的扩展名。例如，可通过字符串的lastIndexOf()方法定位最后一个点号位置，再用substring()截取扩展名部分。
