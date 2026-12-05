---
title: "Ability Category Schema Definition-Translation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/translation-0000001311851877
fileName: translation-0000001311851877
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Translation

#### **Translation**

**translation-translationInfo**

**Request**

Translation request. In the request body, **Utterance** must contain the original user statements.

A request example is as follows:

```
{
  "slots": {
    "content": {
      "name": "content",
      "slotType": "string",
      "values": [
        {"real":"苹果"}
      ]
    },
    "source": {
      "name": "source",
      "slotType": "string",
      "values": [
        {"real":"zh-CN"}
      ]
    },
    "target": {
      "name": "target",
      "slotType": "string",
      "values": [
        {"real":"en-US"}
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| content | Content to be translated. | Yes | string | Maximum length: 512 characters |
| source | Language of the content to be translated, for example, **zh-CN**. | Yes | string | Maximum length: 16 characters |
| target | Target language, for example, **en-US**. | Yes | string | Maximum length: 16 characters |

**Response**

Translation response. A response example is as follows:

```
{
  "items":[
    {
      "original": "苹果",
      "oriLangCountry": "zh-CN",
      "translated": "apple",
      "transLangCountry": "en-US",
      "shortAnswer": "Apple",
      "link": {
        "webURL": "",
        "deepLink": {
          "url": "url",
          "appName": "appName",
          "appPackage": "appPackage",
          "minVersion": "",
          "minAndroidAPILevel": ""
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
| items | / | Yes | TranslationInfoItem[] | Maximum number of items: 16 |

**Structure**

**TranslationInfoItem**

Translation result.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| original | Content to be translated. | Yes | string | Maximum length: 512 characters |
| oriLangCountry | Language of the content to be translated, for example, **zh-CN**. | Yes | string | Maximum length: 32 characters |
| translated | Translation result. | Yes | string | Maximum length: 512 characters |
| transLangCountry | Language of the translation result, for example, **en-US**. | Yes | string | Maximum length: 32 characters |
| link | Card redirection URL, that is, page (provided by the developer) redirection URL. | No | Interaction | / |
| shortAnswer | Announcement. | No | string | Maximum length: 512 characters |

**Dream Interpretation**

**dreamInterpretation-dreamInterpretationInfo**

**Request**

Dream interpretation request. A request example is as follows:

```
{
  "slots": {
    "keyword": {
      "name": "keyword",
      "slotType": "string",
      "values": [
        {"real":"Dreaming of taking the train"}
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| keyword | Search keyword. | Yes | string | Maximum length: 256 characters |

**Response**

Dream interpretation response. A response example is as follows:

```
{
  "items":[
    {
      "content": "You are living a life of happiness with nothing to worry about.",
      "name": "Travel by train",
      "link": {
        "webURL": "",
        "deepLink": {
          "url": "url",
          "appName": "appName",
          "appPackage": "appPackage",
          "minVersion": "",
          "minAndroidAPILevel": ""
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
| items | / | Yes | DreamInterpretationInfoItem[] | Maximum number of items: 16 |

**Structure**

**DreamInterpretationInfoItem**

Dream interpretation result details.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| name | Dreamland. | Yes | string | Maximum length: 64 characters |
| content | Dream interpretation content (each paragraph is enclosed by <p></p>). | Yes | string | Maximum length: 512 characters |
| link | Card redirection URL, that is, page (provided by the developer) redirection URL. | No | Interaction | / |
