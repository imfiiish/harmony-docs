---
title: "AirTouch格式说明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/format-description-0000002112248816
fileName: format-description-0000002112248816
lang: cn
section: "上架分发与运营 > 分发 > AirTouch > 制作标签"
updated: "2026-04-09 11:18:05"
---
# AirTouch格式说明

标签如果包含AirTouch格式的记录，标签内容就会转发给AirTouch，由AirTouch对内容进行处理，符合AirTouch格式的标签定义如下：

| 格式 | 字段 | 示例 |
| --- | --- | --- |
| AirTouch格式记录 | Record Head | TNF：0x02（NdefRecord.TNF_MIME_MEDIA） |
| Type | hw或airtouch |  |
| Payload | AirTouch标签内容 |  |

AirTouch标签内容为“[创建服务](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/create-service-0000002105172798#ZH-CN_TOPIC_0000002105172798__li1318115108185)”章节下载的标签内容（下载下来后需先进行Base64解码，再写入Payload）。

标签内容说明（Base64编码）：

Airtouch标识|AirTouch格式版本信息|AirTouch签名|AirtTouch ID|AirTouch跳转信息|AirTouch跳转参数| Airtouch签名公钥。

其中，当开发者在[新建商家直达服务](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/create-service-0000002105172798#ZH-CN_TOPIC_0000002105172798__li20667114554214)配置签名算法字段时，如果选择HMACSHA256签名算法，则标签内容中含有AirTouch签名信息，无AirTouch签名公钥信息；如果选择RSA3072签名算法，则标签内容中含有AirTouch签名信息和AirTouch签名公钥信息。
