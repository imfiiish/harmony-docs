---
title: "ssap (NearLink SSAP Connection Capability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap
fileName: nearlink-ssap
lang: en
section: "Guides and API references > API references > System > Network > NearLink Kit > ArkTS APIs"
updated: "2026-12-02 12:01:42"
---
# ssap (NearLink SSAP Connection Capability)

This module provides the SparkLink Service Access Protocol (SSAP) connection function.

**Since:** 5.0.1(13)

#### Modules to Import

```
import { ssap } from '@kit.NearLinkKit';
```

#### ConnectionState

type ConnectionState = constant.ConnectionState

Enumerated values of connection statuses with a remote device.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Type | Description |
| --- | --- |
| [constant.ConnectionState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-constant#connectionstate) | Connection status with a remote device. |

#### createClient

createClient(address: string): Client

Creates an SSAP client instance.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| address | string | Yes | Address of a remote server device. The address format is 11:22:33:AA:BB:FF. |

**Returns:**

| Type | Description |
| --- | --- |
| [Client](#client) | SSAP client instance. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | [Sync] Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr);
  console.info('client: ' + JSON.stringify(client));
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### createServer

createServer(): Server

Creates an SSAP server instance.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Returns:**

| Type | Description |
| --- | --- |
| [Server](#server) | SSAP server instance. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let server: ssap.Server;
try {
  server = ssap.createServer();
  console.info('server: ' + JSON.stringify(server));
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### Client

This capability allows your app to interact with a remote device through SSAP. Before doing so, you must create a [Client](#client) instance using the [ssap.createClient](#createclient) method.

You need to create only one instance for a remote device per app.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

#### connect

connect(): Promise<void>

Initiates a connection to the server. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.connect().then(() => {
    console.info('connect success');
  }).catch ((err: BusinessError) => {
    console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
  });
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### disconnect

disconnect(): Promise<void>

Disconnects from the server, regardless of whether a connection exists or is in progress. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.connect().then(() => {
    console.info('connect success'); // Set up a connection.
  }).catch ((err: BusinessError) => {
    console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
  });
  client.disconnect().then(() => {
    console.info('disconnect success'); // Disconnect the connection.
  }).catch ((err: BusinessError) => {
    console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
  });
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### close

close(): void

Closes the client instance.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.close();
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### getServices

getServices(): Promise<Array<Service>>

Obtains a list of services supported by the server. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Returns:**

| Type | Description |
| --- | --- |
| Promise‌<‌Array‌<‌[Service](#service)‌>‌> | Promise used to return the list of services supported by the server. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.connect().then(() => {
    console.info('connect success');
  }).catch ((err: BusinessError) => {
    console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
  });
  // The connection takes a long time, and the service can only be accessed once the connection is set up. You can adjust the timer length based on the connection speed.
  setTimeout(() => {
    client.getServices().then((result: Array<ssap.Service>) => {
      console.info('getServices successfully:' + JSON.stringify(result));
    }).catch ((err: BusinessError) => {
      console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
    });
  }, 3000);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### readProperty

readProperty(property: Property): Promise<Property>

Reads a property from the server. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| property | [Property](#property) | Yes | Property from the server. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[Property](#property)> | Promise used to return properties from the server. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | [Sync/Async] Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.connect().then(() => {
    console.info('connect success');
  }).catch ((err: BusinessError) => {
    console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
  });
  // Create a property. During actual development, the property needs to be obtained from the server through the getServices API.
  let arrayBufferC = new ArrayBuffer(8);
  let properV = new Uint8Array(arrayBufferC);
  properV[0] = 1;
  let property: ssap.Property = {
    serviceUuid:'37bea880-fc70-11ea-b720-000000004386',
    propertyUuid: '37bea880-fc70-11ea-b720-000000001234',
    value: arrayBufferC
  };
  // The connection takes a long time, and the service can only be accessed once the connection is set up. You can adjust the timer length based on the connection speed.
  setTimeout(()=>{
    client.readProperty(property).then((result: ssap.Property) => {
      console.info('readProperty successfully:' + JSON.stringify(result));
    }).catch ((err: BusinessError) => {
      console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
    });
  }, 3000);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### writeProperty

writeProperty(property: Property, writeType: PropertyWriteType): Promise<void>

Writes a property from the server. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| property | [Property](#property) | Yes | Property from the server. |
| writeType | [PropertyWriteType](#propertywritetype) | Yes | Write type. The server can respond with or without returning results. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | [Sync/Async] Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.connect().then(() => {
    console.info('connect success');
  }).catch ((err: BusinessError) => {
    console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
  });
  // Create a property. During actual development, the property needs to be obtained from the server through the getServices API.
  let arrayBufferC = new ArrayBuffer(8);
  // Value of the property expected to be written.
  let properV = new Uint8Array(arrayBufferC);
  properV[0] = 1;
  let property: ssap.Property = {
    serviceUuid:'37bea880-fc70-11ea-b720-000000004386',
    propertyUuid: '37bea880-fc70-11ea-b720-000000001234',
    value: arrayBufferC
  };
  // The connection takes a long time, and the service can only be accessed once the connection is set up. You can adjust the timer length based on the connection speed.
  setTimeout(()=>{
    client.writeProperty(property, ssap.PropertyWriteType.WRITE_NO_RESPONSE).then(() => {
      console.info('writeProperty success');
    }).catch ((err: BusinessError) => {
      console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
    });
  }, 3000);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### setPropertyNotification

setPropertyNotification(property: Property, enable: boolean): Promise<void>

Sets a property change notification. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| property | [Property](#property) | Yes | Property from the server. |
| enable | boolean | Yes | **true**: The notification function is enabled. **false**: The notification function is disabled. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | [Sync/Async] Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.connect().then(() => {
    console.info('connect success');
  }).catch ((err: BusinessError) => {
    console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
  });
  // Create a property. During actual development, the property needs to be obtained from the server through the getServices API.
  let arrayBufferC = new ArrayBuffer(8);
  let properV = new Uint8Array(arrayBufferC);
  properV[0] = 1;
  let property: ssap.Property = {
    serviceUuid:'37bea880-fc70-11ea-b720-000000004386',
    propertyUuid: '37bea880-fc70-11ea-b720-000000001234',
    value: arrayBufferC
  };
  // The connection takes a long time, and the service can only be accessed once the connection is set up. You can adjust the timer length based on the connection speed.
  setTimeout(()=>{
    client.setPropertyNotification(property, true).then(() => {
      console.info('setPropertyNotification success');
    }).catch ((err: BusinessError) => {
      console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
    });
  }, 3000);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### requestMtuSize

requestMtuSize(mtu: number): Promise<void>

Initiates a Maximum Transmission Unit (MTU) negotiation request. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mtu | number | Yes | MTU, in bytes. The value range is [22, 512]. The default value is **256**. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | [Sync] Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.connect().then(() => {
    console.info('connect success');
  });
  // The connection takes a long time, and the service can only be accessed once the connection is set up. You can adjust the timer length based on the connection speed.
  setTimeout(()=>{
    client.requestMtuSize(128).then(() => {
      console.info('requestMtuSize success');
    }).catch ((err: BusinessError) => {
      console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
    });
  }, 3000);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### on( 'propertyChange')

on(type: 'propertyChange', callback: Callback<Property>): void

Subscribes to the property change event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'propertyChange'** indicates a property change event. This event is triggered when the client receives a property change notification from the server. |
| callback | Callback<[Property](#property)> | Yes | Callback used to return the property from the server. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onPropertyChange:(data: ssap.Property) => void = (data: ssap.Property) => {
  console.info('data:' + JSON.stringify(data));
};
let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.on('propertyChange', onPropertyChange);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### off( 'propertyChange')

off(type: 'propertyChange', callback?: Callback<Property>): void

Unsubscribes from the property change event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'propertyChange'** indicates a property change event. |
| callback | Callback<[Property](#property)> | No | Callback used to return the property from the server. If this parameter is set, the current callback subscription is canceled. If this parameter is not set, all callbacks corresponding to the type are unsubscribed. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onPropertyChange:(data: ssap.Property) => void = (data: ssap.Property) => {
  console.info('data:' + JSON.stringify(data));
};
let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.off('propertyChange', onPropertyChange);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### on( 'connectionStateChange')

on(type: 'connectionStateChange', callback: Callback<ConnectionChangeState>): void

Subscribes to connection status change events for the client. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'connectionStateChange'** indicates a connection status change event. This event is triggered when the connection status between the client and server changes. For example, the connection status may change when the client calls [Client.connect](#connect) or [Client.disconnect](#disconnect). |
| callback | Callback<[ConnectionChangeState](#connectionchangestate)> | Yes | Callback used to return the connection status reporting parameters. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onConnectionStateChange:(data: ssap.ConnectionChangeState) => void = (data: ssap.ConnectionChangeState) => {
  console.info('data:' + JSON.stringify(data));
};
let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.on('connectionStateChange', onConnectionStateChange);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### off( 'connectionStateChange')

off(type: 'connectionStateChange', callback?: Callback<ConnectionChangeState>): void

Unsubscribes from connection status change events for the client. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'connectionStateChange'** indicates a connection status change event. |
| callback | Callback<[ConnectionChangeState](#connectionchangestate)> | No | Callback used to return the connection status reporting parameters. If this parameter is set, the current callback subscription is canceled. If this parameter is not set, all callbacks corresponding to the type are unsubscribed. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onConnectionStateChange:(data: ssap.ConnectionChangeState) => void = (data: ssap.ConnectionChangeState) => {
  console.info('data:' + JSON.stringify(data));
};
let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.off('connectionStateChange', onConnectionStateChange);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### on( 'mtuChange')

on(type: 'mtuChange', callback: Callback<number>): void

Subscribes to MTU change events for the client. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'mtuChange'** indicates an MTU change event. This event is triggered when the client initiates MTU negotiation by calling [Client.requestMtuSize](#requestmtusize). |
| callback | Callback<number> | Yes | Callback used to return the MTU after negotiation. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onMtuChange:(data: number) => void = (data: number) => {
  console.info('data:' + data);
};
let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.on('mtuChange', onMtuChange);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### off( 'mtuChange')

off(type: 'mtuChange', callback?: Callback<number>): void

Unsubscribes from MTU change events for the client. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'mtuChange'** indicates an MTU change event. |
| callback | Callback<number> | No | Callback used to return the MTU after negotiation. If this parameter is set, the current callback subscription is canceled. If this parameter is not set, all callbacks corresponding to the type are unsubscribed. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onMtuChange:(data: number) => void = (data: number) => {
  console.info('data:' + data);
};
let addr: string = '00:11:22:33:AA:FF'; // Remote device address obtained through scanning.
let client: ssap.Client;
try {
  client = ssap.createClient(addr); // You need to create only one instance for a remote device per app.
  client.off('mtuChange', onMtuChange);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### Server

This capability allows your app to interact with a remote device through SSAP. Before doing so, you must create a **Server** instance using the **createServer** method.

You need to create only one instance for a remote device per app.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

#### addService

addService(service: Service): void

Adds a service to the server.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| service | [Service](#service) | Yes | Information about a service provided by the server. Multiple services can be added, identified by their UUIDs. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | [Sync] Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

// Construct the descriptor of attribute 1.
let descriptorsArray1: Array<ssap.PropertyDescriptor> = [];
let descriptor1: ssap.PropertyDescriptor = {
  serviceUuid:'37bea880-fc70-11ea-b720-000000004386',
  propertyUuid: '37bea880-fc70-11ea-b720-000000001234',
  value: new ArrayBuffer(2),
  descriptorType: ssap.PropertyDescriptorType.CLIENT_PROPERTY_CONFIG,
  isWriteable: true
};
descriptorsArray1[0] = descriptor1;
// Construct the descriptor of attribute 2.
let descriptorsArray2: Array<ssap.PropertyDescriptor> = [];
let descriptor2: ssap.PropertyDescriptor = {
  serviceUuid:'37bea880-fc70-11ea-b720-000000004386',
  propertyUuid: '37bea880-fc70-11ea-b720-000000003421',
  value: new ArrayBuffer(2),
  descriptorType: ssap.PropertyDescriptorType.CLIENT_PROPERTY_CONFIG,
  isWriteable: true
};
descriptorsArray2[0] = descriptor2;
// Construct properties.
let propertiesArray: Array<ssap.Property> = [];
let valueBuffer = new ArrayBuffer(8);
let propertyValue = new Uint8Array(valueBuffer);
propertyValue[0] = 1;
let property1: ssap.Property = {
  serviceUuid: '37bea880-fc70-11ea-b720-000000004386',
  propertyUuid: '37bea880-fc70-11ea-b720-000000001234',
  value: valueBuffer,
  descriptors:descriptorsArray1,
  operation: ssap.Operation.READABLE | ssap.Operation.WRITE_NO_RESPONSE | ssap.Operation.NOTIFY
};
let property2: ssap.Property = {
  serviceUuid: '37bea880-fc70-11ea-b720-000000004386',
  propertyUuid: '37bea880-fc70-11ea-b720-000000003421',
  value: valueBuffer,
  descriptors:descriptorsArray2,
  operation: ssap.Operation.WRITE_WITH_RESPONSE | ssap.Operation.NOTIFY
};
propertiesArray[0] = property1;
propertiesArray[1] = property2;
// Construct a service.
let service: ssap.Service = {
  serviceUuid: '37bea880-fc70-11ea-b720-000000004386',
  properties: propertiesArray
};
let server: ssap.Server;
try {
  server = ssap.createServer();
  server.addService(service);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### removeService

removeService(serviceUuid: string): void

Removes a service from the server.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| serviceUuid | string | Yes | Service UUID, that is, UUID displayed when users add a service, for example, **37bea880-fc70-11ea-b720-000000004386**. For details about the UUID format, please refer to [UUID Format for a Standard NearLink Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq#uuid-format-for-a-standard-nearlink-service). |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | [Sync] Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let server: ssap.Server;
try {
  server = ssap.createServer();
  // The service has been added using addService. You can remove a service by specifying its UUID.
  let serviceUuid = '37bea880-fc70-11ea-b720-000000004386';
  server.removeService(serviceUuid);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### close

close(): void

Closes the server instance.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let server: ssap.Server;
try {
  server = ssap.createServer();
  server.close();
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### notifyPropertyChanged

notifyPropertyChanged(address: string, property: Property): Promise<void>

Notifies the client of property value updates. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| address | string | Yes | Address of a client device. The address format is 11:22:33:AA:BB:FF. |
| property | [Property](#property) | Yes | Property whose value changes. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | [Sync] Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

// Construct a descriptor.
let descriptorsArray: Array<ssap.PropertyDescriptor> = [];
let arrayBuffer = new ArrayBuffer(8);
let descValue = new Uint8Array(arrayBuffer);
descValue[0] = 11;
descValue[1] = 22;
let descriptor: ssap.PropertyDescriptor = {
  serviceUuid:'37bea880-fc70-11ea-b720-000000004386',
  propertyUuid: '37bea880-fc70-11ea-b720-000000001234',
  value: arrayBuffer,
  descriptorType:ssap.PropertyDescriptorType.PROPERTY,
  isWriteable:true
};
descriptorsArray[0] = descriptor;
// Construct properties.
let arrayBufferProperty = new ArrayBuffer(8);
let properValue = new Uint8Array(arrayBufferProperty);
properValue[0] = 123; // Value after the update.
let property: ssap.Property = {
  serviceUuid:'37bea880-fc70-11ea-b720-000000004386',
  propertyUuid: '37bea880-fc70-11ea-b720-000000001234',
  value: arrayBufferProperty,
  descriptors:descriptorsArray
};
let server: ssap.Server;
try {
  server = ssap.createServer();
  // This address is that of the connected client device and is cached on the server.
  server.notifyPropertyChanged('00:11:22:33:AA:FF', property).then(() => {
    console.info('notifyPropertyChanged success');
  }).catch ((err: BusinessError) => {
    console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
  });
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### sendResponse

sendResponse(response: ServerResponse): void

Responds to read or write requests from the client.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| response | [ServerResponse](#serverresponse) | Yes | Response data for the client. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | [Sync] Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

// After receiving a read or write request, respond to the request through this API.
let arrayBuffer = new ArrayBuffer(8);
let descValue = new Uint8Array(arrayBuffer);
descValue[0] = 11;
descValue[1] = 22;
let resp: ssap.ServerResponse = {
  address: '00:11:22:33:AA:FF', // Address of a requester client.
  requestId: 1, // Request ID.
  value: arrayBuffer // Response data.
};
let server: ssap.Server;
try {
  server = ssap.createServer();
  // This address is that of the connected client device and is cached on the server.
  server.sendResponse(resp);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### on('connectionStateChange')

on(type: 'connectionStateChange', callback: Callback<ConnectionChangeState>): void

Subscribes to connection status change events for the server. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'connectionStateChange'** indicates a connection status change event. This event is triggered when the connection status between the client and server changes. For example, the connection status may change when a connection request or disconnection request is received. |
| callback | Callback<[ConnectionChangeState](#connectionchangestate)> | Yes | Callback used to return the connection status reporting parameters. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onConnectionStateChange:(data: ssap.ConnectionChangeState) => void = (data: ssap.ConnectionChangeState) => {
  console.info('data:' + JSON.stringify(data));
};
let server: ssap.Server;
try {
  server = ssap.createServer();
  server.on('connectionStateChange', onConnectionStateChange);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### off( 'connectionStateChange')

off(type: 'connectionStateChange', callback?: Callback<ConnectionChangeState>): void

Unsubscribes from connection status change events for the server. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'connectionStateChange'** indicates a connection status change event. |
| callback | Callback<[ConnectionChangeState](#connectionchangestate)> | No | Callback used to return the connection status reporting parameters. If this parameter is set, the current callback subscription is canceled. If this parameter is not set, all callbacks corresponding to the type are unsubscribed. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onConnectionStateChange:(data: ssap.ConnectionChangeState) => void = (data: ssap.ConnectionChangeState) => {
  console.info('data:' + JSON.stringify(data));
};
let server: ssap.Server;
try {
  server = ssap.createServer();
  server.off('connectionStateChange', onConnectionStateChange);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### on( 'propertyRead')

on(type: 'propertyRead', callback: Callback<PropertyReadRequest>): void

Subscribes to the client property read request event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'propertyRead'** indicates a property read request event. This event is triggered when a property read request is received from the client. |
| callback | Callback<[PropertyReadRequest](#propertyreadrequest)> | Yes | Callback used to return the property read request parameters of the client. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onPropertyReadRequest:(data: ssap.PropertyReadRequest) => void = (data: ssap.PropertyReadRequest) => {
  console.info('data:' + JSON.stringify(data));
};
let server: ssap.Server;
try {
  server = ssap.createServer();
  server.on('propertyRead', onPropertyReadRequest);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### off( 'propertyRead')

off(type: 'propertyRead', callback?: Callback<PropertyReadRequest>): void

Unsubscribes from the client property read request event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'propertyRead'** indicates a property read request event. |
| callback | Callback<[PropertyReadRequest](#propertyreadrequest)> | No | Callback used to return the property read request parameters of the client. If this parameter is set, the current callback subscription is canceled. If this parameter is not set, all callbacks corresponding to the type are unsubscribed. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onPropertyReadRequest:(data: ssap.PropertyReadRequest) => void = (data: ssap.PropertyReadRequest) => {
  console.info('data:' + JSON.stringify(data));
};
let server: ssap.Server;
try {
  server = ssap.createServer();
  server.off('propertyRead', onPropertyReadRequest);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### on( 'propertyWrite')

on(type: 'propertyWrite', callback: Callback<PropertyWriteRequest>): void

Subscribes to the client property write request event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'propertyWrite'** indicates a property write request event. This event is triggered when a property write request is received from the client. |
| callback | Callback<[PropertyWriteRequest](#propertywriterequest)> | Yes | Callback used to return the property write request parameters of the client. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onPropertyWriteRequest:(data: ssap.PropertyWriteRequest) => void = (data: ssap.PropertyWriteRequest) => {
  console.info('data:' + JSON.stringify(data));
};
let server: ssap.Server;
try {
  server = ssap.createServer();
  server.on('propertyWrite', onPropertyWriteRequest);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### off( 'propertyWrite')

off(type: 'propertyWrite', callback?: Callback<PropertyWriteRequest>): void

Unsubscribes from the client property write request event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'propertyWrite'** indicates a property write request event. |
| callback | Callback<[PropertyWriteRequest](#propertywriterequest)> | No | Callback used to return the property write request parameters of the client. If this parameter is set, the current callback subscription is canceled. If this parameter is not set, all callbacks corresponding to the type are unsubscribed. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onPropertyWriteRequest:(data: ssap.PropertyWriteRequest) => void = (data: ssap.PropertyWriteRequest) => {
  console.info('data:' + JSON.stringify(data));
};
let server: ssap.Server;
try {
  server = ssap.createServer();
  server.off('propertyWrite', onPropertyWriteRequest);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### on( 'mtuChange')

on(type: 'mtuChange', callback: Callback<number>): void

Subscribes to MTU change events for the server. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'mtuChange'** indicates an MTU change event. This event is triggered when the client initiates an MTU negotiation request. |
| callback | Callback<number> | Yes | Callback used to return the MTU after negotiation. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onMtuChange:(data: number) => void = (data: number) => {
  console.info('data:' + data);
};
let server: ssap.Server;
try {
  server = ssap.createServer();
  server.on('mtuChange', onMtuChange);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### off( 'mtuChange')

off(type: 'mtuChange', callback?: Callback<number>): void

Unsubscribes from MTU change events for the server. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'mtuChange'** indicates an MTU change event. |
| callback | Callback<number> | No | Callback used to return the MTU after negotiation. If this parameter is set, the current callback subscription is canceled. If this parameter is not set, all callbacks corresponding to the type are unsubscribed. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { ssap } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onMtuChange:(data: number) => void = (data: number) => {
  console.info('data:' + data);
};
let server: ssap.Server;
try {
  server = ssap.createServer();
  server.off('mtuChange', onMtuChange);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### Service

NearLink service.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| serviceUuid | string | No | No | Service UUID, for example, **37bea880-fc70-11ea-b720-000000004386**. For details about the UUID format, please refer to [UUID Format for a Standard NearLink Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq#uuid-format-for-a-standard-nearlink-service). |
| properties | Array<[Property](#property)> | No | No | Property list of a service. |

#### Property

Property of a service.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| serviceUuid | string | No | No | Service UUID, for example, **37bea880-fc70-11ea-b720-000000004386**. For details about the UUID format, please refer to [UUID Format for a Standard NearLink Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq#uuid-format-for-a-standard-nearlink-service). |
| propertyUuid | string | No | No | Property UUID, in the same format as **serviceUuid**. |
| value | ArrayBuffer | No | No | Data value of a property. |
| descriptors | Array<[PropertyDescriptor](#propertydescriptor)> | No | Yes | Descriptor list of the current property. By default, this field is not carried if it is not set. |
| operation | number | No | Yes | Operation supported by a property. The default value is **0**, indicating that no operation is supported. To enable a property to support an operation, you need to assign a value to this field, for example, **READABLE\|WRITE_NO_RESPONSE**. The value range is [0, 15]. For details about the operation corresponding to each bit, please refer to [Operation](#operation). |

#### PropertyDescriptor

Descriptor of a property.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| serviceUuid | string | No | No | Service UUID, for example, **37bea880-fc70-11ea-b720-000000004386**. For details about the UUID format, please refer to [UUID Format for a Standard NearLink Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq#uuid-format-for-a-standard-nearlink-service). |
| propertyUuid | string | No | No | Property UUID, in the same format as **serviceUuid**. |
| value | ArrayBuffer | No | No | Data value of a descriptor. |
| descriptorType | [PropertyDescriptorType](#propertydescriptortype) | No | No | Descriptor type of a property. |
| isWriteable | boolean | No | Yes | Indicates whether a descriptor is writable. The value **true** indicates yes, and the value **false** indicates no. The default value is **true**. |

#### PropertyReadRequest

Property read request parameters of the client.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| address | string | No | No | Address of a client device. The address format is 11:22:33:AA:BB:FF. |
| serviceUuid | string | No | No | Service UUID, for example, **37bea880-fc70-11ea-b720-000000004386**. For details about the UUID format, please refer to [UUID Format for a Standard NearLink Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq#uuid-format-for-a-standard-nearlink-service). |
| propertyUuid | string | No | No | Property UUID, in the same format as **serviceUuid**. |
| requestId | number | No | No | Request ID. The value range is [0, 65535]. |

#### PropertyWriteRequest

Property write request parameters of the client.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| address | string | No | No | Address of a client device. The address format is 11:22:33:AA:BB:FF. |
| serviceUuid | string | No | No | Service UUID, for example, **37bea880-fc70-11ea-b720-000000004386**. For details about the UUID format, please refer to [UUID Format for a Standard NearLink Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq#uuid-format-for-a-standard-nearlink-service). |
| propertyUuid | string | No | No | Property UUID, in the same format as **serviceUuid**. |
| value | ArrayBuffer | No | No | Value written by the client. |
| requestId | number | No | No | Write request ID of the client. This ID must be carried in the response returned by the server. The value range is [0, 65535]. |
| writeType | [PropertyWriteType](#propertywritetype) | No | No | Property write type of the client. |

#### ServerResponse

Response to a client request.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| address | string | No | No | Address of a client device. The address format is 11:22:33:AA:BB:FF. |
| requestId | number | No | No | Request ID. The value range is [0, 65535]. |
| value | ArrayBuffer | No | No | Returned data value. |

#### ConnectionChangeState

Connection status reporting parameters.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| address | string | No | No | Address of a remote device. The address format is 11:22:33:AA:BB:FF. |
| state | [ConnectionState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-constant#connectionstate) | No | No | Connection status with a remote device. |

#### PropertyDescriptorType

Enumerated values of property descriptor types.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Value | Description |
| --- | --- | --- |
| PROPERTY | 1 | Property. |
| CLIENT_PROPERTY_CONFIG | 2 | Property configuration on the client. |
| SERVER_PROPERTY_CONFIG | 3 | Property configuration on the server. |
| PROPERTY_FORMAT | 4 | Property format. |
| TYPE_VENDOR | 255 | Manufacturer-defined field. |

#### Operation

Enumerated values of operation types supported by a property.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Value | Description |
| --- | --- | --- |
| READABLE | 0x01 | Data is readable. |
| WRITE_NO_RESPONSE | 0x02 | Write requests without responses are supported. |
| WRITE_WITH_RESPONSE | 0x04 | Write requests with responses are supported. |
| NOTIFY | 0x08 | Notifications are supported. |

#### PropertyWriteType

Enumerated values of write types supported by a property.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Value | Description |
| --- | --- | --- |
| WRITE | 1 | Property write request that requires a response from the server. |
| WRITE_NO_RESPONSE | 2 | Property write request that does not require a response from the server. |
