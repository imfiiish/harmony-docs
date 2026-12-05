---
title: "SSAP Client"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-ssap-client-connect
fileName: nearlink-ssap-client-connect
lang: en
section: "Guides and API references > Guides > System > Network > NearLink Kit > SSAP Connection and Data Transfer"
updated: "2026-12-02 11:53:06"
---
# SSAP Client

You can use SparkLink Service Access Protocol (SSAP) client-related capabilities, such as connection to the client, data transfer with the client, and service operations.

#### Use Cases

These capabilities provide client devices with the capability to connect to the server for data transfer.

#### API Description

| API | Description |
| --- | --- |
| [createClient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#createclient)(address: string): Client | Creates an SSAP client instance. |
| [connect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#connect)(): Promise<void> | Initiates a connection to the server. |
| [getServices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#getservices)(): Promise<Array<Service>> | Obtains a list of services supported by the server. This API uses a promise to return the result. |
| [readProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#readproperty)(property: Property): Promise<Property> | Reads a property from the server. This API uses a promise to return the result. |
| [writeProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#writeproperty)(property: Property, writeType: PropertyWriteType): Promise<void> | Writes a property to the server. This API uses a promise to return the result. |
| [setPropertyNotification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#setpropertynotification)(property: Property, enable: boolean): Promise<void> | Enables or disables a property change notification. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#on-propertychange)(type: 'propertyChange', callback: Callback<Property>): void | Subscribes to the property change event. This API uses a callback to return the result asynchronously. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#on-connectionstatechange)(type: 'connectionStateChange', callback: Callback<ConnectionChangeState>): void | Subscribe to the connection status change event. This API uses a callback to return the result asynchronously. |

#### Development Procedure

1. Import required modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { scan, ssap, dataTransfer, constant, remoteDevice } from '@kit.NearLinkKit';
  ```
2. Create an SSAP client instance. **addr** indicates the remote device address obtained through [scanning](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-start-scan).
  ```
  let client: ssap.Client;
  @State chosenDeviceAddr: string = '00:11:22:33:AA:FF';
  try {
    client = ssap.createClient(chosenDeviceAddr);
    hilog.info(this.domainId, this.logTag, `client: ${JSON.stringify(client)}`);
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
3. Subscribe to the connection status change event. The **client** object is created in Step 2. The object will be used in the following steps.
  ```
  let connectionStateChangeCallback:(data: ssap.ConnectionChangeState) => void =
    (data: ssap.ConnectionChangeState) => {
    hilog.info(this.domainId, this.logTag, `Connection state: ${JSON.stringify(data)}`);
  };
  try {
    client.on('connectionStateChange', connectionStateChangeCallback);
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
4. Subscribes to the property change event.
  ```
  let propertyChangeCallback:(data: ssap.Property) => void = (data: ssap.Property) => {
    hilog.info(this.domainId, this.logTag, `Property changed: ${JSON.stringify(data)}`);
    // ...
  };
  try {
    client.on('propertyChange', propertyChangeCallback);
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
5. Initiate a connection to the server. After the connection is successful, you will receive the callback for connection status changes subscribed to in Step 3. Then, you can perform data transfer.
  ```
  try {
    client.connect().then(() => {
      hilog.info(this.domainId, this.logTag, `Connect success`);
    }).catch((err: BusinessError) => {
      hilog.error(this.domainId, this.logTag, `errCode: ${err.code}, errMessage: ${err.message}`);
    });
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
6. Obtains a list of services supported by the server.
  ```
  try {
    client.getServices().then((result: Array<ssap.Service>) => {
      // ...
      hilog.info(this.domainId, this.logTag, `Get services successfully: ${JSON.stringify(result)}`);
      // ...
    }).catch((err: BusinessError) => {
      hilog.error(this.domainId, this.logTag, `errCode: ${err.code}, errMessage: ${err.message}`);
    });
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
7. Read the property value of a specified service. The [serviceUuid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#property) and [propertyUuid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#property) parameters in the **property** object are obtained in Step 6.
  ```
  const SERVICE_UUID: string = 'FFFFFFFF-1234-5678-ABCD-000000001234';
  const PROPERTY_UUID: string = 'FFFFFFFF-1234-5678-ABCD-000000001234';
  
  let arrayBufferProperty = new ArrayBuffer(1);
  let properV = new Uint8Array(arrayBufferProperty);
  properV[0] = 1;
  let property: ssap.Property = {
    serviceUuid: SERVICE_UUID,
    propertyUuid: PROPERTY_UUID,
    value: arrayBufferProperty
  };
  // ...
  try {
    client.readProperty(property).then((result: ssap.Property) => {
      hilog.info(this.domainId, this.logTag, `Read property successfully: ${JSON.stringify(result)}`);
      // ...
    }).catch((err: BusinessError) => {
      hilog.error(this.domainId, this.logTag, `errCode: ${err.code}, errMessage: ${err.message}`);
    });
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
8. Write the property value of a specified service. The [serviceUuid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#property) and [propertyUuid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#property) parameters in the **property** object are obtained in Step 6.
  ```
  try {
    let properValue = new Uint8Array(arrayBufferProperty);
    properValue[0] = 1;
    client.writeProperty(property, ssap.PropertyWriteType.WRITE_NO_RESPONSE).then(() => {
      hilog.info(this.domainId, this.logTag, `Write property success`);
      // ...
    }).catch((err: BusinessError) => {
      hilog.error(this.domainId, this.logTag, `errCode: ${err.code}, errMessage: ${err.message}`);
    });
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
9. Enable the property change notification. The [serviceUuid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#property) and [propertyUuid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-ssap#property) parameters in the **property** object are obtained in Step 6.
  If a property value changes on the server, the client will receive updated data through the event subscribed to in Step 4.
  ```
  try {
    client.setPropertyNotification(property, true).then(() => {
      hilog.info(this.domainId, this.logTag, `setPropertyNotification success`);
      // ...
    }).catch((err: BusinessError) => {
      hilog.error(this.domainId, this.logTag, `errCode: ${err.code}, errMessage: ${err.message}`);
    });
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```

#### Sample Code

For details about the SSAP client functions, see the implementation method in **entry/src/main/ets/pages/SsapClientPage.ets** in [NearLink sample code](https://gitcode.com/harmonyos_samples/nearlink-kit_-sample-code).
