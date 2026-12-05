---
title: "Ability Category Schema Definition-Calendar"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/calendar-0000001263768920
fileName: calendar-0000001263768920
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Calendar

#### **Calendar**

**holiday-holidayInfo**

**Request**

Holiday check request.

A request example is as follows:

```
{
  "slots": {
    "holidayName": {
      "name": "holidayName",
      "slotType": "string",
      "values": [
        {"real":"National Day"}
      ]
    },
    "datetime": {
      "name": "datetime",
      "slotType": "string",
      "values": [
        {"real":"May 20"}
      ]
    },
    "next": {
      "name": "next",
      "slotType": "string",
      "values": [
        {"real":"Next time"}
      ]
    },
    "category": {
      "name": "category",
      "slotType": "string",
      "values": [
        {"real":"Public holiday"}
      ]
    }
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| holidayName | Holiday name. (You need to set at least one parameter in this table.) | No | string | Maximum length: 32 characters |
| datetime | Holiday date, for example, **May 1** or **May 1, 2019**. (You need to set at least one parameter in this table.) | No | string | Maximum length: 32 characters |
| next | Next time. (You need to set at least one parameter in this table.) | No | string | Enumerated values: **Recent** and **Next time** |
| category | Holiday type, for example, **Public holiday** or **Festival**. (You need to set at least one parameter in this table.) | No | string | Maximum length: 32 characters |

**Response**

Holiday check response. A response example is as follows:

```
{
  "items": [{
    "id": "123",
    "name": "National Day",
    "duration": "7",
    "holidayEndDate": "2019-10-07",
    "holidayStartDate": "2019-10-01",
    "workDay": "The holiday lasts from October 1 to October 7 (seven days). Go to work on September 29 (Sunday) and October 12 (Saturday).",
    "workDayDetails": ["2019-09-29", "2019-10-12"],
    "vocationDayDetails": ["2019-10-01", "2019-10-02", "2019-10-03", "2019-10-04", "2019-10-05", "2019-10-06", "2019-10-07"],
    "date": "2019-10-01",
    "year": "2019",
    "category": "Legal holiday",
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
    }
  }]
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | Holiday. | Yes | HolidayInfoItem[] | Maximum number of items: 32 |

**datetime-datetimeInfo**

**Request**

Current time obtaining request.

Currently, this request does not have any parameters.

**Response**

Current time obtaining request. A response example is as follows:

```
{
  "datetime": "20190125122530000",
  "city": "Nanjing",
  "dateOfWeek": "SUN",
  "timezone": "+0800"
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| datetime | Current time. | Yes | DateTimeFormatString | / |
| city | City where a user is located. | No | string | Maximum length: 20 characters |
| dateOfWeek | Day in a week. | No | string | Enumerated values: **SUN, MON, TUE, WED, THU, FRI,**and **SAT** |
| timezone | Current time zone. | No | string | / |

**Structure**

**HolidayInfoItem**

Holiday entry.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| name | Holiday name. | Yes | string | Maximum length: 32 characters |
| duration | Holiday duration. | Yes | string | Maximum length: 32 characters |
| holidayStartDate | Holiday start date. | Yes | DateFormatString | / |
| holidayEndDate | Holiday end date. | Yes | DateFormatString | / |
| workDay | Working day arrangement, for example, **The holiday lasts from May 1 to May 3 (three days). Go to work on April 29 (Saturday) and April 30 (Sunday)**. | Yes | string | Maximum length: 256 characters |
| workDayDetails | Working days around the holiday, for example, **["2019-09-29", "2019-10-12"]**. | Yes | DateFormatString[] | Maximum number of items: 20 |
| vocationDayDetails | List of days off during the holiday, for example, **["2019-10-01", "2019-10-02", "2019-10-03", "2019-10-04", "2019-10-05", "2019-10-06", "2019-10-07"]**. | Yes | DateFormatString[] | Maximum number of items: 20 |
| source | Source in text description for brand exposure. | No | string | Maximum length: 32 characters |
| date | Holiday date. | Yes | string | Maximum length: 32 characters |
| year | Year. | Yes | string | Maximum length: 32 characters |
| category | Holiday category. | Yes | string | Maximum length: 32 characters |
| link | Card redirection URL, that is, page (provided by the developer) redirection URL. | No | Interaction | / |
