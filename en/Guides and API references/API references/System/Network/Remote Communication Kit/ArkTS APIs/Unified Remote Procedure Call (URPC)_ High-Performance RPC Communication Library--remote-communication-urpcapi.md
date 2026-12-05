---
title: "Unified Remote Procedure Call (URPC): High-Performance RPC Communication Library"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-urpcapi
fileName: remote-communication-urpcapi
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > ArkTS APIs"
updated: "2026-12-02 12:01:07"
---
# Unified Remote Procedure Call (URPC): High-Performance RPC Communication Library

This module provides the URPC function. Apps can initiate RPC requests through the code generation APIs provided by URPC. Common URPC methods include [urpcStubCreate](#urpcstubcreate), [UrpcCall](#urpccall), [UrpcCancel](#urpccancel), and [UrpcDestroy](#urpcdestroy).

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

#### Modules to Import

```
import { urpc } from '@kit.RemoteCommunicationKit';
```

#### FlowbufType

type FlowbufType =

'INT8' | 'UINT8' | 'INT16' | 'UINT16' | 'INT32' | 'UINT32' | 'INT64' | 'UINT64' | 'BOOL' | 'FLOAT' | 'DOUBLE' | 'STRING' | 'BYTES' | 'MESSAGE' | 'REPEATED_INT8' | 'REPEATED_UINT8' | 'REPEATED_INT16' | 'REPEATED_UINT16' | 'REPEATED_INT32' | 'REPEATED_UINT32' | 'REPEATED_INT64' | 'REPEATED_UINT64' | 'REPEATED_BOOL' | 'REPEATED_FLOAT' | 'REPEATED_DOUBLE' | 'REPEATED_STRING' | 'REPEATED_BYTES' | 'REPEATED_MESSAGE' | 'ARRAY_INT8' | 'ARRAY_UINT8' | 'ARRAY_INT16' | 'ARRAY_UINT16' | 'ARRAY_INT32' | 'ARRAY_UINT32' | 'ARRAY_INT64' | 'ARRAY_UINT64' | 'ARRAY_BOOL' | 'ARRAY_FLOAT' | 'ARRAY_DOUBLE'

Defines value types supported by URPC communication.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

| Type | Description |
| --- | --- |
| 'INT8' | The parameter type is INT8. |
| 'UINT8' | The parameter type is UINT8. |
| 'INT16' | The parameter type is INT16. |
| 'UINT16' | The parameter type is UINT16. |
| 'INT32' | The parameter type is INT32. |
| 'UINT32' | The parameter type is UINT32. |
| 'INT64' | The parameter type is INT64. |
| 'UINT64' | The parameter type is UINT64. |
| 'BOOL' | The parameter type is BOOL. |
| 'FLOAT' | The parameter type is FLOAT. |
| 'DOUBLE' | The parameter type is DOUBLE. |
| 'STRING' | The parameter type is STRING. |
| 'BYTES' | The parameter type is BYTES. |
| 'MESSAGE' | The parameter type is MESSAGE, which is customized. |
| 'REPEATED_INT8' | The parameter type is a variable-length INT8 array. This field is reserved and cannot be used in this version. |
| 'REPEATED_UINT8' | The parameter type is a variable-length UINT8 array. This field is reserved and cannot be used in this version. |
| 'REPEATED_INT16' | The parameter type is a variable-length INT16 array. This field is reserved and cannot be used in this version. |
| 'REPEATED_UINT16' | The parameter type is a variable-length UINT16 array. This field is reserved and cannot be used in this version. |
| 'REPEATED_INT32' | The parameter type is a variable-length INT32 array. This field is reserved and cannot be used in this version. |
| 'REPEATED_UINT32' | The parameter type is a variable-length UINT32 array. This field is reserved and cannot be used in this version. |
| 'REPEATED_INT64' | The parameter type is a variable-length INT64 array. This field is reserved and cannot be used in this version. |
| 'REPEATED_UINT64' | The parameter type is a variable-length UINT64 array. This field is reserved and cannot be used in this version. |
| 'REPEATED_BOOL' | The parameter type is a variable-length BOOL array. This field is reserved and cannot be used in this version. |
| 'REPEATED_FLOAT' | The parameter type is a variable-length FLOAT array. This field is reserved and cannot be used in this version. |
| 'REPEATED_DOUBLE' | The parameter type is a variable-length DOUBLE array. This field is reserved and cannot be used in this version. |
| 'REPEATED_STRING' | The parameter type is a variable-length STRING array. This field is reserved and cannot be used in this version. |
| 'REPEATED_BYTES' | The parameter type is a variable-length BYTES array. This field is reserved and cannot be used in this version. |
| 'REPEATED_MESSAGE' | The parameter type is a variable-length custom MESSAGE array. This field is reserved and cannot be used in this version. |
| 'ARRAY_INT8' | The parameter type is a fixed-length INT8 array. This field is reserved and cannot be used in this version. |
| 'ARRAY_UINT8' | The parameter type is a fixed-length UINT8 array. This field is reserved and cannot be used in this version. |
| 'ARRAY_INT16' | The parameter type is a fixed-length INT16 array. This field is reserved and cannot be used in this version. |
| 'ARRAY_UINT16' | The parameter type is a fixed-length UINT16 array. This field is reserved and cannot be used in this version. |
| 'ARRAY_INT32' | The parameter type is a fixed-length INT32 array. This field is reserved and cannot be used in this version. |
| 'ARRAY_UINT32' | The parameter type is a fixed-length UINT32 array. This field is reserved and cannot be used in this version. |
| 'ARRAY_INT64' | The parameter type is a fixed-length INT64 array. This field is reserved and cannot be used in this version. |
| 'ARRAY_UINT64' | The parameter type is a fixed-length UINT64 array. This field is reserved and cannot be used in this version. |
| 'ARRAY_BOOL' | The parameter type is a fixed-length BOOL array. This field is reserved and cannot be used in this version. |
| 'ARRAY_FLOAT' | The parameter type is a fixed-length FLOAT array. This field is reserved and cannot be used in this version. |
| 'ARRAY_DOUBLE' | The parameter type is a fixed-length DOUBLE array. This field is reserved and cannot be used in this version. |

#### FlowbufElement<T>

Defines the types of non-array URPC input parameters and return values.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [FlowbufType](#flowbuftype) | No | No | Value types supported by URPC communication. |
| value | T | No | No | Value of a parameter. For example, if the value of **type** is **'INT8'**, the value of **value** is of the number type. Value example: **0**. |
| name | string | No | No | Name of a parameter. |

**Example:**

```
import { urpc } from '@kit.RemoteCommunicationKit';

let version: urpc.FlowbufElement<number> = {type: 'INT8', value: 0, name: ''};
```

#### FlowbufArrayElement<T>

Defines the types of URPC input parameters and return values of the array type.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [FlowbufType](#flowbuftype) | No | No | Value types supported by URPC communication. |
| value | T[] | No | No | Value of a parameter. For example, if the value of **type** is **'ARRAY_INT8'**, the value of **value** is of the number type. Value example: **[1,2,3]**. |
| length | number | No | No | Length of the array. The value ranges from 0 to 2147483647. |

**Example:**

```
import { urpc } from '@kit.RemoteCommunicationKit';

let version: urpc.FlowbufArrayElement<number> = {type: 'ARRAY_INT8', value: [1,2,3], length: 3};
```

#### urpcStubCreate

urpcStubCreate(config: UrpcInitConfiguration, funcList: string | string[]): Promise<UrpcStub>

Creates UrpcStub. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Required permissions:** ohos.permission.INTERNET

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [UrpcInitConfiguration](#urpcinitconfiguration) | Yes | Stub configuration. |
| funcList | string \| string[] | Yes | List of URPC functions to be called. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[UrpcStub](#urpcstub)> | Promise used to return the object that can be used to send a URPC request. |

**Error codes:**

For details about the error codes, please refer to [API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | Parameter error. |
| 10079100998 | Function name error. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { urpc } from '@kit.RemoteCommunicationKit';

// The following IP address is for reference only.
let node: urpc.IpAndPort = {
  ip: '192.168.1.1',
  port: 8000
}
let connect: urpc.UrpcConnectConfiguration = {
  node: node,
  protocol: 'eat',
}
let config: urpc.UrpcInitConfiguration = {
  timeout: 3000,
  mode: 'client',
  connect: connect
}

const funcList:string[] = ['uploadFile'];
urpc.urpcStubCreate(config, funcList).then((urpcStub: urpc.UrpcStub) => {
  urpcStub.destroy();
}).catch((err: BusinessError<string>) => {
  console.error(`Failed to create urpc stub, error code ${err.code}, error info ${err.data}`);
})
```

#### UrpcCall

type UrpcCall = (funcName: string, request: object, returnValue: object, config?: CallingOption) => UrpcPromise

Sends a URPC request and obtains a response from the server.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| funcName | string | Yes | Function name in a URPC request. |
| request | object | Yes | URPC request object. The object size cannot exceed 1 MB. otherwise, error code [1007910001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007910001-request-data-transmission-error) will be reported. |
| returnValue | object | Yes | URPC response object. The object size cannot exceed 100 KB. otherwise, error code [1007910006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication#section1007910006-request-too-large) will be reported. |
| config | [CallingOption](#callingoption) | No | Configuration for a single request. This field is reserved and does not take effect in the current version. |

**Returns:**

| Type | Description |
| --- | --- |
| [UrpcPromise](#urpcpromise) | Promise used to return the response object from the server. |

**Error codes:** For details about the error codes, please refer to [API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication).

#### UrpcCancel

type UrpcCancel = (callingId?: number | number[]) => void

Cancels specified or all ongoing URPC requests.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callingId | number \| number[] | No | Identifier of a request to be canceled. If this field is not set, all requests corresponding to the UrpcStub are canceled. The value ranges from 0 to 2147483647. |

**Error codes:** For details about the error codes, please refer to [API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication).

#### UrpcDestroy

type UrpcDestroy = () => void

Destroys a [UrpcStub](#urpcstub) instance.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

**Error codes:** For details about the error codes, please refer to [API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-remote-communication).

#### UrpcStub

Represents a communication session that can be used to initiate URPC requests and provides various remote call methods (such as **call**, **cancel**, and **destroy**).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

**Attributes:**

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | number | Yes | No | Unique identifier of **UrpcStub**. |
| call | [UrpcCall](#urpccall) | No | No | Request for calling URPC. |
| cancel | [UrpcCancel](#urpccancel) | No | No | Request for canceling URPC. |
| destroy | [UrpcDestroy](#urpcdestroy) | No | No | Request for destroying **UrpcStub**. |

#### UrpcInitConfiguration

Defines the configuration parameters of a session, providing detailed control over various aspects of the HTTP session.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| mode | [UrpcMode](#urpcmode) | No | Yes | Running mode of URPC. The default value is **'client'**. |
| connect | [UrpcConnectConfiguration](#urpcconnectconfiguration) | No | No | Stub-related connection configurations, including the IP address, port number, URPC connection protocol, and whether multipath is enabled. |
| timeout | number | No | No | URPC connection timeout interval, in milliseconds. The value ranges from 0 to 4294967295. This field is reserved and does not take effect in the current version. |

**Example:**

```
import { urpc } from '@kit.RemoteCommunicationKit';

// The following IP address is for reference only.
let node: urpc.IpAndPort = {
  ip: '192.168.1.1',
  port: 8000
}
let connect: urpc.UrpcConnectConfiguration = {
  node: node,
  protocol: 'eat',
}
let config: urpc.UrpcInitConfiguration = {
  timeout: 3000,
  mode: 'client',
  connect: connect
}
```

#### UrpcMode

type UrpcMode = 'client'

Defines the mode of the URPC node. Currently, only the **'client'** mode is supported, indicating that the client can initiate requests and wait for responses from the server.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

| Type | Description |
| --- | --- |
| 'client' | Mode of the URPC node. The value is fixed to **'client'**. |

#### UrpcConnectConfiguration

Defines key URPC connection configurations, including the IP address, port number, and optional parameters such as the transmission protocol.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| node | [IpAndPort](#ipandport) | No | No | IP address and port number for connection. |
| protocol | [UrpcProtocol](#urpcprotocol) | No | Yes | Transmission protocol type used for connection. The default value is **'eat'** (EAT). |
| multiPath | boolean | No | Yes | Indicates whether to support multipath transmission. The value **true** indicates yes and the multiple paths include cellular network and Wi-Fi. The value **false** indicates no and is the default value. This field is reserved and does not take effect in the current version. |
| flags | number | No | Yes | Indicates whether to enable certificate verification. The default value is **0**, indicating yes. Any non-0 value indicates no. |
| host | string | No | Yes | Domain name of the URPC service. The default value is an empty string. |
| caPath | string | No | Yes | Path of the certificate to be verified. The default value is an empty string. |

**Example:**

```
import { urpc } from '@kit.RemoteCommunicationKit';

// The following IP address is for reference only.
let node: urpc.IpAndPort = {
  ip: '192.168.1.1',
  port: 8000
}
let connect: urpc.UrpcConnectConfiguration = {
  node: node,
  protocol: 'eat',
  multiPath: false,
  flags: 0,
  host: '192.168.1.1',
  caPath: 'data/single_urpc/eat.pem'
}
```

#### IpAndPort

Defines the IP address and port number for URPC connection.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| ip | string | No | No | IPv4 or IPv6 address of URPC. |
| port | number | No | No | Port number for URPC connection. The value ranges from 0 to 65535. |

**Example:**

```
import { urpc } from '@kit.RemoteCommunicationKit';

// The following IP address is for reference only.
let node: urpc.IpAndPort = {
  ip: '192.168.1.1',
  port: 8000
}
```

#### UrpcPromise

Returns a value to a URPC request.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| promise | Promise<Object> | No | No | Response object of a URPC request. |
| callingId | number | No | No | Unique ID of a URPC request. The value ranges from 0 to 2147483647. |

#### UrpcProtocol

type UrpcProtocol = 'eat'

URPC connection protocol. Currently, only the **'eat'** option is supported.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

| Type | Description |
| --- | --- |
| 'eat' | Transmission protocol of the URPC node. The value is fixed to **'eat'**. |

#### CallingOption

Priority of a URPC request.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.RemoteCommunication

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| priority | number | No | Yes | Priority of a URPC request. The default value is **0** and the maximum value is **3** (highest priority). A request with a higher priority can be transmitted first. This field is reserved and does not take effect in the current version. |
