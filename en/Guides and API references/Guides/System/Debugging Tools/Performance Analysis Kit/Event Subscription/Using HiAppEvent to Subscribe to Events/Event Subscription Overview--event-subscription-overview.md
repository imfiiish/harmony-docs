---
title: "Event Subscription Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/event-subscription-overview
fileName: event-subscription-overview
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events"
updated: "2026-12-02 11:53:25"
---
# Event Subscription Overview

#### Event Description

The HiAppEvent module can be used to subscribe to application events and system events.

#### Application Events

Application events are defined by developers. For example, a button click event. The fields contained in the **params** object of an application event come from the application. You can customize the fields through the [write](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventwrite-1) API. You can determine the field meanings as required.

#### System Events

System events occur during application running, such as performance, power consumption, and stability issues. The fields contained in the **params** object of system events are defined by the system services. In addition, you can add custom parameters to the **params** object for crash events and application freeze events through the [setEventParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventseteventparam12) API.

For details about the supported system events, detection principles, and fields in **params**, see the related topics.

[Crash Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-crash-events)

[Application Freeze Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-freeze-events)

[App Freeze Warning Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-appfreezewarning-events)

[Resource Leak Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-resourceleak-events)

[Address Sanitizer Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events)

[Main Thread Jank Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-mainthreadjank-events)

[Task Execution Timeout Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-apphicollie-events)

[Application Killed Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-killed-events)

[ArkWeb Fling Jank Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-web-fling-jank-events)

[Time-Consuming Launch Events Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-launch-event)

[Scrolling Frame Loss Events Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-scroll-jank-event)

[High CPU Load Events Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-cpu-usage-high-event)

[24-Hour Power-Consuming Component Usage Statistics Events Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-battery-usage-event)

#### Event Subscription Methods

HiAppEvent provides the [addWatcher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventaddwatcher) API for subscribing to system events. The following subscription methods are supported:

Method 1: Set **triggerCondition** to implement the **onTrigger()** callback. When the callback conditions are met, the system automatically triggers the callback.

Method 2: If the **triggerCondition** parameter is not set, use the **holder** object returned by the event subscription to obtain the subscribed event.

If the event is not generated or the log information is not captured, the query result may be empty. In this case, you are advised to call the query interface for multiple times.

Method 3: Implement the **onReceive()** callback, which is triggered in real time when the subscribed event occurs.

For details about event subscription using ArkTS APIs, see [hiAppEvent.addWatcher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventaddwatcher). The C/C++ event subscription APIs support only method 1 and method 3. For details, see [Subscribing to an Event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-events-ndk#step-2-subscribing-to-an-event).
