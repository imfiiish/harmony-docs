---
title: "SSAP Server"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-ssap-server-connect
fileName: nearlink-ssap-server-connect
lang: en
section: "Guides and API references > Guides > System > Network > NearLink Kit > SSAP Connection and Data Transfer"
updated: "2026-12-02 11:52:57"
---
# SSAP Server

You can use SparkLink Service Access Protocol (SSAP) server-related capabilities such as connection to the server, data transfer with the server, and service management.

After an SSAP connection is established, the SSAP server stops advertising automatically. If the server expects to be discovered by clients, you can re-initiate advertising by referring to [Sending NearLink Advertising Packets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-send-advertising).

#### Use Cases

These capabilities allow your app to transfer data using NearLink. You can connect client devices to the server for data transfer.

#### API Description

| API | Description |
| --- | --- |
| [createServer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#createserver)(): Server | Creates an SSAP server instance. |
| [addService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#addservice)(service: Service): void | Adds a service to the server. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#onconnectionstatechange)(type: 'connectionStateChange', callback: Callback<ConnectionChangeState>): void | Subscribe to the connection status change event. This API uses a callback to return the result asynchronously. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#on-propertyread)(type: 'propertyRead', callback: Callback<PropertyReadRequest>): void | Subscribes to the client property read request event. This API uses a callback to return the result asynchronously. |
| [sendResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#sendresponse)(response: ServerResponse): void | Responds to read or write requests from the client. |
| [notifyPropertyChanged](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#notifypropertychanged)(address: string, property: Property): Promise<void> | Notify the client of property value updates. This API uses a promise to return the result. |

#### Development Procedure

1. Import required modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { ssap, advertising, dataTransfer, constant, manager } from '@kit.NearLinkKit';
  ```
2. Creates an SSAP server instance.
  ```
  let server: ssap.Server;
  try {
    server = ssap.createServer();
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
3. Add a service supported by the server. The **server** object is created in Step 2. The object will be used in the following steps.
  ```
  let property1: ssap.Property;
  let property2: ssap.Property;
  const SERVICE_UUID: string = 'FFFFFFFF-1234-5678-ABCD-000000001234';
  const PROPERTY_UUID_1: string = 'FFFFFFFF-1234-5678-ABCD-000000001234';
  const PROPERTY_UUID_2: string = 'FFFFFFFF-1234-5678-ABCD-000000001234';
  let READABLE: number = ssap.Operation.READABLE;
  let WRITE_NO_RESPONSE: number = ssap.Operation.WRITE_NO_RESPONSE;
  let WRITE_WITH_RESPONSE: number = ssap.Operation.WRITE_WITH_RESPONSE;
  let NOTIFY: number = ssap.Operation.NOTIFY;
  // ...
  try {
    let descriptorsArray1: ssap.PropertyDescriptor[] = [];
    let descriptorsArray2: ssap.PropertyDescriptor[] = [];
    let arrayBuffer = new ArrayBuffer(2);
    let descValue = new Uint8Array(arrayBuffer);
    descValue[0] = 1;
    descValue[1] = 0;
    let descriptor1: ssap.PropertyDescriptor = {
      serviceUuid: SERVICE_UUID,
      propertyUuid: PROPERTY_UUID_1,
      value: arrayBuffer,
      descriptorType:ssap.PropertyDescriptorType.CLIENT_PROPERTY_CONFIG,
      isWriteable:true
    };
    let descriptor2: ssap.PropertyDescriptor = {
      serviceUuid: SERVICE_UUID,
      propertyUuid: PROPERTY_UUID_2,
      value: arrayBuffer,
      descriptorType:ssap.PropertyDescriptorType.PROPERTY,
      isWriteable:false
    };
    descriptorsArray1[0] = descriptor1;
    descriptorsArray2[0] = descriptor2;
    let propertiesArray: ssap.Property[] = [];
    let arrayBufferProperty = new ArrayBuffer(1);
    let properValue = new Uint8Array(arrayBufferProperty);
    properValue[0] = 11;
    property1 = {
      serviceUuid: SERVICE_UUID,
      propertyUuid: PROPERTY_UUID_1,
      value: arrayBufferProperty,
      descriptors: descriptorsArray1,
      operation: READABLE | WRITE_NO_RESPONSE | NOTIFY
    };
    property2 = {
      serviceUuid: SERVICE_UUID,
      propertyUuid: PROPERTY_UUID_2,
      value: arrayBufferProperty,
      descriptors: descriptorsArray2,
      operation: READABLE | WRITE_WITH_RESPONSE
    };
    propertiesArray[0] = property1;
    propertiesArray[1] = property2;
    let service: ssap.Service = {
      serviceUuid: SERVICE_UUID,
      properties:propertiesArray
    };
    server.addService(service);
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
4. Subscribes to the connection status change event.
  ```
  let connectionStateChangeCallback = (data: ssap.ConnectionChangeState) => {
    hilog.info(this.domainId, this.logTag, `Connection state change: ${JSON.stringify(data)}`);
    // ...
  };
  try {
    server.on('connectionStateChange', connectionStateChangeCallback);
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
5. Subscribe to the client property read request event.
  ```
  let onReceivePropertyReadEvent:(data: ssap.PropertyReadRequest) => void = (data: ssap.PropertyReadRequest) => {
    hilog.info(this.domainId, this.logTag, `Property data received: ${JSON.stringify(data)}`);
    // ...
  };
  try {
    server.on('propertyRead', onReceivePropertyReadEvent);
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
6. Subscribe to the property write request event from the client and notify the client of the property value update after receiving the event.
  ```
  let onReceivePropertyWriteEvent:(data: ssap.PropertyWriteRequest) => void = (data: ssap.PropertyWriteRequest) => {
    hilog.info(this.domainId, this.logTag, `PropertyWriteRequest: ${JSON.stringify(data)}`);
    let property: ssap.Property = {
      serviceUuid: data.serviceUuid,
      propertyUuid: data.propertyUuid,
      value: data.value
    };
    server.notifyPropertyChanged(data.address, property).then(() => {
      hilog.info(this.domainId, this.logTag, `notifyPropertyChanged success`);
      // ...
    }).catch((err:BusinessError) => {
      hilog.error(this.domainId, this.logTag,
        `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
      // ...
    });
  };
  try {
    server.on('propertyWrite', onReceivePropertyWriteEvent);
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```

#### Sample Code

For details about the SSAP server functions, see the implementation method in **entry/src/main/ets/pages/SsapServerPage.ets** in [NearLink sample code](https://gitcode.com/harmonyos_samples/nearlink-kit_-sample-code).
