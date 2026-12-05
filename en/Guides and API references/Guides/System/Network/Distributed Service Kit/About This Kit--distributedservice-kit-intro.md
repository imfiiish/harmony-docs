---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributedservice-kit-intro
fileName: distributedservice-kit-intro
lang: en
section: "Guides and API references > Guides > System > Network > Distributed Service Kit"
updated: "2026-12-02 11:52:39"
---
# About This Kit

Distributed Service Kit implements distributed device management, distributed hardware management, distributed keyboard and mouse traversal, and distributed component management.

Distributed services are underpinned by distributed device management, which involves discovering and authenticating nearby devices, querying device information, and listening for device status. That is, distributed services can be performed only between authenticated devices.

You can implement cross-application collaboration by referring to [Cross-Device UIAbility Connection Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/abilityconnectmanager-guidelines). After the devices are signed in with the same account and successfully networked, an application can start a [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) of the same application on another device, enabling the exchange of information, byte streams, images, and data streams across devices.

#### Working Principles

The application is required to initiate a request for device discovery, authentication, query, and listening.

#### Constraints

The application needs user authorization before implementing distributed device management.

#### Emulator Support

This module is not supported on the Emulator.
