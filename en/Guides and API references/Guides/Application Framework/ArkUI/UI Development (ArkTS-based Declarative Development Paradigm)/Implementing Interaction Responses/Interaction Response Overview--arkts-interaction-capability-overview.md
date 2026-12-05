---
title: "Interaction Response Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-capability-overview
fileName: arkts-interaction-capability-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Implementing Interaction Responses"
updated: "2026-12-02 11:50:11"
---
# Interaction Response Overview

The ArkUI framework provides comprehensive interaction capabilities, supporting direct handling of basic input events, a gesture system built upon these events, and advanced interactions including drag-and-drop and focus management.

#### Basic Input Event

When a user interacts with an input device (touchscreen, keyboard, mouse, or touchpad), the device driver generates signals that the system captures and delivers to the application. These signals are referred to as basic events.

Basic events are broadly categorized into two types: pointer and non-pointer events.

#### Pointer Event

Pointer events carry location information indicating where the event occurred. The dispatch target is the component hit by the first event in the sequence (for example, **Down** or **Begin**).

Pointer events include [touch events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch), [mouse events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key), and [axis events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-axis).

#### Non-pointer Event

Non-pointer events lack specific location information and do not depend on a particular operation location. The dispatch target is the currently focused component.

Non-pointer events include [key events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key), [crown events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-crown), and [focus axis events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-focus-axis).

#### Additional Notes

Basic events typically begin with a start marker and end with an end marker, with multiple move or update events in between. For example, touch event sequence is Down -> Move -> Move -> ... -> Up, and mouse wheel axis event sequence is Begin -> Update -> Update -> ... -> End.

Some basic events do not follow this pattern. For example, key events only have **Down** and **Up** states, with **Down** events reported continuously during sustained presses.

For pointer events, the system ensures as much as possible that the components involved in the response receive a complete sequence, which helps developers determine when processing begins and ends. However, for non-pointer events, the system provides no such guarantee: due to focus changes, the start and end may be dispatched to different components.

#### Gesture System

A gesture is an interaction pattern recognized when a series of basic events meet specific characteristics. Example: A click is detected when a press and release occur within a short timeframe.

ArkUI system components (for example, buttons and lists) automatically recognize and handle common gestures. Applications can bind multiple gestures to a component, either implicitly (through default bindings) or explicitly. When a press occurs, all gestures registered on the hit component participate in recognition. They continue receiving input until one gesture is successfully recognized, after which only that gesture continues to process subsequent events.

Use exclusive gestures if two gestures must not both succeed. Use parallel gestures if gestures should coexist without conflict. For details, see [GestureGroup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-gesture-events-combined-gestures).

You can also dynamically decide which gestures can participate in processing only when the user presses down. For details, see [Gesture Conflict Handling](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-gesture-events-gesture-judge).

#### Unified Drag-and-Drop

For details, see [Implementing Unified Drag and Drop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-drag-event).

#### Focus System

For details, see [Focus Event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event).
