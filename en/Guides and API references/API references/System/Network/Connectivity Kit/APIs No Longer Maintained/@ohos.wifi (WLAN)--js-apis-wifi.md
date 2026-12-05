---
title: "@ohos.wifi (WLAN)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifi
fileName: js-apis-wifi
lang: en
section: "Guides and API references > API references > System > Network > Connectivity Kit > APIs No Longer Maintained"
updated: "2026-12-02 12:01:30"
---
# @ohos.wifi (WLAN)

This module provides basic Wi-Fi functions (such as Wi-Fi scanning, connection management, connection information query, and signal strength acquisition), peer-to-peer (P2P) functions (such as device discovery, group creation and management, and P2P connection), and Wi-Fi notifications. It is applicable to scenarios where apps access the network or perform P2P data transmission and connection with other devices over Wi-Fi.

The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module are no longer maintained since API version 9. You are advised to use [@ohos.wifiManager (WLAN)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager).

#### Modules to Import

```
import wifi from '@ohos.wifi';
```

#### wifi.isWifiActive(deprecated)

isWifiActive(): boolean

Checks whether Wi-Fi is enabled.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [wifiManager.isWifiActive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswifiactive) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if Wi-Fi is enabled; returns **false** otherwise. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  let isWifiActive = wifi.isWifiActive();
  console.info("isWifiActive:" + isWifiActive);
} catch (error) {
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.scan(deprecated)

scan(): boolean

Starts Wi-Fi scanning.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [wifiManager.scan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagerscandeprecated) instead.

**Required permissions**: **ohos.permission.SET_WIFI_INFO** and **ohos.permission.LOCATION**

**System capability**: SystemCapability.Communication.WiFi.STA

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if the operation is successful; returns **false** otherwise. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  wifi.scan();
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.getScanInfos(deprecated)

getScanInfos(): Promise<Array<WifiScanInfo>>

Obtains the scan result. This API uses a promise to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [wifiManager.getScanInfoList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetscaninfolist10) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO and ohos.permission.LOCATION or ohos.permission.GET_WIFI_PEERS_MAC

**System capability**: SystemCapability.Communication.WiFi.STA

**Return value**

| Type | Description |
| --- | --- |
| Promise< Array<[WifiScanInfo](#wifiscaninfodeprecated)> > | Promise used to return the detected hotspots. |

#### wifi.getScanInfos(deprecated)

getScanInfos(callback: AsyncCallback<Array<WifiScanInfo>>): void

Obtains the scan result. This API uses an asynchronous callback to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [wifiManager.getScanInfoList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetscaninfolist10) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO and ohos.permission.LOCATION or ohos.permission.GET_WIFI_PEERS_MAC

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback< Array<[WifiScanInfo](#wifiscaninfodeprecated)>> | Yes | Callback used to return the result. If the operation is successful, **err** is **0** and **data** is the detected hotspots. Otherwise, **err** is a non-zero value and **data** is empty. |

**Example**

```
import wifi from '@ohos.wifi';

wifi.getScanInfos().then(result => {
    let len = result.length;
    console.info("wifi received scan info: " + len);
    for (let i = 0; i < len; ++i) {
        console.info("ssid: " + result[i].ssid);
        console.info("bssid: " + result[i].bssid);
        console.info("capabilities: " + result[i].capabilities);
        console.info("securityType: " + result[i].securityType);
        console.info("rssi: " + result[i].rssi);
        console.info("band: " + result[i].band);
        console.info("frequency: " + result[i].frequency);
        console.info("channelWidth: " + result[i].channelWidth);
        console.info("timestamp: " + result[i].timestamp);
    }
});
```

#### WifiScanInfo(deprecated)

Represents the Wi-Fi hotspot information.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [WifiScanInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifiscaninfo) instead.

**System capability**: SystemCapability.Communication.WiFi.STA

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| ssid | string | No | No | Service set identifier (SSID) of the hotspot, in UTF-8 format. The maximum length is 32 bytes. |
| bssid | string | No | No | Basic service set identifier (BSSID) of the hotspot, for example, **00:11:22:33:44:55**. |
| capabilities | string | No | No | Hotspot capabilities. |
| securityType | [WifiSecurityType](#wifisecuritytypedeprecated) | No | No | Wi-Fi encryption type. |
| rssi | number | No | No | Received signal strength indicator (RSSI) of the hotspot, in dBm. |
| band | number | No | No | Frequency band of the Wi-Fi access point. The value **1** indicates 2.4 GHz, and the value **2** indicates 5 GHz. |
| frequency | number | No | No | Frequency of the Wi-Fi access point, in MHz. |
| channelWidth | number | No | No | Bandwidth of the Wi-Fi access point. |
| timestamp | number | No | No | Timestamp. |

#### WifiSecurityType(deprecated)

Enumerates the Wi-Fi security types.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [WifiSecurityType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifisecuritytype) instead.

**System capability**: SystemCapability.Communication.WiFi.Core

| Name | Value | Description |
| --- | --- | --- |
| WIFI_SEC_TYPE_INVALID | 0 | Invalid security type. |
| WIFI_SEC_TYPE_OPEN | 1 | Open security type. |
| WIFI_SEC_TYPE_WEP | 2 | Wired Equivalent Privacy (WEP). |
| WIFI_SEC_TYPE_PSK | 3 | Pre-shared key (PSK). |
| WIFI_SEC_TYPE_SAE | 4 | Simultaneous Authentication of Equals (SAE). |

#### WifiDeviceConfig(deprecated)

Represents the Wi-Fi configuration information.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [WifiDeviceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifideviceconfig) instead.

**System capability**: SystemCapability.Communication.WiFi.STA

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| ssid | string | No | No | Service set identifier (SSID) of the hotspot, in UTF-8 format. The maximum length is 32 bytes. |
| bssid | string | No | No | BSSID of the hotspot, for example, **00:11:22:33:44:55**. |
| preSharedKey | string | No | No | PSK of the hotspot. The maximum length is 64 bytes. |
| isHiddenSsid | boolean | No | No | Whether the network is hidden. The value **true** indicates that the network is hidden, and the value **false** indicates the opposite. |
| securityType | [WifiSecurityType](#wifisecuritytypedeprecated) | No | No | Security type. |

#### wifi.addUntrustedConfig(deprecated)

addUntrustedConfig(config: WifiDeviceConfig): Promise<boolean>

Adds the configuration of an untrusted network. This API uses a promise to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.addCandidateConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageraddcandidateconfig) instead.

**Required permissions**: ohos.permission.SET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [WifiDeviceConfig](#wifideviceconfigdeprecated) | Yes | Wi-Fi configuration information. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** means the operation is successful; the value **false** means the opposite. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  let config:wifi.WifiDeviceConfig = {
    ssid : "****",
    bssid:  "****",
    preSharedKey: "****",
    isHiddenSsid: false,
    securityType: 0,
    creatorUid: 0,
    disableReason: 0,
    netId: 0,
    randomMacType: 0,
    randomMacAddr:  "****",
    ipType: 0,
    staticIp: {
      ipAddress: 0,
      gateway: 0,
      dnsServers: [],
      domains: []
    }
  }
  wifi.addUntrustedConfig(config).then(result => {
    console.info("result:" + JSON.stringify(result));
  });
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.addUntrustedConfig(deprecated)

addUntrustedConfig(config: WifiDeviceConfig, callback: AsyncCallback<boolean>): void

Adds the configuration of an untrusted network. This API uses an asynchronous callback to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.addCandidateConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageraddcandidateconfig-1) instead.

**Required permissions**: ohos.permission.SET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [WifiDeviceConfig](#wifideviceconfigdeprecated) | Yes | Wi-Fi configuration information. |
| callback | AsyncCallback<boolean> | Yes | Callback used to return the result. If the operation is successful, **error** is **0** and **data** is **true**. If the operation fails, **data** is **false** and **error** is not **0**. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  let config:wifi.WifiDeviceConfig = {
    ssid : "****",
    bssid:  "****",
    preSharedKey: "****",
    isHiddenSsid: false,
    securityType: 0,
    creatorUid: 0,
    disableReason: 0,
    netId: 0,
    randomMacType: 0,
    randomMacAddr:  "****",
    ipType: 0,
    staticIp: {
      ipAddress: 0,
      gateway: 0,
      dnsServers: [],
      domains: []
    }
  }
  wifi.addUntrustedConfig(config, (error, result) => {
    console.info("result:" + JSON.stringify(result));
  });
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.removeUntrustedConfig(deprecated)

removeUntrustedConfig(config: WifiDeviceConfig): Promise<boolean>

Removes the configuration of an untrusted network. This API uses a promise to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.removeCandidateConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagerremovecandidateconfig) instead.

**Required permissions**: ohos.permission.SET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [WifiDeviceConfig](#wifideviceconfigdeprecated) | Yes | Wi-Fi configuration information. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** means the operation is successful; the value **false** means the opposite. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  let config:wifi.WifiDeviceConfig = {
    ssid : "****",
    bssid:  "****",
    preSharedKey: "****",
    isHiddenSsid: false,
    securityType: 0,
    creatorUid: 0,
    disableReason: 0,
    netId: 0,
    randomMacType: 0,
    randomMacAddr:  "****",
    ipType: 0,
    staticIp: {
      ipAddress: 0,
      gateway: 0,
      dnsServers: [],
      domains: []
    }
  }
  wifi.removeUntrustedConfig(config).then(result => {
    console.info("result:" + JSON.stringify(result));
  });
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.removeUntrustedConfig(deprecated)

removeUntrustedConfig(config: WifiDeviceConfig, callback: AsyncCallback<boolean>): void

Removes the configuration of an untrusted network. This API uses an asynchronous callback to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.removeCandidateConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagerremovecandidateconfig-1) instead.

**Required permissions**: ohos.permission.SET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [WifiDeviceConfig](#wifideviceconfigdeprecated) | Yes | Wi-Fi configuration information. |
| callback | AsyncCallback<boolean> | Yes | Callback used to return the result. If the operation is successful, **error** is **0** and **data** is **true**. If the operation fails, **data** is **false** and **error** is not **0**. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  let config:wifi.WifiDeviceConfig = {
    ssid : "****",
    bssid:  "****",
    preSharedKey: "****",
    isHiddenSsid: false,
    securityType: 0,
    creatorUid: 0,
    disableReason: 0,
    netId: 0,
    randomMacType: 0,
    randomMacAddr:  "****",
    ipType: 0,
    staticIp: {
      ipAddress: 0,
      gateway: 0,
      dnsServers: [],
      domains: []
    }
  }
  wifi.removeUntrustedConfig(config, (error, result) => {
  console.info("result:" + JSON.stringify(result));
  });
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.getSignalLevel(deprecated)

getSignalLevel(rssi: number, band: number): number

Queries the Wi-Fi signal strength.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [wifiManager.getSignalLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetsignallevel) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| rssi | number | Yes | RSSI of the hotspot, in dBm. |
| band | number | Yes | Frequency band of the Wi-Fi access point. |

**Return value**

| Type | Description |
| --- | --- |
| number | Signal level obtained. The value range is [0, 4]. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  let rssi = 0;
  let band = 0;
  let level = wifi.getSignalLevel(rssi, band);
  console.info("level:" + JSON.stringify(level));
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.getLinkedInfo(deprecated)

getLinkedInfo(): Promise<WifiLinkedInfo>

Obtains Wi-Fi connection information. This API uses a promise to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [wifiManager.getLinkedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetlinkedinfo) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Return value**

| Type | Description |
| --- | --- |
| Promise<[WifiLinkedInfo](#wifilinkedinfodeprecated)> | Promise used to return the Wi-Fi connection information. |

#### wifi.getLinkedInfo(deprecated)

getLinkedInfo(callback: AsyncCallback<WifiLinkedInfo>): void

Obtains Wi-Fi connection information. This API uses an asynchronous callback to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [wifiManager.getLinkedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetlinkedinfo-1) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[WifiLinkedInfo](#wifilinkedinfodeprecated)> | Yes | Callback used to return the result. If the operation is successful, **err** is **0** and **data** is the Wi-Fi connection information obtained. If the operation fails, **err** is not **0**. |

**Example**

```
import wifi from '@ohos.wifi';

wifi.getLinkedInfo((err, data:wifi.WifiLinkedInfo) => {
    if (err) {
        console.error("get linked info error");
        return;
    }
    console.info("get wifi linked info: " + JSON.stringify(data));
});

wifi.getLinkedInfo().then(data => {
    console.info("get wifi linked info: " + JSON.stringify(data));
}).catch((error:number) => {
    console.info("get linked info error");
});
```

#### WifiLinkedInfo(deprecated)

Provides information about a Wi-Fi connection.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [WifiLinkedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifilinkedinfo) instead.

**System capability**: SystemCapability.Communication.WiFi.STA

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| ssid | string | No | No | Service set identifier (SSID) of the hotspot, in UTF-8 format. The maximum length is 32 bytes. |
| bssid | string | No | No | BSSID of the hotspot, for example, **00:11:22:33:44:55**. |
| rssi | number | No | No | Received signal strength indicator (RSSI) of the hotspot, in dBm. |
| band | number | No | No | Frequency band of the Wi-Fi access point. The value **1** indicates 2.4 GHz, and the value **2** indicates 5 GHz. |
| linkSpeed | number | No | No | Speed of the Wi-Fi access point, in Mbit/s. |
| frequency | number | No | No | Frequency of the Wi-Fi access point, in MHz. |
| isHidden | boolean | No | No | Whether the Wi-Fi access point is a hidden network. The value **true** indicates that the Wi-Fi access point is a hidden network, and the value **false** indicates the opposite. |
| isRestricted | boolean | No | No | Whether to restrict data volume at the Wi-Fi access point. The value **true** means to restrict data volume at the Wi-Fi access point, and the value **false** indicates the opposite. |
| macAddress | string | No | No | MAC address of the device. |
| ipAddress | number | No | No | IP address of the Wi-Fi connection. |
| connState | [ConnState](#connstatedeprecated) | No | No | Wi-Fi connection status. |

#### ConnState(deprecated)

Enumerates the Wi-Fi connection statuses.

This API is supported since API version 6 and deprecated since API version 9. You are advised to use [ConnState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#connstate) instead.

**System capability**: SystemCapability.Communication.WiFi.STA

| Name | Value | Description |
| --- | --- | --- |
| SCANNING | 0 | The device is scanning for available APs. |
| CONNECTING | 1 | A Wi-Fi connection is being established. |
| AUTHENTICATING | 2 | The Wi-Fi connection is being authenticated. |
| OBTAINING_IPADDR | 3 | The IP address of the Wi-Fi connection is being obtained. |
| CONNECTED | 4 | The Wi-Fi connection is established. |
| DISCONNECTING | 5 | The Wi-Fi connection is being disconnected. |
| DISCONNECTED | 6 | The Wi-Fi connection is disconnected. |
| UNKNOWN | 7 | The Wi-Fi connection fails to be established. |

#### wifi.isConnected(deprecated)

isConnected(): boolean

Checks whether the Wi-Fi connection is established.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.isConnected](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagerisconnected) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if the Wi-Fi connection is established; returns **false** otherwise. |

#### wifi.isFeatureSupported(deprecated)

isFeatureSupported(featureId: number): boolean

Checks whether the device supports the Wi-Fi feature specified by the feature ID.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.isFeatureSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagerisfeaturesupported) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| featureId | number | Yes | Feature ID. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if the feature is supported; returns **false** otherwise. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  let featureId = 0;
  let ret = wifi.isFeatureSupported(featureId);
  console.info("isFeatureSupported:" + ret);
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.getIpInfo(deprecated)

getIpInfo(): IpInfo

Obtains IP information.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.getIpInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetipinfo) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Return value**

| Type | Description |
| --- | --- |
| [IpInfo](#ipinfodeprecated) | Represents the IP information obtained. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  let info = wifi.getIpInfo();
  console.info("info:" + JSON.stringify(info));
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### IpInfo(deprecated)

IP information obtained.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.getIpInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetipinfo) instead.

**System capability**: SystemCapability.Communication.WiFi.STA

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| ipAddress | number | No | No | IP address. |
| gateway | number | No | No | Gateway. |
| netmask | number | No | No | Subnet mask. |
| primaryDns | number | No | No | IP address of the preferred DNS server. |
| secondDns | number | No | No | IP address of the alternate DNS server. |
| serverIp | number | No | No | IP address of the DHCP server. |
| leaseDuration | number | No | No | Lease duration of the IP address, in seconds. |

#### wifi.getCountryCode(deprecated)

getCountryCode(): string

Obtains the country code.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.getCountryCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetcountrycode) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.Core

**Return value**

| Type | Description |
| --- | --- |
| string | Country code obtained. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  let code = wifi.getCountryCode();
  console.info("code:" + code);
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.getP2pLinkedInfo(deprecated)

getP2pLinkedInfo(): Promise<WifiP2pLinkedInfo>

Obtains P2P connection information. This API uses a promise to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.getP2pLinkedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetp2plinkedinfo) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Return value**

| Type | Description |
| --- | --- |
| Promise<[WifiP2pLinkedInfo](#wifip2plinkedinfodeprecated)> | Promise used to return the P2P link information. |

#### WifiP2pLinkedInfo(deprecated)

Provides information about the P2P connection.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [WifiP2pLinkedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifip2plinkedinfo) instead.

**System capability**: SystemCapability.Communication.WiFi.P2P

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| connectState | [P2pConnectState](#p2pconnectstatedeprecated) | No | No | P2P connection state. |
| isGroupOwner | boolean | No | No | Whether the device is the group owner. The value **true** indicates that the device is the group owner, and the value **false** indicates the opposite. |
| groupOwnerAddr | string | No | No | MAC address of the group. |

#### P2pConnectState(deprecated)

Enumerates the P2P connection states.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [P2pConnectState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#p2pconnectstate) instead.

**System capability**: SystemCapability.Communication.WiFi.P2P

| Name | Value | Description |
| --- | --- | --- |
| DISCONNECTED | 0 | Disconnected. |
| CONNECTED | 1 | Connected. |

#### wifi.getP2pLinkedInfo(deprecated)

getP2pLinkedInfo(callback: AsyncCallback<WifiP2pLinkedInfo>): void

Obtains P2P connection information. This API uses an asynchronous callback to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.getP2pLinkedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetp2plinkedinfo-1) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[WifiP2pLinkedInfo](#wifip2plinkedinfodeprecated)> | Yes | Callback used to return the result. If the operation is successful, **err** is **0** and **data** is the P2P link information. If the operation fails, **err** is not **0**. |

**Example**

```
import wifi from '@ohos.wifi';

wifi.getP2pLinkedInfo((err, data:wifi.WifiP2pLinkedInfo) => {
   if (err) {
       console.error("get p2p linked info error");
       return;
   }
  console.info("get wifi p2p linked info: " + JSON.stringify(data));
});

wifi.getP2pLinkedInfo().then(data => {
  console.info("get wifi p2p linked info: " + JSON.stringify(data));
});
```

#### wifi.getCurrentGroup(deprecated)

getCurrentGroup(): Promise<WifiP2pGroupInfo>

Obtains the current P2P group information. This API uses a promise to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.getCurrentGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetcurrentgroup) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO and ohos.permission.LOCATION

**System capability**: SystemCapability.Communication.WiFi.P2P

**Return value**

| Type | Description |
| --- | --- |
| Promise<[WifiP2pGroupInfo](#wifip2pgroupinfodeprecated)> | Promise used to return the P2P group information obtained. |

#### wifi.getCurrentGroup(deprecated)

getCurrentGroup(callback: AsyncCallback<WifiP2pGroupInfo>): void

Obtains the current P2P group information. This API uses an asynchronous callback to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.getCurrentGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetcurrentgroup-1) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO and ohos.permission.LOCATION

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[WifiP2pGroupInfo](#wifip2pgroupinfodeprecated)> | Yes | Callback used to return the result. If the operation is successful, **err** is **0** and **data** is the group information obtained. If the operation fails, **err** is not **0**. |

**Example**

```
import wifi from '@ohos.wifi';

wifi.getCurrentGroup((err, data:wifi.WifiP2pGroupInfo) => {
   if (err) {
       console.error("get current P2P group error");
       return;
   }
  console.info("get current P2P group: " + JSON.stringify(data));
});

wifi.getCurrentGroup().then(data => {
  console.info("get current P2P group: " + JSON.stringify(data));
});
```

#### wifi.getP2pPeerDevices(deprecated)

getP2pPeerDevices(): Promise<WifiP2pDevice[]>

Obtains the P2P peer device list. This API uses a promise to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.getP2pPeerDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetp2ppeerdevices) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO and ohos.permission.LOCATION

**System capability**: SystemCapability.Communication.WiFi.P2P

**Return value**

| Type | Description |
| --- | --- |
| Promise<[WifiP2pDevice](#wifip2pdevicedeprecated)[]> | Promise used to return the peer device list. |

#### wifi.getP2pPeerDevices(deprecated)

getP2pPeerDevices(callback: AsyncCallback<WifiP2pDevice[]>): void

Obtains the P2P peer device list. This API uses an asynchronous callback to return the result.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.getP2pPeerDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagergetp2ppeerdevices-1) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO and ohos.permission.LOCATION

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[WifiP2pDevice](#wifip2pdevicedeprecated)[]> | Yes | Callback used to return the result. If the operation is successful, **err** is **0** and **data** is the peer device list obtained. If the operation fails, **err** is not **0**. |

**Example**

```
import wifi from '@ohos.wifi';

wifi.getP2pPeerDevices((err, data:wifi.WifiP2pDevice) => {
   if (err) {
       console.error("get P2P peer devices error");
       return;
   }
  console.info("get P2P peer devices: " + JSON.stringify(data));
});

wifi.getP2pPeerDevices().then(data => {
  console.info("get P2P peer devices: " + JSON.stringify(data));
});
```

#### WifiP2pDevice(deprecated)

Represents the P2P device information.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [WifiP2pDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifip2pdevice) instead.

**System capability**: SystemCapability.Communication.WiFi.P2P

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| deviceName | string | No | No | Device name. |
| deviceAddress | string | No | No | MAC address of the device. |
| primaryDeviceType | string | No | No | Type of the primary device. |
| deviceStatus | [P2pDeviceStatus](#p2pdevicestatusdeprecated) | No | No | Device status. |
| groupCapabilitys | number | No | No | Group capability, in the form of bitmask. |

#### P2pDeviceStatus(deprecated)

Enumerates the P2P device states.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [P2pDeviceStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#p2pdevicestatus) instead.

**System capability**: SystemCapability.Communication.WiFi.P2P

| Name | Value | Description |
| --- | --- | --- |
| CONNECTED | 0 | Connected. |
| INVITED | 1 | Invited. |
| FAILED | 2 | Failed. |
| AVAILABLE | 3 | Available. |
| UNAVAILABLE | 4 | Unavailable. |

#### wifi.createGroup(deprecated)

createGroup(config: WifiP2PConfig): boolean

Creates a P2P group.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.createGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagercreategroup) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [WifiP2PConfig](#wifip2pconfigdeprecated) | Yes | Group configuration. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if the operation is successful; returns **false** otherwise. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  let config:wifi.WifiP2PConfig = {
    deviceAddress: "****",
    netId: 0,
    passphrase: "*****",
    groupName: "****",
    goBand: 0
  }
  wifi.createGroup(config);
  
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### WifiP2PConfig(deprecated)

Represents P2P group configuration.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [WifiP2PConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifip2pconfig) instead.

**System capability**: SystemCapability.Communication.WiFi.P2P

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| deviceAddress | string | No | No | Device address. |
| netId | number | No | No | Network ID. The value **-1** indicates a temporary group, and **-2** indicates a persistent group. |
| passphrase | string | No | No | Passphrase of the group. |
| groupName | string | No | No | Group name. |
| goBand | [GroupOwnerBand](#groupownerbanddeprecated) | No | No | Frequency band of the group. |

#### GroupOwnerBand(deprecated)

Enumerates the P2P group frequency bands.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [GroupOwnerBand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#groupownerband) instead.

**System capability**: SystemCapability.Communication.WiFi.P2P

| Name | Value | Description |
| --- | --- | --- |
| GO_BAND_AUTO | 0 | Auto. |
| GO_BAND_2GHZ | 1 | 2 GHz. |
| GO_BAND_5GHZ | 2 | 5 GHz. |

#### wifi.removeGroup(deprecated)

removeGroup(): boolean

Removes this P2P group.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.removeGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagerremovegroup) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if the operation is successful; returns **false** otherwise. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  wifi.removeGroup();
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.p2pConnect(deprecated)

p2pConnect(config: WifiP2PConfig): boolean

Sets up a P2P connection.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.p2pConnect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagerp2pconnect) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO and ohos.permission.LOCATION

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [WifiP2PConfig](#wifip2pconfigdeprecated) | Yes | P2P group configuration. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if the operation is successful; returns **false** otherwise. |

**Example**

```
import wifi from '@ohos.wifi';

let recvP2pConnectionChangeFunc = (result:wifi.WifiP2pLinkedInfo) => {
    console.info("p2p connection change receive event: " + JSON.stringify(result));
    wifi.getP2pLinkedInfo((err, data:wifi.WifiP2pLinkedInfo) => {
        if (err) {
            console.error("failed to get getP2pLinkedInfo: " + JSON.stringify(err));
            return;
        }
        console.info("get getP2pLinkedInfo: " + JSON.stringify(data));
    });
}
wifi.on("p2pConnectionChange", recvP2pConnectionChangeFunc);

let recvP2pDeviceChangeFunc = (result:wifi.WifiP2pDevice) => {
    console.info("p2p device change receive event: " + JSON.stringify(result));
}
wifi.on("p2pDeviceChange", recvP2pDeviceChangeFunc);

let recvP2pPeerDeviceChangeFunc = (result:wifi.WifiP2pDevice[]) => {
    console.info("p2p peer device change receive event: " + JSON.stringify(result));
    wifi.getP2pPeerDevices((err, data:wifi.WifiP2pDevice[]) => {
        if (err) {
            console.error('failed to get peer devices: ' + JSON.stringify(err));
            return;
        }
        console.info("get peer devices: " + JSON.stringify(data));
        let len = data.length;
        for (let i = 0; i < len; ++i) {
            if (data[i].deviceName === "my_test_device") {
                console.info("p2p connect to test device: " + data[i].deviceAddress);
                let config:wifi.WifiP2PConfig = {
                    deviceAddress:data[i].deviceAddress,
                    netId:-2,
                    passphrase:"",
                    groupName:"",
                    goBand:0,
                }
                wifi.p2pConnect(config);
            }
        }
    });
}
wifi.on("p2pPeerDeviceChange", recvP2pPeerDeviceChangeFunc);

let recvP2pPersistentGroupChangeFunc = () => {
    console.info("p2p persistent group change receive event");

    wifi.getCurrentGroup((err, data:wifi.WifiP2pGroupInfo) => {
        if (err) {
            console.error('failed to get current group: ' + JSON.stringify(err));
            return;
        }
        console.info("get current group: " + JSON.stringify(data));
    });
}
wifi.on("p2pPersistentGroupChange", recvP2pPersistentGroupChangeFunc);

setTimeout(() => {wifi.off("p2pConnectionChange", recvP2pConnectionChangeFunc);}, 125 * 1000);
setTimeout(() => {wifi.off("p2pDeviceChange", recvP2pDeviceChangeFunc);}, 125 * 1000);
setTimeout(() => {wifi.off("p2pPeerDeviceChange", recvP2pPeerDeviceChangeFunc);}, 125 * 1000);
setTimeout(() => {wifi.off("p2pPersistentGroupChange", recvP2pPersistentGroupChangeFunc);}, 125 * 1000);
console.info("start discover devices -> " + wifi.startDiscoverDevices());
```

#### wifi.p2pCancelConnect(deprecated)

p2pCancelConnect(): boolean

Cancels this P2P connection.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.p2pCancelConnect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagerp2pcancelconnect) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if the operation is successful; returns **false** otherwise. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  wifi.p2pCancelConnect();
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.startDiscoverDevices(deprecated)

startDiscoverDevices(): boolean

Starts to discover devices.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.startDiscoverDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagerstartdiscoverdevices) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO and ohos.permission.LOCATION

**System capability**: SystemCapability.Communication.WiFi.P2P

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if the operation is successful; returns **false** otherwise. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  wifi.startDiscoverDevices();
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### wifi.stopDiscoverDevices(deprecated)

stopDiscoverDevices(): boolean

Stops discovering devices.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.stopDiscoverDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanagerstopdiscoverdevices) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether the device discovery is stopped successfully. **true** if the operation is successful; **false** otherwise. |

**Example**

```
import wifi from '@ohos.wifi';

try {
  wifi.stopDiscoverDevices();
}catch(error){
  console.error("failed:" + JSON.stringify(error));
}
```

#### WifiP2pGroupInfo(deprecated)

Represents the P2P group information.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [WifiP2pGroupInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifip2pgroupinfo) instead.

**System capability**: SystemCapability.Communication.WiFi.P2P

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isP2pGo | boolean | No | No | Whether the device is the group owner. The value **true** indicates that the device is the group owner, and the value **false** indicates the opposite. |
| ownerInfo | [WifiP2pDevice](#wifip2pdevicedeprecated) | No | No | Device information of the group. |
| passphrase | string | No | No | Passphrase of the group. |
| interface | string | No | No | Interface name. |
| groupName | string | No | No | Group name. |
| networkId | number | No | No | Network ID. |
| frequency | number | No | No | Frequency of the group, in MHz. |
| clientDevices | [WifiP2pDevice](#wifip2pdevicedeprecated)[] | No | No | List of connected devices. |
| goIpAddress | string | No | No | IP address of the group. |

#### wifi.on('wifiStateChange')(deprecated)

on(type: 'wifiStateChange', callback: Callback<number>): void

Subscribes to Wi-Fi status change events.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageronwifistatechange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **wifiStateChange**. |
| callback | Callback<number> | Yes | Callback for status changes. |

**WLAN states**

| Value | Description |
| --- | --- |
| 0 | Deactivated |
| 1 | Activated |
| 2 | Activating |
| 3 | Deactivating |

#### wifi.off('wifiStateChange')(deprecated)

off(type: 'wifiStateChange', callback?: Callback<number>): void

Unsubscribes from Wi-Fi status change events.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageroffwifistatechange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **wifiStateChange**. |
| callback | Callback<number> | No | Callback to unregister. If this parameter is not specified, all callbacks for the specified event will be unregistered. |

**Example**

```
import wifi from '@ohos.wifi';

let recvPowerNotifyFunc = (result:number) => {
    console.info("Receive power state change event: " + result);
}

// Register an event.
wifi.on("wifiStateChange", recvPowerNotifyFunc);

// Unregister an event.
wifi.off("wifiStateChange", recvPowerNotifyFunc);
```

#### wifi.on('wifiConnectionChange')(deprecated)

on(type: 'wifiConnectionChange', callback: Callback<number>): void

Subscribes to Wi-Fi connection status change events.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageronwificonnectionchange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **wifiConnectionChange**. |
| callback | Callback<number> | Yes | Callback for status changes. |

**WLAN connection states**

| Value | Description |
| --- | --- |
| 0 | Disconnected. |
| 1 | Connected. |

#### wifi.off('wifiConnectionChange')(deprecated)

off(type: 'wifiConnectionChange', callback?: Callback<number>): void

Unsubscribes from Wi-Fi connection status change events.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageroffwificonnectionchange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **wifiConnectionChange**. |
| callback | Callback<number> | No | Callback to unregister. If this parameter is not specified, all callbacks for the specified event will be unregistered. |

**Example**

```
import wifi from '@ohos.wifi';

let recvWifiConnectionChangeFunc = (result:number) => {
    console.info("Receive wifi connection change event: " + result);
}

// Register an event.
wifi.on("wifiConnectionChange", recvWifiConnectionChangeFunc);

// Unregister an event.
wifi.off("wifiConnectionChange", recvWifiConnectionChangeFunc);
```

#### wifi.on('wifiScanStateChange')(deprecated)

on(type: 'wifiScanStateChange', callback: Callback<number>): void

Subscribes to WLAN scan state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageronwifiscanstatechange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **wifiScanStateChange**. |
| callback | Callback<number> | Yes | Callback for status changes. |

**WLAN scan states**

| Value | Description |
| --- | --- |
| 0 | Scan failed. |
| 1 | Scan successful. |

#### wifi.off('wifiScanStateChange')(deprecated)

off(type: 'wifiScanStateChange', callback?: Callback<number>): void

Unsubscribes from WLAN scan state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageroffwifiscanstatechange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **wifiScanStateChange**. |
| callback | Callback<number> | No | Callback to unregister. If this parameter is not specified, all callbacks for the specified event will be unregistered. |

**Example**

```
import wifi from '@ohos.wifi';

let recvWifiScanStateChangeFunc = (result:number) => {
    console.info("Receive Wifi scan state change event: " + result);
}

// Register an event.
wifi.on("wifiScanStateChange", recvWifiScanStateChangeFunc);

// Unregister an event.
wifi.off("wifiScanStateChange", recvWifiScanStateChangeFunc);
```

#### wifi.on('wifiRssiChange')(deprecated)

on(type: 'wifiRssiChange', callback: Callback<number>): void

Subscribes to RSSI changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageronwifirssichange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **wifiRssiChange**. |
| callback | Callback<number> | Yes | Callback used to return the RSSI, in dBm. |

#### wifi.off('wifiRssiChange')(deprecated)

off(type: 'wifiRssiChange', callback?: Callback<number>): void

Unsubscribes from RSSI changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageroffwifirssichange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.STA

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **wifiRssiChange**. |
| callback | Callback<number> | No | Callback to unregister. If this parameter is not specified, all callbacks for the specified event will be unregistered. |

**Example**

```
import wifi from '@ohos.wifi';

let recvWifiRssiChangeFunc = (result:number) => {
    console.info("Receive wifi rssi change event: " + result);
}

// Register an event.
wifi.on("wifiRssiChange", recvWifiRssiChangeFunc);

// Unregister an event.
wifi.off("wifiRssiChange", recvWifiRssiChangeFunc);
```

#### wifi.on('hotspotStateChange')(deprecated)

on(type: 'hotspotStateChange', callback: Callback<number>): void

Subscribes to hotspot state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageronhotspotstatechange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.AP.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **hotspotStateChange**. |
| callback | Callback<number> | Yes | Callback for status changes. |

**Hotspot states**

| Value | Description |
| --- | --- |
| 0 | Deactivated |
| 1 | Activated |
| 2 | Activating |
| 3 | Deactivating |

**Example**

```
import wifi from '@ohos.wifi';

let recvHotspotStateChangeFunc = (result:number) => {
    console.info("Receive hotspot state change event: " + result);
}

// Register an event.
wifi.on("hotspotStateChange", recvHotspotStateChangeFunc);

// Unregister an event.
wifi.off("hotspotStateChange", recvHotspotStateChangeFunc);
```

#### wifi.off('hotspotStateChange')(deprecated)

off(type: 'hotspotStateChange', callback?: Callback<number>): void

Unsubscribes from hotspot state changes.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageroffhotspotstatechange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.AP.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **hotspotStateChange**. |
| callback | Callback<number> | No | Callback to unregister. If this parameter is not specified, all callbacks for the specified event will be unregistered. |

#### wifi.on('p2pStateChange')(deprecated)

on(type: 'p2pStateChange', callback: Callback<number>): void

Subscribes to P2P state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageronp2pstatechange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pStateChange**. |
| callback | Callback<number> | Yes | Callback for status changes. |

**P2P states**

| Value | Description |
| --- | --- |
| 1 | Available |
| 2 | Opening |
| 3 | Opened |
| 4 | Closing |
| 5 | Closed |

#### wifi.off('p2pStateChange')(deprecated)

off(type: 'p2pStateChange', callback?: Callback<number>): void

Unsubscribes from P2P state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [wifiManager.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageroffp2pstatechange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pStateChange**. |
| callback | Callback<number> | No | Callback to unregister. If this parameter is not specified, all callbacks for the specified event will be unregistered. |

**Example**

```
import wifi from '@ohos.wifi';

let recvP2pStateChangeFunc = (result:number) => {
    console.info("Receive p2p state change event: " + result);
}

// Register an event.
wifi.on("p2pStateChange", recvP2pStateChangeFunc);

// Unregister an event.
wifi.off("p2pStateChange", recvP2pStateChangeFunc);
```

#### wifi.on('p2pConnectionChange')(deprecated)

on(type: 'p2pConnectionChange', callback: Callback<WifiP2pLinkedInfo>): void

Subscribes to P2P connection state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageronp2pconnectionchange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pConnectionChange**. |
| callback | Callback<[WifiP2pLinkedInfo](#wifip2plinkedinfodeprecated)> | Yes | Callback for status changes. |

#### wifi.off('p2pConnectionChange')(deprecated)

off(type: 'p2pConnectionChange', callback?: Callback<WifiP2pLinkedInfo>): void

Unsubscribes from P2P connection state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageroffp2pconnectionchange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pConnectionChange**. |
| callback | Callback<[WifiP2pLinkedInfo](#wifip2plinkedinfodeprecated)> | No | Callback to unregister. If this parameter is not specified, all callbacks for the specified event will be unregistered. |

**Example**

```
import wifi from '@ohos.wifi';

let recvP2pConnectionChangeFunc = (result:wifi.WifiP2pLinkedInfo) => {
    console.info("Receive p2p connection change event: " + result);
}

// Register an event.
wifi.on("p2pConnectionChange", recvP2pConnectionChangeFunc);

// Unregister an event.
wifi.off("p2pConnectionChange", recvP2pConnectionChangeFunc);
```

#### wifi.on('p2pDeviceChange')(deprecated)

on(type: 'p2pDeviceChange', callback: Callback<WifiP2pDevice>): void

Subscribes to P2P device state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageronp2pdevicechange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO and ohos.permission.LOCATION

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pDeviceChange**. |
| callback | Callback<[WifiP2pDevice](#wifip2pdevicedeprecated)> | Yes | Callback for status changes. |

#### wifi.off('p2pDeviceChange')(deprecated)

off(type: 'p2pDeviceChange', callback?: Callback<WifiP2pDevice>): void

Unsubscribes from P2P device state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageroffp2pdevicechange) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pDeviceChange**. |
| callback | Callback<[WifiP2pDevice](#wifip2pdevicedeprecated)> | No | Callback to unregister. If this parameter is not specified, all callbacks for the specified event will be unregistered. |

**Example**

```
import wifi from '@ohos.wifi';

let recvP2pDeviceChangeFunc = (result:wifi.WifiP2pDevice) => {
    console.info("Receive p2p device change event: " + result);
}

// Register an event.
wifi.on("p2pDeviceChange", recvP2pDeviceChangeFunc);

// Unregister an event.
wifi.off("p2pDeviceChange", recvP2pDeviceChangeFunc);
```

#### wifi.on('p2pPeerDeviceChange')(deprecated)

on(type: 'p2pPeerDeviceChange', callback: Callback<WifiP2pDevice[]>): void

Subscribes to P2P peer device state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageronp2ppeerdevicechange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO and ohos.permission.LOCATION

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pPeerDeviceChange**. |
| callback | Callback<[WifiP2pDevice](#wifip2pdevicedeprecated)[]> | Yes | Callback for status changes. |

#### wifi.off('p2pPeerDeviceChange')(deprecated)

off(type: 'p2pPeerDeviceChange', callback?: Callback<WifiP2pDevice[]>): void

Unsubscribes from P2P peer device state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageroffp2ppeerdevicechange) instead.

**Required permissions**: ohos.permission.LOCATION

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pPeerDeviceChange**. |
| callback | Callback<[WifiP2pDevice](#wifip2pdevicedeprecated)[]> | No | Callback to unregister. If this parameter is not specified, all callbacks for the specified event will be unregistered. |

**Example**

```
import wifi from '@ohos.wifi';

let recvP2pPeerDeviceChangeFunc = (result:wifi.WifiP2pDevice[]) => {
    console.info("Receive p2p peer device change event: " + result);
}

// Register an event.
wifi.on("p2pPeerDeviceChange", recvP2pPeerDeviceChangeFunc);

// Unregister an event.
wifi.off("p2pPeerDeviceChange", recvP2pPeerDeviceChangeFunc);
```

#### wifi.on('p2pPersistentGroupChange')(deprecated)

on(type: 'p2pPersistentGroupChange', callback: Callback<void>): void

Subscribes to P2P persistent group state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageronp2ppersistentgroupchange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pPersistentGroupChange**. |
| callback | Callback<void> | Yes | Callback for status changes. |

#### wifi.off('p2pPersistentGroupChange')(deprecated)

off(type: 'p2pPersistentGroupChange', callback?: Callback<void>): void

Unsubscribes from P2P persistent group state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageroffp2ppersistentgroupchange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pPersistentGroupChange**. |
| callback | Callback<void> | No | Callback to unregister. If this parameter is not specified, all callbacks for the specified event will be unregistered. |

**Example**

```
import wifi from '@ohos.wifi';

let recvP2pPersistentGroupChangeFunc = (result:void) => {
    console.info("Receive p2p persistent group change event: " + result);
}

// Register an event.
wifi.on("p2pPersistentGroupChange", recvP2pPersistentGroupChangeFunc);

// Unregister an event.
wifi.off("p2pPersistentGroupChange", recvP2pPersistentGroupChangeFunc);
```

#### wifi.on('p2pDiscoveryChange')(deprecated)

on(type: 'p2pDiscoveryChange', callback: Callback<number>): void

Subscribes to P2P device discovery state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageronp2pdiscoverychange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pDiscoveryChange**. |
| callback | Callback<number> | Yes | Callback for status changes. |

**P2P discovered device states**

| Value | Description |
| --- | --- |
| 0 | Initial state. |
| 1 | Discovered. |

#### wifi.off('p2pDiscoveryChange')(deprecated)

off(type: 'p2pDiscoveryChange', callback?: Callback<number>): void

Unsubscribes from P2P device discovery state changes.

Before calling this API, you can call [wifiManager.isWlanSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageriswlansupported) to check whether the device supports Wi-Fi.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [wifiManager.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager#wifimanageroffp2pdiscoverychange) instead.

**Required permissions**: ohos.permission.GET_WIFI_INFO

**System capability**: SystemCapability.Communication.WiFi.P2P

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which has a fixed value of **p2pDiscoveryChange**. |
| callback | Callback<number> | No | Callback to unregister. If this parameter is not specified, all callbacks for the specified event will be unregistered. |

**Example**

```
import wifi from '@ohos.wifi';

let recvP2pDiscoveryChangeFunc = (result:number) => {
    console.info("Receive p2p discovery change event: " + result);
}

// Register an event.
wifi.on("p2pDiscoveryChange", recvP2pDiscoveryChangeFunc);

// Unregister an event.
wifi.off("p2pDiscoveryChange", recvP2pDiscoveryChangeFunc);
```
