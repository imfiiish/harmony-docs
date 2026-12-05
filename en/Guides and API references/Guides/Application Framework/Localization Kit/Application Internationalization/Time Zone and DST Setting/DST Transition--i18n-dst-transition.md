---
title: "DST Transition"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/i18n-dst-transition
fileName: i18n-dst-transition
lang: en
section: "Guides and API references > Guides > Application Framework > Localization Kit > Application Internationalization > Time Zone and DST Setting"
updated: "2026-12-02 11:50:36"
---
# DST Transition

#### Use Cases

DST is a local time system that sees manual adjustment to the time with the aim of saving energy in certain countries/regions. When DST is enabled, the time is usually advanced by a certain period compared to the standard time.

#### How It Works

When the system time reaches the DST transition point, DST transition is automatically implemented based on the DST transition rules configured in the system. If an application uses a standard TS API, for example, Date(), to obtain and display the time, it also displays the DST time when the DST transition time is reached.

#### DST Transition Calculation

1. Import the required module.
  ```
  import { i18n } from '@kit.LocalizationKit';
  ```
2. Application scenario.

- Calculate the number of hours in a day: The number of hours in a full day may change on the day when daylight saving time shifts, and is not always 24 hours. For example, in most countries, the day when daylight saving time starts has 23 hours, and the day when daylight saving time ends has 25 hours. Calculate the number of hours between wall-clock times before and after a daylight saving time shift. The sample code is as follows:
  ```
  let calendar: i18n.Calendar = i18n.getCalendar('zh-Hans');
  calendar.setTimeZone('Europe/London');
  calendar.set (2021, 2, 27, 16, 0, 0); // Time before the DST starts
  let startTime = calendar.getTimeInMillis();
  calendar.set (2021, 2, 28, 16, 0, 0); // Time in the DST period
  let finishTime = calendar.getTimeInMillis();
  let hours = (finishTime - startTime) / (3600 * 1000); // hours = 23
  ```

#### Storing and Displaying Time Data

Store and display time data according to the local DST timing rules. The time gap and repetition caused by DST transition need to be processed.

The transition into DST will cause a period of time gap, for example, transition from 1:59:59 to 3:00:00. The transition out of DST will cause a period of time overlap, for example, rollback from 3:59:59 to 3:00:00.

It is recommended that the DST flag be added to the local time when DST is active.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/7ppfnKxGRemCiAgq-KnwLQ/en-us_image_0000002828549631.png?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B68A0346256DA65B25F2979F526D84AD16F2E485B6200E32EB5894CDBD05E06)

#### Storing and Transmitting Time Data

You are advised to use the standard time (UTC or GMT) of time zone 0 for time data storage and transmission. This helps prevent data loss or errors caused by DST transition.
