---
title: "并发场景下AES加密失败"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-universal-keystore-3
fileName: faqs-universal-keystore-3
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 密钥管理（Universal Keystore）"
updated: "2026-10-27 03:22:18"
---
# 并发场景下AES加密失败

**原因**

使用HUKS重复导入相同的密钥时，[huks.importKeyItem](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-huks#huksimportkeyitem9)会判断密钥是否存在。如果存在，会删除并重新生成密钥，这可能导致其他线程的init操作失败。

**解决措施**

使用HUKS时，相同密钥只需导入一次，系统会安全存储密钥，并使用密钥别名进行密码学操作。如果不需要系统保存密钥，可以使用cryptoFramework。
