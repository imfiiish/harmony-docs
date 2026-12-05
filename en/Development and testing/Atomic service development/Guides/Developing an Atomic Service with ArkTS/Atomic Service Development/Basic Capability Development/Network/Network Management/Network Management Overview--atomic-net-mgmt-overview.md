---
title: "Network Management Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-net-mgmt-overview
fileName: atomic-net-mgmt-overview
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Network > Network Management"
updated: "2026-11-19 02:50:24"
---
# Network Management Overview

Network management functions include:

- [HTTP data request](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-http-request): initiates a data request through HTTP.
- [WebSocket connection](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-websocket-connection): establishes a bidirectional connection between the server and client through WebSocket.
- [Network connection management](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-net-connection-manager): provides basic network management capabilities, including management of Wi-Fi/cellular/Ethernet connection priorities, network quality evaluation, subscription to network connection status changes, query of network connection information, and DNS resolution.
- [mDNS management](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-net-mdns): provides Multicast DNS (mDNS) management capabilities, such as adding, removing, discovering, and resolving local services on a LAN.

#### Constraints

To use the functions of the network management module, you must obtain the permissions listed in the following table.

Before requesting permissions, ensure that the [basic principles for using permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-principles-for-using-permissions) are met. Then, declare the corresponding permission by referring to [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).

| Permission | Description |
| --- | --- |
| ohos.permission.GET_NETWORK_INFO | Allows an application to obtain the network connection information. |
| ohos.permission.INTERNET | Allows an application to open network sockets to connect to the network. |
