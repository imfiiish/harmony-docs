---
title: "Managing SSAP Connections and Services"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-ssap-connection-guide
fileName: nearlink-ssap-connection-guide
lang: en
section: "Guides and API references > Guides > System > Network > Connectivity Kit > NearLink"
updated: "2026-12-02 11:53:15"
---
# Managing SSAP Connections and Services

Service management and interaction between NearLink devices are implemented based on the SparkLink Service Access Protocol (SSAP). This protocol defines the structure, discovery, and access process of services, as well as the signaling used in the process, enabling NearLink devices to interconnect at the service layer. An application can participate as a server or a client:

- Server: the bearer of services. It creates services and declares the properties in them, receives and responds to read and write requests from clients for properties, and can push updates to clients that have enabled notifications when a property value changes.
- Client: the consumer of services. It scans for and discovers server devices and initiates a connection. After the connection is established, it can obtain the service list supported by the server, read or write properties, and subscribe to property change notifications.

After the server creates services and declares properties, the client can scan for, discover, and connect to the server, obtain the service list, read and write properties, and subscribe to property change notifications. After the interaction is complete, the connection is disconnected.

A typical development scenario is as follows: peripheral devices such as keyboards and mice act as servers to provide input services to a central device, and applications on the central device act as clients to access the services and properties of the peripheral devices.

Before development, complete the permission declaration and runtime request as described in [Getting Started](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-preparations-guide), and ensure that NearLink is enabled on the device (see [Getting Started > Querying the NearLink Switch State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-preparations-guide#querying-the-nearlink-switch-state)).

#### SSAP Server Development

The SSAP server is the bearer of services: it creates services and declares properties, receives and responds to property read and write requests from clients, and can push property changes to clients that have enabled notifications through [notifyPropertyChanged()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-ssap#notifypropertychanged).

After an SSAP connection is established, the SSAP server advertising stops automatically. If you want the server to be discovered by clients later, see [Discovering NearLink Devices > Initiating NearLink Advertising](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-device-discovery-guide#initiating-nearlink-advertising) to start advertising again.

#### Available APIs

The following table lists the APIs for SSAP server management. For the complete API descriptions and sample code, see [@ohos.nearlink.ssap (NearLink SSAP Connection Capability)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-ssap).

| Name | Description |
| --- | --- |
| createServer(): Server | Creates an SSAP server instance. |
| addService(service: Service): void | Adds a service to the server. |
| onConnectionStateChange(callback: Callback<ConnectionChangeState>): void | Subscribes to connection state change events. This API uses an asynchronous callback to return the result. |
| onPropertyRead(callback: Callback<PropertyReadRequest>): void | Subscribes to client property read request events. This API uses an asynchronous callback to return the result. |
| onPropertyWrite(callback: Callback<PropertyWriteRequest>): void | Subscribes to client property write request events. This API uses an asynchronous callback to return the result. |
| notifyPropertyChanged(address: string, property: Property): Promise<void> | Notifies the client of property value updates. This API uses a Promise to return the result. |

#### How to Develop

1. Import the required modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { ssap } from '@kit.ConnectivityKit';
  ```
2. Define SSAP server variables for use in subsequent steps.
  ```
  let server: ssap.Server;
  let propertyValue1: number;
  let propertyValue2: number;
  ```
3. Create an SSAP server instance.
  ```
  try {
    server = ssap.createServer();
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
4. Add the services supported by the server. Services and properties use custom UUIDs (standard UUIDs are prohibited). For details, see [NearLink FAQ > What Is the Difference Between Standard UUIDs and Custom UUIDs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq-guide#what-is-the-difference-between-standard-uuids-and-custom-uuids). Properties that support notifications must declare the client property configuration descriptor. For details, see [NearLink FAQ > What Is the Role of the SSAP Property Descriptor](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq-guide#what-is-the-role-of-the-ssap-property-descriptor). If you want clients to discover the server through scanning and establish a connection, the server must call [advertising.startAdvertising()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-advertising#advertisingstartadvertising) to actively start advertising. For details, see [Discovering NearLink Devices > Initiating NearLink Advertising](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-device-discovery-guide#initiating-nearlink-advertising).
  ```
  try {
    let property1: ssap.Property = {
      serviceUuid: 'FFFFFFFF-1234-5678-ABCD-000000001234',
      propertyUuid: 'FFFFFFFF-1234-5678-ABCD-000000001235',
      value: new ArrayBuffer(1),
      operation: ssap.Operation.READABLE | ssap.Operation.WRITE_NO_RESPONSE | ssap.Operation.NOTIFY,
      descriptors: [{
        serviceUuid: 'FFFFFFFF-1234-5678-ABCD-000000001234',
        propertyUuid: 'FFFFFFFF-1234-5678-ABCD-000000001235',
        value: new ArrayBuffer(2),
        descriptorType: ssap.PropertyDescriptorType.CLIENT_PROPERTY_CONFIG,
        isWriteable: true
      }]
    };
  
    let property2: ssap.Property = {
      serviceUuid: 'FFFFFFFF-1234-5678-ABCD-000000001234',
      propertyUuid: 'FFFFFFFF-1234-5678-ABCD-000000001236',
      value: new ArrayBuffer(1),
      operation: ssap.Operation.READABLE | ssap.Operation.WRITE_WITH_RESPONSE
    };
  
    let service: ssap.Service = {
      serviceUuid: 'FFFFFFFF-1234-5678-ABCD-000000001234',
      properties: [property1, property2]
    };
  
    server.addService(service);
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
5. Subscribe to connection state change events, and save the client address in the callback for subsequent notifications. When you no longer need to subscribe to the events, call [offConnectionStateChange()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-ssap#offconnectionstatechange) to unsubscribe.
  ```
  try {
    server.onConnectionStateChange((data: ssap.ConnectionChangeState) => {
      hilog.info(0x0000, 'testTag', `Connection state: ${JSON.stringify(data)}`);
      this.connectedAddress = data.address;
      // ...
    });
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
6. Subscribe to client property read request events. After the server receives a read request, the framework automatically replies with the current value of the property.
  ```
  try {
    server.onPropertyRead((data: ssap.PropertyReadRequest) => {
      hilog.info(0x0000, 'testTag', `Property read: ${JSON.stringify(data)}`);
      // ...
    });
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
7. Subscribe to the client property write request event and save the written value to the corresponding property. When the event subscription is no longer needed, call [offPropertyWrite()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-ssap#offpropertywrite) to unsubscribe.
  ```
  try {
    // Property write request: save the written value to the corresponding property.
    server.onPropertyWrite((data: ssap.PropertyWriteRequest) => {
      hilog.info(0x0000, 'testTag', `Property write: ${JSON.stringify(data)}`);
      // ...
    });
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
8. Notify the client of the property value update. Here, connectedAddress is the address of the connected client, which is assigned and saved in the connection state callback in step 5.
  ```
  try {
    // Update the property with a fixed sample value; replace it with service data in actual development.
    propertyValue1 = 0x4E;
    let buffer = new ArrayBuffer(1);
    new Uint8Array(buffer)[0] = propertyValue1;
    let property: ssap.Property = {
      serviceUuid: 'FFFFFFFF-1234-5678-ABCD-000000001234',
      propertyUuid: 'FFFFFFFF-1234-5678-ABCD-000000001235',
      value: buffer
    };
    await server.notifyPropertyChanged(this.connectedAddress, property);
    // ...
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```

#### SSAP Client Development

An SSAP client is the consumer of services: it discovers server devices by scanning and initiates a connection. After the connection is established, it can obtain the list of services supported by the server, read and write properties, and subscribe to property change notifications.

#### Available APIs

The following table lists the APIs for SSAP client connection. For the complete API descriptions and sample code, see [@ohos.nearlink.ssap (NearLink SSAP Connection Capability)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-ssap).

| Name | Description |
| --- | --- |
| createClient(address: string): Client | Creates an SSAP client instance. |
| connect(): Promise<void> | Initiates a connection to the server. This API uses a Promise to return the result. |
| disconnect(): Promise<void> | Initiates disconnection from the server to disconnect an existing connection or terminate a connection being established. This API uses a Promise to return the result. |
| getServices(): Promise<Array<Service>> | Obtains the list of services supported by the server. This API uses a Promise to return the result. |
| readProperty(property: Property): Promise<Property> | Reads a property from the server. This API uses a Promise to return the result. |
| writeProperty(property: Property, writeType: PropertyWriteType): Promise<void> | Writes a property to the server. This API uses a Promise to return the result. |
| setPropertyNotification(property: Property, enable: boolean): Promise<void> | Enables or disables property change notifications. This API uses a Promise to return the result. |
| onPropertyChange(callback: Callback<Property>): void | Subscribes to property change events. This API uses an asynchronous callback to return the result. |
| onConnectionStateChange(callback: Callback<ConnectionChangeState>): void | Subscribes to connection state change events. This API uses an asynchronous callback to return the result. |

#### How to Develop

1. Import the required modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { ssap } from '@kit.ConnectivityKit';
  ```
2. Define SSAP client variables for use in subsequent steps.
  ```
  let client: ssap.Client;
  ```
3. Create an SSAP client instance. The address parameter is the remote device address obtained through the [NearLink scan](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-device-discovery-guide#initiating-a-nearlink-scan).
  ```
  try {
    client = ssap.createClient(address);
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
4. Subscribe to connection state change events.
  ```
  try {
    client.onConnectionStateChange((data: ssap.ConnectionChangeState) => {
      hilog.info(0x0000, 'testTag', `Connection state: ${JSON.stringify(data)}`);
      // ...
    });
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
5. Subscribe to property change events. When you no longer need to subscribe to events, call [offConnectionStateChange()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-ssap#offconnectionstatechange) and [offPropertyChange()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-ssap#offpropertychange) to unsubscribe.
  ```
  try {
    client.onPropertyChange((data: ssap.Property) => {
      hilog.info(0x0000, 'testTag', `Property changed: ${JSON.stringify(data)}`);
      // ...
    });
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
6. Initiate a connection to the server. After the connection is established, the connection state change event subscribed to in step 4 is triggered, and you can confirm the connection result in the callback.
  ```
  try {
    await client.connect();
    // ...
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
7. Obtain the list of services supported by the server. The service list is used to confirm the service capabilities provided by the server. The services and properties specified when reading or writing properties later must be included in the service list.
  ```
  let services: ssap.Service[] = [];
  try {
    services = await client.getServices();
    // ...
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
8. Enable property change notifications. Call [setPropertyNotification()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-ssap#setpropertynotification) to enable notifications for a specified property. The corresponding property on the server must declare the NOTIFY operation and the client property configuration descriptor; otherwise, the client cannot receive property change notifications. For the complete conditions, see [NearLink FAQ > How Does the Client Receive Property Change Notifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq-guide#how-does-the-client-receive-property-change-notifications).
  ```
  try {
    await client.setPropertyNotification(property, true);
    // ...
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
9. Read the property value of a specified service. property is the property to read, which can be obtained from the service list returned by [getServices()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-ssap#getservices). The service and property UUIDs must be custom UUIDs and must be consistent with the UUIDs declared on the server. For details, see [NearLink FAQ > What Is the Difference Between Standard UUIDs and Custom UUIDs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq-guide#what-is-the-difference-between-standard-uuids-and-custom-uuids).
  ```
  let result: ssap.Property | null = null;
  try {
    result = await client.readProperty(property);
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
10. Write the property value of a specified service. property is the property to write, which can be obtained from the service list.
  ```
  try {
    let valueBuffer = new ArrayBuffer(1);
    let value = new Uint8Array(valueBuffer);
    value[0] = 1;
    property.value = valueBuffer;
  
    await client.writeProperty(property, ssap.PropertyWriteType.WRITE_NO_RESPONSE);
    // ...
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
