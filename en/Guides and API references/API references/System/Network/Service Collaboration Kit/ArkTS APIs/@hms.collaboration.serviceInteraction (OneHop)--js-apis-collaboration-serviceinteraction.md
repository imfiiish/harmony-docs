---
title: "@hms.collaboration.serviceInteraction (OneHop)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-collaboration-serviceinteraction
fileName: js-apis-collaboration-serviceinteraction
lang: en
section: "Guides and API references > API references > System > Network > Service Collaboration Kit > ArkTS APIs"
updated: "2026-12-02 12:00:52"
---
# @hms.collaboration.serviceInteraction (OneHop)

This module provides the OneHop capability, which allows devices to trigger connections, transfer information, and disconnect connections by tapping the top of the devices.

**Since:** 26.0.0

#### Modules to Import

```
import { serviceInteraction } from '@kit.ServiceCollaborationKit';
```

#### TriggerType

Enumerates the modes for triggering OneHop.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| KNOCK | 'knock' | OneHop is triggered by tapping the top of the devices. |

#### CollaborationConfig

Parameter configuration for registering the OneHop callback method.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| triggerType | [TriggerType](#triggertype) | No | No | Mode for triggering OneHop. Currently, only the **'knock'** mode is supported. |
| windowId | number | No | No | App window ID for the registration of multiple windows, which is used to distinguish the callback registration of different windows. It is obtained through [this.getUIContext().getWindowId()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getwindowid23). |
| appLinking | string | No | Yes | App link for redirecting to a specified app page after a tap. The value is in URL format. |
| timeOut | number | No | Yes | Timeout interval for automatically disconnecting a connection after no data is transmitted. The value is an integer. The default value is **20**. Unit: second. |

#### Connection

Link management object for establishing a link between devices. It is used to manage connections, send messages, and disconnect connections.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| connectId | number | No | No | ID of the link established between devices. Unique ID of a connection session, which is used to distinguish different connection devices. |

#### sendMessage

sendMessage(data: ArrayBuffer): Promise<void>

Sends information to the peer device in the connection. This API uses a promise to return the result.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.KNOCK_COLLABORATION

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| data | ArrayBuffer | Yes | Information to be sent to the peer end. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-servicecollaboration).

| ID | Error Message |
| --- | --- |
| 201 | The permissions check failed. |
| 1028501001 | IPC communication exception. |
| 1028501002 | Invalid parameter. |

**Example:**

For details, please refer to [Example](#example).

#### disconnect

disconnect(): Promise<void>

Disconnects from the peer device. This API uses a promise to return the result.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.KNOCK_COLLABORATION

**Since:** 26.0.0

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-servicecollaboration).

| ID | Error Message |
| --- | --- |
| 201 | The permissions check failed. |
| 1028501001 | IPC communication exception. |

**Example:**

For details, please refer to [Example](#example).

#### ServiceInteractionCallback

Callback object required for registering the OneHop callback method.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.0

#### onDeviceConnect

onDeviceConnect(connection: Connection): void

Connects to the peer device successfully.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| connection | [Connection](#connection) | Yes | Link management object for establishing a link between devices. It contains the connection ID and operation method, which can be used to send messages and disconnect connections. |

**Example:**

For details, please refer to [Example](#example).

#### onDeviceDisconnect

onDeviceDisconnect(connection: Connection, retCode: number): void;

Callback triggered when the peer end is disconnected. This method is called when the connection is disconnected.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| connection | [Connection](#connection) | Yes | Link management object for establishing a link between devices. It contains the connection ID and operation method, which can be used to send messages and disconnect connections. |
| retCode | number | Yes | Status code of the connection to the peer device, indicating the cause of the disconnection. The value is an integer. The value **0** indicates a normal disconnection, and a non-zero value indicates an abnormal disconnection. |

**Example:**

For details, please refer to [Example](#example).

#### onMessageReceive

onMessageReceive(connection: Connection, data: ArrayBuffer): void

Callback triggered when a message is received from the peer end. When the peer device sends a message through the **Connection** object, the local end receives this callback.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| connection | [Connection](#connection) | Yes | Link management object for establishing a link between devices. It contains the connection ID and operation method, which can be used to send messages and disconnect connections. |
| data | ArrayBuffer | Yes | Information received by the local end from the peer end. |

**Example:**

For details, please refer to [Example](#example).

#### onConnectFail

onConnectFail(retCode: number): void

Callback triggered when the connection to the peer device fails. The system calls this method when a connection fails to be established between devices in OneHop mode.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| retCode | number | Yes | Status code of the connection to the peer device, indicating the cause of the connection failure. The value is an integer. A non-zero value indicates that the connection fails. |

**Example:**

For details, please refer to [Example](#example).

#### onServiceInteraction

onServiceInteraction(config: CollaborationConfig, callbacks: ServiceInteractionCallback): void

Registers the OneHop callback method. After the registration is successful, the system calls the corresponding callback method when a connection is triggered between devices in OneHop mode.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.KNOCK_COLLABORATION

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [CollaborationConfig](#collaborationconfig) | Yes | Parameter for registering the OneHop callback method. The configuration includes the triggering mode, window ID, app link, and timeout interval. |
| callbacks | [ServiceInteractionCallback](#serviceinteractioncallback) | Yes | Callback object required for registering the OneHop callback method. The callback methods include device connection, disconnection, message receiving, and connection failure. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-servicecollaboration).

| ID | Error Message |
| --- | --- |
| 201 | The permissions check failed. |
| 1028501001 | IPC communication exception. |
| 1028501002 | Invalid parameter. |

**Example:**

For details, please refer to [Example](#example).

#### offServiceInteraction

offServiceInteraction(config: CollaborationConfig, callbacks?: ServiceInteractionCallback): void

Unregisters the OneHop callback method. After this method is called, the callback for events such as device connection, disconnection, and message receiving will no longer be received.

**System capability:** SystemCapability.Collaboration.Connection

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.KNOCK_COLLABORATION

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [CollaborationConfig](#collaborationconfig) | Yes | Parameter for registering the OneHop callback method. The configuration includes the triggering mode, window ID, app link, and timeout interval. |
| callbacks | [ServiceInteractionCallback](#serviceinteractioncallback) | No | Callback object required for unregistering the OneHop callback method. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-servicecollaboration).

| ID | Error Message |
| --- | --- |
| 201 | The permissions check failed. |
| 1028501001 | IPC communication exception. |
| 1028501002 | Invalid parameter. |

**Example:**

For details, please refer to [Example](#example).

#### Example

```
import { serviceInteraction } from '@kit.ServiceCollaborationKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { util } from '@kit.ArkTS';

/**
 * Connection information encapsulation.
 */
interface ConnectionInfo {
  connection: serviceInteraction.Connection;
  deviceName: string;
}

/**
 * Core process:
 * 1. Register a listener: Register onServiceInteraction only once.
 * 2. Process the callback: Each time the devices tap with each other, a callback is triggered, and a new Connection object is returned.
 * 3. Multi-connection processing: Use connectionList to manage multiple connections, and set a callback for each connection.
 */
@Entry
@Component
struct LuckyCardExchangePage {
  @State connectionStatus: string = 'Disconnected'
  @State connectionList: ConnectionInfo[] = [];
  @State windowId: number = 0;
  private appLinking: string = 'https://example.com/luckycard/exchange';
  @State sendMessage: string = '';
  @State receivedMessage: string = '';

  aboutToAppear() {
    this.windowId = this.getUIContext().getWindowId() as number;
    this.registerServiceInteraction();
  }

  aboutToDisappear() {
    this.unregisterServiceInteraction();
    this.disconnectAll();
  }

  /**
   * 1. Register a listener (only once).
   *
   * Important: This callback may be called multiple times, and is triggered each time the devices tap with each other.
   * Each call returns a new Connection object.
   */
  private registerServiceInteraction(): void {
    const config: serviceInteraction.CollaborationConfig = {
      triggerType: serviceInteraction.TriggerType.KNOCK,
      windowId: this.windowId,
      appLinking: this.appLinking
    };

    // 2. Process the callback: Use a unified entry to process all connection events.
    const callback: serviceInteraction.ServiceInteractionCallback = {
      onDeviceConnect: (connection: serviceInteraction.Connection) => {
        this.addConnection(connection);
      },
      onDeviceDisconnect: (connection: serviceInteraction.Connection, retCode: number) => {
        this.onDisconnected(connection, retCode);
      },
      onMessageReceive: (connection: serviceInteraction.Connection, data: ArrayBuffer) => {
        this.onMessageReceived(connection, data);
      },
      onConnectFail: (retCode: number) => {
        hilog.info(0, 'MEMOMOCK', 'Connection failed. Error code: ' + retCode);
      },
    };
    try {
      serviceInteraction.onServiceInteraction(config, callback);
    } catch (error) {
      hilog.error(0, 'MEMOMOCK', 'Registration failed. Message: ' + error.message);
    }
    hilog.info(0, 'MEMOMOCK', 'Service interaction listener registered.');
  }

  /**
   * Unregisters the listener.
   */
  private unregisterServiceInteraction(): void {
    const config: serviceInteraction.CollaborationConfig = {
      triggerType: serviceInteraction.TriggerType.KNOCK,
      windowId: this.windowId,
      appLinking: this.appLinking
    };
    try {
      serviceInteraction.offServiceInteraction(config);
    } catch (error) {
      hilog.error(0, 'MEMOMOCK', 'Unregistration failed. Message: ' + error.message);
    }
    hilog.info(0, 'MEMOMOCK', 'Service interaction listener canceled.');
  }

  /**
   * 3. Multi-connection processing: Add a new connection.
   *
   * This method is called each time two devices tap with each other to create a ConnectionInfo object.
   */
  private addConnection(connection: serviceInteraction.Connection): void {
    // Check whether a connection with the same connection ID already exists.
    const exists = this.connectionList.some(
      item => item.connection.connectId === connection.connectId
    );

    if (exists) {
      hilog.info(0, 'MEMOMOCK', 'Connection already exists. connectionId: ' + connection.connectId);
      return;
    }

    // Create a connection.
    const connectionInfo: ConnectionInfo = {
      connection: connection,
      deviceName: 'Device' + (this.connectionList.length + 1)
    };
    // Add the connection to the connection list.
    this.connectionList.push(connectionInfo);
    this.updateConnectionStatus();

    hilog.info(0, 'MEMOMOCK', 'New connection established. connectionId: ' + connection.connectId +
      ', Current connections: ' + this.connectionList.length));
  }

  /**
   * Process the disconnection (identified by the connection ID).
   */
  private onDisconnected(connection: serviceInteraction.Connection, retCode: number): void {
    const index = this.connectionList.findIndex(
      item => item.connection.connectId === connection.connectId
    );

    if (index > -1) {
      this.connectionList.splice(index, 1);
      hilog.info(0, 'MEMOMOCK', 'Disconnected, connectionId: ' + connection.connectId + ', retCode: ' + retCode);
    }

    this.updateConnectionStatus();
  }

  /**
   * Process the message receiving (identified by the connection ID).
   */
  private onMessageReceived(connection: serviceInteraction.Connection, data: ArrayBuffer): void {
    const connectionInfo = this.connectionList.find(
      item => item.connection === connection
    );

    const deviceName = connectionInfo ? connectionInfo.deviceName : 'Unknown device'
    hilog.info(0, 'MEMOMOCK', 'Message received. Device: ' + deviceName + ', connectionId: ' + connection.connectId);
    let decoder = util.TextDecoder.create('utf-8');
    let str = decoder.decodeToString(new Uint8Array(data));
    hilog.info(0, 'MEMOMOCK', 'data: ' + data + ', str: ' + str);
    this.receivedMessage = str;
  }

  /**
   * Update the connection status.
   */
  private updateConnectionStatus(): void {
    this.connectionStatus = this.connectionList.length > 0
      ? 'Connected to ' + this.connectionList.length + ' devices'
      : 'Not connected',
  }

  /**
   * Disconnect all connections.
   */
  private disconnectAll(): void {
    this.connectionList.forEach(item => {
      item.connection.disconnect();
    });
    this.connectionList = [];
    this.updateConnectionStatus();
  }

  build() {
    Column() {
      Text('OneHop for collaboration')
        .fontSize(24)
        .fontWeight(FontWeight.Bold)
        .margin({ top: 40, bottom: 20 })

      Text('Connection status: ' + this.connectionStatus)
        .fontSize(16)
        .margin({ bottom: 20 })

      if (this.connectionList.length > 0) {
        Text('Connected device:')
          .fontSize(14)
          .margin({ bottom: 10 })

        ForEach(this.connectionList, (item: ConnectionInfo) => {
          Text(item.deviceName + ' (ID: ' + item.connection.connectId + ')')
            .fontSize(14)
            .margin({ bottom: 5 })
        })
      }

      Text('Instructions: Tap two devices together to establish a connection.')
        .fontSize(12)
        .fontColor(Color.Gray)
        .margin({ top: 20 })

      if (this.connectionList.length > 0) {
        TextInput()
          .margin({ top: 20, bottom: 20 })
          .onChange((value) => {
            this.sendMessage = value;
          })
        Button('Send a message to the connected device').onClick(() => {
          this.connectionList.forEach((connnection) => {
            let textEncoder: util.TextEncoder = new util.TextEncoder();
            let uint8Array = new Uint8Array(textEncoder.encodeInto(this.sendMessage).length);
            textEncoder.encodeIntoUint8Array(this.sendMessage, uint8Array);
            try {
              connnection.connection.sendMessage(uint8Array.buffer);
            } catch (error) {
              hilog.error (0, 'MEMOMOCK', 'Message sending failed. Message: ' + error.message);
            }
          })
        })

        Button('Disconnected').onClick (() => {
          this.connectionList.forEach((connnection) => {
            try {
              connnection.connection.disconnect();
            } catch (error) {
              hilog.error (0, 'MEMOMOCK', 'Disconnection failed. Message: ' + error.message);
            }
          })
        })
      }

      if(this.receivedMessage != '' && this.connectionList.length > 0){
        TextArea({
          text: this.receivedMessage
        })
          .margin({ top: 20, bottom: 20 })
      }
    }
    .width('100%')
    .height('100%')
    .padding(20)
  }
}
```
