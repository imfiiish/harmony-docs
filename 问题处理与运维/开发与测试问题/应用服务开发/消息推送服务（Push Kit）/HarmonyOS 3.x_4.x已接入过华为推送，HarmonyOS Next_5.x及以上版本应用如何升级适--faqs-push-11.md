---
title: "HarmonyOS 3.x/4.x已接入过华为推送，HarmonyOS Next/5.x及以上版本应用如何升级适配"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-push-11
fileName: faqs-push-11
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 消息推送服务（Push Kit）"
updated: "2026-10-27 03:02:25"
---
# HarmonyOS 3.x/4.x已接入过华为推送，HarmonyOS Next/5.x及以上版本应用如何升级适配

#### 问题现象

HarmonyOS 3.x/4.x已接入过[推送服务（Push Kit）](https://developer.huawei.com/consumer/cn/doc/HMSCore-Guides/service-introduction-0000001050040060)，现在需要给HarmonyOS Next/5.x及之后的系统版本推送通知，应用需要如何升级适配。

#### 背景知识

HarmonyOS 3.x/4.x应用适配HarmonyOS Next/5.x需要在[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/#/home/)上创建不同APP ID的应用，创建流程可参考官网[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。

HarmonyOS Next/5.x接入[Push Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-kit-introduction)，开发流程按客户端和服务端可分为以下几个步骤。

- 客户端：
  1. 开通推送服务。
  2. 申请通知消息自分类权益。
  3. Push Token获取与场景化消息推送。
- 服务端：
  1. 基于服务账号生成鉴权令牌。
  2. 调用REST API推送场景化消息。
  3. 开发消息回执。

#### 解决方案

HarmonyOS Next/5.x应用升级适配Push Kit流程按客户端和服务端差异点主要在以下几个方面。

**客户端：**

- 开通推送服务：HarmonyOS 3.x/4.x与HarmonyOS Next/5.x应用在同一个项目中时，HarmonyOS 3.x/4.x应用接入Push Kit时已开通过推送服务，HarmonyOS Next/5.x应用无须再开通推送服务权益。但需要注意HarmonyOS Next/5.x应用除Wearable设备外，数据处理地固定为中国。
- 自分类权益：自分类权益以应用为维度，适配HarmonyOS Next/5.x仍需要开通对应权益。HarmonyOS Next/5.x及以上系统版本的自分类权益请了解详情，HarmonyOS 3.x/4.x及以下系统版本的自分类权益请了解详情。

**服务端：**

- 基于服务账号生成的鉴权令牌：HarmonyOS Next/5.x只支持基于服务账号生成鉴权令牌（JSON Web Token）方式，如果之前HarmonyOS 3.x/4.x使用的是OAuth 2.0开放鉴权（客户端模式），需要修改鉴权生成方式。
- 调用REST API推送场景化消息：场景化消息请求体结构中，请求URL版本为V3（https://push-api.cloud.huawei.com/v3/[projectId]/messages:send）时，仅支持给HarmonyOS Next/5.x及之后的系统版本推送通知；版本为V2（https://push-api.cloud.huawei.com/v2/[projectId]/messages:send）时，仅支持给HarmonyOS 3.x/4.x的系统版本推送通知。HarmonyOS Next/5.x应用接入Push Kit时服务端开发可以参考Push Kit服务端样例。
- 开发消息回执：HarmonyOS Next/5.x需要使用V2回执接口，V1接口不支持/v3/{projectId}/messages:send接口发消息回执。HarmonyOS 5及以上系统版本请查看回执说明，HarmonyOS 3.x/4.x及以下系统版本请查看回执说明。
- HarmonyOS 开发者中心在线推送通知消息：在线测试推送消息时，HarmonyOS Next/5.x应用需要选择“推送通知（V3 Beta）”页签，HarmonyOS 3.x/4.x版本应用需要选择“推送通知（V2）”页签。

#### 总结

HarmonyOS 3.x/4.x与HarmonyOS Next/5.x客户端和服务端Push Kit接入均存在差异，如果您的项目之前已经基于HarmonyOS 3.x/4.x的系统接入过Push Kit，仍然需要按照HarmonyOS Next/5.x[开发流程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-gettingstart#开发流程)重新进行开发客户端和服务端。

#### 常见FAQ

Q：HarmonyOS 3.x/4.x和HarmonyOS Next/5.x使用的HarmonyOS 开发者中心账号是同一个吗，Push kit接入时使用的基于服务账号生成的鉴权令牌是账号级别的还是项目级别？

A：HarmonyOS 3.x/4.x和HarmonyOS Next/5.x使用的HarmonyOS 开发者中心账号可以是同一个账号，[基于服务账号生成的鉴权令牌](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-jwt-token)是项目级别的，可以在华为开发者联盟的[API Console](https://developer.huawei.com/consumer/cn/hdc-console/#/home/)上生成。

Q：HarmonyOS 5基于服务账号生成鉴权令牌需要创建服务账号密钥，选择的项目中同时包含了HarmonyOS 3.x/4.x和HarmonyOS Next/5.x的应用是否会影响线上HarmonyOS 3.x/4.x应用正常推送？

A：创建[服务账号密钥](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-credential-0000002723016406#section3554194116341)不影响项目中HarmonyOS 3.x/4.x应用线上推送。

Q：在HarmonyOS 开发者中心测试推送消息时提示Push Token不合法是什么原因？

A：请检查是否选择了正确的推送通知页签。HarmonyOS Next/5.x应用需要选择“推送通知（V3 Beta）”页签，HarmonyOS 3.x/4.x应用需要选择“推送通知（V2）”页签。如果应用类型与页签不匹配，会导致Push Token不合法。
