---
title: "Text Clock"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/textclock-0000001929656652
fileName: textclock-0000001929656652
lang: en
section: "Design > App design > Components > Display Components"
updated: "2025-10-31 08:48:37"
---
# Text Clock

The current date or time is displayed in text, supporting the 12-hour or 24-hour format. For details about the APIs for development, see [TextClock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textclock).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164836.53496242031011480565096381066433:50001231000000:2800:272757A7E6DB5452C8C7EFB13BBD148F7F8A5F0B231334805FCE4E883212885D.jpg)

#### How to Use

Display the current date or time in strings in real time.

**Default Styles**

The date (year, month, day, day of the week) and time (hour, minute, and second) can be combined in multiple sub-styles.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164836.68582980860202884346107198644562:50001231000000:2800:361D5F438BA7778F0EF2CACAFAEE622638E3CC832BEFC24DC1AF112914280AEC.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164836.71676522647050982393606845803663:50001231000000:2800:ADA50E09FDCE772F020E6686F1A83FE7D4036E213119145FF9F20D1EA502CB26.png) |
| **24-hour format** | **12-hour format** |

**Date Formats**

By default, the following sub-formats of date are provided.

|  |  |  |
| --- | --- | --- |
| **Default Style** | **Format** | **Example** |
| Style 1 | EEEE, M, d, yyyy | Saturday, February 4, 2023 |
| Style 2 | M d, yyyy | February 4, 2023 |
| Style 3 | M, d, EEEE | February 4, Saturday |
| Style 4 | M, d | February 4 |

The year, month, and day of the week can be an abbreviation or a full name. The full name for a day of the week (for example, Saturday) is used by default. The abbreviation for a day of the week (for example, Sat.) is used only when the display space is insufficient.

|  |  |  |
| --- | --- | --- |
|  | **Format** | **Example** |
| Year | yyyy | 2023 |
|  | yy (last two digits of the year) | 23 |
| Month | MM (full name) | February |
|  | M (abbreviation) | Feb |
| Day | dd (full date) | 04 |
|  | d | 4 |
| Day of the week | EEEE (full name) | Saturday |
|  | E, EE, EEE (abbreviation) | Sat. |

**Customized Date Formats**

In addition to the default styles, you can customize the display format. The year, month, and day, and day of the week can be split into sub-elements and arranged freely. (The following table shows only examples, which are not provided as default styles.)

|  |  |  |
| --- | --- | --- |
| **Customized Style** | **Format** | **Example** |
| Style 1 | MM/dd/yyyy | 02/04/2023 |
| Style 2 | EEEE, MM, dd | Saturday, Feb 4 |

The available date separator formats are listed in the table below.

You can also customize the separator style. For example, you can use a comma (,) as the separator to achieve a 2023, 2, 4 display style.

|  |  |  |
| --- | --- | --- |
| **Separator** | **Format** | **Example** |
| Month day, year | M d, yyyy | February 4, 2023 |
| / | yyyy/M/d | 2023/2/4 |
| - | yyyy-M-d | 2023-2-4 |
| . | yyyy.M.d | 2023.2.4 |

**Time Formats**

The time can be displayed in 24-hour or 12-hour format. By default, the following sub-styles are provided.

Format properties are described as follows:

- H: hour (0–23), h: hour (1–12)
- m: minute
- s: second
- SSS: ms
- a: morning/afternoon (valid only in the 12-hour clock system)

|  |  |  |  |
| --- | --- | --- | --- |
| **Default Style** | **Clock System** | **Format** | **Example** |
| Style 1 | 24-hour | HH:mm:ss | 17:00:04 |
|  | 12-hour | hh:mm:ss aa | 5:00:04 AM |
|  |  | hh:mm:ss | 5:00:04 |
| Style 2 | 24-hour | HH:mm | 17:00 |
|  | 12-hour | hh:mm aa | 5:00 AM |
|  |  | hh:mm | 5:00 |
| Style 3 | / | mm:ss | 00:04 |
| Style 4 | / | mm:ss.SS | 00:04.91 |
| Style 5 | / | mm:ss.SSS | 00:04.536 |

**Customized Time Formats**

In addition to the default styles, you can also customize the time format. That is, hour, minute, second, and millisecond can be split into sub-elements, whose sequence can be adjusted to set the display format.

|  |  |  |
| --- | --- | --- |
| **Customized Style** | **Format** | **Example** |
| Time followed by the AM or PM designation | hh:mm:ss aa | 5:00:04 AM |
| Only the number of hours | HH | 17 |

**Attributes**

- Configurable clock system (12-hour or 24-hour)
- Configurable time zone
- Configurable text size, font weight, color, and style (inherited from text)
- Configurable background color of the text clock

|  |  |  |
| --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164836.88724174565967693125680088376721:50001231000000:2800:73D29119C4C91D0DC92C4725FF17EE6CBA5EBE81B57AB78770D052C0937C6253.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164837.32951161584632140173482380277750:50001231000000:2800:4B7E115AD36CFC345CA4A28A96E9FB383F38A6F4F176B88B44E61C5D7E3B8F82.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164837.17672494886205810786942862163821:50001231000000:2800:3893FEC1411872566E979ED824633B454AEA0450F27ADD72AB5002FDA5D2E497.png) |
| **Light mode** | **Dark mode** | **Immersive mode** |

#### Development Documents

[TextClock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textclock)
