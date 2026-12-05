---
title: "Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/background-tasks-glossary
fileName: background-tasks-glossary
lang: en
section: "Guides and API references > Guides > Application Framework > Background Tasks Kit"
updated: "2026-12-02 11:49:45"
---
# Glossary

#### C

#### ContinuousTask

A type of long-running, user-perceptible background tasks, such as background music playback, navigation, and device connection. Use a continuous task to prevent the app process from being suspended.

#### T

#### Transient Task

A type of tasks that require high real-time performance and are not time-consuming, such as state saving and message sending. A transient task can be requested to extend the running time of an app in the background.

#### Transparency Quota

A time quota management mechanism for transient tasks. An app is allocated a certain transient task quota, and once the quota is exhausted, no further transient task requests are allowed.

#### W

#### WorkScheduler

A deferred task scheduling mechanism provided by the system for tasks that do not require high real-time performance and can be executed with a delay. When conditions are met, the system schedules and launches the app based on factors such as memory and power consumption.

#### WorkSchedulerExtensionAbility

The callback extension capability for deferred tasks, which implements the [onWorkStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-workschedulerextensionability#onworkstart) and [onWorkStop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-workschedulerextensionability#onworkstop) methods to handle the start and end callbacks of deferred tasks.
