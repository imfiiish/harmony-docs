---
title: "Ability Category Schema Definition-Games"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/games-0000001310552857
fileName: games-0000001310552857
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Games

**Games**

**joke-jokeInfo**

**Request**

Joke check request.

A request example is as follows:

```
{
  "slots": {
    "title": {
      "name": "title",
      "slotType": "string",
      "values": [
        {"real":"Cannot be modified"}
      ]
    },
    "author": {
      "name": "author",
      "slotType": "string",
      "values": [
        {"real":""}
      ]
    },
    "category": {
      "name": "category",
      "slotType": "string",
      "values": [
        {"real":"Campus joke"}
      ]
    },
    "album": {
      "name": "album",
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
| title | Joke title. | No | string | Maximum length: 128 characters |
| author | Joke author. | No | string | Maximum length: 128 characters |
| category | Joke category. | No | string | Maximum length: 128 characters |
| album | Joke album. | No | string | Maximum length: 128 characters |
| filterFlag | Filter type, for example, **Audio**, **Video**, or **Text**. Multiple filter types are separated by vertical bars (\|). | No | string | Maximum length: 128 characters. The enumerated values are **Audio**, **Video**, and **Text**. |

**Response**

Riddle check response.

A response example is as follows:

```
 {
     "items": [{
       "id": "123",
       "title": "Late for School",
       "author": "",
       "tag": "",
       "category": "Campus Joke",
       "content": "Teacher: Tom, why are you always late for school? Tom: Because every time I come to the corner, there is a sign that says, "School - Go Slow".",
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
       },
       "audioLink": {
         "webURL": "",
         "deepLink": {
           "url": "demo://audio.joke.huawei.com/action?param1=xxx¶m2=yyy",
           "appName": "demo",
           "appPackage": "com.demo.joke",
           "minVersion": "",
           "minAndroidAPILevel": "23"
         },
         "quickApp": {
           "url": "hap://app/com.huawei.hag/demo/joke",
           "minPlatformVersion": "",
           "minVersion": ""
         }
       },
       "videoLink": {
         "webURL": "",
         "deepLink": {
           "url": "demo://video.joke.huawei.com/action?param1=xxx¶m2=yyy",
           "appName": "demo",
           "appPackage": "com.demo.joke",
           "minVersion": "",
           "minAndroidAPILevel": "23"
         },
         "quickApp": {
           "url": "hap://app/com.huawei.hag/demo/joke",
           "minPlatformVersion": "",
           "minVersion": ""
         }
       },
       "imageInfo": {
         "small": {
           "url": "https://example.com/joke_small@1x.png",
           "widthPixels": 72,
           "heightPixels": 72
         },
         "medium": {
           "url": "https://example.com/joke_medium@2x.png",
           "widthPixels": 172,
           "heightPixels": 172
         },
         "large": {
           "url": "https://example.com/joke_large@3x.png",
           "widthPixels": 280,
           "heightPixels": 280
         }
       }
     }]
   }
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Joke information. (Object array. A maximum of 20 results can be returned each time. If the number of results exceeds 20, the system re-obtains the results.) | Yes | JokeInfoItem[] | / |

**Structure**

**JokeInfoItem**

Joke entry. The filter type is specified by **filterFlag**.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| id | Joke entry ID. | Yes | string | Maximum length: 64 characters |
| title | Joke title. | Yes | string | Maximum length: 128 characters |
| author | Joke author. | No | string | Maximum length: 128 characters |
| tag | Joke tag. | No | string | Maximum length: 128 characters |
| category | Joke category. | No | string | Maximum length: 128 characters |
| content | Text joke (each paragraph is enclosed by <p></p>). | No | string | / |
| link | Card redirection URL (joke redirection URL). | No | Interaction | / |
| audioLink | Audio link. | No | Interaction | / |
| videoLink | Video link. | No | Interaction | / |
| image | Image mapping the text. | No | ImageInfo[] | Maximum number of items: 256 |
