---
title: "Exchange Rate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/exchange-rate-0000001265677980
fileName: exchange-rate-0000001265677980
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Exchange Rate

This API is used to obtain exchange rate information after HUAWEI Ability Gallery receives an exchange rate query request.

**rate-exchange**

**Common API Definition**

For details, please refer to the definition in "[Fulfillment API](https://developer.huawei.com/consumer/en/doc/distribution/service/fulfillment-api-0000001225764764#section814016256120)" under HUAWEI Ability Gallery on HUAWEI Developer.

The following defines exchange rate query in the API. The request parameter definition is transferred through **inquire.intent.slots**.

The response parameter definition is returned through **reply.commands.body.templateContent**. The following focuses on the definition of the request and response.

Method: POSTURL: /rate/exchange

**Request**

Exchange rate query request:

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| fromCurrency | Original currency, for example, CNY. | Yes | string | Maximum length: 32 characters |
| number | Number. The default value is **1**. | No | string | Maximum length: 32 characters |
| toCurrency | Target currency, for example, US$. | No | string | Maximum length: 32 characters |

**Response**

Result returned after the exchange rate conversion. The parameters **fromCurrency** and **toCurrency** must be returned based on the language code specified by **locale** in the request. Language codes that need to be supported are as follows: es_ES, es_US, en_US, en_GB, tr_TR, ar_EG, fr_FR, de_DE, it_IT, hi_IN, fi_FI, sv_SE, da_DK, nb_NO, pl_PL, ja_JP, th_TH, ml_IN, ru_RU, and zh_CN. A response example is as follows:

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Exchange rate conversion. | Yes | [ExchangeRateItem](#EN-US_TOPIC_0000001265677980__p980324610273)[] | Maximum number of items: 16 |
| categoryId | Category ID. Each category ID matches one category name. | No | string | Maximum length: 32 characters |
| categoryName | Category name, which identifies the category of the result. Examples: **FAQs, Animals, Pets, Buildings, Store signs, Art, Food, Cars, Flowers, Books, Landmarks, Famous paintings, Administrative divisions,** and**Stocks** | Yes | string | Maximum length: 32 characters |
| shortAnswer | Announcement. | No | string | Maximum length: 512 characters |

**Structure**

**ExchangeRateItem**

Exchange rate conversion.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| answer | Exchange rate, which is accurate to six decimal places. | No | string | Maximum length: 32 characters |
| fromCurrency | Original currency, for example, CNY. | No | string | Maximum length: 32 characters |
| number | Number. The default value is **1**. | No | string | Maximum length: 32 characters |
| toCurrency | Target currency, for example, US$. | No | string | Maximum length: 32 characters |
| extendObject | More detailed data in the search result, such as video, audio, and image information. | No | object | / |
| updateTime | UTC time when the exchange rate is updated. | No | string | Maximum length: 32 characters |

**Example**

**Request**

```
{
  "version": "1.0",
  "session": {
    "isNew": "true",
    "sessionId": "123456"
  },
  "endpoint": {
    "auth": {
      "apiAccessToken": "",
      "application": {
        "appId": "da8afea3619a411fb59bf5f673b7ff1e"
      }
    },
    "device": {
      "deviceId": "2906",
      "supportedInterfaces": {}
    },
    "audioPlayer": {
      "token": "",
      "posInMilliSeconds": "",
      "playStatus": ""
    },
    "locale": "en_GB"
  },
  "header": {
    "type": "IntentRequest",
    "prodPkgName": "com.huawei.intelligent",
    "timestamp": "15869741258"
  },
  "inquire": {
    "inquireId": "efd1f6ca-8fdf-11e8-9eb6-529269fb1459",
    "intent": {
      "name": "queryRateExchange",
      "apiKey": "rate-exchange",
      "slots": {
        "fromCurrency": {
          "name": "fromCurrency",
          "values": [
            {
              "real": "Dollar"
            }
          ]
        },
        "number": {
          "name": "number",
          "values": [
            {
              "real": "1"
            }
          ]
        },
        "toCurrency": {
          "name": "toCurrency",
          "values": [
            {
              "real": "RMB"
            }
          ]
        }
      }
    },
    "utterance": {
      "original": ""
    }
  }
}
```

**Response**

```
{
  "version": "1.0",
  "reply": {
    "displayText": "displayText",
    "commands": [
      {
        "head": {
          "namespace": "Render",
          "name": "DisplayTemplate"
        },
        "body": {
          "templateType": "travel-scenicInfo",
          "templateContent": {
            "items": {
              "items": [
                {
                  "answer": "6.932601",
                  "fromCurrency": "Dollar",
                  "number": "1",
                  "toCurrency": "RMB",
                  "extendObject": {},
                  "updateTime": "1583408377"
                }
              ],
              "categoryId": "string",
              "categoryName": "string",
              "shortAnswer": "The exchange rate between us dollar and RMB is 6.932601"
            }
          }
        }
      }
    ]
  },
  "isEndSession": true,
  "errorCode": "0",
  "errorMessage": "OK"
}
```
