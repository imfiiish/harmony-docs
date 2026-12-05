---
title: "fileIo.open读取应用沙盒路径失败"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-29
fileName: faqs-local-file-manager-29
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:18"
---
# fileIo.open读取应用沙盒路径失败

**问题现象**

获取到demo中的歌曲path，将其转换为uri发送给另一个app。通过context获取应用文件的应用沙箱路径后，将其传入fileIo.open时发现报错。

**解决措施**

uid是系统中用于[应用沙箱](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/access-token-overview#应用沙箱)隔离的唯一标识符，它分配给每个应用进程，确保应用在运行时相互隔离（如文件系统，内存空间等），可以通过[getOsAccountLocalId接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9)获取。

进行文件共享时， 获取当前应用的uid，使用fileIo.chown修改文件属主，将uid更改为应用的。
