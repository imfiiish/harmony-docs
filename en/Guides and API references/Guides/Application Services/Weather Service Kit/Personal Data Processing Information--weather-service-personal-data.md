---
title: "Personal Data Processing Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/weather-service-personal-data
fileName: weather-service-personal-data
lang: en
section: "Guides and API references > Guides > Application Services > Weather Service Kit"
updated: "2026-12-02 11:48:20"
---
# Personal Data Processing Information

Weather Service Kit queries the weather forecast data of the specified location based on the location information provided by the caller. It does not proactively collect the location information of users.

Approximate location information (two decimal places) is supported globally, and precise location information (five decimal places) is supported only in the Chinese mainland.

#### List of Personal Data Processed by Huawei

Last modified: January 30, 2026

| Personal Data | Purpose of Use | Retention Period |
| --- | --- | --- |
| Longitude and latitude (two or five decimal places) | Query weather data based on the longitude and latitude. | Not stored. |

#### Guidance for You to Help End Users Control Personal Data

- How to clear end users' personal data
  The latitude and longitude data is pseudonymized and not associated with information that can be used to identify users, such as user IDs and device IDs. The cloud server does not store the data.
