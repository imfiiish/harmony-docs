---
title: "字体管理器中注册自定义字体时字体文件的路径如何填写"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-32
fileName: faqs-local-file-manager-32
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:18"
---
# 字体管理器中注册自定义字体时字体文件的路径如何填写

建议将字体文件放置在rawfile目录中，通过路径/data/storage/el1/bundle/entry/resources/rawfile/进行访问。请注意，放置文件会占用应用安装所需的存储空间，避免放置过大的文件。

**参考链接**

[资源分类与访问](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/resource-categories-and-access)
