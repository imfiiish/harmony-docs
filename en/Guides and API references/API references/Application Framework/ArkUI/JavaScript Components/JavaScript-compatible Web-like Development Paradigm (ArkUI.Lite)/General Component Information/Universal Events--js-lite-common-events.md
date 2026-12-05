---
title: "Universal Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-common-events
fileName: js-lite-common-events
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Lite) > General Component Information"
updated: "2026-12-02 11:59:20"
---
# Universal Events

#### Event Description

Unlike private events, universal events, such as tap, long press, and swipe, can be bound to most components to respond to basic user interactions. For details, check the corresponding component documentation.

| Name | Parameter | Description |
| --- | --- | --- |
| click | - | Triggered when the component is clicked. |
| longpress | - | Triggered when the component is long pressed. |
| swipe5+ | [SwipeEvent](#swipeevent) | Triggered when a user quickly swipes on the component. |

#### BaseEvent

**BaseEvent** defines the basic event type, providing common event information such as the event type, trigger time, device information, and target object and obtaining the unified event context during event processing.

| Attribute | Type | Description |
| --- | --- | --- |
| type | string | Event type, such as **click** and **longpress**. |
| timestamp | number | Timestamp when the event is triggered. Unit: ms |
| deviceId8+ | number | ID of the device that triggers the event. |
| target12+ | [Target](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-events#target6) | Target object that triggers the event. |

#### SwipeEvent

**SwipeEvent** inherits from [BaseEvent](#baseevent), which is used to describe event information triggered by a quick swipe on a component. It includes the swipe direction attribute and is suitable for handling component swipe interactions.

| Attribute | Type | Description |
| --- | --- | --- |
| direction | string | Swipe direction. The value can be one of the following: 1. **left**: Swipe left. 2. **right**: Swipe right. 3. **up**: Swipe up. 4. **down**: Swipe down. |
