---
title: "Ability Category Schema Definition-Audiobooks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/audiobooks-0000001312536637
fileName: audiobooks-0000001312536637
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Audiobooks

#### **Audiobooks**

**audio-search**

Application scope: HiVoice, HiSearch, and HUAWEI Assistant

**Request**

Audiobook query (by voice) request.

1. Fuzzy search intent. The API key is audio-search.
  Scenario 1: A user searches for an album name (or radio station name), for example, Qin Empire or Qin Empire II: Alliance, by voice.
  Scenario 2: A user searches for an artist name, for example, Sun Haohui, by voice.
  Scenario 3: A user searches for a category name, for example, historical novel, by voice.
  Scenario 4: A user searches for both the artist name and album name, for example, Sun Haohui's Qin Empire, by voice.
  Scenario 5: A user searches for both the artist name and category name, for example, Guo Degang's crosstalk, by voice.
  In the preceding scenarios, the album ID list needs to be returned. If the developer has provided metadata for HUAWEI Ability Gallery, this API does not need to be implemented.
2. In the fuzzy search scenario where the album ID list is to be returned, pagination is not required. The maximum number of records that can be returned is configurable. By default, a maximum of 50 album records can be returned.
  The**pageSize** field specifies the maximum number of album records that can be returned, and is sent to the developer.
3. Parameter description
  (1) **albumName**: album or radio station to which an audio program belongs.
  (2) **artistName**: performer of an audio program or host/guest of a radio station.
  (3) **category**: category of the novel (such as historical and time traveling) broadcast on an audio program, or category of a radio station (such as music, economy, and traffic).
  (4) **pageSize**: maximum number of records returned on each page. If this parameter is not carried, the default value 50 is used. The parameter value is a digit.
  (5) **keyword**: keyword used to search for radio channels.
  (6) **province**: province name used to search for radio channels.
  (7) **city**: city name used to search for radio channels.
  A request example is as follows:
  ```
  {
    "slots": {
      "albumName": {
        "name": "albumName",
        "slotType": "string",
        "values": [
          {"real":"Qin Empire II: Alliance"}
        ]
      },
      "artistName": {
        "name": "artistName",
        "slotType": "string",
        "values": [
          {"real":"Sun Haohui"}
        ]
      },
      "category": {
        "name": "category",
        "slotType": "string",
        "values": [
          {"real":"Historical novel"}
        ]
      },
      "pageSize": {
        "name": "pageSize",
        "slotType": "string",
        "values": [
          {"real":"50"}
        ]
      },
      "keyword": {
        "name": "keyword",
        "slotType": "string",
        "values": [
          {"real":"News broadcast"}
        ]
      },
      "province": {
        "name": "province",
        "slotType": "string",
        "values": [
          {"real":"Jiangsu Province"}
        ]
      },
      "city": {
        "name": "city",
        "slotType": "string",
        "values": [
          {"real":"Nanjing"}
        ]
      }
    }
  }
  ```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| albumName | Album name. | No | string | Maximum length: 32 characters |
| artistName | Artist name. | No | string | Maximum length: 32 characters |
| category | Category name. | No | string | Maximum length: 32 characters |
| pageSize | Maximum number of records returned on each page. If this parameter is not carried, the default value **50** is used. | No | string | Maximum length: 16 characters |
| keyword | Keyword used to search for radio channels. | No | string | Maximum length: 64 characters |
| province | Province name used to search for radio channels. | No | string | Maximum length: 32 characters |
| city | City name used to search for radio channels. | No | string | Maximum length: 32 characters |

**Response**

Response to the audiobook query (by voice) request.

A response example is as follows:

```
{
  "totalCount": 30,
  "audioItemList":[{
     "metadata":{
        "contentType":"20",
        "source":"HUAWEI Music",
        "contentExInfo":{}
     }
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| totalCount | Total number of album resources returned from all pages. By default, the maximum value **50** is used. The number of album resources that can be returned cannot exceed the value of **pageSize**. | Yes | long | Minimum value: 1. Maximum value: 1000 |
| audioItemList | List of returned program or album resources. In the search scenario, the resource URL does not need to be returned. | Yes | AudioPlayerAudioWithMetaItem[] | / |

**audio-albumDetail**

**Request**

Album details query request.

1. The program list is returned based on the album ID, and the API key is audio-albumDetail. If the developer has provided metadata for HUAWEI Ability Gallery, this API does not need to be implemented.
2. In the scenario of querying the audio program list by album ID, pagination is required.
  The parameters **startIndex** and **pageSize** must be set for a pagination request.
3. Parameter description
  (1) **albumCode**: unique ID of an album or radio station.
  (2) **chapter**: chapter of the album where the program list is returned. The parameter value is a digit.
  (3) **startIndex**: number of the start page. If this parameter is not carried, the query starts from the first record. The parameter value is a digit.
  (4) **pageSize**: maximum number of records returned on each page. If this parameter is not carried, the default value **50** is used. The parameter value is a digit.
  (5) **orderBy**: parameter sorting rule. The options are **0** (ascending sequence) and **1** (descending sequence). If this parameter is not carried, the value **0** is used by default.
  A request example is as follows:

```
{
    "albumCode": {
      "name": "albumCode",
      "slotType": "string",
      "values": [
        {"real":"xx"}
      ]
    },
    "chapter": {
      "name": "chapter",
      "slotType": "string",
      "values": [
        {"real":"1"}
      ]
    },
    "startIndex": {
      "name": "startIndex",
      "slotType": "string",
      "values": [
        {"real":"1"}
      ]
    },
    "pageSize": {
      "name": "pageSize",
      "slotType": "string",
      "values": [
        {"real":"50"}
      ]
    },
    "orderBy": {
      "name": "orderBy",
      "slotType": "string",
      "values": [
        {"real":"0"}
      ]
    }
  }
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| albumCode | Unique ID of an album, which is used to obtain the program list from the album. | No | string | Maximum length: 32 characters |
| chapter | Chapter of the album where the program list is returned. The parameter value is a digit. | No | string | Maximum length: 16 characters |
| startIndex | Number of the start page. If this parameter is not carried, the query starts from the first record. | No | string | Maximum length: 16 characters |
| pageSize | Maximum number of records returned on each page. If this parameter is not carried, the default value **50** is used. | No | string | Maximum length: 16 characters |
| orderBy | Sorting rule. The options are **0** (ascending sequence) and **1** (descending sequence). If this parameter is not carried, the value **0** is used by default. | No | string | Maximum length: 16 characters |

**Response**

Album details.

A response example is as follows:

```
{
  "audioItemList":[{
     "stream":{
       "url":"xxx"
     },
     "metadata":{
        "contentType":"19",
        "source":"HUAWEI Music",
        "contentExInfo":{}
     }
    }
  ]
}
```

| HTTP Status Code | errorCode | errorMessage | Category | Remarks | Try Again |
| --- | --- | --- | --- | --- | --- |
| 200 | 43 | Access token invalid or no longer valid | All | Invalid access token. | Yes (The device obtains a new access token and uses it to initiate a request again.) |

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| next | Number of the next page, which is returned to the service side in the pagination scenario. | No | string | Maximum length: 16 characters |
| page | Number of the current page, which is returned to the service side in the pagination scenario. If this parameter is not carried, pagination is not supported. | No | string | Maximum length: 16 characters |
| totalCount | Total number of resource records found in the current query intent scenario, which is not the number of records returned in the current request. This parameter is used for pagination query. | No | long | / |
| audioItemList | Program list details in an album. If the resource URL is permanent valid, it can be returned together with program list details in this structure. | Yes | AudioPlayerAudioWithMetaItem[] | / |
| parentAlbum | Album information. This parameter is valid and mandatory only for voice-albumDetail query. | No | AudioPlayerAudioMetaData | / |

**audio-queryContentUrl**

**Request**

Program resource URL query request.

1. The program URL and resource description are returned based on the program ID, and the API key is audio-queryContentUrl. If the developer has provided metadata that contains the URL for HUAWEI Ability Gallery, this API does not need to be implemented.
2. Parameter description
  **contentCode**: unique code of an audio program.
  A request example is as follows:

```
{
      "contentCode": {
        "name": "contentCode",
        "slotType": "string",
        "values": [
          {"real":"yy"}
        ]
      }
  }
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| contentCode | Unique code of an audio program, which is used to obtain the URL and resource description of the program. | No | string | Maximum length: 32 characters |
| albumCode | Code of the album to which an audio program belongs. | No | string | Maximum length: 32 characters |

**Response**

Audio program resource URL.

A response example is as follows:

```
{
  "audioItemList":[{
     "stream":{
       "url":"xxx"
     }
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| audioItemList | Program resource URL. | Yes | AudioPlayerWithoutMetaItem[] | / |

**Structure**

**AudioPlayerWithoutMetaItem**

Audio program resource URL.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| stream | Playback stream information. When the URL of a program is queried, use this parameter to return the playback URL to the device. This parameter is mandatory only for obtaining the program URL or a radio station query. | No | AudioPlayStream | / |

**AudioPlayerAudioWithMetaItem**

Audio playback items (containing metadata).

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| stream | Playback stream information. When the URL of a program is queried, use this parameter to return the playback URL to the device. This parameter is mandatory only for obtaining the program URL or a radio station query. | No | AudioPlayStream | / |
| metadata | Audio metadata. | No | AudioPlayerAudioMetaData | / |

**AudioPlayerAudioMetaData**

Audio metadata.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| contentType | Audio resource type. The options are **3** (artist), **5** (favorites and playback history list), **6** (radio), **19** (content), and **20** (albums, excluding radio albums). | Yes | string | / |
| collectTimes | Number of favorites. This parameter indicates the popularity of an audio resource. | No | long | / |
| commentTimes | Number of comments. This parameter indicates the popularity of an audio resource. | No | long | / |
| shareTimes | Number of times shared. This parameter indicates the popularity of an audio resource. | No | long | / |
| listenTimes | Number of playback times. This parameter indicates the popularity of an audio resource. | No | long | / |
| viewTimes | Number of views. This parameter indicates the popularity of an audio resource. | No | long | / |
| confidence | Confidence (in percentage), indicating the accuracy of the returned result. For example, if the confidence is 95%, the value of this parameter is **95**. The default value is **100**, indicating a full match. | No | long | Minimum value: 0. Maximum value: 100 |
| source | Content source, such as BabyBus, Beva Kid's Song, XBL Zone, Qingting FM, and AJRICE. Use the acronym of a developer name as the parameter value. Currently, the predefined enumerated values are as follows: XMLYFM, QTFM, QEFM, LRTS, YQTS, KLFM, FMAJMDFM, FMFFFM, FMDFSJ, EGDD, HESY, BWEG, BBBS, BLHEG, EGDUODUO, XBL, KSJGS, FDDSH, KDGS, DBSJ, ZXSY, 36KE, LSDS, and SLL. | Yes | string | Maximum length: 32 characters |
| sourceName | Content source name, such as BabyBus, Beva Kid's Song, XBL Zone, Qingting FM, and AJRICE. Use the acronym of a developer name as the parameter value. Currently, the predefined enumerated values are as follows: XMLYFM, QTFM, QEFM, LRTS, YQTS, KLFM, FMAJMDFM, FMFFFM, FMDFSJ, EGDD, HESY, BWEG, BBBS, BLHEG, EGDUODUO, XBL, KSJGS, FDDSH, KDGS, DBSJ, ZXSY, 36KE, LSDS, and SLL. | No | string | Maximum length: 32 characters |
| contentExInfo | Extended service information. When the value of ContentType is 3, 5, 6, 19, or 20, the parameter is respectively AudioContentArtistExInfo, AudioContentPlayListExInfo, AudioContentRadioExInfo, AudiobookExInfo, or AudioContentAlbumExInfo. | Yes | AudioContentAlbumExInfo, AudioContentRadioExInfo, AudiobookExInfo, AudioContentPlayListExInfo, or AudioContentArtistExInfo | / |

**AudioPlayStream**

Playback stream information. When the URL of a program is queried, use this parameter to return the playback URL to the device.

This parameter is mandatory only for obtaining the program URL or a radio station query.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Audio URL. | Yes | string | / |
| backupUrl | If a developer returns a standby URL of the audio streaming media resource, the URL is returned by using this parameter. This parameter is used when the download URL specified by url is invalid. | No | string | / |

**AudiobookExInfo**

Audio program content in the response.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| contentCode | Unique code of an audio program. | Yes | string | Maximum length: 32 characters |
| contentName | Name of an audio program. | Yes | string | Maximum length: 400 characters |
| contentSubName | Sub name of an audio program. | No | string | Maximum length: 400 characters |
| timeLength | Program duration in seconds. | Yes | string | / |
| fileSize | File size. | No | long | / |
| albumCode | Code of the album to which a program belongs. | Yes | string | Maximum length: 32 characters |
| status | Program status. The values **0, 1,**and**2** indicate respectively that the program is offline, online, and unavailable (deleted or uncopyrighted). The default value is **1**. | Yes | int | / |
| artistCodes | Codes of artists in a program, which are separated by vertical bars (\|). | No | string | Maximum length: 1000 characters |
| artistNames | Names of artists in a program, which are separated by slashes (/). | No | string | Maximum length: 1000 characters |
| cpName | Developer name. | No | string | Maximum length: 300 characters |
| author | Lyricist. This parameter is available in scenarios where nursery rhymes are used in a program. | No | string | Maximum length: 300 characters |
| composer | Composer. This parameter is available in scenarios where nursery rhymes are used in a program. | No | string | Maximum length: 300 characters |
| freeFlag | Indicates whether a program is free of charge. The options are **0** (no) and **1** (yes). The default value is **0**. | Yes | int | / |
| resAddress | Resource file URL. If the resource file URL of a developer is permanently valid, it can be directly returned using this parameter, avoiding subsequent queries for the URL. | No | string | Maximum length: 512 characters |
| link | Deep link to the resource file. | No | Interaction | / |
| lyricAddress | Lyric file URL. This parameter is available in scenarios where nursery rhymes are used in a program. | No | string | Maximum length: 512 characters |
| description | Description of a program. | No | string | Maximum length: 2048 characters |
| releaseDate | Release date, in *yyyy*-*MM*-*dd* format. | No | string(DateFormatString) | / |
| icon | URL of a program icon. | No | ImageInfo | / |
| firstClass | Level-1 category. | No | string | Maximum length: 64 characters. The enumerated values are **AUDIO** and **CHILD**. |
| secondClass | Level-2 category. Audio programs are divided into the following level-2 categories: radio, fiction, children, comics, book review, open class, talk show, audio book, comedy sketch, speech, poetry, drama, history, humanities, radio drama, consultation, and lecture. Children's programs are divided into the following level-2 categories: story, English, national studies, encyclopedia, classroom, early education, parenting, voice, and ancient poem. If a program belongs to multiple categories, separate the categories with vertical bars (\|). | No | string | Maximum length: 64 characters |
| thirdClass | Level-3 category or category name, for example, fictional programs, including martial arts, time travel, romance, mystery, official, city, rebirth, suspense, supernatural, and history programs. If a program belongs to multiple categories, separate the categories with vertical bars (\|). | No | string | Maximum length: 128 characters |
| age | Age group. | No | string | Maximum length: 16 characters. The enumerated values are **1, 2, 3, 4, 5,**and **6** |
| crowd | Intended audience. | No | string | Maximum length: 32 characters. The enumerated values are **CHILD** and **ADULT**. |
| language | Language, including Western languages, minority languages, Japanese, Korean, Cantonese, Hokkien, Chinese, and unknown languages. | No | string | Maximum length: 16 characters |
| chapter | Episode of a season, for example, episode 5 of season 1. By default, this parameter is left empty, indicating that there is only one episode. | No | int | / |
| bought | Indicates whether a program is purchased. The options are **0** (no) and **1** (yes). This parameter is invalid in the search scenario and valid in scenarios where the album details are obtained and the API key is **audio-albumDetail**. | No | string | / |
| extendValue | Extended parameter. | No | object | / |

**AudioContentPlayListExInfo**

Extended parameters for the favorites and playback history.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| albumCode | Album code. | Yes | string | Maximum length: 64 characters |
| albumName | Album name, for example, **The crow and the fox**. | Yes | string | Maximum length: 64 characters |
| contentId | Content ID. Each album only contains the last program that is played. | No | string | Maximum length: 32 characters |
| contentName | Name of an audio program. | Yes | string | Maximum length: 400 characters |
| chapter | Chapter number. This parameter is valid in the playback history scenario. | No | int | / |
| offsetTime | Last playback time. This parameter is mandatory in the playback history scenario and is invalid in the favorites scenario. | No | string | Maximum length: 64 characters |
| icon | URL of an album icon. | No | ImageInfo | / |
| firstClass | Level-1 category. | No | string | Maximum length: 64 characters. The enumerated values are**AUDIO** and **CHILD**. |
| secondClass | Level-2 category. Audio programs are divided into the following level-2 categories: radio, fiction, children, comics, book review, open class, talk show, audio book, comedy sketch, speech, poetry, drama, history, humanities, radio drama, consultation, and lecture. Children's programs are divided into the following level-2 categories: story, English, national studies, encyclopedia, classroom, early education, parenting, voice, and ancient poem. If a program belongs to multiple categories, separate the categories with vertical bars (\|). | No | string | Maximum length: 64 characters |
| thirdClass | Level-3 category or category name, for example, fictional programs, including martial arts, time travel, romance, mystery, official, city, rebirth, suspense, supernatural, and history programs. If a program belongs to multiple categories, separate the categories with vertical bars (\|). | No | string | Maximum length: 64 characters |
| lastPlayTime | Last playback time, in *yyyyMMddHHmmssSSS* format. | Yes | string(DateTimeFormatString) | / |

**AudioContentAlbumExInfo**

Album content in the response.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| albumCode | Album code. | Yes | string | Maximum length: 32 characters |
| albumName | Album name. | Yes | string | Maximum length: 300 characters |
| albumSubName | Sub name of an album. | No | string | Maximum length: 300 characters |
| status | Song status. The options are **0** (offline) and **1** (online). The default value is **1**. | Yes | int | / |
| artistCodes | Codes of artists in an album, which are separated by vertical bars (\|). | No | string | Maximum length: 1000 characters |
| artistNames | Names of artists in an album, which are separated by slashes (/). | Yes | string | Maximum length: 1000 characters |
| author | Author. | No | string | Maximum length: 300 characters |
| cpName | Developer name. | No | string | Maximum length: 300 characters |
| songNum | Number of programs in an album. | No | int | / |
| description | Album description. | No | string | Maximum length: 2048 characters |
| releaseDate | Release date, in *yyyy*-*MM*-*dd* format. | No | string(DateFormatString) | / |
| icon | URL of an album icon. | Yes | ImageInfo | / |
| firstClass | Level-1 category. | No | string | Maximum length: 64 characters. The enumerated values are **AUDIO** and **CHILD**. |
| secondClass | Level-2 category. Audio programs are divided into the following level-2 categories: radio, fiction, children, comics, book review, open class, talk show, audio book, comedy sketch, speech, poetry, drama, history, humanities, radio drama, consultation, and lecture. Children's programs are divided into the following level-2 categories: story, English, national studies, encyclopedia, classroom, early education, parenting, voice, and ancient poem. If a program belongs to multiple categories, separate the categories with vertical bars (\|). | No | string | Maximum length: 64 characters |
| thirdClass | Level-3 category or category name, for example, fictional programs, including martial arts, time travel, romance, mystery, official, city, rebirth, suspense, supernatural, and history programs. If a program belongs to multiple categories, separate the categories with vertical bars (\|). | No | string | Maximum length: 128 characters |
| age | Age group. | No | string | Enumerated values: **1, 2, 3, 4, 5,**and**6** |
| crowd | Intended audience. | No | string | Maximum length: 32 characters. The enumerated values are **CHILD** and **ADULT**. |
| language | Language, including Western languages, minority languages, Japanese, Korean, Cantonese, Hokkien, Chinese, and unknown languages. | No | string | Maximum length: 16 characters |
| link | Deep link to the resource file. | No | Interaction | / |
| chargeType | Album purchase type. The options are **0** (free of charge), **1**(wholly purchased), and **2** (separately purchased). | Yes | int | Enumerated values: **0, 1**, and **2** |
| buyCount | Number of purchased episodes. If an album is wholly purchased, set this parameter to**totalcount**. If it is separately purchased, set this parameter to the actual number of purchased episodes. This parameter is valid upon obtaining the album details (the API key is **audio-albumDetail**). | No | string | / |
| bought | The default value is **0**. If an album is wholly purchased, set this parameter to **1**. If it is separately purchased, set this parameter to **0**. This parameter is valid upon obtaining the album details (the API key is **audio-albumDetail**). | No | string | / |
| origPrice | Original price. This parameter is valid upon obtaining the album details (the API key is **audio-albumDetail**). | No | string | / |
| price | Price for common users. This parameter is valid upon obtaining the album details (the API key is **audio-albumDetail**). | No | string | / |
| memberPrice | Price for VIP users. This parameter is valid upon obtaining the album details (the API key is **audio-albumDetail**). | No | string | / |
| audition | Number of the first free episodes. This parameter is valid upon obtaining the album details (the API key is **audio-albumDetail**). | No | string | / |
| complete | Album status. The value **0** indicates that the album is updating, and value **1**indicates that the album update is complete. The default value is **1**. | No | int | / |
| extendValue | Extended parameter. | No | object | / |

**AudioContentRadioExInfo**

Radio content in the response.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| radioCode | Radio station ID. | Yes | string | / |
| radioName | Radio station name. | Yes | string | / |
| radioSubName | Alias of a radio station, for example, Mango TV, alias of Hunan TV. | No | string | / |
| status | Program status. The values**0**, **1**, and**2** indicate respectively that the program is offline, online, and unavailable (deleted or uncopyrighted). The default value is **1**. | No | int | / |
| artistCodes | Artist codes, which are separated by vertical bars (\|). | No | string | Maximum length: 1000 characters |
| artistNames | Artist names, which are separated by slashes (/). | No | string | Maximum length: 1000 characters |
| icon | URL of a radio icon. | No | ImageInfo | / |
| parentFmId | ID of the parent radio station. Values excluding **0** indicate a children's radio station. | No | int | / |
| fmFrequency | Radio channel, for example, 88.8 FM. | No | string | / |
| resAddress | Resource file URL. If the resource file URL of a developer is permanently valid, it can be directly returned using this parameter, avoiding subsequent queries for the URL. | Yes | string | Maximum length: 512 characters |
| link | Deep link to the resource file. | No | Interaction | / |
| firstClass | Level-1 category. The fixed and default value is **AUDIO** for radio abilities. | No | string | Maximum length: 64 characters. The enumerated value is **AUDIO**. |
| secondClass | Level-2 category. The fixed and default value is **RADIO** for radio abilities. | No | string | Maximum length: 64 characters. The enumerated value is **RADIO**. |
| thirdClass | Level-3 category or category name. For example, the values **2, 6**, and **7** indicate respectively a public radio station, talk radio station, and celebrity radio station. The actual value prevails. If a radio station belongs to multiple categories, separate the categories with vertical bars (\|). | No | string | Maximum length: 128 characters |
| freeFlag | Indicates whether a program is free of charge. The options are **0** (no) and **1** (yes). The default value is**0**. | No | int | / |
| extendValue | Extended parameter. | No | object | / |

**AudioContentArtistExInfo**

Artist content in the response.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| artistCode | Artist code. | Yes | string | Maximum length: 32 characters |
| artistName | Artist name. | Yes | string | Maximum length: 300 characters |
| artistSubName | Any aliases an artist has. | No | string | Maximum length: 300 characters |
| status | Song status. The values **0, 1**, and **2** indicate respectively that the song is offline, online, and unavailable (deleted or uncopyrighted). The default value is **1**. | Yes | int | / |
| artistSex | Artist gender. The values **0, 1, 2**, and **3** indicate respectively male, female, both male and female artists, and artists whose genders are unknown. | No | int | / |
| icon | URL of an album icon. | No | ImageInfo | / |
| description | Artist description. | No | string | Maximum length: 2048 characters |
| extendValue | Extended parameter. | No | object | / |
