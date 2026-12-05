---
title: "Ability Category Schema Definition"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/ability-category-schema-0000001269764961
fileName: ability-category-schema-0000001269764961
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Voice Access Guide > Content Ability Access Guide > API Description"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition

#### **1. Contents**

| Ability Category | API Key | Description |
| --- | --- | --- |
| Constellation | [sign-fortuneInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/constellation-0000001261617654#section74441530203618) | Horoscope check. |
| Maps and navigation | [restriction-restrictionInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/maps-navigation-0000001309153453#section152271923132512) | Traffic restriction search. |
| Maps and navigation | [poi-poiSearchInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/maps-navigation-0000001309153453#EN-US_TOPIC_0000001309153453__p1562764413287) | Map query (local area information). |
| Maps and navigation | [trafficCondition-trafficConditionInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/maps-navigation-0000001309153453#EN-US_TOPIC_0000001309153453__p13789518325) | Traffic status query. |
| Maps and navigation | [geocoder-geocoderInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/maps-navigation-0000001309153453#EN-US_TOPIC_0000001309153453__p1598418387372) | Location query (reverse geocoding). |
| Encyclopedia | [encyclopedia-automobileInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/encyclopedia-0000001261792458#section11904131913417) | Car encyclopedia. |
| Encyclopedia | [encyclopedia-celebrityInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/encyclopedia-0000001261792458#section9623183873814) | Celebrity encyclopedia. |
| Encyclopedia | [encyclopedia-plantInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/encyclopedia-0000001261792458#section6512925104112) | Plant encyclopedia. |
| Encyclopedia | [encyclopedia-animalInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/encyclopedia-0000001261792458#section17404164016440) | Animal encyclopedia. |
| Encyclopedia | [encyclopedia-artworkInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/encyclopedia-0000001261792458#section893134384713) | Artwork encyclopedia. |
| Encyclopedia | [encyclopedia-constructionInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/encyclopedia-0000001261792458#section5348748205014) | Architecture encyclopedia. |
| Encyclopedia | [encyclopedia-genericInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/encyclopedia-0000001261792458#section5889133911547) | General encyclopedia. |
| Local life | [life-garbageClassification](https://developer.huawei.com/consumer/en/doc/distribution/service/local-life-0000001310133785#section165851603543) | Garbage classification. |
| Recipes | [recipe-recipeInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/recipes-0000001262545516#section9682019683) | Recipe search. |
| Weather | [weather-weatherInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/weather-0000001262554924#section174419123448) | Weather check (information about the weather). |
| Weather | [weather-weatherCityInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/weather-0000001262554924#section264720916526) | Weather check (by city). |
| Smart chat | [riddle-riddleInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/smart-chat-0000001310467229#EN-US_TOPIC_0000001310467229__p193916512117) | Riddles. |
| Games | [joke-jokeInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/games-0000001310552857#EN-US_TOPIC_0000001310552857__p158586299248) | Jokes. |
| Calendar | [holiday-holidayInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/calendar-0000001263768920#EN-US_TOPIC_0000001263768920__p16632196192215) | Holiday check. |
| Calendar | [datetime-datetimeInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/calendar-0000001263768920#EN-US_TOPIC_0000001263768920__p387725712253) | Time check. |
| Translation | [translation-translationInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/translation-0000001311851877#EN-US_TOPIC_0000001311851877__p117125213392) | Text translation. |
| Dream interpretation | [dreamInterpretation-dreamInterpretationInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/dream-interpretation-0000001326254457#EN-US_TOPIC_0000001326254457__p109482405620) | Dream interpretation. |
| Express delivery | [logistics-searchLogisticsInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/express-delivery-0000001264746270#EN-US_TOPIC_0000001264746270__p253673216818) | Delivery status check |
| Express delivery | [logistics-subscriptionInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/express-delivery-0000001264746270#EN-US_TOPIC_0000001264746270__p17441134720127) | Express delivery binding and tracking. |
| Taxis | [taxi-addressList](https://developer.huawei.com/consumer/en/doc/distribution/service/taxis-0000001312127881#EN-US_TOPIC_0000001312127881__p13492105619248) | Taxi (address list query). |
| Taxis | [taxi-prepareInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/taxis-0000001312127881#EN-US_TOPIC_0000001312127881__p1020415717301) | Taxi (taxi booking). |
| Online stores | [shopping-scanImage](https://developer.huawei.com/consumer/en/doc/distribution/service/online-stores-0000001312224841#EN-US_TOPIC_0000001312224841__p985611911519) | Item purchase (image scanning for shopping). |
| Online stores | [shopping-scanCode](https://developer.huawei.com/consumer/en/doc/distribution/service/online-stores-0000001312224841#EN-US_TOPIC_0000001312224841__p210319191491) | Item purchase (bar code scanning for shopping). |
| News | [news-newsInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/news-0000001265284624#EN-US_TOPIC_0000001265284624__p191622817152) | News listening. |
| News | [news-newsVideoInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/news-0000001265284624#EN-US_TOPIC_0000001265284624__p771620236216) | News reading (short news video recommendation). |
| Audiobooks | [audio-search](https://developer.huawei.com/consumer/en/doc/distribution/service/audiobooks-0000001312536637#EN-US_TOPIC_0000001312536637__p15438812466) | Audiobooks (audio search). |
| Audiobooks | [audio-albumDetail](https://developer.huawei.com/consumer/en/doc/distribution/service/audiobooks-0000001312536637#EN-US_TOPIC_0000001312536637__p41971155125812) | Audiobooks (album details query and obtaining of the program lists for an album). |
| Audiobooks | [audio-queryContentUrl](https://developer.huawei.com/consumer/en/doc/distribution/service/audiobooks-0000001312536637#EN-US_TOPIC_0000001312536637__p3421127141118) | Audiobooks (program resource URL obtaining) |
| Sports events | [sports-events](https://developer.huawei.com/consumer/en/doc/distribution/service/sports-0000001266023594#EN-US_TOPIC_0000001266023594__p1537671165010) | Sports events information |
| Question bank | [questionBank-scanImage](https://developer.huawei.com/consumer/en/doc/distribution/service/question-bank-0000001313332629#EN-US_TOPIC_0000001313332629__p14446247152717) | Question bank search (search for questions using image scanning). |
| Short videos | [videoClips-queryVideoClips](https://developer.huawei.com/consumer/en/doc/distribution/service/short-videos-0000001265938034#EN-US_TOPIC_0000001265938034__p1796417411413) | Short video viewing (query). |
| Train tickets | [railway-ticketInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/train-tickets-0000001313665497#EN-US_TOPIC_0000001313665497__p20106131114113) | Train ticket status query (train ticket details). |
| Fitness | [sports-sportsInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/sports-0000001266023594#EN-US_TOPIC_0000001266023594__p1537671165010) | Fitness (fitness data). |
| Stocks | [stockFund-stockQuery](https://developer.huawei.com/consumer/en/doc/distribution/service/stocks-0000001266151648#EN-US_TOPIC_0000001266151648__p1260042615211) | stockFund-stockQuery |
| Exchange rate | [rate-exchange](https://developer.huawei.com/consumer/en/doc/distribution/service/exchange-rate-0000001265677980#EN-US_TOPIC_0000001265677980__p109941428162113) | rate-exchange |

#### **2. General Card Template Schema Definition**

**General Card Template Schema Definition**

#### **2.1 Plain Text Template**

BasicTextTemplate

```
{
  "type": "BasicTextTemplate",
  "content": {
    "primaryInfo": {
      "primaryText": {
        "text": "string",
        "highlightText": [
          "string"
        ],
        "highlightColor": "ColorAccent"
      },
      "primaryNumericalList": [
        {
          "numerical": "string",
          "highlightNumerical": "string",
          "highlightColor": "ColorAccent"
        }
      ],
      "tagText": "string"
    },
    "auxiliaryInfo": [
      {
        "auxiliaryText": [
          {
            "text": "string",
            "bulletsUrl": "string",
            "highlightText": [
              "string"
            ],
            "highlightColor": "ColorAccent",
            "subTitle": "string"
          }
        ]
      },
      {
        "score": 0,
        "tagText": [
          "string"
        ],
        "tagStyle": [
          {
            "type": "GRADE",
            "style": 1,
            "color": "ColorPrimary"
          }
        ]
      },
      {
        "price": [
          {
            "price": 0,
            "originalPrice": 0,
            "priceUnit": "CNY"
          }
        ]
      }
    ],
    "detailUrl": {
      "webURL": "string",
      "deepLink": {
        "url": "string",
        "appName": "string",
        "appPackage": "string",
        "minVersion": 0,
        "minAndroidAPILevel": 0
      },
      "quickApp": {
        "url": "string",
        "minPlatformVersion": 0,
        "minVersion": 0
      },
      "faLink": {
        "packageName": "string",
        "serviceName": "string",
        "startParams": "string",
        "minVersion": 0,
        "minApiVersion": 0
      },
      "silentLink": {
        "url": "string",
        "appName": "string",
        "appPackage": "string",
        "appBrief": "string",
        "appIconUrl": "string"
      }
    },
    "dataSource": {
      "dataSource": "string",
      "updateTime": "string",
      "statement": "string",
      "tagText": "string",
      "tagStyle": {
        "type": "GRADE",
        "style": 1,
        "color": "ColorPrimary"
      }
    }
  }
}
```

**TextTemplatRsp**

Plain text card response definition

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| type | Card template type. | O | string | BasicTextTemplate |
| content | Card content information. | O | [TextContentInfo](#EN-US_TOPIC_0000001269764961__p62581674311) | / |

**TextContentInfo**

Card content information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| primaryInfo | Primary information. | O | [PrimaryInfo](#EN-US_TOPIC_0000001269764961__p1968744418443) | Contains a maximum of 32 (specified by **maxLength**) bytes. |
| auxiliaryInfo | Auxiliary information. | O | [AuxiliaryTextInfo](#EN-US_TOPIC_0000001269764961__p11571721115711), [TagTextInfo](#EN-US_TOPIC_0000001269764961__p66100149214), or [PriceInfo](#EN-US_TOPIC_0000001269764961__p588317313426) | Contains a maximum of three (specified by **maxItems**) items. |
| detailUrl | HTML5 link to be redirected when a card is tapped. The value must be an HTTPS URL. | O | [Interaction](#section946645531019) | Contains a maximum of 512 (specified by **maxLength**) bytes. |
| dataSource | Card data source | O | [DataSourceInfo](#EN-US_TOPIC_0000001269764961__p18376178181916) | / |

**PrimaryInfo**

Primary information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| primaryText | Text in primary information. | O | PrimaryText | / |
| primaryNumericalList | Digits in primary information. | O | PrimaryNumerical | Contains a maximum of four (specified by **maxItems**) items. |
| tagText | Tag text. | O | String | Contains a maximum of 32 (specified by **maxLength**) bytes. |

**PrimaryText**

Text in primary information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| text | Text in primary information. | O | String | Contains a maximum of 64 (specified by **maxLength**) bytes. |
| highlightText | Text to be highlighted. | O | String | Contains a maximum of two (specified by **maxItems**) items. |
| highlightColor | Value of the highlight color. | O | String | The options are **ColorAccent**, **Color1**, **Color2**, **Color3**, **Color4**, **Color5**, **Color6**, **Color7**, **Color8**, and **Color9**. |

**PrimaryNumerical**

List of digits in primary information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| PrimaryNumerical | Digit in primary information. | / | PrimaryNumericalList | / |
| tagText | Tag text. | O | String | Contains a maximum of 32 (specified by **maxLength**) bytes. |

**PrimaryNumericalList**

Plain text card response definition

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| numerical | Digit. | O | String | Contains a maximum of 64 (specified by **maxLength**) bytes. |
| highlightNumerical | Highlighted digits. | O | String | Contains a maximum of 64 (specified by **maxLength**) bytes. |
| highlightColor | Value of the highlight color. | O | String | The options are **ColorAccent**, **Color1**, **Color2**, **Color3**, **Color4**, **Color5**, **Color6**, **Color7**, **Color8**, and **Color9**. |

**AuxiliaryTextInfo**

Auxiliary text information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| auxiliaryText | Auxiliary text. | O | AuxiliaryText | Contains a maximum of four (specified by **maxItems**) items. |

**AuxiliaryText**

Auxiliary text

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| text | Text in auxiliary information. | M | String | Contains a maximum of 64 (specified by **maxLength**) bytes. |
| bulletsUrl | URL to a bullet in an auxiliary text. | O | String | Contains a maximum of 256 (specified by **maxLength**) bytes. |
| highlightText | Text to be highlighted. | O | list[string] | Contains a maximum of two (specified by **maxItems**) items. |
| highlightColor | Value of the highlight color. | O | String | The options are **ColorAccent**, **Color1**, **Color2**, **Color3**, **Color4**, **Color5**, **Color6**, **Color7**, **Color8**, and **Color9**. |
| subTitle | Tag of an auxiliary text. This parameter is invalid when auxiliary texts are displayed in groups. | O | String | Contains a maximum of 32 (specified by **maxLength**) bytes. |

**TagTextInfo**

Tag text information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| **score** | Score (5-point scale). For example, **4.5**. | O | float | / |
| tagText | Tag text. | O | list[String] | Contains a maximum of four (specified by maxItems) items. |
| **tagStyle** | Tag style. | O | list[TagStyle] | Contains a maximum of four (specified by **maxItems**) items. |

**TagStyle**

Tag style

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| type | Tag type. | O | String | The options are **GRADE**, **TIME**, **DURATION**, **EPISODE**, **HOT**, **NEWEST**, **VIP**, **RECOMMEND**, **CUSTOM**, and **NONE**. |
| style | Tag style. This parameter is valid only when **type** is set to **CUSTOM**. The default value is **1**. | O | String | **1**: tags with background color **2**: tags with a border |
| color | Tag color. This parameter is valid only when **type** is set to **CUSTOM**. | O | String | The options are **ColorPrimary**, **ColorSecondary**, **ColorTeriary**, **ColorPrimaryInverse**, **ColorSecondaryInverse**, **ColorTertiaryInverse**, **ColorAccent**, **Color1**, **Color2**, **Color3**, **Color4**, **Color5**, **Color6**, **Color7**, **Color8**, and **Color9**. |

**DataSourceInfo**

Card data source

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| dataSource | Data source, for example, **HUAWEI Video**. | O | String | Contains a maximum of 32 (specified by **maxLength**) bytes. |
| updateTime | Update time. For example, **Updated at 2020-06-22 20:11:00**. | O | String | Contains a maximum number of 128 (specified by **maxLength**) bytes. |
| statement | Statement. | O | String | Contains a maximum of 128 (specified by **maxLength**) bytes. |
| tagText | Text on the data source tag. | O | String | Contains a maximum of 32 (specified by **maxLength**) bytes. |

#### **2.2 Graphic Template**

BasicImageDetailTemplate

```
{
  "type": "BasicImageDetailTemplate",
  "content": {
    "primaryInfo": {
      "primaryText": {
        "text": "string",
        "highlightText": [
          "string"
        ],
        "highlightColor": "ColorAccent"
      },
      "primaryNumericalList": [
        {
          "numerical": "string",
          "highlightNumerical": "string",
          "highlightColor": "ColorAccent"
        }
      ],
      "tagText": "string"
    },
    "auxiliaryInfo": [
      {
        "auxiliaryText": [
          {
            "text": "string",
            "bulletsUrl": "string",
            "highlightText": [
              "string"
            ],
            "highlightColor": "ColorAccent",
            "subTitle": "string"
          }
        ]
      },
      {
        "score": 0,
        "tagText": [
          "string"
        ],
        "tagStyle": [
          {
            "type": "GRADE",
            "style": 1,
            "color": "ColorPrimary"
          }
        ]
      },
      {
        "price": [
          {
            "price": 0,
            "originalPrice": 0,
            "priceUnit": "CNY"
          }
        ]
      }
    ],
    "imageInfo": {
      "imageInfoList": [
        {
          "scale": "OneToOne",
          "url": "string"
        }
      ],
      "functionTag": "string",
      "functionTagImgUrl": "string",
      "operatorTag": "string"
    },
    "detailUrl": {
      "webURL": "string",
      "deepLink": {
        "url": "string",
        "appName": "string",
        "appPackage": "string",
        "minVersion": 0,
        "minAndroidAPILevel": 0
      },
      "quickApp": {
        "url": "string",
        "minPlatformVersion": 0,
        "minVersion": 0
      },
      "faLink": {
        "packageName": "string",
        "serviceName": "string",
        "startParams": "string",
        "minVersion": 0,
        "minApiVersion": 0
      },
      "silentLink": {
        "url": "string",
        "appName": "string",
        "appPackage": "string",
        "appBrief": "string",
        "appIconUrl": "string"
      }
    },
    "dataSource": {
      "dataSource": "string",
      "updateTime": "string",
      "statement": "string",
      "tagText": "string",
      "tagStyle": {
        "type": "GRADE",
        "style": 1,
        "color": "ColorPrimary"
      }
    }
  }
}
```

**ImageDetailTemplatRsp**

Graphic card response definition

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| type | Card template type. | O | string | BasicImageDetailTemplate |
| content | Card content information. | O | ImageDetailContentInfo | / |

**ImageDetailContentInfo**

Card content information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| primaryInfo | Primary information. | O | [PrimaryInfo](https://developer.huawei.com/#PrimaryInfo) | / |
| auxiliaryInfo | Auxiliary information. | O | [AuxiliaryTextInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/5060301#AuxiliaryTextInfo), [TagTextInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/5060301#TagTextInfo), or [PriceInfo](https://developer.huawei.com/consumer/en/doc/distribution/service/5060301#PriceInfo) | / |
| ImageInfo | Image information. | O | [Imageinfo](https://developer.huawei.com/consumer/en/doc/distribution/service/5060301#Imageinfo) | / |
| detailUrl | HTML5 link to be redirected when a card is tapped. The value must be an HTTPS URL. | O | [Interaction](#section946645531019) | Contains a maximum of 512 (specified by **maxLength**) bytes. |
| dataSource | Card data source | O | [DataSourceInfo](#EN-US_TOPIC_0000001269764961__p18376178181916) | / |

**PrimaryInfo**

Primary information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| primaryText | Text in primary information. | O | [PrimaryText](#EN-US_TOPIC_0000001269764961__p17393182374610) | / |
| primaryNumericalList | Digits in primary information. | O | [PrimaryNumerical](#EN-US_TOPIC_0000001269764961__p124108517498) | / |
| tagText | Tag text. | O | string | Contains a maximum of 32 (specified by **maxLength**) bytes. |

**AuxiliaryTextInfo**

Auxiliary information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| AuxiliaryText | Text in auxiliary information. | O | string | Contains a maximum of 64 (specified by **maxLength**) bytes. |
| bulletsUrl | URL to a bullet in an auxiliary text. | O | string | Contains a maximum of 256 (specified by **maxLength**) bytes. |
| highlightText | Text to be highlighted. | O | string | Contains a maximum of two (specified by **maxItems**) items. |
| highlightColor | Value of the highlight color. | O | string | The options are **ColorAccent**, **Color1**, **Color2**, **Color3**, **Color4**, **Color5**, **Color6**, **Color7**, **Color8**, and **Color9**. |
| subTitle | Tag of an auxiliary text. This parameter is invalid when auxiliary texts are displayed in groups. | O | string | Contains a maximum of 32 (specified by **maxLength**) bytes. |

**TagTextInfo**

Tag text information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| score | Score (5-point scale). For example, **4.5**. | O | / | / |
| tagText | Tag text. | O | string | Contains a maximum of four (specified by **maxItems**) items. |
| tagStyle | Tag style. | O | [TagStyle](#EN-US_TOPIC_0000001269764961__p181221238141219) | Contains a maximum of two (specified by **maxItems**) items. |

**TagStyle**

Tag style of primary information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| type | Tag type. | O | string | The options are **GRADE**, **TIME**, **DURATION**, **EPISODE**, **HOT**, **NEWEST**, **VIP**, **RECOMMEND**, **CUSTOM**, and **NONE**. |
| style | Tag style. This parameter is valid only when **type** is set to **CUSTOM**. The default value is **1**. | O | string | The options are **1** and **2**. |
| color | Bullet color. | O | string | The options are **ColorPrimary**, **ColorSecondary**, **ColorTeriary**, **ColorPrimaryInverse**, **ColorSecondaryInverse**, **ColorTertiaryInverse**, **ColorAccent**, **Color1**, **Color2**, **Color3**, **Color4**, **Color5**, **Color6**, **Color7**, **Color8**, and **Color9**. |

**PriceInfo**

Price information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| price | Prices in auxiliary information. | O | [Price](#EN-US_TOPIC_0000001269764961__p6686115404317) | Contains a maximum of four (specified by **maxItems**) items. |

**Price**

Prices in auxiliary information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| price | Current price, in USD. | O | floating point | / |
| originalPrice | Original price, in USD. | O | floating point | / |
| priceUnit | Currency. | O | string | Array [1] |

**Imageinfo**

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| imageInfoList | Image list, which supports images of various aspect ratios such as 1:1, 3:2, and 3:4. | O | [ImageItem](#EN-US_TOPIC_0000001269764961__p175628618559) | / |
| functionTag | Text on a function tag. | O | string | Contains a maximum of 32 (specified by **maxLength**) bytes. |
| functionTagImgUrl | URL for downloading the image of a function tag. | O | string | Contains a maximum of 256 (specified by **maxLength**) bytes. |
| operatorTag | Text on an operations tag. | O | string | Contains a maximum of 32 (specified by **maxLength**) bytes. |

**ImageItem**

Image information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| scale | Image aspect ratio, which is 1:1 (**OneToOne**) by default. | O | string | The options are **OneToOne**, **OneToOneCircle**, **ThreeToTwo**, **ThreeToFour**, **FiveToSeven**, and **SixteenToNine**. |
| url | URL for downloading an image. | O | string | Contains a maximum of 256 (specified by **maxLength**) bytes. |

#### **2.3 Grid Template**

ImageGridTemplate

```
{
  "type": "ImageGridTemplate",
  "content": {
    "title": "string",
    "moreInfoLink": {
      "webURL": "string",
      "deepLink": {
        "url": "string",
        "appName": "string",
        "appPackage": "string",
        "minVersion": 0,
        "minAndroidAPILevel": 0
      },
      "quickApp": {
        "url": "string",
        "minPlatformVersion": 0,
        "minVersion": 0
      },
      "silentLink": {
        "url": "string",
        "appName": "string",
        "appPackage": "string",
        "appBrief": "string",
        "appIconUrl": "string"
      },
      "buttonImageURL": "string",
      "buttonText": "string"
    },
    "gridContent": [
      {
        "contentId": "string",
        "primaryInfo": {
          "primaryText": {
            "text": "string",
            "highlightText": [
              "string"
            ],
            "highlightColor": "ColorAccent"
          },
          "tagText": "string",
          "tagStyle": {
            "type": "GRADE",
            "style": 1,
            "color": "ColorPrimary"
          }
        },
        "extendContent": [
          "string"
        ],
        "speakContent": "string",
        "auxiliaryInfo": [
          {
            "auxiliaryText": [
              {
                "text": "string",
                "bulletsUrl": "string",
                "highlightText": [
                  "string"
                ],
                "highlightColor": "ColorAccent",
                "subTitle": "string"
              }
            ]
          },
          {
            "score": 0,
            "tagText": [
              "string"
            ],
            "tagStyle": [
              {
                "type": "GRADE",
                "style": 1,
                "color": "ColorPrimary"
              }
            ]
          },
          {
            "price": [
              {
                "price": 0,
                "originalPrice": 0,
                "priceUnit": "CNY"
              }
            ]
          }
        ],
        "imageInfo": {
          "imageInfoList": [
            {
              "scale": "OneToOne",
              "url": "string"
            }
          ],
          "functionTag": {
            "type": "GRADE",
            "functionTag": "string",
            "style": 1,
            "color": "ColorPrimary",
            "imageUrl": "string"
          },
          "operatorTag": {
            "type": "HOT",
            "operatorTag": "string",
            "style": 1,
            "color": "ColorPrimary"
          }
        },
        "detailUrl": {
          "webURL": "string",
          "deepLink": {
            "url": "string",
            "appName": "string",
            "appPackage": "string",
            "minVersion": 0,
            "minAndroidAPILevel": 0
          },
          "quickApp": {
            "url": "string",
            "minPlatformVersion": 0,
            "minVersion": 0
          },
          "faLink": {
            "packageName": "string",
            "serviceName": "string",
            "startParams": "string",
            "minVersion": 0,
            "minApiVersion": 0
          },
          "silentLink": {
            "url": "string",
            "appName": "string",
            "appPackage": "string",
            "appBrief": "string",
            "appIconUrl": "string"
          }
        }
      }
    ],
    "dataSource": {
      "dataSource": "string",
      "updateTime": "string",
      "statement": "string",
      "tagText": "string",
      "tagStyle": {
        "type": "GRADE",
        "style": 1,
        "color": "ColorPrimary"
      }
    }
  }
}
```

**ImageGridTemplatRsp**

Grid card response definition

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| type | Card template type. | O | string | BasicImageDetailTemplate |
| content | Card content information. | O | [ImageGridContentInfo](#EN-US_TOPIC_0000001269764961__p134903081315) | / |

**ImageGridContentInfo**

Card content information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| title | Grid card title. | O | / | Contains a maximum of 64 (specified by **maxLength**) bytes. |
| moreInfoLink | / | O | [ButtonInteraction](https://developer.huawei.com/consumer/en/doc/distribution/service/5060301#ButtonInteraction) | / |
| gridContent | / | O | ImageGridContentItem | Contains a maximum of 12 (**maxItems**) items. |
| dataSource | / | O | [DataSourceInfo](#EN-US_TOPIC_0000001269764961__p18376178181916) | / |

**ImageGridContentItem**

Content item

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| contentId | Content ID. | O | string | Contains a maximum of 64 (specified by **maxLength**) bytes. |
| primaryInfo | / | O | [GridPrimaryText](#EN-US_TOPIC_0000001269764961__p6581919121812) | / |
| extendContent | Alternative messages instructing users to input a voice command. | O | string | Contains a maximum of 50 (specified by **maxItems**) items. Each value supports a maximum of 128 (specified by **maxLength**) bytes. |
| speakContent | Voice command input by a user, for example, **the first one**. The value is transferred to you through HiVoice. | O | string | Contains a maximum number of 128 (specified by **maxLength**) bytes. |
| auxiliaryInfo | Auxiliary information. | O | [AuxiliaryTextInfo](#EN-US_TOPIC_0000001269764961__p11571721115711), [TagTextInfo](#EN-US_TOPIC_0000001269764961__p66100149214), or [PriceInfo](#EN-US_TOPIC_0000001269764961__p588317313426) | Contains a maximum of four (specified by **maxItems**) items. |
| imageInfo | / | O | GridImageInfo | / |
| detailUrl | / | O | [Interaction](#section946645531019) | / |

**GridPrimaryText**

Primary text

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| primaryText | Text in primary information. | O | [PrimaryText](#EN-US_TOPIC_0000001269764961__p17393182374610), | / |
| tagText | Tag text. | O | string | Contains a maximum of 32 (specified by **maxLength**) bytes. |

**GridImageInfo**

Image information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| imageInfoList | Image list, which supports images of various aspect ratios such as 1:1, 3:2, and 3:4. | O | [ImageItem](#EN-US_TOPIC_0000001269764961__p175628618559) | / |
| functionTag | / | / | [GridFunctionTag](#EN-US_TOPIC_0000001269764961__p2812152111231) | / |
| operatorTag | / | / | [GridOperatorTag](#EN-US_TOPIC_0000001269764961__p151083401347) | / |

**ImageItem**

Image information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| scale | Image aspect ratio, which is 1:1 (**OneToOne**) by default. | O | string | The options are **OneToOne**, **OneToOneCircle**, **ThreeToTwo**, **ThreeToFour**, **FiveToSeven**, and **SixteenToNine**. |
| url | URL for downloading an image. | / | string | Contains a maximum of 256 (specified by**maxLength**) bytes. |

**GridFunctionTag**

Function tag

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| type | Tag type. | O | string | The options are **GRADE**, **TIME**, **DURATION**, **EPISODE**, and **CUSTOM**. |
| functionTag | Text on a function tag. | O | string | Contains a maximum of 32 (specified by**maxLength**) bytes. |
| style | Tag style. | O | string | The options are **1**and **2**. |
| color | Bullet color. | O | string | The options are **ColorPrimary**, **ColorSecondary**, **ColorTeriary**, **ColorPrimaryInverse**, **ColorSecondaryInverse**, **ColorTertiaryInverse**, **ColorAccent, Color1**, **Color2**, **Color3**, **Color4**, **Color5**, **Color6**, **Color7**, **Color8**, and **Color9**. |
| imageUrl | URL for downloading the image of a function tag. This parameter is valid only when **type** is set to **CUSTOM**. | O | string | Contains a maximum of 256 (specified by **maxLength**) bytes. |

**GridOperatorTag**

Operations tag

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| type | Tag type. | O | string | The options are **HOT**, **NEWEST**, **VIP**, **RECOMMEND**, and **CUSTOM**. |
| operatorTag | Text on an operations tag. | O | string | Contains a maximum of 32 (specified by **maxLength**) bytes. |
| style | Tag style. | O | string | The options are **1** and **2**. |
| color | Bullet color. | O | string | The options are **ColorPrimary**, **ColorSecondary**, **ColorTeriary**, **ColorPrimaryInverse**, **ColorSecondaryInverse**, **ColorTertiaryInverse**, **ColorAccent**, **Color1**, **Color2**, **Color3**, **Color4**, **Color5**, **Color6**, **Color7**, **Color8**, and **Color9**. |

#### **2.4 List Template**

ListTemplate

```
{
  "type": "ListTemplate",
  "content": {
    "title": "string",
    "listContent": [
      {
        "primaryInfo": {
          "primaryText": {
            "text": "string",
            "highlightText": [
              "string"
            ],
            "highlightColor": "ColorAccent"
          },
          "tagText": "string",
          "tagStyle": {
            "type": "GRADE",
            "style": 1,
            "color": "ColorPrimary"
          }
        },
        "extendContent": [
          "string"
        ],
        "speakContent": "string",
        "auxiliaryInfo": [
          {
            "auxiliaryText": [
              {
                "text": "string",
                "bulletsUrl": "string",
                "highlightText": [
                  "string"
                ],
                "highlightColor": "ColorAccent",
                "subTitle": "string"
              }
            ]
          },
          {
            "score": 0,
            "tagText": [
              "string"
            ],
            "tagStyle": [
              {
                "type": "GRADE",
                "style": 1,
                "color": "ColorPrimary"
              }
            ]
          },
          {
            "price": [
              {
                "price": 0,
                "originalPrice": 0,
                "priceUnit": "CNY"
              }
            ]
          }
        ],
        "imageInfo": {
          "imageInfoList": [
            {
              "scale": "OneToOne",
              "url": "string"
            }
          ],
          "functionTag": {
            "type": "GRADE",
            "functionTag": "string",
            "style": 1,
            "color": "ColorPrimary",
            "imageUrl": "string"
          },
          "operatorTag": {
            "type": "HOT",
            "operatorTag": "string",
            "style": 1,
            "color": "ColorPrimary"
          }
        },
        "detailUrl": {
          "webURL": "string",
          "deepLink": {
            "url": "string",
            "appName": "string",
            "appPackage": "string",
            "minVersion": 0,
            "minAndroidAPILevel": 0
          },
          "quickApp": {
            "url": "string",
            "minPlatformVersion": 0,
            "minVersion": 0
          },
          "faLink": {
            "packageName": "string",
            "serviceName": "string",
            "startParams": "string",
            "minVersion": 0,
            "minApiVersion": 0
          },
          "silentLink": {
            "url": "string",
            "appName": "string",
            "appPackage": "string",
            "appBrief": "string",
            "appIconUrl": "string"
          }
        },
        "operateIconInfo": [
          {
            "type": "JUMP",
            "buttonName": "string",
            "operParameters": {
              "webURL": "string",
              "deepLink": {
                "url": "string",
                "appName": "string",
                "appPackage": "string",
                "minVersion": 0,
                "minAndroidAPILevel": 0
              },
              "quickApp": {
                "url": "string",
                "minPlatformVersion": 0,
                "minVersion": 0
              },
              "faLink": {
                "packageName": "string",
                "serviceName": "string",
                "startParams": "string",
                "minVersion": 0,
                "minApiVersion": 0
              },
              "silentLink": {
                "url": "string",
                "appName": "string",
                "appPackage": "string",
                "appBrief": "string",
                "appIconUrl": "string"
              }
            },
            "iconUrl": "string"
          }
        ],
        "dataSourceInfo": {
          "dataSource": "string",
          "updateTime": "string",
          "statement": "string",
          "tagText": "string",
          "tagStyle": {
            "type": "GRADE",
            "style": 1,
            "color": "ColorPrimary"
          }
        }
      }
    ],
    "dataSource": {
      "dataSource": "string",
      "updateTime": "string",
      "statement": "string",
      "tagText": "string",
      "tagStyle": {
        "type": "GRADE",
        "style": 1,
        "color": "ColorPrimary"
      }
    }
  }
  "pagination": {
    "next": "string",
    "total": 0
  }
 }
}
```

**ListTemplateRsp**

List card response definition

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| type | Card template type. | O | string | BasicImageDetailTemplate |
| content | Card content information. | O | [ListContentInfo](#EN-US_TOPIC_0000001269764961__p1853001114465) | / |
| pagination | Pagination structure in the response body, which carries the parameter **next** that indicates the next page number. | O | [PaginationRsp](#EN-US_TOPIC_0000001269764961__p10384145154814) | The options are **1** and **2**. |

**ListContentInfo**

Card content information.

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| title | List card title. | O | string | Contains a maximum of 64 (specified by **maxLength**) bytes. |
| listContent | Card content information. | O | [ListContentItem](#EN-US_TOPIC_0000001269764961__p283782365017) | Contains a maximum of 50 (specified by **maxItems**) items. |
| dataSource | Card data source. | O | [DataSourceInfo](#EN-US_TOPIC_0000001269764961__p18376178181916) | / |

**PaginationRsp**

Pagination structure in the response body carrying the next page number

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| next | Number of the next page. If this parameter is not carried, the current page is the last page. | O | string | Contains a maximum of 16 (specified by **maxLength**) bytes. |
| total* | Total number of data records. | O | / | The minimum value is **0**. |

**ListContentItem**

Content item

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| primaryInfo | Primary information. | O | [GridPrimaryText](#EN-US_TOPIC_0000001269764961__p6581919121812) | / |
| extendContent | Alternative messages instructing users to input a voice command. | O | string | Contains a maximum of 50 (specified by **maxItems**) items. Each value supports a maximum of 128 (specified by **maxLength**) bytes. |
| speakContent | Voice command input by a user, for example, **the first one**. The value is transferred to you through HiVoice. | O | string | Contains a maximum number of 128 (specified by **maxLength**) bytes. |
| auxiliaryInfo | Auxiliary information. | O | [AuxiliaryTextInfo](#EN-US_TOPIC_0000001269764961__p11571721115711), [TagTextInfo](#EN-US_TOPIC_0000001269764961__p66100149214), or [PriceInfo](#EN-US_TOPIC_0000001269764961__p588317313426) | / |
| ImageInfo | Image information. | O | [Imageinfo](#EN-US_TOPIC_0000001269764961__p18323131913459) | / |
| detailUrl | HTML5 link to be redirected when a card is tapped. The value must be an HTTPS URL. | O | [Interaction](#section946645531019) | Contains a maximum of 512 (specified by **maxLength**) bytes. |
| operateIconInfo | Operation icon information. | O | [OperateIconInfo](#EN-US_TOPIC_0000001269764961__p17990241534) | Contains a maximum of two (specified by **maxItems**) items. |
| dataSourceInfo | Card data source. | O | [DataSourceInfo](#EN-US_TOPIC_0000001269764961__p18376178181916) | / |

**OperateIconInfo**

Operation icon information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| type | Type of an operation icon. | O | string | JUMP |
| buttonName | Button name. | O | string | Contains a maximum of 32 (specified by **maxLength**) bytes. |
| operParameters | / | O | [Interaction](#section946645531019) | / |
| iconUrl | URL for downloading an operation icon. | O | string | Contains a maximum of 256 (specified by **maxLength**) bytes. |

#### **2.5 Full Image Template**

FullImageTemplate

```
{
  "type": "FullImageTemplate",
  "content": [
    {
      "primaryInfo": {
        "primaryText": {
          "text": "string",
          "highlightText": [
            "string"
          ],
          "highlightColor": "ColorAccent"
        },
        "tagText": "string"
      },
      "auxiliaryInfo": {
        "text": "string",
        "highlightText": [
          "string"
        ],
        "highlightColor": "ColorAccent",
        "bulletsUrl": "string"
      },
      "imageInfo": {
        "url": "string"
      },
      "detailUrl": {
        "webURL": "string",
        "deepLink": {
          "url": "string",
          "appName": "string",
          "appPackage": "string",
          "minVersion": 0,
          "minAndroidAPILevel": 0
        },
        "quickApp": {
          "url": "string",
          "minPlatformVersion": 0,
          "minVersion": 0
        },
        "faLink": {
          "packageName": "string",
          "serviceName": "string",
          "startParams": "string",
          "minVersion": 0,
          "minApiVersion": 0
        },
        "silentLink": {
          "url": "string",
          "appName": "string",
          "appPackage": "string",
          "appBrief": "string",
          "appIconUrl": "string"
        }
      }
    }
  ]
```

**FullImageTemplateRsp**

Full image card response definition

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| type | Card template type. | O | string | BasicImageDetailTemplate |
| content | Card content information. | O | FullImageContentInfo | Contains a maximum of three (specified by **maxItems**) items. |

**FullImageContentInfo**

Card content information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| primaryInfo | Primary information. | O | [FullPrimaryInfo](#EN-US_TOPIC_0000001269764961__p144301712175918) | / |
| auxiliaryInfo | Auxiliary information. | O | [FullAuxiliaryText](#EN-US_TOPIC_0000001269764961__p144264211628) | / |
| ImageInfo | Image information. | O | [FullImageInfo](#EN-US_TOPIC_0000001269764961__p894616451673) | / |
| detailUrl | HTML5 link to be redirected when a card is tapped. The value must be an HTTPS URL. | O | [Interaction](#section946645531019) | Contains a maximum of 512 (specified by **maxLength**) bytes. |

**FullPrimaryInfo**

Primary information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| primaryText | / | O | [PrimaryText](#EN-US_TOPIC_0000001269764961__p17393182374610) | / |
| tagText | Tag text. | O | string | Contains a maximum of 32 (specified by **maxLength**) bytes. |

**FullAuxiliaryText**

Auxiliary information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| text | Auxiliary text. | O | string | Contains a maximum of 64 (specified by **maxLength**) bytes. |
| highlightText | Value of the highlight color. | O | HighlightColor | The options are **ColorAccent**, **Color1**, **Color2**, **Color3**, **Color4**, **Color5**, **Color6**, **Color7**, **Color8**, and **Color9**. |
| bulletsUrl | URL to a bullet in an auxiliary text. | O | string | Contains a maximum of 256 (specified by **maxLength**) bytes. |

**FullImageInfo**

Image information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| url | URL for downloading an image. | O | string | Contains a maximum of 256 (specified by **maxLength**) bytes. |

#### **3. Common Structure**

Structure

CpSkuIdDef

Product ID

| Type | Value |
| --- | --- |
| string | Contains a maximum of 32 bytes and follows the regular expression pattern *[a-zA-Z0-9\-\_]*. |

#### **3.1 Interaction**

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| webURL | HTML5 link to be redirected when a card is tapped. The value must be an HTTPS URL. | O | string | Contains a maximum of 512 bytes. |
| deepLink | Redirection to a native app. | O | [NativeAppLinkInteraction](#section034913138127) | / |
| quickApp | Redirection to a quick app. | O | [QuickAppLinkInteraction](#section7290998144) | / |
| SilentLinkInteraction | Redirection to an HTML5 page for automatic file download. | O | [SilentLinkInteraction](#section73291012101117) | / |

#### **3.2 NativeAppLinkInteraction**

Redirection to a native app

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| url | Deep link to an app. | M | string | Contains a maximum of 512 bytes. |
| appName | App name. | M | string | Contains a maximum of 256 bytes. |
| appPackage | App package name. | M | string | Contains a maximum of 256 bytes. |
| minVersion | Earliest version number of a native app that is supported. The version number is specified by **VersionCode**. | M | long | / |
| minAndroidAPILevel | Minimum Android API level required. | M | long | / |

#### **3.3 QuickAppLinkInteraction**

Redirection to a quick app

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| url | Deep link to a quick app. | M | string | Contains a maximum of 512 bytes. |
| minPlatformVersion | Earliest version number of Huawei Quick App Loader that is required. | M | long | / |
| minVersion | Earliest version number of a quick app that is supported. The version number is specified by **VersionCode**. | M | long | / |

#### **3.4 ButtonInteraction**

Button link interaction

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| webURL | HTML5 link to be redirected when a card is tapped. The value must be an HTTPS URL. | O | string | Contains a maximum of 512 bytes. |
| deepLink | Redirection to a native app. | O | [NativeAppLinkInteraction](#section034913138127) | / |
| quickApp | Redirection to a quick app. | O | [QuickAppLinkInteraction](#section7290998144) | / |
| buttonImageURL | Image URL corresponding to a hyperlink or button text, which is available when **buttonLinkArray** is specified. The value must be an HTTPS URL. | O | string | Contains a maximum of 512 bytes. |
| buttonText | Text content of a hyperlink or button, which is available when **buttonLinkArray** is specified. | O | string | Contains a maximum of 64 bytes. |

#### **3.5 Image**

Single image

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| url | Image URL, which must be in HTTPS format. | M | string | Contains a maximum of 512 bytes. |
| widthPixels | Image width, in pixels. | M | long | Minimum value: **1**; maximum value: **16384** |
| heightPixels | Image height, in pixels. | M | long | Minimum value: **1**; maximum value: **16384** |

#### **3.6 ImageInfo**

Multiple images

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| small | Small image | O | Image | / |
| medium | Medium image | O | Image | / |
| large | Large Image | O | Image | / |

#### **3.7 DateFormatString**

Date (in the format *yyyy-MM-dd*)

| Type | Value |
| --- | --- |
| string | Regular expression pattern: [0-9]{4}-[0-9]{1,2}-[0-9]{1,2} |

#### **3.8 DateTimeSecondFormatString**

Time (in the format *yyyyMMddHHmmss*)

| Type | Value |
| --- | --- |
| string | Regular expression pattern: [0-9]{14}. |

#### **3.9 PaginationReq**

Pagination structure in the request body containing page-based query conditions

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| limit | Maximum number of records returned on each page. | O | long | Minimum value: **0** |
| start | Number of the start page. If this parameter is not carried, the query starts from the first record. | O | string | Contains a maximum of 16 bytes. |

#### **3.10 PaginationRsp**

Pagination structure in the response body carrying the next page number

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| next | Number of the next page. If this parameter is not carried, the current page is the last page. | O | string | Contains a maximum of 16 bytes. |
| total | Total number of data records. | M | long | Minimum value: **0** |

#### **3.11 Location**

Geographical location information

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| locationSystem | Coordinate system of location data. | M | string | The options are **BD09LL** (Baidu's coordinate system), **GCJ02** (coordinate system formulated by Chinese State Bureau of Surveying and Mapping), and **WGS84** (GPS coordinate system). |
| latitude | Latitude, in *ddd.dddddd* format. The value is decimal and accurate to six decimal places. | M | string | Contains a maximum of 10 bytes. |
| longitude | Longitude, in *ddd.dddddd* format. The value is decimal and accurate to six decimal places. | M | string | Contains a maximum of 10 bytes. |
| poild | Location ID. | O | string | Contains a maximum of 32 bytes. |

#### **3.12 DeepLinkInteraction**

Redirection through a deep link

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| appLinkType | Link type, which includes native apps, quick apps, and HTML5 pages. The three types of link are parsed on the device side in descending order. | M | int | The options are **0** (native app), **1** (quick app), and **2** (HTML5 page). |
| linkUrl | RL to which a user is redirected from a card. | M | string | Contains a maximum of 512 bytes. |
| appName | App name. This parameter is optional if **appLinkType** is set to **2**. | M | string | Contains a maximum of 256 bytes. |
| icon | URL to the icon of a redirection link, which is left empty when HiVoice is used. | O | string | Contains a maximum of 512 bytes. |
| brief | Display text of a redirection link, which is left empty when HiVoice is used. | O | string | Contains a maximum of 512 bytes. |
| appPackage | App package name. This parameter is optional if **appLinkType** is set to**2**. | O | string | Contains a maximum of 256 bytes. |
| minVersion | Earliest version number of a native app that is supported. This parameter is optional if **appLinkType** is set to **2**. | O | long | / |
| minAndroidAPILevel | Minimum Android API level required. This parameter is mandatory if **appLinkType** is set to **0**. | O | long | / |
| minPlatformVersion | Earliest version number of Huawei Quick App Loader that is required. This parameter is mandatory if **appLinkType** is set to **1**. | O | long | / |

#### **3.13 SilentLinkInteraction**

Redirection to an HTML5 page for automatic file download

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| url | HTML5 link, which must be an HTTPS URL. | M | string | Contains a maximum of 512 bytes. |
| appName | App name. | M | string | Contains a maximum of 256 bytes. |
| appPackage | App package name. | M | string | Contains a maximum of 256 bytes. |
| appBrief | App description to be displayed on the app download page. | M | string | Contains a maximum of 512 bytes. |
| appIconUrl | URL to an app icon to be displayed on the app download page. | M | string | Contains a maximum of 512 bytes. |

#### **3.14 TextTemplatRsp**

Text card response definition

| Parameter | Description | Mandatory (M)/Optional (O) | Type | Value |
| --- | --- | --- | --- | --- |
| type | Card template type. | O | string | The options are **BasicTextTemplate**, **BasicImageDetailTemplate**, **ImageGridTemplate**, **ShortcutGridTemplate**, **FullImageTemplate**, **ListTemplate**, and **CombinedTemplate**. |
| content | Card content information. | O | TextContentInfo | / |
| style | Primary text style. | O | TextStyleInfo | Contains a maximum of 64 bytes. |
