---
title: "Ability Category Schema Definition-Short Videos"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/short-videos-0000001265938034
fileName: short-videos-0000001265938034
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Short Videos

#### **Short Videos**

**videoClips-queryVideoClips**

**Request**

Request for information related to Huawei short videos.

Currently, this request does not have any parameters.

**Response**

Information related to Huawei short videos.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | / | No | VideoClipsInfo[] | Maximum number of items: 100 |

**Structure**

**VideoClipsInfo**

Short video information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| vodId | Short video ID. | Yes | string | Maximum length: 64 characters |
| vodName | Short video name. | Yes | string | Maximum length: 256 characters |
| spName | SP name. | No | string | Maximum length: 128 characters |
| playNum | Number of playback times. | No | int | / |
| image | Short video image. | No | ImageInfo | / |
| detailUrl | Short video URL. | Yes | Interaction | / |
