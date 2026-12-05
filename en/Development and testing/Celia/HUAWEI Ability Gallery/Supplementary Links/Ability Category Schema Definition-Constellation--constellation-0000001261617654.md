---
title: "Ability Category Schema Definition-Constellation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/constellation-0000001261617654
fileName: constellation-0000001261617654
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Constellation

#### **1. Constellation**

**Constellation**

#### **1.1 sign-fortuneInfo**

Request

Horoscope check request.

A request example is as follows:

```
{
  "slots": {
    "beginDate": {
      "name": "beginDate",
      "slotType": "string",
      "values": [{
        "real":"2019-01-07"
        }
      ]
    },
    "endDate": {
      "name": "endDate",
      "slotType": "string",
      "values": [{
        "real":"2019-01-08"
        }
      ]
    },
    "signName": {
      "name": "signName",
      "slotType": "string",
      "values": [{
        "real":"Aries"
        }
      ]
    },
    "type": {
      "name": "type",
      "slotType": "string",
      "values": [{
        "real": "[\"today\",\"week\"]"
        }
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| beginDate | Start time. | No | DateFormatString | / |
| endDate | End time. The interval between the start time and end time cannot exceed 100 days. | No | DateFormatString | / |
| signName | Constellation name. | No | SignType | / |
| type | Horoscope type. You can look up multiple horoscopes. | No | SignInfoLuckyRatingType[] | Maximum number of items: 5 |

Response

Horoscope check response.

A response example is as follows:

```
{
  "signInfo": [
    {
      "date": "2018-10-18",
      "signURL": "https://aaa.bbbc.ccc",
      "signName": "Aries",
      "today": {
        "datetime": "2018-10-18",
        "summaryStar": 5,
        "summaryDes": "Comprehensive fortune",
        "workStar": 4,
        "workDes": "Flourishing career",
        "healthStar": 4,
        "healthDes": "Good health",
        "loveStar": 3.5,
        "loveDes": "Luck in romance",
        "moneyStar": 5,
        "moneyDes": "Greate fortune making",
        "luckyNumber": 6,
        "matchSign": "Virgo",
        "luckyColor": "Green"
      },
      "week": {
        "datetime": "2018-10-15–2018-10-21",
        "summaryStar": 5,
        "summaryDes": "Comprehensive fortune of this week",
        "workStar": 5,
        "workDes": "Flourishing career of this week",
        "healthStar": 5,
        "healthDes": "Good health of this week",
        "loveStar": 5,
        "loveDes": "Luck in romance of this week",
        "moneyStar": 5,
        "moneyDes": "Great fortune making of this week",
        "luckyNumber": 6,
        "matchSign": "Virgo",
        "luckyColor": "Green"
      },
      "month": {
        "datetime": "2018-10-15–2018-10-21",
        "summaryStar": 5,
        "summaryDes": "Comprehensive fortune of this month",
        "workStar": 5,
        "workDes": "Flourishing career of this month",
        "healthStar": 5,
        "healthDes": "Good health of this month",
        "loveStar": 5,
        "loveDes": "Luck in romance of this month",
        "moneyStar": 5,
        "moneyDes": "Great fortune making of this month",
        "luckyNumber": 6,
        "matchSign": "Virgo",
        "luckyColor": "Green"
      }
    },
    {
      "date": "2018-10-19",
      "signURL": "https://aaa.bbbc.ccc",
      "today": {
        "datetime": "2018-10-19",
        "summaryStar": 5,
        "summaryDes": "Comprehensive fortune",
        "workStar": 5,
        "workDes": "Flourishing career",
        "healthStar": 5,
        "healthDes": "Good heath",
        "loveStar": 5,
        "loveDes": "Luck in romance",
        "moneyStar": 5,
        "moneyDes": "Greate fortune making",
        "luckyNumber": 6,
        "matchSign": "Virgo",
        "luckyColor": "Green"
      },
      "week": {
        "datetime": "2018-10-15–2018-10-21",
        "summaryStar": 5,
        "summaryDes": "Comprehensive fortune of this week",
        "workStar": 5,
        "workDes": "Flourishing career of this week",
        "healthStar": 5,
        "healthDes": "Good health of this week",
        "loveStar": 5,
        "loveDes": "Luck in romance of this week",
        "moneyStar": 5,
        "moneyDes": "Great fortune making of this week",
        "luckyNumber": 6,
        "matchSign": "Virgo",
        "luckyColor": "Green"
      },
      "month": {
        "datetime": "2018-10-15–2018-10-21",
        "summaryStar": 5,
        "summaryDes": "Comprehensive fortune of this month",
        "workStar": 5,
        "workDes": "Flourishing career of this month",
        "healthStar": 5,
        "healthDes": "Good health of this month",
        "loveStar": 5,
        "loveDes": "Luck in romance of this month",
        "moneyStar": 5,
        "moneyDes": "Great fortune making of this month",
        "luckyNumber": 6,
        "matchSign": "Virgo",
        "luckyColor": "Green"
      }
    }
  ]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| signInfo | Horoscope information list. | Yes | SignFortureInfoItem[] | Maximum number of items: 128 |

#### **1.2 Structure**

**SignType**

Constellation type.

| Type | Value Range |
| --- | --- |
| string | Enumerated values: Aries, Gemini, Leo, Libra, Sagittarius, Aquarius, Taurus, Cancer, Virgo, Scorpio, Capricorn, and Pisces |

**SignInfoLuckyRatingType**

The options are today (horoscope for today), tomorrow (horoscope for tomorrow), week (horoscope for this week), month (horoscope for this month), and year (horoscope for this year).

**SignFortureInfoItem**

Horoscope information for a specific day.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| date | Date | Yes | DateFormatString | / |
| signURL | Constellation icon. | Yes | string | Maximum length: 256 characters |
| today | Horoscope for today. | Yes | SignLuckyRate | / |
| tomorrow | Horoscope for tomorrow. | Yes | SignLuckyRate | / |
| week | Horoscope for this week. | Yes | SignLuckyRate | / |
| month | Horoscope for this month. | Yes | SignLuckyRate | / |
| year | Horoscope for this year. | Yes | SignLuckyRate | / |

**SignLuckyRate**

Horoscope information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| datetime | Horoscope time. This parameter can be set to a day in *yyyy*-*mm*-*dd* format, for example, 2018-10-21. It can be set to a time period in *yyyy*-*mm*-*dd*–*yyyy*-*mm*-*dd* format, for example, 2018-10-15–2018-10-21. | Yes | string | Maximum length: 32 characters |
| summaryStar | Overall index, for example, 5. The highest score is 5. | Yes | number | Minimum value: 0. Maximum value: 5 |
| summaryDes | Overall horoscope. | Yes | string | Maximum length: 512 characters |
| workStar | Career index, for example, 4. The highest score is 5. | Yes | number | Minimum value: 0. Maximum value: 5 |
| workDes | Career horoscope. | Yes | string | Maximum length: 256 characters |
| healthStar | Health index, for example, 5. The highest score is 5. | Yes | number | Minimum value: 0. Maximum value: 5 |
| healthDes | Health horoscope. | Yes | string | Maximum length: 256 characters |
| loveStar | Romance index, for example, 3. The highest score is 5. | Yes | number | Minimum value: 0. Maximum value: 5 |
| loveDes | Romance horoscope. | Yes | string | Maximum length: 256 characters |
| moneyStar | Wealth index, for example, 5. The highest score is 5. | Yes | number | Minimum value: 0. Maximum value: 5 |
| moneyDes | Wealth horoscope. | Yes | string | Maximum length: 256 characters |
| luckyNumber | Lucky number, for example, 4. | Yes | int | Minimum value: 0. Maximum value: 9 |
| matchSign | Constellation for speed dating, for example, Virgo. | Yes | string | Maximum length: 32 characters |
| luckyColor | Lucky color, for example, Blue. | Yes | string | Maximum length: 16 characters |
