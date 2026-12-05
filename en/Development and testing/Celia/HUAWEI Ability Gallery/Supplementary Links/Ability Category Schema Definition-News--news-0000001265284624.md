---
title: "Ability Category Schema Definition-News"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/news-0000001265284624
fileName: news-0000001265284624
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-News

#### **News**

**news-newsInfo**

Application scope: HiSearch and HiVoice

**Request**

News query request.

A request example is as follows:

```
{
  "slots": {
    "newsCategory": {
      "name": "newsCategory",
      "slotType": "string",
      "values": [
        {
          "real": "Entertainment"
        }
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| beginDateTime | Earliest release time of a news article. The default value is three days before the current time. | No | DateTimeFormatString | / |
| endDateTime | Latest release time of a news article. The default value is the current time. | No | DateTimeFormatString | / |
| limit | Number of requested news records. The default value is **5**, and the maximum value is **10**. | No | string | Maximum length: 10 characters |
| newsCategory | News channel. By default, this parameter is left empty. For example, channels to which entertainment news belongs are as follows: important news, finance, real estate, science and technology, politics, culture, health, football, and society. | No | string | Maximum length: 128 characters |
| dateTime | News release time. By default, this parameter is left empty. For example, the value **Morning** indicates a piece of morning news. | No | string | Maximum length: 128 characters |
| person | News character. By default, this parameter is left empty. For example, if the latest news of an actor is required, set this parameter to the actor's name. | No | string | Maximum length: 128 characters |
| location | Place where the news happened. By default, this parameter is left empty. For example, if a piece of news about what happened in Shenzhen yesterday is required, set this parameter to **Shenzhen**. | No | string | Maximum length: 128 characters |
| keywords | Other keywords. By default, this parameter is left empty. For example, if a piece of news of interest rate increase is required, set this parameter to **interest rate increase**. | No | string | Maximum length: 128 characters |
| srcFrom | News source. By default, this parameter is left empty. For example, if a piece of news from XXX is required, set this parameter to **XXX news**. | No | string | Maximum length: 128 characters |

**Response**

News.

A response example is as follows:

```
{
  "newsInfo": [
    {
      "contentId": "abcd-1234-fghi-5678",
      "pubTime": "20181201202000000",
      "title": "New title",
      "source": "XX news",
      "subtitle": "News subtitle",
      "digest": "Digest",
      "voiceUrl": "https://example.com/voice.mp3",
      "image": {
        "medium": {
          "url": "https://example.com/img.png",
          "widthPixels": 600,
          "heightPixels": 400
        }
      },
      "link": {
          "webURL": "",
          "deepLink": {
            "url": "demo://news/action?param1=xxx¶m2=yyy",
            "appName": "demo",
            "appPackage": "com.demo.news",
            "minVersion": "",
            "minAndroidAPILevel": "23"
          },
          "quickApp": {
            "url": "hap://app/com.huawei.hag/demo/news",
            "minPlatformVersion": "",
            "minVersion": ""
          }
        },
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| newsInfo | / | No | NewsInfoItem[] | Maximum number of items: 128 |

**news-newsVideoInfo**

**Request**

Request for information related to Huawei news short videos.

Currently, this request does not have any parameters.

**Response**

Response to the request for information related to Huawei news short videos.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | / | No | NewsVideoInfo[] | Maximum number of items: 100 |

**Structure**

**NewsInfoItem**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| contentId | Content ID. | Yes | string | Maximum length: 128 characters |
| pubTime | Release time. | Yes | DateTimeFormatString | / |
| title | Title. | Yes | string | Maximum length: 128 characters |
| source | News source. | Yes | string | Maximum length: 128 characters |
| subtitle | News subtitle. | No | string | Maximum length: 128 characters |
| digest | Digest of an article, which contains about 160 characters. By default, this parameter is left empty. | No | string | Maximum length: 256 characters |
| voiceUrl | Voice URL of an article. By default, this parameter is left empty. The value must be an HTTPS URL. In the voice scenario, the response must contain non-empty character strings. | No | string | Maximum length: 512 characters |
| image | News image. | No | ImageInfo | / |
| link | Link to the page where news is played. | No | Interaction | / |

**NewsVideoInfo**

News short video information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| vodId | News short video ID. | Yes | string | Maximum length: 64 characters |
| vodName | News short video name. | Yes | string | Maximum length: 256 characters |
| spName | SP name. | No | string | Maximum length: 128 characters |
| playNum | Number of playback times. | No | int | / |
| image | News short video image. | No | ImageInfo | / |
| detailUrl | URL of a news short video. | Yes | Interaction | / |
| publishTime | News release time, in *yyyyMMddHHmmss* format. | No | string | Maximum length: 14 characters |
| spIcon | URL of an SP icon. | No | string | Maximum length: 256 characters |
