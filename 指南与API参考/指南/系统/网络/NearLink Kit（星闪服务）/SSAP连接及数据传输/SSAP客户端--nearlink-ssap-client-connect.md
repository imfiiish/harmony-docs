---
title: "SSAP客户端"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/nearlink-ssap-client-connect
fileName: nearlink-ssap-client-connect
lang: cn
section: "指南与API参考 > 指南 > 系统 > 网络 > NearLink Kit（星闪服务） > SSAP连接及数据传输"
updated: "2026-11-30 07:14:34"
---
# SSAP客户端

提供SSAP（SparkLink Service Access Protocol）客户端相关的连接、数据传输和服务操作功能。

#### 场景介绍

提供设备作为客户端的能力，客户端可连接服务端进行数据传输。

#### 接口说明

| 接口名 | 描述 |
| --- | --- |
| [createClient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#createclient)(address: string): Client | 创建ssap客户端实例。 |
| [connect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#connect)(): Promise<void> | 向服务端发起连接。 |
| [getServices](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#getservices)(): Promise<Array<Service>> | 获取服务端支持的服务列表。使用Promise异步回调。 |
| [readProperty](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#readproperty)(property: Property): Promise<Property> | 读取服务端属性。使用Promise异步回调。 |
| [writeProperty](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#writeproperty)(property: Property, writeType: PropertyWriteType): Promise<void> | 写入服务端属性。使用Promise异步回调。 |
| [setPropertyNotification](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#setpropertynotification)(property: Property, enable: boolean): Promise<void> | 启用/禁用某个属性变化的通知。 |
| [on](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#on-propertychange)(type: 'propertyChange', callback: Callback<Property>): void | 订阅属性变化事件。使用callback异步回调。 |
| [on](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#on-connectionstatechange)(type: 'connectionStateChange', callback: Callback<ConnectionChangeState>): void | 订阅连接状态变化事件。使用callback异步回调。 |

#### 开发步骤

1. 导入相关模块。
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { scan, ssap, dataTransfer, constant, remoteDevice } from '@kit.NearLinkKit';
  ```
2. 创建ssap客户端实例。其中参数addr是通过[扫描流程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/nearlink-start-scan)获取的远端设备地址。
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
3. 订阅连接状态变化事件。其中client对象在步骤2创建，后续步骤中使用的client对象也是一样，不再赘述。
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
4. 订阅属性变化事件。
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
5. 向服务端发起连接。连接成功后会收到步骤3中订阅的连接状态变化的回调，之后可以进行数据交互。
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
6. 获取服务端支持的服务列表。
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
7. 读取指定服务的属性值，参数property中的[serviceUuid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#property)以及[propertyUuid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#property)通过步骤6获取。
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
8. 写入指定服务的属性值，参数property中的[serviceUuid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#property)以及[propertyUuid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#property)通过步骤6获取。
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
9. 设置支持属性变化通知，参数property中的[serviceUuid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#property)以及[propertyUuid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-ssap#property)通过步骤6获取。
  之后如果服务端属性值发生变化，则客户端通过步骤4订阅的事件接收新数据。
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

#### 示例代码

SSAP客户端功能可参考[星闪示例代码](https://gitcode.com/harmonyos_samples/nearlink-kit_-sample-code)，entry/src/main/ets/pages/SsapClientPage.ets中的实现方法。
