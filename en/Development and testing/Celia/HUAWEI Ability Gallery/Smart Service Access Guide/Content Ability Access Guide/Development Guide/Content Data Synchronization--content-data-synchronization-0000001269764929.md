---
title: "Content Data Synchronization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/content-data-synchronization-0000001269764929
fileName: content-data-synchronization-0000001269764929
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Content Ability Access Guide > Development Guide"
updated: "2023-10-13 00:35:57"
---
# Content Data Synchronization

There are a large number of mobile users, and frequent access to public data on a developer's server can cause a bandwidth bottleneck on the server. To resolve this issue, HUAWEI Ability Gallery provides the content data synchronization function. With it, HUAWEI Ability Gallery periodically obtains and saves specified data from the developer's server, so that the data can be used to provide abilities for users. This greatly reduces the frequency of accessing the developer's server, and shortens the service request delay to some degree. This function is applicable to certain data for common content, including albums, stocks, weather, sports events and live sports scores.

#### **1. Process of Synchronizing Content Data**

After the developer and operations personnel of HUAWEI Ability Gallery configure content data synchronization, HUAWEI Ability Gallery starts a timer to periodically obtain and save data from the developer's server. When a Huawei product needs to display data proactively or upon user request, it directly requests data from HUAWEI Ability Gallery.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162818.21606467788768604239660307094912:50001231000000:2800:AC1F1262A0D85E89CF3A07D5AA1265E9BD7EAA562061492399664423794ECDE4.png?needInitFileName=true?needInitFileName=true)

#### **2. Content Data Synchronization Policies**

Currently, HUAWEI Ability Gallery supports the following synchronization policies:

Full synchronization: applicable when the total content data volume is small, or when data needs to be calibrated periodically.

Incremental synchronization: applicable when the total content data volume is large but only a small amount of data changes, or when data needs to be updated in real time.

#### **3. Content Data Classification**

HUAWEI Ability Gallery can synchronize multiple types of content data, mainly including:

- Express Delivery development please refer to Delivery Information Notification API
- Stock
  Full stock data synchronization: Synchronizes full stock data supported by a third-party ability, including the stock code, stock name, URL of the stock details page, stock exchange, and time of public listing. After the ability is released, HUAWEI Ability Gallery obtains the full data at 00:15 every seven days. For details about the synchronization API, please refer to [API for Obtaining Financial Information](#section17818122222).
  Incremental stock data synchronization: Synchronizes stock data added or updated by a third-party ability. After the ability is released, HUAWEI Ability Gallery obtains incremental data every half an hour. For details about the synchronization API, please refer to [API for Obtaining Financial Information](#section17818122222).
- Sports event
  Sports event synchronization: Synchronizes full sports schedule data provided by a third-party ability, including the sports event name, sports event ID, round, season, starting time, and popularity, every hour. For details about the synchronization API, please refer to [API for Obtaining Sports League Information](#section732818514237).
  Live sports schedule and score synchronization: Synchronizes the sports schedule and scores added or updated by a third-party ability every 15s. For details about the synchronization API, please refer to. [API for Obtaining Sports Schedule Information](#section714910228258).
  Team information synchronization: Synchronizes information about all teams supported by a third-party ability, including the team ID, team name, league information, team logo, and team introduction, every hour. For details about the synchronization API, please refer to [API for Obtaining Team Information](#section172752162313).
- Audio
  Synchronizes audio data supported by a third-party ability, including the audio album name, name of radio station, artist name, and resource URL, at 01:00 everyday. For details about the synchronization API, please refer to [API for Obtaining Incremental Metadata of Audio Abilities](#section14418191322616).

#### **4. Content Data Synchronization APIs**

**Content Data Synchronization APIs**

#### **4.1 Content Data Synchronization API Specifications**

Huawei uses an ability aggregation gateway to periodically call the developer ability APIs to obtain content data and save the data to the database. In addition, Huawei provides APIs for developer servers to call for real-time content data synchronization.

#### **4.2 Developer Content Data Access**

Before importing content data, check the total data volume and daily data change volume by using the following checklist.

| Check Item | Description | Result |
| --- | --- | --- |
| Total data volume | Total number of data records that a developer can provide for Huawei. | / |
| Daily data change volume | Number of daily changed data records that a developer can provide for Huawei. | / |
| Data size | Maximum size of a data record. | / |
| Sync frequency | Frequency of full or incremental synchronization. | / |

#### **4.3 Security Requirements**

**Interface Protocol and Header Fields**

- Interface protocol: HTTPS
- HTTPS certificate: Use a certificate issued by a valid CA. A self-signed certificate is not allowed.
- Data format: Both the request and response are in JSON format.
- Request method: POST
- Packet compression: Responses must be compressed in GZ format to reduce bandwidth consumption.
- Persistent connection: HTTP keep-alive is supported to avoid repeated TLS connection establishment. Huawei servers use persistent connections to call APIs.

The following is an example of a request header:

```
POST / HTTP/1.1
Content-Type : application/json;charset=UTF-8
Host : your.host.of.api
Accept : application/json
Accept-Charset : utf-8
Content-Length : 1024
```

#### **4.4 Result Codes**

**Service Result Code Definition**

| HTTP Status Code | Service Result Code | Description | Remarks |
| --- | --- | --- | --- |
| 200 | 0 | OK | Success. |
| 400 | 1 | Invalid parameter | Invalid parameter. |
| 400 | 2 | Incorrect signature | Incorrect signature. |
| 400 | 3 | Too many parameters | Too many parameters. |
| 400 | 4 | Unsupported signature method | Unsupported signature method. |
| 400 | 5 | Invalid/Used timestamp parameter | Invalid/Used timestamp parameter. |
| 400 | 6 | Unsupported open api | Unsupported API. |
| 401 | 12 | Session key invalid or no longer valid | Invalid session key. |
| 403 | 31 | Forbidden | Information authentication failed. |
| 400 | 32 | Data parse error | Data parsing error. |
| 400 | 80 | Request Timeout | Request timeout. |
| 500 | 101 | Unknown error | Unknown error. |
| 500 | 102 | Server internal error | Server error. |
| 500 | 103 | Service temporarily unavailable | Service unavailable. |

**Definition of ContentTypeId**

| Definition of ContentTypeId | Type |
| --- | --- |
| 1001 | Financial information |
| 1003 | Sports information. |
| 10031001 | Member information. |
| 10031002 | Team information. |
| 10031003 | Schedule information. |
| 10031004 | Real-time situations. |
| 10031005 | League information. |
| 1009 | Speech metadata information. |
| 10091001 | Full speech metadata information. |
| 1011 | Weather data synchronization. |
| 10111001 | Weather data synchronization on the hour and on the half hour. |
| 10111002 | Weather data synchronization on the quarter hour. |

#### **5. API List**

**Server URL**

#### **5.1 API for Obtaining Financial Information**

**Basic Information**

Method: POST

URL: /financial/financial-info

Function: To obtain financial information.

**Request Header**

Currently, the request header does not have any parameters.

**Request Message**

- Name: requestBody
- Mandatory: Yes
- Type: FinancialInfoReq
- Description: Request message.

**Response Message**

Result Code 200

- Response body type: FinancialInfoRsp
- Description: The query is successful and the query result is returned.

#### **5.2 API for Obtaining Team Information**

**Basic Information**

Method: POST

URL: /sports/teams

Function: To obtain the information about sports teams.

**Request Header**

Currently, the request header does not have any parameters.

**Request Message**

- Name: requestBody
- Mandatory: Yes
- Type: SportsTeamInfoReq
- Description: Request message.

**Response Message**

Result Code 200

- Response body type: SportsTeamInfoRsp
- Description: The query is successful and the query result is returned.

#### **5.3 API for Obtaining Sports League Information**

**Basic Information**

Method: POST

URL: /sports/leagues

Function: To obtain information about sports leagues.

**Request Header**

Currently, the request header does not have any parameters.

**Request Message**

- Name: requestBody
- Mandatory: Yes
- Type: SportsLeagueInfoReq
- Description: Request message.

**Response Message**

Result Code 200

- Response body type: SportsLeagueInfoRsp
- Description: The query is successful and the query result is returned.

#### **5.4 API for Obtaining Sports Schedule Information**

**Basic Information**

Method: POST

URL: /sports/schedules

Function: To obtain information about sports schedules.

**Request Header**

Currently, the request header does not have any parameters.

**Request Message**

- Name: requestBody
- Mandatory: Yes
- Type: SportsScheduleInfo
- Description: Request message.

**Response Message**

Result Code 200

- Response body type: SportsScheduleInfoRsp
- Description: The query is successful and the query result is returned.

#### **5.5 API for Obtaining Incremental Metadata of Audio Abilities**

**Basic Information**

Method: POST

URL: /audio/metadata

Function: To obtain the incremental metadata of audio abilities. The full metadata is transferred offline, or provided by developers in files to download.

**Request Header**

Currently, the request header does not have any parameters.

**Request Message**

- Name: requestBody
- Mandatory: Yes
- Type: AudioContentInfoReq
- Description: Request message.

**Response Message**

Result Code 200

- Response body type: AudioContentInfoRsp
- Description: The query is successful and the query result is returned.

#### **5.6 Basic Type Structure**

**LeagueId**

League ID, which is NBA (NBA), UK_EPL (Premier League), ITA_SERIEA (Serie A), ESP_LALIGA (La Liga), GEM_BUNDESLIGA (Bundesliga), FRA_L1 (Ligue 1), CN_CBA (CBA), or CN_CSL (Chinese Super League).

| Type | Value Range |
| --- | --- |
| string | Enumerated values: **NBA**, **UK_EPL**, **ITA_SERIEA**, **ESP_LALIGA**, **GEM_BUNDESLIGA**, **FRA_L1**, **CN_CBA**, and **CN_CSL** |

**DateTimeFormatString**

Time format: yyyyMMddHHmmss

| Type | Value Range |
| --- | --- |
| string | Regular expression pattern: [0-9]{14} |

**DateFormatString**

Date format: *yyyy*-*HH*-*dd*

| Type | Value Range |
| --- | --- |
| string | Regular expression pattern: [0-9]{4}-[0-9]{1,2}-[0-9]{1,2} |

#### **5.7 Object Type Structure**

**FinancialInfoReq**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| appKey | Access key set by a developer in HUAWEI Ability Gallery. | Yes | string | / |
| appSecret | Parameter signature: base64(hmac-sha256(secretKey, ts)). In the signature,**secretKey** indicates the secret access key allocated by Huawei for a developer's server. | Yes | string | / |
| ts | Timestamp, which is used for encryption and cache penetration. The value is the number of milliseconds between the current computer time and 00:00:00 on January 1, 1970 (GMT). | Yes | string | / |
| countryCode | Country code. The value **CN** is used by default if this parameter is not carried. | No | string | / |
| language | Language type. The value **ZH** is used by default if this parameter is not carried. | No | string | / |
| abilityId | Ability ID. If a developer has multiple abilities, content data can be obtained by the ability ID. | No | string | / |
| pageSize | Number of records returned on each page. The default value is **200**. For example, if the value is **200**, the developer can return 200 or fewer records of financial content data to HUAWEI Ability Gallery. | Yes | int | / |
| page | Number of the page where the first record is returned. If the request is sent for the first time, set this parameter to **0**. | Yes | int | / |
| updateTime | UTC time when data is updated, in *yyyyMMddHHmmssSSS* format. Data records whose update time is later than the specified UTC time will be returned. | No | string | / |

**FinancialInfoRsp**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| code | Service result code. | No | string | / |
| desc | Result code description, which can be a success message or cause of failure. | No | string | / |
| totalPage | Total number of pages where data is returned. | No | int | / |
| currentPage | Number of the current page. | No | int | / |
| data | / | No | FinancialData | / |

**FinancialData**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| contents | Financial content list. | No | FinancialContentItem | / |

**FinancialContentItem**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| contentId | Unique ID of a stock information record. Each developer must ensure the uniqueness of the parameter value. | No | string | Maximum length: 32 characters |
| type | Content type. The value **STOCK**indicates a record of stock information and value **ARKET_INDEX**indicates a record of market index information. | No | string | Maximum length: 32 characters |
| code | Stock code. This parameter is mandatory when **type** is set to **STOCK**. | No | string | Maximum length: 16 characters |
| name | Name of a stock or index. | No | string | Maximum length: 64 characters |
| description | Description. | No | string | Maximum length: 512 characters |
| exchange | Stock exchange. | No | string | Maximum length: 64 characters |
| mbmChartImageUrl | URL of the stock trend chart on the corresponding page. This URL is used to display the obtained stock trend chart in a card. | No | string | Maximum length: 512 characters |
| mbmChartUrl | URL of the stock trend page. This URL is used to display the stock trend page after the stock trend chart in the card is tapped. | No | string | Maximum length: 512 characters |
| url | URL of the details page. This URL is used to display the details page. | No | string | Maximum length: 512 characters |
| status | Stock status. The value**0** indicates that the stock has been delisted and value **1** indicates that the stock has been listed. | No | int | Enumerated values: **0** and **1** |
| releaseDate | UTC time when the stock is listed, in *yyyyMMddHHmmss* format. | No | string | / |
| updateTime | UTC time when data is updated, in *yyyyMMddHHmmss* format. | No | string | / |
| alias | List of stock short names or aliases. | No | string | Maximum number of items: 32; maximum length of each item: 64 characters |

**SportsTeamInfoReq**

Query by league ID list.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| leagueIds | League ID. Use commas (,) to separate multiple league IDs. | No | LeagueId | Maximum number of items: 32 |

**SportsTeamInfoRsp**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| data | / | Yes | SportsTeamInfoItem | Maximum number of items: 32 |

**SportsLeagueInfoReq**

Query by league ID list.

Currently, the request header does not have any parameters.

**SportsLeagueInfoRsp**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| data | / | Yes | SportsLeagueInfoItem | Maximum number of items: 32 |

**AudioContentInfoReq**

Request for obtaining audio ability content data.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| pagination | Pagination structure in the request body which contains pagination query criteria. | Yes | PaginationReq | / |
| timestamp | Time format: *yyyyMMddHHmmss* | No | string(DateTimeFormatString) | / |

**AudioContentInfoRsp**

Definition of responses containing audio ability content data.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| source | Content source, such as BabyBus, Beva Kid's Song, XBL Zone, Qingting FM, and AJRICE. | No | string | Maximum length: 32 characters |
| contentItems | Number of metadata records. | Yes | AudioContentInfoItem | / |
| pagination | Pagination structure in the response body which contains pagination query criteria. | No | PaginationRsp | / |
| expectedNextTimestamp | Time format: *yyyyMMddHHmmss* | No | string(DateTimeFormatString) | / |
| errorCode | Result code. | No | string | Maximum length: 32 characters |
| errorMessage | Result code description. | No | string | Maximum length: 256 characters |

**AudioContentInfoItem**

Definition of audio ability content in the response.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| type | Content type. | Yes | string | Maximum length: 32 characters. The enumerated values are **ALBUM**, **CONTENT**, **ARTIST**, and **RADIO**. |
| hosting | Audio operations data. The default value is **NO**. | No | string | Maximum length: 16 characters. Enumerated values are**true** and **false**. |
| payload | Records of album data, audio program data, artist data, and radio data. | Yes | AudioContentObjDef, AudioAlbumObjDef, AudioArtistObjDef, or AudioRadioObjDef | / |

**AudioContentObjDef**

Audio program content in the response.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| contentCode | Unique code of an audio program. | Yes | string | Maximum length: 32 characters |
| cpContentCode | Unique code of a program (such as Qingting FM) provided by the developer. | No | string | Maximum length: 64 characters |
| contentName | Name of the audio program. | Yes | string | Maximum length: 400 characters |
| contentSubName | Sub name of the audio program. | No | string | Maximum length: 400 characters |
| timeLength | Program duration in seconds. | Yes | string | / |
| fileSize | File size. | No | long | / |
| albumCode | Code of the album to which the program belongs. | Yes | string | Maximum length: 32 characters |
| status | Program status. The values **0**, **1**, and **2**indicate respectively that the program is offline, online, and unavailable (deleted or uncopyrighted). The default value is**1**. | Yes | int | / |
| artistCodes | Codes of artists in the program, which are separated by vertical bars (\|). | No | string | Maximum length: 1000 characters |
| artistNames | Names of artists in the program, which are separated by slashes (/). | No | string | Maximum length: 1000 characters |
| cpName | Developer name. | No | string | Maximum length: 300 characters |
| author | Author of the program. | No | string | Maximum length: 300 characters |
| composer | Song composer. This parameter is available only in scenarios where songs are used in a program. | No | string | Maximum length: 300 characters |
| freeFlag | Indicates whether the program is free of charge. The options are **0** (no) and **1** (yes). The default value is **0**. | Yes | int | / |
| resAddress | Resource file URL. If the resource file URL of a developer is permanently valid, it can be directly returned using this parameter, avoiding subsequent queries for the URL. | No | string | Maximum length: 512 characters |
| link | Deep link to the resource file. | No | Interaction | / |
| lyricAddress | Lyric file URL. This parameter is available in scenarios where songs are used in a program. | No | string | Maximum length: 512 characters |
| description | Description of the program. | No | string | Maximum length: 2048 characters |
| releaseDate | Release date, in *yyyy*-*HH*-*dd* format. | No | string(DateFormatString) | / |
| icon | URL of the program icon. | No | ImageInfo | / |
| firstClass | Level-1 category. | Yes | string | Maximum length: 64 characters. The enumerated values are **AUDIO** and **CHILD**. |
| secondClass | Level-2 category. Audio programs are divided into the following level-2 categories: radio, fiction, children, comics, book review, open class, talk show, audio book, comedy sketch, speech, poetry, drama, history, humanities, radio drama, consultation, lecture, and others. Children programs are divided into the following level-2 categories: story, English, national studies, encyclopedia, classroom, early education, parenting, voice, and ancient poem. If a program belongs to multiple categories, separate the categories with vertical bars (\|). | Yes | string | Maximum length: 64 characters |
| thirdClass | Level-3 category or category name, for example, fictional programs, including martial arts, time travel, romance, mystery, official, city, rebirth, suspense, supernatural, and history programs. If a program belongs to multiple categories, separate the categories with vertical bars (\|). | Yes | string | Maximum length: 128 characters |
| age | Age group. | No | string | Enumerated values: **1, 2, 3, 4, 5**, and **6** |
| crowd | Intended audience. | Yes | string | Maximum length: 32 characters. The enumerated values are **CHILD** and **ADULT**. |
| language | Language, including Western languages, minority languages, Japanese, Korean, Cantonese, Hokkien, and Chinese. | Yes | string | Maximum length: 16 characters |
| chapter | Episode of a season, for example, episode 5 of season 1. By default, this parameter is left empty, indicating that there is only one episode. | No | int | / |
| extendValue | Extended parameter. | No | object | / |

**AudioAlbumObjDef**

Album content in the response.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| albumCode | Album code. | Yes | string | Maximum length: 32 characters |
| cpAlbumCode | Album code, for example, code of an album used by Qingting FM. | No | string | Maximum length: 64 characters |
| albumName | Album name. | Yes | string | Maximum length: 300 characters |
| albumSubName | Sub name of the album. | No | string | Maximum length: 300 characters |
| status | Song status. The values **0**, **1**, and**2** indicate respectively that the song is offline, online, and unavailable (deleted or uncopyrighted). The default value is **1**. | Yes | int | / |
| artistCodes | Codes of artists in the album, which are separated by vertical bars (\|). | No | string | Maximum length: 1000 characters |
| artistNames | Names of artists in the album, which are separated by slashes (/). | No | string | Maximum length: 1000 characters |
| author | Author of the album. | No | string | Maximum length: 300 characters |
| cpName | Developer name. | No | string | Maximum length: 300 characters |
| songNum | Number of programs in the album. | Yes | int | / |
| description | Album description. | No | string | Maximum length: 2048 characters |
| releaseDate | Release date, in *yyyy*-*HH*-*dd* format. | No | string(DateFormatString) | / |
| icon | URL of the album icon. | No | ImageInfo | / |
| firstClass | Level-1 category. | Yes | string | Maximum length: 64 characters. The enumerated values are AUDIO and CHILD. |
| secondClass | Level-2 category. Audio programs are divided into the following level-2 categories: radio, fiction, children, comics, book review, open class, talk show, audio book, comedy sketch, speech, poetry, drama, history, humanities, radio drama, consultation, lecture, and others. Children programs are divided into the following level-2 categories: story, English, national studies, encyclopedia, classroom, early education, parenting, voice, and ancient poem. If a program belongs to multiple categories, separate the categories with vertical bars (\|). | Yes | string | Maximum length: 64 characters |
| thirdClass | Level-3 category or category name, for example, fictional programs, including martial arts, time travel, romance, mystery, official, city, rebirth, suspense, supernatural, and history programs. If a program belongs to multiple categories, separate the categories with vertical bars (\|). | Yes | string | Maximum length: 128 characters |
| age | Age group. | No | string | Enumerated values: **1**,**2**, **3**, **4**, **5**, and **6** |
| crowd | Intended audience. | Yes | string | Maximum length: 32 characters. The enumerated values are **CHILD** and **ADULT**. |
| language | Language, including Western languages, minority languages, Japanese, Korean, Cantonese, Hokkien, and Chinese. | No | string | Maximum length: 16 characters |
| link | Deep link to the resource file. | No | Interaction | / |
| chargeType | Album purchase type. The values **0**, **1**, and **2**indicate respectively that the album is free of charge, wholly purchased, and separately purchased. | Yes | int | Enumerated values: **0**, **1**, and **2** |
| complete | Album status. The value**0** indicates that the album is updating, and value **1** indicates that the album updating is complete. The default value is **1**. | No | int | / |
| extendValue | Extended parameter. | No | object | / |

**AudioArtistObjDef**

Artist content in the response.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| artistCode | Artist code. | Yes | string | Maximum length: 32 characters |
| artistName | Artist name. | Yes | string | Maximum length: 300 characters |
| artistSubName | Sub name of an artist. | No | string | Maximum length: 300 characters |
| status | Song status. The values **0**, **1**, and **2** indicate respectively that the song is offline, online, and unavailable (deleted or uncopyrighted). The default value is **1**. | Yes | int | / |
| artistSex | Artist gender. The values **0**, **1**, **2**, and **3** indicate respectively male, female, both male and female artists, and artists whose genders are unknown. | No | int | / |
| icon | URL of the album icon. | No | ImageInfo | / |
| description | Artist description. | No | string | Maximum length: 2048 characters |
| extendValue | Extended parameter. | No | object | / |

**AudioRadioObjDef**

Radio content in the response.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| radioCode | Radio ID. | Yes | string | / |
| radioName | Name of a radio station. | Yes | string | / |
| radioSubName | Alias of the radio station, for example, Mango TV, alias of Hunan TV. | No | string | / |
| status | Radio program status. The values **0**,**1**, and **2** indicate respectively that the program is offline, online, and unavailable (deleted or uncopyrighted). The default value is **1**. | No | int | / |
| artistCodes | Artist codes, which are separated by vertical bars (\|). | No | string | Maximum length: 1000 characters |
| artistNames | Artist names, which are separated by slashes (/). | No | string | Maximum length: 1000 characters |
| icon | URL of the radio icon. | No | ImageInfo | / |
| parentFmId | ID of the parent radio station. Values excluding **0** indicate a children's radio station. | No | int | / |
| fmFrequency | Radio channel, for example, 88.8 FM. | Yes | string | / |
| resAddress | Resource file URL. If the resource file URL of a developer is permanently valid, it can be directly returned using this parameter, avoiding subsequent queries for the URL. | No | string | Maximum length: 512 characters |
| link | Deep link to the resource file. | No | Interaction | / |
| firstClass | Level-1 category. The fixed and default value is **AUDIO** for radio abilities. | No | string | Maximum length: 64 characters. The enumerated value is **AUDIO**. |
| secondClass | Level-2 category. The fixed and default value is **RADIO** for radio abilities. | No | string | Maximum length: 64 characters. The enumerated value is **RADIO**. |
| thirdClass | Level-3 category or category name. For example, the values **2**, **6**, and**7** indicate respectively a public radio station, talk radio station, and celebrity radio station. The actual value prevails. If a radio station belongs to multiple categories, separate the categories with vertical bars (\|). | Yes | string | Maximum length: 128 characters |
| freeFlag | Indicates whether the radio station is free of charge. The options are **0** (no) and **1** (yes). The default value is **0**. | No | int | / |
| extendValue | Extended parameter. | No | object | / |

**SportsTeamInfoItem**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| teamId | Team ID. | Yes | string | Maximum length: 32 characters |
| teamName | Team name. | Yes | string | Maximum length: 64 characters |
| leagueId | League ID, which is NBA (NBA), UK_EPL (Premier League), ITA_SERIEA (Serie A), ESP_LALIGA (La Liga), GEM_BUNDESLIGA (Bundesliga), FRA_L1 (Ligue 1), CN_CBA (CBA), or CN_CSL (Chinese Super League). | Yes | string(LeagueId) | / |
| leagueName | League name. | Yes | string | Maximum length: 32 characters |
| alias | Team alias. | No | string | Maximum length: 64 characters |
| logo | Team logo. | Yes | Image | / |
| hot | Popularity: 0: not popular; 1: popular. | Yes | int | Enumerated values: **0** and **1** |
| desc | Brief description of a team. | No | string | Maximum length: 512 characters |
| homePage | Link to the team homepage. | No | Interaction | / |
| chiefCoach | Chief coach. | No | string | Maximum length: 64 characters |

**SportsLeagueInfoItem**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| leagueId | League ID, which is NBA (NBA), UK_EPL (Premier League), ITA_SERIEA (Serie A), ESP_LALIGA (La Liga), GEM_BUNDESLIGA (Bundesliga), FRA_L1 (Ligue 1), CN_CBA (CBA), or CN_CSL (Chinese Super League). | Yes | string(LeagueId) | / |
| leagueName | League name. | Yes | string | Maximum length: 32 characters |
| logo | Team logo. | No | Image | / |

**SportsScheduleInfo**

The query modes of the SportsScheduleInfo request are as follows: (1) Query of league schedules by league ID, start date, and end date. (2) Query of all known league schedules in a specified period by start date and end date.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| leagueId | League ID, which is NBA (NBA), UK_EPL (Premier League), ITA_SERIEA (Serie A), ESP_LALIGA (La Liga), GEM_BUNDESLIGA (Bundesliga), FRA_L1 (Ligue 1), CN_CBA (CBA), or CN_CSL (Chinese Super League). | No | string(LeagueId) | / |
| beginDate | Query start date (for example, 2018-09-09). | No | string | Maximum length: 20 characters |
| endDate | Query end date (for example, 2018-09-09). | No | string | Maximum length: 20 characters |

**SportsScheduleInfoRsp**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| data | / | Yes | SportsScheduleInfoItem | Maximum number of items: 256 |

**SportsScheduleInfoItem**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| matchId | ID of a sports game. | Yes | string | Maximum length: 32 characters |
| leagueId | League ID, which is NBA (NBA), UK_EPL (Premier League), ITA_SERIEA (Serie A), ESP_LALIGA (La Liga), GEM_BUNDESLIGA (Bundesliga), FRA_L1 (Ligue 1), CN_CBA (CBA), or CN_CSL (Chinese Super League). | Yes | string(LeagueId) | / |
| leagueName | League name. | Yes | string | Maximum length: 32 characters |
| pubTime | Schedule release time. | Yes | string | Maximum length: 20 characters |
| season | Season, in a format similar to 2017-2018. | Yes | string | Maximum length: 32 characters |
| round | Round, for example, the first round. | No | string | Maximum length: 32 characters |
| beginTime | Start time of a sports game. | Yes | string | Maximum length: 20 characters |
| status | Status. 1: not started; 2: in progress; 3: ended | Yes | string | Maximum length: 8 characters |
| process | Current progress, which is valid only for a sports game whose status value is **2** (in progress). For example, in the second quarter. | Yes | string | Maximum length: 32 characters |
| gameTime | Elapsed time, which is valid only for a sports game whose status value is **2** (in progress). | Yes | string | Maximum length: 32 characters |
| matchType | Competition type, for example, regular season or playoffs. | Yes | string | Maximum length: 32 characters |
| informations | Information about the competition. | Yes | SportsScheduleInformationItem | / |
| hot | Popularity. 0: not popular; 1: popular | Yes | int | Enumerated values: **0** and **1** |
| homeTeam | Home team information. | No | SportsScheduleTeam | / |
| awayTeam | Away team information. | No | SportsScheduleTeam | / |

**SportsScheduleInformationItem**

Information about the competition.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| title | Information title. | Yes | string | Maximum length: 128 characters |
| infoType | Information type. The options are **TEXTLIVE**, **VIDEOLIVE**, and **IMAGE**. | Yes | string | Maximum length: 16 characters. The enumerated values are **TEXTLIVE**, **VIDEOLIVE**, and **IMAGE**. |
| link | / | No | Interaction | / |
| image | Single image information. | No | Image | / |

**SportsScheduleTeam**

Team information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| teamId | Team ID. | Yes | string | Maximum length: 32 characters |
| teamName | Team name. | Yes | string | Maximum length: 64 characters |
| logo | Team logo URL. | Yes | string | Maximum length: 512 characters |
| score | Score. | No | long | / |
| prescore | Big score. | No | long | / |

**Interaction**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| webURL | HTML5 link to be redirected when a card is tapped. The value must be an HTTPS URL. | No | string | Maximum length: 512 characters |
| deepLink | Deep link to the native app. | No | NativeAppLinkInteraction | / |
| quickApp | Link to a quick app. | No | QuickAppLinkInteraction | / |

**NativeAppLinkInteraction**

Link to the native app.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Deep link to the native app. | Yes | string | Maximum length: 512 characters |
| appName | App name. | No | string | Maximum length: 256 characters |
| appPackage | App package name. | Yes | string | Maximum length: 256 characters |
| minVersion | Earliest version number of the native app. | Yes | long | / |
| minAndroidAPILevel | Minimum Android API level. | No | long | / |

**QuickAppLinkInteraction**

Link to a quick app.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Deep link to the quick app. | Yes | string | Maximum length: 512 characters |
| minPlatformVersion | Earliest version number of the quick app engine. | Yes | long | / |
| minVersion | Earliest version number of the quick app. | Yes | long | / |

**Image**

Single image information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Image URL, which must be in HTTPS format. | Yes | string | Maximum length: 512 characters |
| widthPixels | Image width, in pixels. | Yes | long | Minimum value: 1. Maximum value: 16384 |
| heightPixels | Image height, in pixels. | Yes | long | Minimum value: 1. Maximum value: 16384 |

**ImageInfo**

Image information. At least one image must be provided.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| small | Small image. | No | Image | / |
| medium | Medium image. | No | Image | / |
| large | Large image. | No | Image | / |

**PaginationReq**

Pagination structure in the request body which contains pagination query criteria.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| limit | Minimum number of records returned on each page. | No | long | The minimum value is **0**. |
| start | Number of the start page. If this parameter is not carried, the query starts from the first record. | No | string | Maximum length: 16 characters |

**PaginationRsp**

Pagination structure in the response body which contains pagination query criteria.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| next | Number of the next page. If this parameter is not carried, no more data will be displayed. | No | string | Maximum length: 16 characters |
| total | Total number of data records on all pages. | Yes | long | The minimum value is **0**. |
