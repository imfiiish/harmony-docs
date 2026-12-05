---
title: "Ability Category Schema Definition-Train Tickets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/train-tickets-0000001313665497
fileName: train-tickets-0000001313665497
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Ability Category Schema Definition-Train Tickets

#### **Train Tickets**

**railway-ticketInfo**

**Request**

Train ticket details query request.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| departDate | Departure date, in *yyyy*-*MM*-*dd* format. | No | string | / |
| trainNo | Train number. | No | string | / |
| departStation | Departure station, for example, **Beijing West Railway Station**. | No | string | / |

**Response**

Train ticket details.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| items | / | No | TicketInfoItem[] | / |

**Structure**

**TicketInfoItem**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| trainNo | Train number. | No | string | Maximum length: 32 characters |
| departDate | Departure date. | No | string | Maximum length: 32 characters |
| departCode | Three-letter designator of the departure station. | No | string | Maximum length: 8 characters |
| arriveCode | Three-letter designator of the arrival station. | No | string | Maximum length: 8 characters |
| departName | Departure station name. | No | string | Maximum length: 64 characters |
| arriveName | Arrival station name. | No | string | Maximum length: 64 characters |
| departCity | Departure city. | No | string | Maximum length: 64 characters |
| arriveCity | Arrival city. | No | string | Maximum length: 64 characters |
| trainStop | Indicates whether a train has stopped operating. The value 1 indicates yes. | No | number | / |
| entrance | Ticket gate. | No | string | Maximum length: 32 characters |
| zwdRate | Punctuality for a train. | No | ZwdRate | / |
| trainList | Train information. | No | TrainList[] | / |
| stationList | Station information. | No | StationList[] | / |
| schedWea | Weather during a trip. | No | ScheduleWeather | / |
| detailUrl | Train number details | No | Interaction | / |

**ZwdRate**

Punctuality for a train.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| dzr | Departure punctuality rate. | No | string | Maximum length: 32 characters |
| azr | Arrival punctuality rate. | No | string | Maximum length: 32 characters |
| aazm | Average arrival delay in minutes. | No | string | Maximum length: 32 characters |

**TrainList**

Train information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| trainType | Train type. | No | string | Maximum length: 32 characters |
| trainTypeDesc | Train type description. | No | string | Maximum length: 128 characters |
| coachCount | Number of carriages. | No | string | Maximum length: 8 characters |
| fn | Rated passenger capacity. | No | string | Maximum length: 8 characters |
| maxSpeed | Maximum speed per hour. | No | string | Maximum length: 8 characters |
| dinnerCar | Title of the dining car or bar. | No | string | Maximum length: 64 characters |
| dinnerCarDesc | Content of the dining car or bar. | No | string | Maximum length: 128 characters |
| dinnerCarUnit | Unit of the dining car or bar. | No | string | Maximum length: 8 characters |
| wifi | Indicates whether Wi-Fi is provided. The value **1** indicates yes. | No | string | Maximum length: 8 characters |
| length | Train length. | No | string | Maximum length: 8 characters |

**StationList**

Information related to the stations that a train passes through.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| name | Station name. | No | string | Maximum length: 32 characters |
| code | Three-letter designator of a station. | No | string | Maximum length: 128 characters |
| departTime | Departure time. | No | string | Maximum length: 20 characters |
| arriveTime | Arrival time. | No | string | Maximum length: 20 characters |
| stay | Stay duration in minutes. | No | string | Maximum length: 8 characters |
| arriveDate | Arrival date. | No | string | Maximum length: 20 characters |
| km | Distance between a station and the departure station, in kilometers. | No | string | Maximum length: 128 characters |
| zwd | Scheduled arrival time and delay of a train. | No | Zwd | / |
| gps | Station coordinates. | No | string | Maximum length: 64 characters |
| bgps | Station coordinates on Baidu Maps. | No | string | Maximum length: 64 characters |
| ggps | Station coordinates on Google Maps. | No | string | Maximum length: 64 characters |

**ScheduleWeather**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| weaDesc | Weather description. | No | string | Maximum length: 128 characters |
| departWea | Weather in the departure city. | No | RailwayWeather | / |
| arriveWea | Weather in the arrival city. | No | RailwayWeather | / |

**RailwayWeather**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| cityName | City. | No | string | Maximum length: 64 characters |
| date | Date | No | string | Maximum length: 20 characters |
| hasWea | Indicates whether weather information is provided. The value **1** indicates yes. | No | string | Maximum length: 1 character |
| minTp | Lowest temperature. | No | string | Maximum length: 8 characters |
| maxTp | Highest temperature. | No | string | Maximum length: 8 characters |
| windDirection | Wind direction. | No | string | Maximum length: 16 characters |
| weather | Weather. | No | string | Maximum length: 64 characters |
| weaDesc | Weather description. | No | string | Maximum length: 128 characters |

**Zwd**

Scheduled arrival time and delay of a train.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| status | Train status. The values **1, 2, 3,** and**4** indicate respectively that the train has arrived on time, early, late, and stopped operating. | No | string | Maximum length: 2 characters |
| delay | Delay in minutes. | No | string | Maximum length: 32 characters |
| estimatedTime | Indicates whether a train will arrive on time. | No | string | Maximum length: 64 characters |
