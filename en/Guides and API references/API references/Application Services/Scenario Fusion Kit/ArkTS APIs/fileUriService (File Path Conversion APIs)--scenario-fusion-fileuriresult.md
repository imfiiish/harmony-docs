---
title: "fileUriService (File Path Conversion APIs)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-fileuriresult
fileName: scenario-fusion-fileuriresult
lang: en
section: "Guides and API references > API references > Application Services > Scenario Fusion Kit > ArkTS APIs"
updated: "2026-12-02 11:54:57"
---
# fileUriService (File Path Conversion APIs)

This module provides capabilities for converting file paths in upgrade or clone scenarios for HarmonyOS 4 or earlier and HarmonyOS 5 or later.

**Since:** 5.0.2(14)

#### Modules to Import

```
import { fileUriService } from '@kit.ScenarioFusionKit';
```

#### FileUriResult

Provides an object for file path conversion in convergent scenarios.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScenarioFusionComponent.FileUriService

**Since:** 5.0.2(14)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sourceUri | string | No | No | Source file path. |
| targetUri | string | No | No | Target file path. |
| targetType | [TargetType](#targettype) | No | No | File type enumeration. |

#### TargetType

Defines the supported file types for the object URI.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScenarioFusionComponent.FileUriService

**Since:** 5.0.2(14)

| Name | Value | Description |
| --- | --- | --- |
| UNKNOWN | 0 | Unknown file type. |
| MEDIA | 1 | Media file. |
| FILE | 2 | File management file. |

#### convertFileUris

convertFileUris(sourceFileUris: Array<string>): Promise<Array<FileUriResult>>

Obtains the URI information of the files for which the paths need to be converted. This method returns the result asynchronously through a promise.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.ScenarioFusionComponent.FileUriService

**Device behavior differences:** This API is supported on phones, tablets, TVs, and cars. On other devices, it returns error code 801.

**Since:** 5.0.2(14)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sourceFileUris | Array<string> | Yes | URI information list of the file paths to be converted. The list can contain 1 to 100 records. If the number of records is out of range, error code 401 will be returned. If the original file path contains Chinese characters, the URI will be percent-encoded. Direct conversion may result in invalid paths. Use **decodeURI** to decode the URI before calling this API. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<Array<[FileUriResult](#fileuriresult)>> | Promise used to return a [FileUriResult](#fileuriresult) object. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example:**

```
import { fileUriService } from '@kit.ScenarioFusionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // '/storage/emulated/0/Pictures/test.gif' indicates the file path of test.gif.
  let sourceFileUris: Array<string> =
    ['100', 'content://media/external/files/10', '/storage/emulated/0/Pictures/test.gif',
      '/storage/emulated/0/media/com.test/test.mp4'];
  fileUriService.convertFileUris(sourceFileUris).then(result => {
    hilog.info(0x0000, 'testTag', 'succeeded in converting file uris');
    result.forEach(data => {
      switch (data.targetType) {
        case fileUriService.TargetType.UNKNOWN:
          hilog.info(0x0000, 'testTag', 'input uri or path is not exist');
          break;
        case fileUriService.TargetType.MEDIA:
          hilog.info(0x0000, 'testTag', 'converted media uri: %{public}s', data.targetUri);
          break;
        case fileUriService.TargetType.FILE:
          // If the input path actually exists, targetUri in the result will be the converted URI.
          // Otherwise, targetUri is the same as the input path value without conversion, and targetType is UNKNOWN.
          hilog.info(0x0000, 'testTag', 'converted file path: %{public}s', data.targetUri);
          break;
      }
    });
  }).catch((error: BusinessError) => {
    hilog.error(0x0000, 'testTag', 'Promise error: %{public}d %{public}s', error.code, error.message);
  });
} catch (error) {
  hilog.error(0x0000, 'testTag', 'Failed to convert file uris, failReason: %{public}d %{public}s', error.code, error.message);
}
```
