---
title: "huks.isKeyItemExist和huks.hasKeyItem的区别"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-universal-keystore-12
fileName: faqs-universal-keystore-12
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 密钥管理（Universal Keystore）"
updated: "2026-10-27 03:22:20"
---
# huks.isKeyItemExist和huks.hasKeyItem的区别

[huks.isKeyItemExist](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-huks#huksiskeyitemexist9)：若密钥存在，data为true，若密钥不存在，则error中会输出密钥不存在的error code。开发者需要通过错误码判断密钥不存在，不符合逻辑习惯。建议使用hasKeyItem接口。

[huks.hasKeyItem](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-huks#hukshaskeyitem11)：若密钥存在，返回值为true，若密钥不存在，返回值为false。
