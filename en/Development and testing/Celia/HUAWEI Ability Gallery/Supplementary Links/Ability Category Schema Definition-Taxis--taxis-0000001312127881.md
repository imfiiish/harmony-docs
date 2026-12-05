---
title: "Ability Category Schema Definition-Taxis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/taxis-0000001312127881
fileName: taxis-0000001312127881
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Taxis

#### **Taxis**

**taxi-addressList**

Application scope: HiVoice and HiSearch

**Request**

Address list query request.

A request example is as follows:

```
{
  "slots": {
    "place": {
      "name": "place",
      "slotType": "string",
      "values": [
        {
          "real": "Nanjing South Railway Station"
        }
      ]
    },
    "deviceLocation": {
      "name": "deviceLocation",
      "slotType": "string",
      "values": [
        {
          "real": "{\"locationSystem\":\"BD09LL\",\"latitude\":\"118.785645\",\"longitude\":\"32.039635\"}"
        }
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| city | City, for example, **Beijing**. If both **city** and **deviceLocation** are set, **city** is preferentially used to obtain the address list. | No | string | Maximum length: 64 characters |
| place | Place name, for example, **Nanjing South Railway Station**. | Yes | string | Maximum length: 64 characters |
| deviceLocation | Longitude and latitude of a device, which is used to help identify the place name. | Yes | Location | / |

**Response**

Response to the address list query.

A response example is as follows:

```
{
  "items": [
    {
      "displayName": "Zhenghong Street, Xinjiekou",
      "distance": 7.89,
      "poiLocation": {
        "locationSystem": "BD09LL",
        "latitude": "118.785645",
        "longitude": "32.039635",
        "poiId": "2345"
      },
      "address": "Zhenghong Street, Xinjiekou, Qinhuai District"
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | / | Yes | TaxiAddressInfoItem[] | Maximum number of items: 15 |

**taxi-prepareInfo**

Application scope: HiVoice, HiSearch, and HUAWEI Assistant

**Request**

Preparation information query request for taxi booking.

A request example is as follows:

```
{
  "slots": {
    "srcLocation": {
      "name": "srcLocation",
      "slotType": "string",
      "values": [
        {
          "real": "{\"locationSystem\":\"BD09LL\",\"latitude\":\"118.785645\",\"longitude\":\"32.039635\",\"poiId\":\"2345\"}"
        }
      ]
    },
    "srcAddrDisplayName": {
      "name": "srcAddrDisplayName",
      "slotType": "string",
      "values": [
        {
          "real": "Nanjing South Railway Station"
        }
      ]
    },
    "dstLocation": {
      "name": "srcLocation",
      "slotType": "string",
      "values": [
        {
          "real": "{\"locationSystem\":\"BD09LL\",\"latitude\":\"120.785645\",\"longitude\":\"33.039635\",\"poiId\":\"2346\"}"
        }
      ]
    },
    "dstAddrDisplayName": {
      "name": "dstAddrDisplayName",
      "slotType": "string",
      "values": [
        {
          "real": "Pedestrian street, Xinjiekou"
        }
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| srcLocation | Departure place location. | Yes | Location | / |
| srcAddrDisplayName | Departure place name. | Yes | string | Maximum length: 64 characters |
| dstLocation | Destination place location. | Yes | Location | / |
| dstAddrDisplayName | Destination place name. | Yes | string | Maximum length: 64 characters |
| productType | Product type (such as premier cars, express, and taxi). | No | string | Maximum length: 64 characters |
| rideType | Ride type, such as by express, premium car, taxi, comfort car, business car, and luxury car (in the descending order of priorities). If this parameter is left empty, a ride type is selected by priority. | No | string | Maximum length: 64 characters |
| departureTime | Departure time. (The estimated price varies according to the departure time. By default, the current time is used.) | No | DateTimeFormatString | / |

**Response**

Response to the preparation information query for taxi booking.

A response example is as follows:

```
{
    "carImageUrl": { 
       "small": {
           "url": "https://example.com/car_comfort_small@1x.png",
           "widthPixels": 72,
           "heightPixels": 72
       },
       "medium": {
           "url": "https://example.com/car_comfort_small@2x.png",
           "widthPixels": 172,
           "heightPixels": 172
       },
       "large": {
           "url": "https://example.com/car_comfort_small@3x.png",
           "widthPixels": 280,
           "heightPixels": 280
       }
    },   
    "productType": "Express",
    "rideTypeDisplayNameCn": "Comfortable car",
    "currencyCode": "CNY",
    "estimatePrice": 12.01,
    "time": 15,
    "distance": 8.02,
    "srcAddrDisplayName": "Nanjing South Railway Station",
    "dstAddrDisplayName": "Pedestrian street, Xinjiekou",
    "buttonLinkArray": [
        {
            "buttonImageURL": "",
            "buttonText": "Taxi hailing",
            "webURL": "",
            "deepLink": {
                "url": "OneTravel://flash/action?param1=xxx¶m2=yyy",
                "appName": "DiDi",
                "appPackage": "com.didi.chuxing",
                "minVersion": "",
                "minAndroidAPILevel": "23"
            },
            "quickApp": {
                "url": "hap://app/com.example/home?biz=flash&action=call&slat=32.03766&slng=118.78706&tlng=118.7909&tlat=32.024117",
                "minPlatformVersion": "",
                "minVersion": ""
            }
        }
    ],
    "dynamic": 1.5
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| carImageUrl | Car image URL. | Yes | ImageInfo | / |
| productType | Product type (such as premier cars, express, and taxi). | No | string | Maximum length: 32 characters |
| rideTypeDisplayNameCn | Ride type (such as by comfortable car, business car, luxury car, express, premium car, and taxi). | Yes | string | Maximum length: 32 characters |
| currencyCode | Currency, for example, **CNY**. | Yes | string | Maximum length: 32 characters |
| estimatePrice | Estimated price in yuan (accurate to two decimal places). If the ride type is by taxi, no estimated price is provided and this parameter is left empty. | No | number | / |
| time | Estimated travel time in minutes. If the ride type is by taxi, no estimated price is provided and this parameter is left empty. | No | long | / |
| distance | Estimated distance in kilometers (accurate to two decimal places). If the ride type is by taxi, no estimated distance is provided and this parameter is left empty. | No | number | / |
| srcAddrDisplayName | Departure place name. | Yes | string | Maximum length: 32 characters |
| dstAddrDisplayName | Destination place name. | Yes | string | Maximum length: 32 characters |
| buttonLinkArray | Information related to the link to the estimated price and distance page. | Yes | ButtonInteraction[] | Maximum number of items: 16 |
| dynamic | Dynamic adjustment multiple. | No | number | / |

**Structure**

**TaxiAddressInfoItem**

Taxi hailing address information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| displayName | Brief address name, for example, **Wudaokou Shopping Mall**. | Yes | string | Maximum length: 32 characters |
| distance | Linear distance between the destination and locating addresses in kilometers. The value is accurate to two decimal places, for example, **5.60**. | No | number | / |
| poiLocation | Location of the taxi hailing address. | Yes | Location | / |
| address | Detailed address, for example, **Floor 4, Tongfu Building, No. 501, South Zhongshan Road, Qinhuai District**. | Yes | string | Maximum length: 256 characters |
