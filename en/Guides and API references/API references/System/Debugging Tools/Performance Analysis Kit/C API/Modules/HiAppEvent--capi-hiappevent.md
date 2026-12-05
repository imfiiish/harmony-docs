---
title: "HiAppEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent
fileName: capi-hiappevent
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Modules"
updated: "2026-12-02 12:02:18"
---
# HiAppEvent

#### Overview

Provides APIs for implementing the application event logging functionality. This functionality allows your application to record fault events, statistics events, security events, and user behavior events reported during system running. Based on the event information, you can analyze the operating status of your application.

**System capability**: SystemCapability.HiviewDFX.HiAppEvent

**Since**: 8

#### Files

| Name | Description |
| --- | --- |
| [hiappevent.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-h) | Defines the application event logging functions of the HiAppEvent module. Before performing application event logging, you must construct a parameter list object to store the input event parameters and specify the event domain, event name, and event type. Event domain: domain associated with the application event. Event name: name of the application event. Event type: fault, statistics, security, or behavior. Parameter list: a linked list used to store event parameters. Each parameter consists of a parameter name and a parameter value. |
| [hiappevent_cfg.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-cfg-h) | Defines the configuration items of the event logging configuration function. To configure the application event logging functionality, you can directly use configuration item constants. |
| [hiappevent_event.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-event-h) | Defines the names of all predefined events. In addition to custom events associated with specific applications, you can use predefined events for logging. |
| [hiappevent_param.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-param-h) | Defines the names of all predefined event parameters. In addition to custom events associated with specific applications, you can use predefined events for logging. |
