---
title: "@ohos.net.ethernet (Ethernet Connection Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-ethernet
fileName: js-apis-net-ethernet
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > ArkTS APIs"
updated: "2026-12-02 12:01:06"
---
# @ohos.net.ethernet (Ethernet Connection Management)

The **ethernet** module provides Ethernet management functions such as configuring a network proxy and obtaining the network IP address.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { ethernet } from '@kit.NetworkKit';
```

#### HttpProxy10+

type HttpProxy = connection.HttpProxy

Defines the network proxy configuration.

**System capability**: SystemCapability.Communication.NetManager.Ethernet

| Type | Description |
| --- | --- |
| connection.HttpProxy | Network proxy configuration. |

#### ethernet.getMacAddress14+

getMacAddress(): Promise<Array<MacAddressInfo>>

Obtains the names of all Ethernet NICs and the MAC address information of the corresponding NICs. This API uses a promise to return the result.

**Required permission**: ohos.permission.GET_ETHERNET_LOCAL_MAC

**System capability**: SystemCapability.Communication.NetManager.Ethernet

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[MacAddressInfo](#macaddressinfo14)>> | Promise object used to return the names of all Ethernet NICs and the corresponding MAC address information. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Ethernet Connection Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-net-ethernet).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 2200002 | Operation failed. Cannot connect to service. |
| 2201005 | Device information does not exist. |

**Example**

```
import { ethernet } from '@kit.NetworkKit';
import { BusinessError } from '@kit.BasicServicesKit';

ethernet.getMacAddress().then((data: Array<ethernet.MacAddressInfo>) => {
  console.info(`getMacAddress promise data = ${JSON.stringify(data)}`);
}).catch((error: BusinessError) => {
  console.error(`getMacAddress promise error = ${JSON.stringify(error)}`);
});
```

#### MacAddressInfo14+

Defines the name and MAC address of an Ethernet NIC.

**System capability**: SystemCapability.Communication.NetManager.Ethernet

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| iface | string | No | No | Ethernet NIC name, for example, "eth0". It can be obtained through [getMacAddress](#ethernetgetmacaddress14). |
| macAddress | string | No | No | MAC address information of the Ethernet NIC, in the format of "XX:XX:XX:XX:XX:XX". |
