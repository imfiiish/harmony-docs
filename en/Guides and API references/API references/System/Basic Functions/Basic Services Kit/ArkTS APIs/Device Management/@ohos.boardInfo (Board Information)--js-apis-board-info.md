---
title: "@ohos.boardInfo (Board Information)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-board-info
fileName: js-apis-board-info
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > ArkTS APIs > Device Management"
updated: "2026-12-02 12:02:19"
---
# @ohos.boardInfo (Board Information)

This module provides APIs for querying board-level hardware information. supporting the retrieval of hardware information such as CPU, mainboard, and BIOS. It applies to scenarios such as device identification, asset management, and compatibility judgment. You cannot configure this information.

The initial APIs of this module are supported since API version 26.0.1. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module start a temporary process during execution, which may cause blocking when the system load is high. To ensure the responsiveness of the app main thread, do not call these APIs in the main thread. Hardware information varies by device and remains fixed, so you can cache it locally after the first retrieval to avoid repeated retrieval and improve performance.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { boardInfo } from '@kit.BasicServicesKit';
```

#### Constants

**System capability:** SystemCapability.Startup.BoardInfo

**Model restriction:** The APIs of this module can be used only in the stage model.

**Required permissions**: The items in the table below require different system capabilities.

**Since:** 26.0.1

| Name | Type | Read-Only | Description |
| --- | --- | --- | --- |
| cpuId | string | Yes | CPU ID. Example: **AA AA AA AA 00 00 00 00** (hexadecimal string) |
| cpuArch | string | Yes | CPU architecture. Example: **aarch64** |
| cpuVendor | string | Yes | CPU vendor information. Example: **HISILICON** |
| boardSn | string | Yes | Mainboard serial number. **Required permission:** ohos.permission.ACCESS_BOARD_INFO Example: **0123456789ABCDEF** |
| boardVendor | string | Yes | Mainboard vendor. Example: **HUAWEI** |
| boardName | string | Yes | Mainboard product name. Example: **HAD-PCB** |
| biosVendor | string | Yes | BIOS vendor. Example: **HUAWEI** |
| biosVersion | string | Yes | BIOS version. Example: **1.00** |
| biosDate | string | Yes | BIOS release date. Example: **2026/01/01 08:00:00** |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Example**

```
import { boardInfo } from '@kit.BasicServicesKit';

let cpuId: string = boardInfo.cpuId;
// Output: the value of boardInfo cpuId is :AA AA AA AA 00 00 00 00
console.info('the value of boardInfo cpuId is :' + cpuId);

let cpuArch: string = boardInfo.cpuArch;
// Output: the value of boardInfo cpuArch is :aarch64
console.info('the value of boardInfo cpuArch is :' + cpuArch);

let cpuVendor: string = boardInfo.cpuVendor;
// Output: the value of boardInfo cpuVendor is :HISILICON
console.info('the value of boardInfo cpuVendor is :' + cpuVendor);

let boardSn: string = boardInfo.boardSn;
// Output: the value of boardInfo boardSn is :0123456789ABCDEF
console.info('the value of boardInfo boardSn is :' + boardSn);

let boardVendor: string = boardInfo.boardVendor;
// Output: the value of boardInfo boardVendor is :HUAWEI
console.info('the value of boardInfo boardVendor is :' + boardVendor);

let boardName: string = boardInfo.boardName;
// Output: the value of boardInfo boardName is :HAD-PCB
console.info('the value of boardInfo boardName is :' + boardName);

let biosVendor: string = boardInfo.biosVendor;
// Output: the value of boardInfo biosVendor is :HUAWEI
console.info('the value of boardInfo biosVendor is :' + biosVendor);

let biosVersion: string = boardInfo.biosVersion;
// Output: the value of boardInfo biosVersion is :1.00
console.info('the value of boardInfo biosVersion is :' + biosVersion);

let biosDate: string = boardInfo.biosDate;
// Output result: the value of boardInfo biosDate is :2026/01/01 08:00:00
console.info('the value of boardInfo biosDate is :' + biosDate);
```
