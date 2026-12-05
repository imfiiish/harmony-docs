---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-introduction
fileName: screentimeguard-introduction
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit"
updated: "2026-12-02 11:48:10"
---
# About This Kit

Screen Time Guard Kit provides open capabilities such as screen time management and app usage restriction while ensuring privacy and security protections. This allows you to address the diverse time management needs of different users and better serve your users.

#### Capabilities

[User authorization management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-interface-call-auth-overview): manages user authorization information, including requesting user authorization, revoking user authorization, and querying authorization information.

[AppPicker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-app-picker-overview): provides APIs for starting semi-modal pages for users to select apps for management and quickly access other apps.

[Guard strategy management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-guard-strategy-manage-overview): provides APIs for adding, modifying, querying, deleting, starting, and stopping guard strategies.

[App access restriction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-apps-restriction-overview): sets or removes access restrictions for specified apps. The operations take effect immediately.

#### Relevant Concepts

Token: unique identifier of an app to be managed. The token does not contain the app information, such as the package name and app name, guaranteeing user data privacy and security.

Guard strategy: Screen time guard strategies fall into three types: start/end time, total duration, and shared duration.

Start/end time strategy: The start time and end time for policy enforcement can be specified to permit or restrict access to certain apps.

Total duration strategy: A duration relative to the current time can be specified to permit or restrict access to all or certain apps.

Shared duration strategy: A shared duration can be specified to restrict the total usage time of all or certain apps.

Management scope: All apps can be managed, except for apps on the built-in trustlist (such as Phone, Clock, Contacts, Settings, and Youth mode), the app that initiates screen time guard, and authorized screen time guard apps.

#### Constraints

1. Currently, this kit is available only on phones and tablets.
2. Currently, this kit is available only in the Chinese mainland.
3. This kit can be called only in the main space and is not supported in private spaces or other subspaces.
4. Access from clone apps of the app that calls Screen Time Guard Kit is not supported.

#### Emulator Support

This kit is supported on the Emulator.

There are some general differences between the Emulator and real devices. For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification).
