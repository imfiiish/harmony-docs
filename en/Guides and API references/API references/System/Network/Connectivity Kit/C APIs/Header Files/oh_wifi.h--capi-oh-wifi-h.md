---
title: "oh_wifi.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h
fileName: capi-oh-wifi-h
lang: en
section: "Guides and API references > API references > System > Network > Connectivity Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:19"
---
# oh_wifi.h

#### Overview

Defines APIs for querying the Wi-Fi switch status, obtaining the device MAC address, and obtaining the Wi-Fi connection information.

**File to include**: <ConnectivityKit/wifi/oh_wifi.h>

**Library**: libwifi_ndk.so

**System capability**: SystemCapability.Communication.WiFi.STA

**Since**: 13

**Related module**: [Wifi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-wifi)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_WifiLinkedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-wifi-oh-wifilinkedinfo) | OH_WifiLinkedInfo | Describes the Wi-Fi connection information. This struct describes the hotspot information of the connected STA. The information can be obtained by calling [OH_Wifi_GetLinkedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#oh_wifi_getlinkedinfo). |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [Wifi_ResultCode](#wifi_resultcode) | Wifi_ResultCode | Enumerates the error codes returned by Wi-Fi APIs. |
| [OH_WifiLinkType](#oh_wifilinktype) | OH_WifiLinkType | Enumerates the Wi-Fi link types. |
| [OH_WifiConnState](#oh_wificonnstate) | OH_WifiConnState | Wi-Fi connection status. |
| [OH_WifiChannelWidth](#oh_wifichannelwidth) | OH_WifiChannelWidth | Enumerates the Wi-Fi channel bandwidths. |
| [OH_WifiCategory](#oh_wificategory) | OH_WifiCategory | Enumerates the Wi-Fi categories. |
| [OH_WifiStandard](#oh_wifistandard) | OH_WifiStandard | Enumerates the Wi-Fi standards. |

#### Macros

| Name | Description |
| --- | --- |
| WIFI_MAX_SSID_LEN 33 | [OH_WifiLinkedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-wifi-oh-wifilinkedinfo) indicates the maximum length of the SSID. The valid length is 32 characters, and the last character is reserved and set to '\0'. **Since:** 24 |
| WIFI_MAC_LEN 18 | [OH_WifiLinkedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-wifi-oh-wifilinkedinfo) indicates the maximum length of the MAC address or BSSID. The valid length is 17 characters, and the last character is '\0'. **Since:** 24 |

#### Functions

| Name | Description |
| --- | --- |
| [Wifi_ResultCode OH_Wifi_IsWifiEnabled(bool *enabled)](#oh_wifi_iswifienabled) | Queries whether the Wi-Fi switch is enabled. |
| [Wifi_ResultCode OH_Wifi_GetDeviceMacAddress(char *macAddr, unsigned int *macAddrLen)](#oh_wifi_getdevicemacaddress) | Obtains the actual MAC address of a device. |
| [Wifi_ResultCode OH_Wifi_GetLinkedInfo(OH_WifiLinkedInfo *info)](#oh_wifi_getlinkedinfo) | This API is used to get Wi-Fi connection information. |

#### Enum Description

#### Wifi_ResultCode

```
enum Wifi_ResultCode
```

**Description**

Enumerates the error codes returned by Wi-Fi APIs.

**Since**: 13

| Enum Item | Description |
| --- | --- |
| WIFI_SUCCESS = 0 | Operation success. |
| WIFI_PERMISSION_DENIED = 201 | Permission verification fails. |
| WIFI_INVALID_PARAM = 401 | Invalid parameter. Possible causes: 1. The input parameter is a null pointer. 2. The parameter value is out of the value range. |
| WIFI_NOT_SUPPORTED = 801 | Function not supported due to limited device capabilities. |
| WIFI_OPERATION_FAILED = 2501000 | Operation failed. Possible cause: The internal execution of the service fails. |
| WIFI_STA_DISABLED = 2501001 | STA service not started. Possible cause: Wi-Fi is disabled. **Since:** 21 |

#### OH_WifiLinkType

```
enum OH_WifiLinkType
```

**Description**

Defines the Wi-Fi link type.

**Since**: 24

| Enum Item | Description |
| --- | --- |
| OH_WIFI_LINK_DISCONNECT = -1 | Not connected. |
| OH_WIFI_LINK_DEFAULT_LINK = 0 | Default link. |
| OH_WIFI_LINK_WIFI7_SINGLE_LINK = 1 | Wi-Fi 7 single link. |
| OH_WIFI_LINK_WIFI7_MLSR = 2 | Wi-Fi 7 MLSR (Multi-Link Single Radio). |
| OH_WIFI_LINK_WIFI7_EMLSR = 3 | Wi-Fi 7 EMLSR (Enhanced Multi-Link Single Radio). |
| OH_WIFI_LINK_WIFI7_STR = 4 | Wi-Fi 7 STR (Simultaneous Transmit and Receive). |
| OH_WIFI_LINK_WIFI7_LEGACY = 5 | Wi-Fi 7 legacy mode. |

#### OH_WifiConnState

```
enum OH_WifiConnState
```

**Description**

Wi-Fi connection status.

**Since**: 24

| Enum Item | Description |
| --- | --- |
| OH_WIFI_CONN_SCANNING | The device is scanning for available hotspots. |
| OH_WIFI_CONN_CONNECTING | The Wi-Fi connection is being established. |
| OH_WIFI_CONN_AUTHENTICATING | The Wi-Fi connection is being authenticated. |
| OH_WIFI_CONN_OBTAINING_IPADDR | The IP address of the Wi-Fi connection is being obtained. |
| OH_WIFI_CONN_CONNECTED | The Wi-Fi connection is established. |
| OH_WIFI_CONN_DISCONNECTING | The Wi-Fi connection is being disconnected. |
| OH_WIFI_CONN_DISCONNECTED | The Wi-Fi connection is disconnected. |
| OH_WIFI_CONN_SPECIAL_CONNECT | The Wi-Fi connection is in a special status. |
| OH_WIFI_CONN_UNKNOWN | The Wi-Fi connection fails to be established. |

#### OH_WifiChannelWidth

```
enum OH_WifiChannelWidth
```

**Description**

Wi-Fi channel bandwidth.

**Since**: 24

| Enum Item | Description |
| --- | --- |
| OH_WIFI_WIDTH_20MHZ = 0 | Channel bandwidth of 20 MHz. |
| OH_WIFI_WIDTH_40MHZ = 1 | Channel bandwidth of 40 MHz. |
| OH_WIFI_WIDTH_80MHZ = 2 | Channel bandwidth of 80 MHz. |
| OH_WIFI_WIDTH_160MHZ = 3 | Channel bandwidth of 160 MHz. |
| OH_WIFI_WIDTH_80MHZ_PLUS = 4 | Bandwidth of 80 MHz for two channels. |
| OH_WIFI_WIDTH_INVALID = 5 | Invalid channel bandwidth. |

#### OH_WifiCategory

```
enum OH_WifiCategory
```

**Description**

Wi-Fi category.

**Since**: 24

| Enum Item | Description |
| --- | --- |
| OH_WIFI_CATEGORY_DEFAULT = 1 | Default category. |
| OH_WIFI_CATEGORY_WIFI6 = 2 | Wi-Fi 6 category. |
| OH_WIFI_CATEGORY_WIFI6_PLUS = 3 | Wi-Fi 6+ category. |
| OH_WIFI_CATEGORY_WIFI7 = 4 | Wi-Fi 7 category. |
| OH_WIFI_CATEGORY_WIFI7_PLUS = 5 | Wi-Fi 7+ category. |

#### OH_WifiStandard

```
enum OH_WifiStandard
```

**Description**

Enumerates the Wi-Fi standards.

**Since**: 24

| Enum Item | Description |
| --- | --- |
| OH_WIFI_STANDARD_UNDEFINED = 0 | Invalid Wi-Fi standard. |
| OH_WIFI_STANDARD_11A = 1 | 802.11a Wi-Fi standard. |
| OH_WIFI_STANDARD_11B = 2 | 802.11b Wi-Fi standard. |
| OH_WIFI_STANDARD_11G = 3 | 802.11g Wi-Fi standard. |
| OH_WIFI_STANDARD_11N = 4 | 802.11n Wi-Fi standard. |
| OH_WIFI_STANDARD_11AC = 5 | 802.11ac Wi-Fi standard. |
| OH_WIFI_STANDARD_11AX = 6 | 802.11ax Wi-Fi standard. |
| OH_WIFI_STANDARD_11AD = 7 | 802.11ad Wi-Fi standard. |

#### Function Description

#### OH_Wifi_IsWifiEnabled()

```
Wifi_ResultCode OH_Wifi_IsWifiEnabled(bool *enabled)
```

**Description**

Queries whether the Wi-Fi switch is enabled.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| bool *enabled | Pointer to the boolean value indicating the Wi-Fi state. The value **true** indicates that Wi-Fi is enabled, and the value **false** indicates the opposite. A null pointer is prohibited. If a null pointer is passed in, an error is returned. |

**Returns**

| Type | Description |
| --- | --- |
| [Wifi_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode) | Operation result. For details, see [Wifi_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode). [WIFI_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): The Wi-Fi status is obtained successfully. [WIFI_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): The input parameter is a null pointer. [WIFI_OPERATION_FAILED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): An internal error occurs during service execution. |

#### OH_Wifi_GetDeviceMacAddress()

```
Wifi_ResultCode OH_Wifi_GetDeviceMacAddress(char *macAddr, unsigned int *macAddrLen)
```

**Description**

Obtains the actual MAC address of a device.

**Required permissions**: ohos.permission.GET_WIFI_LOCAL_MAC and ohos.permission.GET_WIFI_INFO

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| char *macAddr | Character array of the device MAC address, which ends with **\0**. |
| unsigned int *macAddrLen | Memory size allocated to **macAddr**. |

**Returns**

| Type | Description |
| --- | --- |
| [Wifi_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode) | Returns the operation result, which is specified by [Wifi_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode). [WIFI_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): The MAC address of the device is obtained successfully. [WIFI_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): The permission is denied. [WIFI_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): This capability is not supported. [WIFI_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): The input **macAddr** is a null pointer. [WIFI_OPERATION_FAILED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): An internal error occurs during internal execution. [WIFI_STA_DISABLED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): The Wi-Fi STA mode is disabled. |

#### OH_Wifi_GetLinkedInfo()

```
Wifi_ResultCode OH_Wifi_GetLinkedInfo(OH_WifiLinkedInfo *info)
```

**Description**

This API is used to get Wi-Fi connection information.

- If macType is set to 1 (device MAC address), you also need to apply for the ohos.permission.GET_WIFI_LOCAL_MAC permission to obtain the value of macAddress. (For API version 8 to 15, this permission is available only to system applications. For API version 16 and later, this permission is available to common applications on PCs/2-in-1 devices, and is available only to system applications on other devices.) If the ohos.permission.GET_WIFI_LOCAL_MAC permission is not granted, no value is returned for macAddress.
- If the application has the ohos.permission.GET_WIFI_PEERS_MAC permission, bssid in the return value is a real BSSID; otherwise, bssid is a random device address.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_WifiLinkedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-wifi-oh-wifilinkedinfo) *info | Pointer to the Wi-Fi connection information structure. |

**Returns**

| Type | Description |
| --- | --- |
| [Wifi_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode) | Returns the operation result, which is specified by [Wifi_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode). [WIFI_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): The Wi-Fi connection information is obtained successfully. [WIFI_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): The permission is denied. [WIFI_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): The capability is not supported. [WIFI_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): The input **info** is a null pointer. [WIFI_OPERATION_FAILED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): An internal error occurs during internal execution. [WIFI_STA_DISABLED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-wifi-h#wifi_resultcode): The Wi-Fi STA mode is not enabled. |
