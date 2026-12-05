---
title: "Ability Category Schema Definition-Sports"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/sports-0000001266023594
fileName: sports-0000001266023594
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Sports

**Content Data Access API Specifications**

Huawei uses a service aggregation gateway to periodically call APIs of the developer's server in order to obtain content data and save the data to the database. In addition, Huawei provides APIs for the developer's server to synchronize content data in real time.

#### **1. Developer Content Data Access**

Before importing content data, check the total data volume and daily data change volume by using the following checklist.

| Check Item | Description | Result |
| --- | --- | --- |
| Total data volume | Total number of data records that a developer can provide for Huawei. | / |
| Daily data change volume | Number of daily changed data records that a developer can provide for Huawei. | / |
| Data size | Maximum size of a single data record. | / |
| Sync frequency | Frequency of full or incremental synchronization. | / |

#### **2. Security Requirements**

**API Protocol and Header Fields**

API protocol: HTTPS

HTTPS certificate: Use a certificate issued by a valid CA. A self-signed certificate is not allowed.

Data format: Both the request and response are in JSON format.

Request method: POST

Packet compression: Responses must be compressed in GZ format to reduce bandwidth consumption.

Persistent connection: HTTP keep-alive is supported to avoid repeatedly establishing a TLS connection. Huawei servers use persistent connections to call APIs.

The following is an example of a request header:

POST / HTTP/1.1

Content-Type : application/json;charset=UTF-8

Host : your.host.of.api

Accept : application/json

Accept-Charset : utf-8

Content-Length : 1024

#### **3. Result Codes**

**Service Result Code Definition**

| HTTP Status Code | Service Result Code | Description |
| --- | --- | --- |
| 200 | 0 | OK |
| 400 | 1 | Invalid parameter |
| 400 | 2 | Incorrect signature |
| 400 | 3 | Too many parameters |
| 400 | 4 | Unsupported signature method |
| 400 | 5 | Invalid/Used timestamp parameter |
| 400 | 6 | Unsupported open API |
| 401 | 12 | Session key invalid or no longer valid |
| 403 | 31 | Forbidden |
| 400 | 32 | Data parse error |
| 400 | 80 | Request timeout |
| 500 | 101 | Unknown error |
| 500 | 102 | Server internal error |
| 500 | 103 | Service temporarily unavailable |

Definition of ContentTypeId

| Value of ContentTypeId | Description |
| --- | --- |
| 1001 | Financial information. |
| 1003 | Sports information. |
| 10031001 | Member information. |
| 10031002 | Team information. |
| 10031003 | Schedule information. |
| 10031004 | Real-time situations. |
| 10031005 | League information. |
| 1009 | Speech metadata information. |
| 1010 | Music metadata information. |
| 1011 | Weather data synchronization. |
| 10111001 | Weather data synchronized on the hour and on the half hour. |
| 10111002 | Weather data synchronized on the quarter hour. |

#### **4. API List**

**Server URL**

</>

#### **4.1 API for Obtaining Sports League Information**

**Basic Information**

Method: POST

URL: /sports/leagues

Function: To obtain information about sports leagues.

**Request Header**

None

**Request Message**

Name: requestBody

Mandatory: Yes

Type: SportsLeagueInfoReq

Description: Request message.

**Response Message**

**Status Code 200**

Response body type: SportsLeagueInfoRsp

Description: The query is successful and the query result is returned.

#### **4.2 API for Obtaining Team Information**

**Basic Information**

Method: POST

URL: /sports/teams

Function: To obtain information about sports teams.

**Request Header**

None

**Request Message**

Name: requestBody

Mandatory: Yes

Type: SportsTeamInfoReq

Description: Request message.

**Response Message**

**Status Code 200**

Response body type: SportsTeamInfoRsp

Description: The query is successful and the query result is returned.

#### **4.3 API for Obtaining Player Information**

**Basic Information**

Method: POST

URL: /sports/players

Function: To obtain information about sports players.

**Request Header**

None

**Request Message**

Name: requestBody

Mandatory: Yes

Type: SportsPlayerInfoReq

Description: Request message.

**Response Message**

**Status Code 200**

Response body type: SportsPlayerInfoRsp

Description: The query is successful and the query result is returned.

#### **4.4 API for Obtaining Sports Schedule Information**

**Basic Information**

Method: POST

URL: /sports/schedules

Function: To obtain information about sports schedules.

**Request Header**

None

**Request Message**

Name: requestBody

Mandatory: Yes

Type: SportsScheduleInfo

Description: Request message.

**Response Message**

**Status Code 200**

Response body type: SportsScheduleInfoRsp

Description: The query is successful and the query result is returned.

#### **4.5 Basic Type Structure**

**LeagueId**

League ID.

| Type | Value Range |
| --- | --- |
| string | / |

**CountryRegion**

Country or region code.

| Type | Value Range |
| --- | --- |
| string | Enumerated values: **AE, AF, AG, AI, AM, AO, AQ, AR, AS, AU, AW, AZ, BB, BD, BF, BH, BI, BJ, BL, BM, BN, BO, BQ, AN, BR, BS, BT, BV, BW, BY, BZ, CC, CD, CF, CG, CI, CK, CL, CM, CO, CR, CV, CW, CX, DJ, DM, DO, DZ, EC, EG, EH, ER, ET, FJ, FK, FM, GA, GD, GE, GF, GH, GM, GN, GP, GQ, GS, GT, GU, GW, GY, HK, HM, HN, HT, ID, IN, IO, IQ, JM, JO, KE, KG, KH, KI, KM, KN, KW, KY, KZ, LA, LB, LC, LK, LR, LS, LY, MA, MG, MH, ML, MM, MN, MO, MP, MQ, MR, MS, MU, MV, MW, MX, MY, MZ, NA, NC, NE, NF, NG, NI, NP, NR, NU, NZ, OM, PA, PE, PF, PG, PH, PK, PN, PR, PS, PW, PY, QA, RE, RW, SA, SB, SC, SG, SH, SL, SN, SO, SR, SS, ST, SV, SZ, TC, TD, TF, TG, TH, TJ, TK, TL, TM, TN, TO, TT, TV, TW, TZ, UA, UG, UY, UZ, VE, VG, VI, VN, VU, WF, WS, YE, YT, ZA, ZM, ZW, TR, CY, IL, JP, KR, AD, AL, AT, AX, BA, BE, BG, CH, CZ, DE, DK, EE, ES, FI, FO, FR, GB, GG, GI, GR, HR, HU, IE, IM, IS, IT, JE, LI, LT, LU, LV, MC, MD, ME, MK, MT, NL, false, PL, PT, RO, RS, SE, SI, SJ, SK, SM, SX, VA, XK, YK, CA, GL, MF, PM, US, VC, UM,**and**ALL** |

**Language**

Information language.

| Type | Value Range |
| --- | --- |
| string | Enumerated values: bs_BA, cs_CZ, da_DK, de_DE, el_GR, en_US, es_ES, et_EE, fi_FI, fr_FR, hr_HR, hu_HU, id_ID, it_IT, ja_JP, ka_GE, km_KH, ko_KR, lt_LT, mk_MK, ms_MY, my_MM, my_ZG, nl_NL, pl_PL, pt_BR, pt_PT, ro_RO, ru_RU, sk_SK, sl_SI, sr_RS, sv_SE, th_TH, tr_TR, vi_VN, zh_CN, zh_HK, am-ET, az_AZ, be_BY, en_GB, es_US, kk_KZ, lo_LA, lv_LV, mi-NZ, mn-MN, nb_NO, ne_NP, si_LK, sw-TZ, uk_UA, uz_UZ, and zh_TW |

**DateTimeFormatString**

Time format, that is, *yyyyMMddHHmmss*.

| Type | Value Range |
| --- | --- |
| string | Regular expression pattern: [0-9]{14} |

**DateFormatString**

Date format, that is, *yyyy-HH-dd*.

| Type | Value Range |
| --- | --- |
| string | Regular expression pattern: [0-9]{4}-[0-9]{1,2}-[0-9]{1,2} |

#### **4.6 Object Type Structure**

**SportsTeamInfoReq**

Request for querying team information by league ID list.

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| leagueIds | League ID. Use commas (,) to separate multiple league IDs. | No | LeagueId[] | Maximum number of items: 100 |
| language | Language of team information. | No | Language | / |

**SportsTeamInfoRsp**

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| data | / | Yes | SportsTeamInfoItem[] | Maximum number of items: 100 |

**SportsLeagueInfoReq**

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| language | Language. | No | Language | / |
| leagueIds | League ID list. | No | LeagueId[] | Maximum number of items: 300 |

**SportsLeagueInfoRsp**

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| data | / | Yes | SportsLeagueInfoItem[] | Maximum number of items: 300 |

**SportsPlayerInfoReq**

Request for querying player information by league ID and team ID list.

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| leagueId | League ID. | Yes | LeagueId | / |
| teamIds | Team ID. Use commas (,) to separate multiple team IDs. | No | TeamId[] | / |
| language | Language of team information. | Yes | Language | / |

**SportsPlayerInfoRsp**

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| data | / | Yes | SportsPlayerInfoItem[] | Maximum number of items: 100 |

**SportsTeamInfoItem**

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| teamId | Team ID. | Yes | string | Maximum length: 32 characters |
| teamName | Team name. | Yes | string | Maximum length: 64 characters |
| leagueId | League ID. | Yes | string(LeagueId) | / |
| leagueName | League name. | Yes | string | Maximum length: 32 characters |
| alias | Team alias. | No | string | Maximum length: 64 characters |
| logo | Team logo. The small size is 256*256px. | Yes | ImageInfo | / |
| hot | Popularity. The options are **0** (not popular) and **1** (popular). | Yes | int | Enumerated values: **0** and **1** |
| desc | Brief description of a team. | No | string | Maximum length: 512 characters |
| homePage | Link to the home page of team information. | No | Interaction | / |
| chiefCoach | Chief coach. | No | string | Maximum length: 64 characters |
| hotCountryRegions | Hot countries or regions. The value **ALL** indicates all countries and regions. | No | CountryRegion[] | / |
| homeVenue | Sports venue information. | No | string | Maximum length: 128 characters |
| historicalHonor | Historical honors, for example, number of championship winning times. | No | string | Maximum length: 128 characters |
| jerseyColor | Jersey color. | No | string | Maximum length: 16 characters |
| famousPlays | Famous player. | No | string | Maximum length: 128 characters |

**SportsLeagueInfoItem**

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| leagueId | League ID. The options are **NBA** (NBA), **UK_EPL** (Premier League), **ITA_SERIEA** (Serie A), ESP_LALIGA (La Liga), **GEM_BUNDESLIGA** (Bundesliga), **FRA_L1** (Ligue 1), **CN_CBA** (CBA), and **CN_CSL** (Chinese Super League). | Yes | string(LeagueId) | / |
| leagueName | League name. | Yes | string | Maximum length: 32 characters |
| logo | League logo. The small size is 256*256px | No | ImageInfo | / |
| matchCategory | Competition category. | No | string | Enumerated values: **FOOTBALL, BASKETBALL, BASEBALL, HOCKEY, LACROSSE, SOCCER, SOFTBALL, VOLLEYBALL, WATERPOLO, CRICKET, HANDBALL,**and**RUGBY** |
| beginDate | Start date of the current season. | No | string | Maximum length: 20 characters |
| endDate | End date of the current season. | No | string | Maximum length: 20 characters |
| season | Season, in a format similar to 2017-2018. | No | string | Maximum length: 32 characters |
| teamAmount | Total number of teams in a league. | No | string | Maximum length: 8 characters |
| hostCountryRegion | Country or region where a league is held. | No | string | Maximum length: 32 characters |
| hostOrganization | Organization that holds a league. | No | string | Maximum length: 32 characters |
| hostVenue | Venue where a league is held. | No | string | Maximum length: 32 characters |
| matchType | Competition type, for example, regular season or playoffs. | No | string | Maximum length: 32 characters |
| founded | League establishment time and description. | No | string | Maximum length: 1282 characters |
| homePage | Link to the home page of league information. | No | Interaction | / |

**SportsPlayerInfoItem**

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| leagueId | League ID. | Yes | string | Maximum length: 32 characters |
| teamId | Team ID. | Yes | string | Maximum length: 32 characters |
| playerId | Player ID. | No | string | Maximum length: 32 characters |
| playerName | Name of a player. | Yes | string | Maximum length: 64 characters |
| aliasName | Alias of a player. Use commas (,) to separate multiple aliases. | No | string | Maximum length: 128 characters |
| club | Club to which a player belongs. | No | string | Maximum length: 64 characters |
| age | Age of a player. | No | string | Maximum length: 2 characters |
| gender | Gender of a player. | No | string | Maximum length: 8 characters |
| birthday | Date of birth of a player. | No | string | Maximum length: 32 characters |
| height | Height of a player. | No | string | Maximum length: 8 characters |
| weight | Weight of a player. | No | string | Maximum length: 8 characters |
| matchCategory | Competition category. The options are as follows: FOOTBALL BASKETBALL BASEBALL HOCKEY LACROSSE SOCCER SOFTBALL VOLLEYBALL WATERPOLO CRICKET HANDBALL RUGBY | No | string | / |
| nationality | Nationality of a player. | No | string | Maximum length: 32 characters |
| school | Graduation school of a player. | No | string | Maximum length: 64 characters |
| image | URL of a player picture. | No | ImageInfo | / |
| honor | Award and honor that a player has won. | No | string | Maximum length: 512 characters |
| position | Position of a player. | No | string | Maximum length: 32 characters |
| homepage | Link to the personal home page of a player. | No | Interaction | / |

**SportsScheduleInfo**

A request can be sent to query **SportsScheduleInfo** in either of the following modes: (1) Query league schedules by league ID, start date, and end date. (2) Query all known league schedules in a period specified by the start date and end date.

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| leagueIds | League ID. | No | LeagueId[] | Maximum number of items: 100 |
| beginDate | Query start date (for example, 2018-09-09). | No | string | Maximum length: 20 characters |
| endDate | Query end date (for example, 2018-09-09). | No | string | Maximum length: 20 characters |
| language | Language of team information. | No | Language | / |

**SportsScheduleInfoRsp**

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| data | / | Yes | SportsScheduleInfoItem[] | Maximum number of items: 256 |

**SportsScheduleInfoItem**

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| matchId | Competition ID. | Yes | string | Maximum length: 32 characters |
| leagueId | League ID. | Yes | string(LeagueId) | / |
| leagueName | League name. | Yes | string | Maximum length: 32 characters |
| logo | League logo. The small size is 256*256px. | No | ImageInfo | / |
| pubTime | Schedule release time.（YYYYMMDDHHMMSS） | Yes | string | Maximum length: 20 characters |
| season | Season, in a format similar to 2017-2018. | Yes | string | Maximum length: 32 characters |
| round | Round, for example, the first round. | No | string | Maximum length: 32 characters |
| beginTime | Start time of a competition.（YYYYMMDDHHMMSS） | Yes | string | Maximum length: 20 characters |
| status | Status. The options are **1** (not started), **2** (in progress), and **3** (ended). | Yes | string | Maximum length: 8 characters |
| process | Current progress, which is valid only for a competition whose**status** is **2** (in progress), for example, in the second quarter. | Yes | string | Maximum length: 32 characters |
| gameTime | Elapsed time, which is valid only for a competition whose **status**is **2** (in progress).such as"05:21" | Yes | string | Maximum length: 32 characters |
| matchType | Competition type, for example, regular season or playoffs. | Yes | string | Maximum length: 32 characters |
| informations | Information about the competition. | Yes | SportsScheduleInformationItem[] | / |
| hot | Popularity. The options are **0** (not popular) and **1** (popular). | Yes | int | Enumerated values: **0** and **1** |
| homeTeam | Home team information. | No | SportsScheduleTeam | / |
| awayTeam | Away team information. | No | SportsScheduleTeam | / |
| hotCountryRegions | Hot countries or regions. The value **ALL** indicates all countries and regions. | No | CountryRegion[] | / |

**SportsScheduleInformationItem**

Information about the competition.

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| title | Information title. | Yes | string | Maximum length: 128 characters |
| infoType | Information type. | Yes | string | Maximum length: 16 characters. Enumerated values: TEXTLIVE, VIDEOLIVE, and IMAGE |
| link | / | No | Interaction | / |
| image | Single image information. | No | Image | / |

**SportsScheduleTeam**

Team information.

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| teamId | Team ID. | Yes | string | Maximum length: 32 characters |
| teamName | Team name. | Yes | string | Maximum length: 64 characters |
| logo | Team logo URL. | Yes | string | Maximum length: 512 characters |
| score | Score. | No | long | / |
| prescore | Big score. | No | long | / |

**Interaction**

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| webURL | Link used to redirect a user to an HTML5 page when the user taps a card. The value must be an HTTPS URL. | No | string | Maximum length: 512 characters |
| deepLink | Information about the link used to redirect a user to a native app. | No | NativeAppLinkInteraction | / |
| quickApp | Information about the link used to redirect a user to a quick app. | No | QuickAppLinkInteraction | / |

**NativeAppLinkInteraction**

Information about the link used to redirect a user to a native app.

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Deep link to an app. | Yes | string | Maximum length: 512 characters |
| appName | App name. | No | string | Maximum length: 256 characters |
| appPackage | App package name. | Yes | string | Maximum length: 256 characters |
| minVersion | Earliest app version number. | Yes | long | / |
| minAndroidAPILevel | Minimum Android API level. | No | long | / |

**QuickAppLinkInteraction**

Information about the link used to redirect a user to a quick app.

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Deep link to a quick app. | Yes | string | Maximum length: 512 characters |
| minPlatformVersion | Earliest version number of the quick app engine. | Yes | long | / |
| minVersion | Earliest version number of the quick app. | Yes | long | / |

**Image**

Single image information.

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Image URL, which must be in HTTPS format. | Yes | string | Maximum length: 512 characters |
| widthPixels | Image width, in pixels. | Yes | long | Minimum value: 1. Maximum value: 16384 |
| heightPixels | Image height, in pixels. | Yes | long | Minimum value: 1. Maximum value: 16384 |

**ImageInfo**

Image information. At least one image must be provided.

| Parameter Name | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| small | Small image. | No | Image | / |
| medium | Medium image. | No | Image | / |
| large | Large image. | No | Image | / |
