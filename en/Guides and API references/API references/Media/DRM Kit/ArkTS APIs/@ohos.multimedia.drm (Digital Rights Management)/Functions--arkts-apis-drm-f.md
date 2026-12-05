---
title: "Functions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-f
fileName: arkts-apis-drm-f
lang: en
section: "Guides and API references > API references > Media > DRM Kit > ArkTS APIs > @ohos.multimedia.drm (Digital Rights Management)"
updated: "2026-12-02 11:54:00"
---
# Functions

The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { drm } from '@kit.DrmKit';
```

#### drm.createMediaKeySystem

createMediaKeySystem(name: string): MediaKeySystem

Creates a MediaKeySystem instance. A maximum of 64 MediaKeySystem instances can be created. If the number of MediaKeySystem instances exceeds this limit, error code 24700103 will be reported. You are advised to call the [destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysystem#destroy) API in a timely manner to release MediaKeySystem instances that are no longer used.

**Atomic service API:** This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.Multimedia.Drm.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| name | string | Yes | DRM solution name. You can obtain the DRM solution name supported by the device through the [drm.getMediaKeySystems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-f#drmgetmediakeysystems12) API, for example, **com.wiseplay.drm**. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaKeySystem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysystem) | MediaKeySystem instance. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [DRM Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drm).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possibly because: 1.Mandatory parameters are left unspecified. 2.Parameter verification failed. |
| 24700101 | All unknown errors. |
| 24700103 | Meet max MediaKeySystem num limit. |
| 24700201 | Fatal service error, for example, service died. |

**Example**

```
import { drm } from '@kit.DrmKit';
// name indicates the DRM solution name. You can obtain the DRM solution name supported by the device through the drm.getMediaKeySystems API, for example, **com.wiseplay.drm**.
let name = 'com.wiseplay.drm';
let mediaKeySystem: drm.MediaKeySystem = drm.createMediaKeySystem(name);
console.info(`createMediaKeySystem success, name: ${name}`);
```

#### drm.isMediaKeySystemSupported

isMediaKeySystemSupported(name: string): boolean

Checks whether the device supports the specified DRM solution.

**Atomic service API:** This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.Multimedia.Drm.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| name | string | Yes | Name of the DRM solution, with a maximum length of 4096 bytes. The name of the DRM solution supported by the device can be obtained through the [drm.getMediaKeySystems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-f#drmgetmediakeysystems12) API, for example, "com.wiseplay.drm". |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether the specified DRM solution is supported. The value **true** indicates yes, and the value **false** indicates no. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [DRM Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drm).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possibly because: 1.Mandatory parameters are left unspecified. 2.Parameter verification failed, the param name's length is zero or too big(exceeds 4096 Bytes). |
| 24700101 | All unknown errors. |
| 24700201 | Fatal service error, for example, service died. |

**Example**

```
import { drm } from '@kit.DrmKit';

let supported: boolean = drm.isMediaKeySystemSupported('com.wiseplay.drm');
console.info("isMediaKeySystemSupported: ", supported);
```

#### drm.isMediaKeySystemSupported

isMediaKeySystemSupported(name: string, mimeType: string): boolean

Checks whether the device supports the specified DRM solution and MIME type.

**Atomic service API:** This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.Multimedia.Drm.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| name | string | Yes | DRM solution name. Since API version 12, the DRM solution names supported by the device, such as "com.wiseplay.drm", can be obtained through the [drm.getMediaKeySystems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-f#drmgetmediakeysystems12) interface. |
| mimeType | string | Yes | MIME type. The supported MIME types depend on the DRM solution. For example, video/avc and video/hevc. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether the specified DRM solution and MIME type are supported. If both are supported, **true** is returned. Otherwise, **false** is returned. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [DRM Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drm).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possibly because: 1.Mandatory parameters are left unspecified. 2.Incorrect parameter types. 3.Parameter verification failed. |
| 24700101 | All unknown errors. |
| 24700201 | Fatal service error, for example, service died. |

**Example**

```
import { drm } from '@kit.DrmKit';

let supported: boolean = drm.isMediaKeySystemSupported('com.wiseplay.drm', 'video/avc');
console.info("isMediaKeySystemSupported: ", supported);
```

#### drm.isMediaKeySystemSupported

isMediaKeySystemSupported(name: string, mimeType: string, level: ContentProtectionLevel): boolean

Checks whether the device supports the specified DRM solution, media type, and content protection level.

**Atomic service API:** This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.Multimedia.Drm.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| name | string | Yes | DRM solution name. You can obtain the DRM solution name supported by the device through the [drm.getMediaKeySystems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-f#drmgetmediakeysystems12) API, for example, **com.wiseplay.drm**. |
| mimeType | string | Yes | MIME type. The supported MIME types depend on the DRM solution. |
| level | [ContentProtectionLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-e#contentprotectionlevel) | Yes | Content protection level used to specify the security protection degree of DRM content. Different levels correspond to different decryption capabilities and security requirements. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether the specified DRM solution, MIME type, and content protection level are supported. If all of them are supported, **true** is returned. Otherwise, **false** is returned. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [DRM Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drm).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Possibly because: 1.Mandatory parameters are left unspecified. 2.Incorrect parameter types. 3.Parameter verification failed. |
| 24700101 | All unknown errors. |
| 24700201 | Fatal service error, for example, service died. |

**Example**

```
import { drm } from '@kit.DrmKit';

let supported: boolean = drm.isMediaKeySystemSupported('com.wiseplay.drm', 'video/avc', drm.ContentProtectionLevel.CONTENT_PROTECTION_LEVEL_SW_CRYPTO);
console.info("isMediaKeySystemSupported: ", supported);
```

#### drm.getMediaKeySystemUuid12+

getMediaKeySystemUuid(name: string): string

Obtains the UUID of the DRM content protection system supported by the specified DRM solution.

**Atomic service API:** This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.Multimedia.Drm.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| name | string | Yes | DRM solution name. You can obtain the DRM solution name supported by the device through the [drm.getMediaKeySystems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-f#drmgetmediakeysystems12) API, for example, **com.wiseplay.drm**. |

**Return value**

| Type | Description |
| --- | --- |
| string | UUID of the DRM content protection system. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [DRM Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drm).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed.Possibly because: 1.Mandatory parameters are left unspecified. 2.Parameter verification failed. |
| 24700101 | All unknown errors. |
| 24700201 | Fatal service error, for example, service died. |

**Example**

```
import { drm } from '@kit.DrmKit';

let uuid: string = drm.getMediaKeySystemUuid('com.wiseplay.drm');
console.info("getMediaKeySystemUuid: ", uuid);
```

#### drm.getMediaKeySystems12+

getMediaKeySystems(): MediaKeySystemDescription[]

Obtains the list of plugins supported by the device.

**Atomic service API:** This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.Multimedia.Drm.Core

**Return value**

| Type | Description |
| --- | --- |
| [MediaKeySystemDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-i#mediakeysystemdescription12)[] | List of plugin information supported by the device. |

**Error codes**

For details about the error codes, see [DRM Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drm).

| ID | Error Message |
| --- | --- |
| 24700101 | All unknown errors. |
| 24700201 | Fatal service error, for example, service died. |

**Example**

```
import { drm } from '@kit.DrmKit';

let description: drm.MediaKeySystemDescription[] = drm.getMediaKeySystems();
// Verify the returned result. description indicates the plugin information list, including the plugin names and unique IDs.
if (description.length > 0) {
  console.info(`getMediaKeySystems success, count: ${description.length}`);
  for (let i = 0; i < description.length; i++) {
    console.info(`name: ${description[i].name}, uuid: ${description[i].uuid}`);
  }
} else {
  console.info('No DRM system available');
}
```
