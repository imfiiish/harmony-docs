---
title: "Ability Category Schema Definition-Smart chat"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/smart-chat-0000001310467229
fileName: smart-chat-0000001310467229
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Smart chat

**Smart Chat**

**riddle-riddleInfo**

**Request**

Riddle check request.

A request example is as follows:

```
{
  "slots": {
      "category": {
        "name": "category",
        "slotType": "string",
        "values": [
          {"real":"Word or character riddle"}
        ]
      },
      "author": {
          "name": "author",
          "slotType": "string",
          "values": [
            {"real":""}
          ]
      },
      "keyword": {
          "name": "keyword",
          "slotType": "string",
          "values": [
            {"real":""}
          ]
      }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| category | Riddle category, for example, **Word or character riddles, Riddles for children, Romantic riddles, Animal riddles, Lantern riddles,**or**Idiom and allusion riddles**. | No | string | Maximum length: 64 characters |
| author | Riddle author. | No | string | Maximum length: 64 characters |
| keyword | Riddle keyword. | No | string | Maximum length: 128 characters |

**Response**

Riddle check response.

A response example is as follows:

```
{
  "riddleInfo":[
  {
      "id": "1",
      "category":"Riddles for children" ,
      "author": "",
      "title": "What kind of table do you find in the field?",
      "answer": "A vegetable",
      "link": {
        "webURL": "",
        "deepLink": {
          "url": "url",
          "appName": "appName",
          "appPackage": "appPackage",
          "minVersion": "",
          "minAndroidAPILevel": "23"
        },
        "quickApp": {
          "url": "url",
          "minPlatformVersion": "",
          "minVersion": ""
        }
      }
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| riddleInfo | Riddle information. (Object array. A maximum of 20 results can be returned each time. If the number of results exceeds 20, the system re-obtains the results.) | Yes | RiddleInfoItem[] | / |

**Structure**

**RiddleInfoItem**

Riddle entry.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| id | Riddle entry ID. | Yes | string | / |
| category | Riddle category, for example, **Romantic riddles**. | Yes | string | / |
| author | Riddle author. | Yes | string | Maximum length: 128 characters |
| title | Riddle title, for example, **What kind of table do you find in a field?** | Yes | string | Maximum length: 128 characters |
| answer | Answer to the riddle, for example, **A vegetable**. | Yes | string | Maximum length: 128 characters |
| image | Riddle image. | No | ImageInfo | / |
| link | Card redirection URL (riddle redirection URL). | No | Interaction | / |
