---
title: "不同开发者的应用之间如何实现用户数据互通"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-faq-19
fileName: account-faq-19
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Account Kit（华为账号服务） > Account Kit常见问题"
updated: "2026-11-30 07:08:54"
---
# 不同开发者的应用之间如何实现用户数据互通

不同开发者的应用，可以使用GroupUnionID关联用户数据来实现数据互通。GroupUnionID是华为账号用户在关联主体账号组内的唯一标识。不同开发者账号加入同一关联主体账号组后，其组内所有开发者的应用获取到用户的GroupUnionID相同。应用获取GroupUnionID流程如下：

1. 开发者账号加入同一关联主体账号组。
  通过[创建关联主体](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-account-group-guide-0000002723019802#section15387160135710)，创建“跳转互通”类型的关联主体，然后在关联主体中[添加关联主体成员](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-account-group-guide-0000002723019802#section1622135572)。
2. 获取GroupUnionID。
  - 针对新用户，在登录时可以直接获取GroupUnionID，具体指导请参考：[通过Authorization Code获取GroupUnionID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-get-groupunionid-code)。
  - 针对已获取OpenID或UnionID的用户，可以批量获取GroupUnionID，具体指导请参考：[通过OpenID或UnionID获取GroupUnionID](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-get-groupunionid)。

GroupUnionID是一个大小写敏感的字符串，最大长度为64字符，在存储、查询、比较GroupUnionID时，请务必保留其原始大小写。
