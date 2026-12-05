---
title: "Introduction to Battery Usage Statistics Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-battery-usage-event
fileName: hiappevent-watcher-battery-usage-event
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > Battery Usage Statistics Event"
updated: "2026-12-02 11:53:34"
---
# Introduction to Battery Usage Statistics Events

#### Introduction

Battery usage statistic events are used to collect power consumption statistics of an application within a day, including the usage duration and detailed power consumption information in the foreground and background. The application power consumption data is collected and reported at 00:00 every day.

For details about how to use the HiAppEvent APIs to subscribe to 24-hour power-consuming component usage statistics events, see the following topic. Currently, only the ArkTS APIs are provided.

- Battery Usage Statistic Events (ArkTS)

This event cannot be subscribed to by using HiAppEvent in the application clone scenario or atomic service scenario. Since API version 22, the event can be subscribed to by using HiAppEvent in the input method application scenario.

#### Detection Principles

Based on the power consumption maintenance and debugging statistics service (**XPower**) of the **hiview** process, the 24-hour battery usage statistics is implemented as follows:

1. Component power consumption modeling: Build the power consumption model of the components based on the power consumption features of different components (such as the screen, Wi-Fi, audio, Bluetooth, modem, and CPU). For example, the power consumption of the screen is related to the screen brightness, refresh frame rate, and display content.
2. During device running, XPower collects the status data of the power consumption features of the components in real time and estimates their power consumption based on the component power consumption model.
3. The power consumption of a component is subject to the applications that use the component. When multiple applications use a component, XPower allocates the power consumption of the component to these applications, but the allocation may not be even.
4. At 00:00 every day, XPower collects statistics on the power consumption of all components of an application within 24 hours and reports the statistics to the application through this event.

#### Event Fields

params

The **params** attribute in the battery usage statistic events information is described as follows.

| Name | Type | Description |
| --- | --- | --- |
| time | number | Event timestamp, in milliseconds. |
| bundle_version | string | Application version. |
| bundle_name | string | App name. |
| begin_time | number | Collection start time, in milliseconds. |
| end_time | number | Collection end time, in milliseconds. |
| foreground_usage | Array<number> | Foreground usage duration per hour, in milliseconds. |
| background_usage | Array<number> | Background usage duration per hour, in milliseconds. |
| cpu_foreground_energy | Array<number> | Estimated foreground power consumption of the CPU component per hour, in mAs. |
| cpu_background_energy | Array<number> | Estimated background power consumption of the CPU component per hour, in mAs. |
| gpu_foreground_energy | Array<number> | Estimated foreground power consumption of the GPU component per hour, in mAs. |
| gpu_background_energy | Array<number> | Estimated background power consumption of the GPU component per hour, in mAs. |
| ddr_foreground_energy | Array<number> | Estimated foreground power consumption of the DDR component per hour, in mAs. |
| ddr_background_energy | Array<number> | Estimated background power consumption of the DDR component per hour, in mAs. |
| display_foreground_energy | Array<number> | Estimated foreground power consumption of the display component per hour, in mAs. |
| display_background_energy | Array<number> | Estimated background power consumption of the display component per hour, in mAs. |
| audio_foreground_energy | Array<number> | Estimated foreground power consumption of the audio component per hour, in mAs. |
| audio_background_energy | Array<number> | Estimated background power consumption of the audio component per hour, in mAs. |
| modem_foreground_energy | Array<number> | Estimated foreground power consumption of the modem component per hour, in mAs. |
| modem_background_energy | Array<number> | Estimated background power consumption of the modem component per hour, in mAs. |
| rom_foreground_energy | Array<number> | Estimated foreground power consumption of the ROM component per hour, in mAs. |
| rom_background_energy | Array<number> | Estimated background power consumption of the ROM component per hour, in mAs. |
| wifi_foreground_energy | Array<number> | Estimated foreground power consumption of the Wi-Fi component per hour, in mAs. |
| wifi_background_energy | Array<number> | Estimated background power consumption of the Wi-Fi component per hour, in mAs. |
| sensor_foreground_energy | Array<number> | Estimated foreground power consumption of the sensor component per hour, in mAs. Note: This attribute is supported since API version 22. |
| sensor_background_energy | Array<number> | Estimated background power consumption of the sensor component per hour, in mAs. Note: This attribute is supported since API version 22. |
| gps_foreground_energy | Array<number> | Estimated foreground power consumption of the gps component per hour, in mAs. Note: This attribute is supported since API version 22. |
| gps_background_energy | Array<number> | Estimated background power consumption of the gps component per hour, in mAs. Note: This attribute is supported since API version 22. |
| others_foreground_energy | Array<number> | Estimated foreground power consumption of other components per hour, in mAs. |
| others_background_energy | Array<number> | Estimated background power consumption of other components per hour, in mAs. |
