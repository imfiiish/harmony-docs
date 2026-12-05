---
title: "@ohos.systemTime (System Time and Time Zone)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-system-time
fileName: js-apis-system-time
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > ArkTS APIs > APIs No Longer Maintained"
updated: "2026-12-02 12:02:40"
---
# @ohos.systemTime (System Time and Time Zone)

The **systemTime** module provides system time and time zone features. You can use the APIs of this module to set and obtain the system time and time zone.

- The APIs of this module are no longer maintained since API version 9. You are advised to use @ohos.systemDateTime (system time and time zone).
- The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { systemTime } from '@kit.BasicServicesKit';
```

#### systemTime.getCurrentTime8+(deprecated)

getCurrentTime(isNano: boolean, callback: AsyncCallback<number>): void

Obtains the time elapsed since the Unix epoch. This API uses an asynchronous callback to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [systemDateTime.getTime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegettime10) instead.

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isNano | boolean | Yes | Whether the time to return is in nanoseconds. - **true**: The result is in nanoseconds. - **false**: The result is in milliseconds. |
| callback | AsyncCallback<number> | Yes | Callback used to return the time elapsed since the Unix epoch. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getCurrentTime(true, (error: BusinessError, time: number) => {
    if (error) {
      console.info(`Failed to get currentTime. message: ${error.message}, code: ${error.code}`);
      return;
    }
    console.info(`Succeeded in getting currentTime: ${time}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get currentTime. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getCurrentTime8+(deprecated)

getCurrentTime(callback: AsyncCallback<number>): void

Obtains the time elapsed since the Unix epoch. This API uses an asynchronous callback to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [systemDateTime.getTime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegettime10) instead.

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<number> | Yes | Callback used to return the time elapsed since the Unix epoch, in milliseconds. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getCurrentTime((error: BusinessError, time: number) => {
    if (error) {
      console.info(`Failed to get currentTime. message: ${error.message}, code: ${error.code}`);
      return;
    }
    console.info(`Succeeded in getting currentTime : ${time}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get currentTime. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getCurrentTime8+(deprecated)

getCurrentTime(isNano?: boolean): Promise<number>

Obtains the time elapsed since the Unix epoch. This API uses a promise to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [systemDateTime.getTime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegettime10) instead.

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isNano | boolean | No | Whether the return result is in nanoseconds. The default value is false. The default value is false. - true: the return result is in nanoseconds (ns). - false: the return result is in milliseconds (ms). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the time elapsed since the Unix epoch. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getCurrentTime().then((time: number) => {
    console.info(`Succeeded in getting currentTime : ${time}`);
  }).catch((error: BusinessError) => {
    console.info(`Failed to get currentTime. message: ${error.message}, code: ${error.code}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get currentTime. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getRealActiveTime8+(deprecated)

getRealActiveTime(isNano: boolean, callback: AsyncCallback<number>): void

Obtains the time elapsed since system startup, excluding the deep sleep time. This API uses an asynchronous callback to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [systemDateTime.getUptime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegetuptime10) instead.

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isNano | boolean | Yes | Whether the time to return is in nanoseconds. - **true**: The result is in nanoseconds. - **false**: The result is in milliseconds. |
| callback | AsyncCallback<number> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getRealActiveTime(true, (error: BusinessError, time: number) => {
    if (error) {
      console.info(`Failed to get real active time. message: ${error.message}, code: ${error.code}`);
      return;
    }
    console.info(`Succeeded in getting real active time : ${time}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get real active time. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getRealActiveTime8+(deprecated)

getRealActiveTime(callback: AsyncCallback<number>): void

Obtains the time elapsed since system startup, excluding the deep sleep time. This API uses an asynchronous callback to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [systemDateTime.getUptime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegetuptime10) instead.

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<number> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getRealActiveTime((error: BusinessError, time: number) => {
    if (error) {
      console.info(`Failed to get real active time. message: ${error.message}, code: ${error.code}`);
      return;
    }
    console.info(`Succeeded in getting real active time : ${time}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get real active time. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getRealActiveTime8+(deprecated)

getRealActiveTime(isNano?: boolean): Promise<number>

Obtains the time elapsed since system startup, excluding the deep sleep time. This API uses a promise to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [systemDateTime.getUptime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegetuptime10) instead.

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isNano | boolean | No | Whether the return result is in nanoseconds. The default value is **false**. - **true**: The return result is in nanoseconds (ns). - **false**: The return result is in milliseconds (ms). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the time elapsed since system startup, excluding the deep sleep time. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getRealActiveTime().then((time: number) => {
    console.info(`Succeeded in getting real active time : ${time}`);
  }).catch((error: BusinessError) => {
    console.info(`Failed to get real active time. message: ${error.message}, code: ${error.code}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get real active time. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getRealTime8+(deprecated)

getRealTime(isNano: boolean, callback: AsyncCallback<number>): void

Obtains the time elapsed since system startup, including the deep sleep time. This API uses an asynchronous callback to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [systemDateTime.getUptime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegetuptime10) instead.

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isNano | boolean | Yes | Whether the time to return is in nanoseconds. - **true**: The result is in nanoseconds. - **false**: The result is in milliseconds. |
| callback | AsyncCallback<number> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getRealTime(true, (error: BusinessError, time: number) => {
    if (error) {
      console.info(`Failed to get real time. message: ${error.message}, code: ${error.code}`);
      return;
    }
    console.info(`Succeeded in getting real time : ${time}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get real time. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getRealTime8+(deprecated)

getRealTime(callback: AsyncCallback<number>): void

Obtains the time elapsed since system startup, including the deep sleep time. This API uses an asynchronous callback to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [systemDateTime.getUptime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegetuptime10) instead.

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<number> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getRealTime((error: BusinessError, time: number) => {
    if (error) {
      console.info(`Failed to get real time. message: ${error.message}, code: ${error.code}`);
      return;
    }
    console.info(`Succeeded in getting real time : ${time}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get real time. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getRealTime8+(deprecated)

getRealTime(isNano?: boolean): Promise<number>

Obtains the time elapsed since system startup, including the deep sleep time. This API uses a promise to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [systemDateTime.getUptime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegetuptime10) instead.

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isNano | boolean | No | Whether the return result is in nanoseconds. The default value is false. The default value is false. - true: the return result is in nanoseconds (ns). - false: the return result is in milliseconds (ms). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the time elapsed since system startup, including the deep sleep time. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getRealTime().then((time: number) => {
    console.info(`Succeeded in getting real time : ${time}`);
  }).catch((error: BusinessError) => {
    console.info(`Failed to get real time. message: ${error.message}, code: ${error.code}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get real time. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getDate8+(deprecated)

getDate(callback: AsyncCallback<Date>): void

Obtains the current system date. This API uses an asynchronous callback to return the result.

Supported since API version 8 and deprecated since API version 9. You are advised to use the new Date() method instead. For details, see the document "How to Convert a Time-Format String to a Date Object".

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<Date> | Yes | Callback used to return the current system date. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getDate((error: BusinessError, date: Date) => {
    if (error) {
      console.info(`Failed to get date. message: ${error.message}, code: ${error.code}`);
      return;
    }
    console.info(`Succeeded in getting date : ${date}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get date. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getDate8+(deprecated)

getDate(): Promise<Date>

Obtains the current system date. This API uses a promise to return the result.

Supported since API version 8 and deprecated since API version 9. You are advised to use the new Date() method instead. For details, see the document "How to Convert a Time-Format String to a Date Object".

**System capability**: SystemCapability.MiscServices.Time

**Return value**

| Type | Description |
| --- | --- |
| Promise<Date> | Promise used to return the current system date. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getDate().then((date: Date) => {
    console.info(`Succeeded in getting date : ${date}`);
  }).catch((error: BusinessError) => {
    console.info(`Failed to get date. message: ${error.message}, code: ${error.code}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get date. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getTimezone8+(deprecated)

getTimezone(callback: AsyncCallback<string>): void

Obtains the system time zone. This API uses an asynchronous callback to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [systemDateTime.getTimezone](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegettimezone) instead.

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<string> | Yes | Callback used to return the system time zone. For details, see [Supported System Time Zones](#supported-system-time-zones). |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getTimezone((error: BusinessError, data: string) => {
    if (error) {
      console.info(`Failed to get timezone. message: ${error.message}, code: ${error.code}`);
      return;
    }
    console.info(`Succeeded in getting timezone : ${data}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get timezone. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.getTimezone8+(deprecated)

getTimezone(): Promise<string>

Obtains the system time zone. This API uses a promise to return the result.

This API is supported since API version 8 and deprecated since API version 9. You are advised to use [systemDateTime.getTimezone](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-date-time#systemdatetimegettimezone-1) instead.

**System capability**: SystemCapability.MiscServices.Time

**Return value**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the system time zone. For details, see [Supported System Time Zones](#supported-system-time-zones). |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.getTimezone().then((data: string) => {
    console.info(`Succeeded in getting timezone: ${data}`);
  }).catch((error: BusinessError) => {
    console.info(`Failed to get timezone. message: ${error.message}, code: ${error.code}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to get timezone. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.setTime(deprecated)

setTime(time : number, callback : AsyncCallback<void>) : void

Sets the system time. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9.

**Required permissions**: ohos.permission.SET_TIME

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| time | number | Yes | Timestamp to set, in milliseconds. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

// Set the system time to 2021-01-20 02:36:25.
let time = 1611081385000;
try {
  systemTime.setTime(time, (error: BusinessError) => {
    if (error) {
      console.info(`Failed to set time. message: ${error.message}, code: ${error.code}`);
      return;
    }
    console.info(`Succeeded in setting time`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to set time. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.setTime(deprecated)

setTime(time : number) : Promise<void>

Sets the system time. This API uses a promise to return the result.

This API is supported since API version 7 and deprecated since API version 9.

**Required permissions**: ohos.permission.SET_TIME

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| time | number | Yes | Timestamp to set, in milliseconds. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

// Set the system time to 2021-01-20 02:36:25.
let time = 1611081385000;
try {
  systemTime.setTime(time).then(() => {
    console.info(`Succeeded in setting time.`);
  }).catch((error: BusinessError) => {
    console.info(`Failed to set time. message: ${error.message}, code: ${error.code}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to set time. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.setDate(deprecated)

setDate(date: Date, callback: AsyncCallback<void>): void

Sets the system date. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9.

**Required permissions**: ohos.permission.SET_TIME

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| date | Date | Yes | Target date to set. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

let date = new Date();
try {
  systemTime.setDate(date, (error: BusinessError) => {
    if (error) {
      console.info(`Failed to set date. message: ${error.message}, code: ${error.code}`);
      return;
    }
    console.info(`Succeeded in setting date.`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to set date. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.setDate(deprecated)

setDate(date: Date): Promise<void>

Sets the system date. This API uses a promise to return the result.

This API is supported since API version 7 and deprecated since API version 9.

**Required permissions**: ohos.permission.SET_TIME

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| date | Date | Yes | Target date to set. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

let date = new Date();
try {
  systemTime.setDate(date).then(() => {
    console.info(`Succeeded in setting date.`);
  }).catch((error: BusinessError) => {
    console.info(`Failed to set date. message: ${error.message}, code: ${error.code}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to set date. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.setTimezone(deprecated)

setTimezone(timezone: string, callback: AsyncCallback<void>): void

Sets the system time zone. This API uses an asynchronous callback to return the result.

This API is supported since API version 7 and deprecated since API version 9.

**Required permissions**: ohos.permission.SET_TIME_ZONE

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| timezone | string | Yes | System time zone to set. For details, see [Supported System Time Zones](#supported-system-time-zones). |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.setTimezone('Asia/Shanghai', (error: BusinessError) => {
    if (error) {
      console.info(`Failed to set timezone. message: ${error.message}, code: ${error.code}`);
      return;
    }
    console.info(`Succeeded in setting timezone.`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to set timezone. message: ${error.message}, code: ${error.code}`);
}
```

#### systemTime.setTimezone(deprecated)

setTimezone(timezone: string): Promise<void>

Sets the system time zone. This API uses a promise to return the result.

This API is supported since API version 7 and deprecated since API version 9.

**Required permissions**: ohos.permission.SET_TIME_ZONE

**System capability**: SystemCapability.MiscServices.Time

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| timezone | string | Yes | System time zone to set. For details, see [Supported System Time Zones](#supported-system-time-zones). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Time and Time Zone Service Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-time).

| ID | Error Message |
| --- | --- |
| -1 | Parameter check failed, permission denied, or system error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

try {
  systemTime.setTimezone('Asia/Shanghai').then(() => {
    console.info(`Succeeded in setting timezone.`);
  }).catch((error: BusinessError) => {
    console.info(`Failed to set timezone. message: ${error.message}, code: ${error.code}`);
  });
} catch (err) {
  let error = err as BusinessError;
  console.info(`Failed to set timezone. message: ${error.message}, code: ${error.code}`);
}
```

#### Supported System Time Zones

The following table lists the supported system time zones and the respective standard time offset (unit: h) between each time zone and time zone 0.

| Time Zone | Offset |
| --- | --- |
| Antarctica/McMurdo | 12 |
| America/Argentina/Buenos_Aires | -3 |
| Australia/Sydney | 10 |
| America/Noronha | -2 |
| America/St_Johns | -3 |
| Africa/Kinshasa | 1 |
| America/Santiago | -4 |
| Asia/Shanghai | 8 |
| Asia/Nicosia | 2 |
| Europe/Berlin | 2 |
| America/Guayaquil | -5 |
| Europe/Madrid | 2 |
| Pacific/Pohnpei | 11 |
| America/Godthab | -2 |
| Asia/Jakarta | 7 |
| Pacific/Tarawa | 12 |
| Asia/Almaty | 6 |
| Pacific/Majuro | 12 |
| Asia/Ulaanbaatar | 8 |
| America/Mexico_City | -6 |
| Asia/Kuala_Lumpur | 8 |
| Pacific/Auckland | 12 |
| Pacific/Tahiti | -10 |
| Pacific/Port_Moresby | 10 |
| Asia/Gaza | 2 |
| Europe/Lisbon | 0 |
| Europe/Moscow | 3 |
| Europe/Kiev | 2 |
| Pacific/Wake | 12 |
| America/New_York | -5 |
| Asia/Tashkent | 5 |
