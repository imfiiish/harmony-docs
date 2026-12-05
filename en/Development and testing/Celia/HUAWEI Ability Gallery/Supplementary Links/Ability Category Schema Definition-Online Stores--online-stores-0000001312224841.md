---
title: "Ability Category Schema Definition-Online Stores"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/online-stores-0000001312224841
fileName: online-stores-0000001312224841
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Online Stores

#### **Online Stores**

**shopping-scanImage**

Application scope: HiSearch, HiVoice, and HiVision

**Request**

Item query request (by image scanning).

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
| image | Base64 string of the image scanned by a user. | No | string | / |
| pagination | Pagination structure in the request body which contains pagination query criteria. | No | PaginationReq | / |

**Response**

Item query (by image scanning) response.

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
| pagination | Pagination structure in the response body where the parameter**next** is carried. | No | PaginationRsp | / |
| items | / | No | ShoppingInfoItem[] | / |

**shopping-scanCode**

**GUI**

Refer to the API key shopping-scanImage.

**Request**

Item query request (by bar code scanning).

A request example is as follows:

```
{
  "slots": {
    "barCode": {
      "name": "barCode",
      "slotType": "string",
      "values": [
        {"real":"9421903455161"}
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| barCode | Bar code string scanned by a user. | No | string | / |
| pagination | Pagination structure in the request body which contains pagination query criteria. | No | PaginationReq | / |

**Response**

Item query (by bar code scanning) response.

A response example is as follows:

```
 {
  "pagination": {
  "limit": 0,
  "start": "string"
  },
  "shoppingInfo": [
    {
      "name": "Dracaena sanderiana",
      "mainImage": 7.89,
      "minPrice": 7.89,
      "maxPrice": 28.89,
      "priceUnix": "CNY",
      "storeId":"66666",
      "storeName":"JD",
      "detailUrl":"",
      "similarity":0.89,
      "box":"233,205,826,725"
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| pagination | Pagination structure in the response body where the parameter next is carried. | No | PaginationRsp | / |
| items | / | No | ShoppingInfoItem[] | / |

**Structure**

**ShoppingInfoItem**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| name | Product name. | No | string | Maximum length: 128 characters |
| minPrice | Lowest price. | No | number | / |
| maxPrice | Highest price. | No | number | / |
| priceUnix | Price unit, for example, **CNY**. | No | string | Maximum length: 32 characters |
| storeId | Store ID. | No | string | Maximum length: 32 characters |
| storeName | Store name. | No | string | Maximum length: 64 characters |
| similarity | Similarity. | No | number | / |
| box | Image recognition range, in *XXX*,*XXX*,*XXX*,*XXX* (respectively corresponding to the left, top, right, and bottom coordinates) format. This parameter is only valid for item purchase by image scanning. | No | string | Maximum length: 64 characters |
| selfSupport | Indicates whether an item is a self-operated one. The options are **0** (no) and**1** (yes). | No | string | Maximum length: 2 characters |
| detailUrl | / | No | Interaction | / |
| mainImage | / | No | ImageInfo | / |
