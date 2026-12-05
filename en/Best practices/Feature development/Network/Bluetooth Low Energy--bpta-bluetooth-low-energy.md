---
title: "Bluetooth Low Energy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-bluetooth-low-energy
fileName: bpta-bluetooth-low-energy
lang: en
section: "Best practices > Feature development > Network"
updated: "2026-11-23 13:48:54"
---
# Bluetooth Low Energy

#### Overview

Bluetooth is a short-range wireless technology standard that is used for exchanging data between fixed and mobile devices. Bluetooth Low Energy (BLE) is a Bluetooth technology designed for lower power consumption. It supports BLE scan, BLE advertising, and Generic Attribute Profile (GATT)-based connection and data transmission. Compared with Classic Bluetooth, BLE allows for lower power consumption and is applicable to devices with long standby time, such as smart watches, healthcare devices, and smart home devices.

This section uses the heartbeat monitor as an example to describe how to implement BLE scanning management, BLE connection state management, and BLE characteristic synchronization on the server and client.

#### How to Implement

Key steps for BLE communication implementation:

1. Advertising and scanning: On the server side, create a GattServer instance, define service characteristics, configure advertising parameters, and start advertising after verifying the Bluetooth state. On the client side, ensure Bluetooth is enabled, configure scan filter criteria, register a device discovery callback, and start scanning to discover connectable devices.
2. Connection management: On the server side, subscribe to GATT profile connection state change events through on('connectionStateChange') to manage the connection lifecycle. On the client side, create a GattClientDevice instance by using the scanned server's advertising address, subscribe to GATT profile connection state change events through on('BLEConnectionStateChange'), initiate a connection request, retrieve services and characteristics upon successful connection, and enable characteristic change notifications for data transmission.
3. Data transmission: On the server side, subscribe to descriptor write request events, prepare data (such as heart rate values), and send the data to the connected client through the characteristic notification mechanism. On the client side, listen for characteristic change events, receive and parse the data, and update the UI or execute the corresponding logic based on service requirements.
4. Disconnection: On the server side, handle disconnection events in the connection state callback, stop advertising, and release resources. On the client side, actively disconnect from the server, close the GATT client, unregister listeners, and reset the connection state. The client may also persist the device ID to enable automatic reconnection.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/05OrEL4VSgGi-vjpnBVd-w/en-us_image_0000002795564004.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA39C57888A238C2428C6591085499950EC1527E2162EBE52E32BC4C13E62FDE)

#### Key Technologies

To implement BLE communication capabilities, you need to use the APIs provided by [@ohos.bluetooth.ble](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble) and [@ohos.bluetooth.access](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-access) modules. The APIs used by the server include [access.enableBluetooth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-access#accessenablebluetooth), [ble.createGattServer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#blecreategattserver), [ble.startAdvertising](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#blestartadvertising), and [notifyCharacteristicChanged](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#notifycharacteristicchanged). The APIs used by the client include [access.enableBluetooth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-access#accessenablebluetooth), [ble.on('BLEDeviceFind')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#bleonbledevicefind), [ble.startBLEScan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#blestartblescan), [connect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#connect), [on('BLECharacteristicChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#onblecharacteristicchange), [on('BLEConnectionStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#onbleconnectionstatechange), and [access.addPersistentDeviceId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-access#accessaddpersistentdeviceid16).

#### How to Develop

The BLE development procedure is as follows:

**On the Server Side**

1. Check whether Bluetooth is enabled. If not, call enableBluetooth() to enable it.
2. Call createGattServer() to create a GattServer instance, which represents the server in a GATT connection.
3. Call addService() to add a service on the server.
4. Call startAdvertising() to start BLE advertising to send data to the client.
5. Call on('connectionStateChange') to subscribe to GATT profile connection state change events on the server.
6. Call notifyCharacteristicChanged() to notify the connected client of characteristic changes on the server.

**On the Client Side**

1. Check whether Bluetooth is enabled. If not, call enableBluetooth() to enable it.
2. Call ble.on('BLEDeviceFind') to subscribe to BLE device scan result reporting events and call startBLEScan() to start a BLE scan.
3. Based on the advertising address of the scanned server, call createGattClientDevice(deviceId) to create a GattClientDevice instance, which represents the client in a GATT connection.
4. Call on('BLEConnectionStateChange') to subscribe to GATT profile connection state change events on the server, and call connect() to connect to the BLE peripheral device.
5. If the connection state returned by the on('BLEConnectionStateChange') callback function is STATE_CONNECTED, call getServices() to discover services and obtain all services supported by the server.
6. After services are discovered via getServices(), call setCharacteristicChangeNotification() to enable notifications for characteristic changes on the server, and call on('BLECharacteristicChange') to subscribe to BLE characteristic change events.
7. After notifications for characteristic changes on the server are enabled, call writeCharacteristicValue() or writeDescriptorValue() to write data to the specified characteristic or descriptor on the server.

#### Bluetooth Scanning Management

#### When to Use

BLE devices are ubiquitous in daily life. When a mobile device enables Bluetooth discovery, dozens or even hundreds of BLE advertising devices are often detected nearby. Without an effective management mechanism, apps will face the following challenges:

- Excessive resource consumption: Processing a large number of irrelevant devices increases CPU and power consumption.
- Poor user experience: A long device list makes it difficult for users to find target devices.
- Reduced connection success rate: In a complex BLE environment, it is difficult to accurately identify target devices.

In this section, a heart rate monitoring scenario is simulated, where users only need to connect to a specific heart rate monitor, rather than all nearby BLE devices. This requirement makes BLE scan management critical, and a custom scan filter can deliver the following capabilities:

- Displaying only devices that support the heart rate service.
- Filtering out devices from non-target vendors.
- Reducing UI refresh frequency and improving application responsiveness.
- Reducing power consumption and extending device battery life.

This management mechanism enables users to quickly find and connect to the intended heart rate monitor, enhancing user experience.

#### How to Implement

During BLE scanning, the server and client follow a clear workflow for efficient device discovery.

On the server side (such as a heart rate monitor), initialize BLE services and configure advertising parameters. The key steps are setting the service UUID (such as [0000180D](#table129904207417) for the heart rate service) and custom manufacturer data, and starting periodic advertising. This advertising includes standard service identifiers and embeds a unique manufacturer ID (such as [0x027D](#table129904207417)) and data mode, enabling precise client-side filtering and accurate device identification in complex wireless environments.

On the client side, check whether Bluetooth is enabled, and create a custom scan filter that matches the target service UUID, manufacturer ID, and specific data mode. Configure low-power scan mode and an appropriate interval to balance discovery speed and power consumption. When advertising packets are captured, the system automatically filters them against the filter criteria and returns only matched devices to the application layer via callbacks. The application then deduplicates and caches the results, and finally displays the simplified list of available devices on the UI.

Note that BLE advertising and scanning are power-intensive operations. Apps should terminate these processes at the appropriate time. For example, on the client side, they should stop scanning immediately after successfully connecting to the target device; on the server side, they should stop advertising once the intended connection is established or the preset timeout is reached. This focus on power efficiency not only significantly extends device battery life but also is a key practice for professional Bluetooth application development.

This collaborative mechanism significantly boosts BLE connection efficiency. The precise advertising on the server and intelligent filtering on the client complement each other, eliminating resource waste caused by traditional full scans. By the time users view the device list in the application, multi-layered filtering is already complete: non-BLE devices are filtered out at the hardware layer, service-mismatched devices are filtered out at the protocol layer, and target devices are validated via manufacturer data at the application layer. This hierarchical filtering strategy not only accelerates device discovery but also significantly reduces system power consumption, laying a solid foundation for subsequent connections and data transmission.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/6QmrBvSgR5ySQTS2ZrDhWg/en-us_image_0000002824004039.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=954BF1DC921F7F08B14BA7525275AFFA961E7CE1EA0B3F6B43DDD3B00E56CE97)

**Key Technologies**

On the server side:

1. Call access.getState() to query the device's Bluetooth state. Enable Bluetooth via enableBluetooth() if the returned BluetoothState indicates it is disabled.
2. Call startAdvertising() to enable advertising. The client can only discover the device when advertising is enabled on the server.
3. When advertising is complete, call stopAdvertising() to stop it.

On the client side:

1. Call access.getState() to query the device's Bluetooth state. Enable Bluetooth via enableBluetooth() if the returned BluetoothState indicates it is disabled.
2. Call startBLEScan() to start scanning, configure scan parameters with ScanOptions, set scan result filters with Array<[ScanFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#scanfilter)>, and call ble.on('BLEDeviceFind') to subscribe to BLE device scan result reporting events and process the scan results.
3. Call connect() to connect to the BLE peripheral device.
4. Call stopBLEScan() to stop Bluetooth scanning. You can stop Bluetooth scanning as required, for example, upon finding the target device or on disconnection.

#### How to Develop

**On the Server Side**

1. Before enabling the advertising function, check whether Bluetooth is enabled based on the value of BluetoothState. If the value is STATE_ON or STATE_TURNING_ON, true is returned, indicating that Bluetooth is enabled.
  ```
  /**
   * Check whether Bluetooth is enabled or turning on.
   * @returns True if enabled or turning on; false otherwise.
   */
  private isBluetoothEnabled(): boolean {
    let state: access.BluetoothState = access.BluetoothState.STATE_OFF;
    try {
      state = access.getState();
    } catch (error) {
      Logger.error(`BluetoothServerModel, isBluetoothEnabled failed, error info: ${JSON.stringify(error)}`);
    }
    Logger.info(`isBluetoothEnabled: state = ${state}`);
    if (state === access.BluetoothState.STATE_ON || state === access.BluetoothState.STATE_TURNING_ON) {
      return true;
    }
    return false;
  }
  ```
2. If Bluetooth is disabled, call access.enableBluetooth() to enable it.
  ```
  access.enableBluetooth();
  ```
3. Call createGattServer() to create a GattServer instance and call addService() to add a service. After the service is successfully added, call startAdvertising() to start advertising.
  ```
  /**
   * Start BLE advertising and initialize a simple Heart Rate service.
   * Also registers connection and descriptor write listeners.
   * @returns `StartAdvertiserResult` status code.
   */
  startAdvertiser(): StartAdvertiserResult {
    if (!this.isBluetoothEnabled()) {
      this.enableBluetooth();
      return StartAdvertiserResult.BLUETOOTH_ENABLING;
    }
    if (!this.isStateChangeListening) {
      // Register Bluetooth state change listener.
      this.onBTStateChange();
    }
    if (this.mGattServer) {
      Logger.warn('[BluetoothServerModel] Existing GATT server detected. Releasing previous instance before starting a new one.');
      // Release GATT server resources and reset state flags.
      this.releaseGattServer();
    }
    // ...
    this.mGattServer = ble.createGattServer();
    this.onDescriptorWriteChange();
    // ...
    // Construct server-side service data.
    const service: ble.GattService = {
      serviceUuid: BLE_SERVICE_UUID,
      isPrimary: true,
      characteristics: characteristics,
      includeServices: []
    }
    try {
      this.mGattServer.addService(service);
    } catch (err) {
      Logger.error(`addService: err = ${JSON.stringify(err)}`);
      this.releaseGattServer();
      return StartAdvertiserResult.FAILURE;
    }
    try {
      // Register connection state change listener on GATT server.
      this.onConnectStateChange();
      // ...
      ble.startAdvertising(setting, advData, advResponse);
      return StartAdvertiserResult.SUCCESS;
    } catch (err) {
      Logger.error(`startAdvertiser: err = ${JSON.stringify(err)}`);
      this.releaseGattServer();
    }
    return StartAdvertiserResult.FAILURE;
  }
  ```
  The table below outlines the constants used in the sample code, including custom manufacturer data and standard services, characteristics, and descriptors defined by the Bluetooth Special Interest Group (SIG). The heart rate monitor is used as an example.
  | Item | Value | Description |
  | --- | --- | --- |
  | Service UUID (BLE_SERVICE_UUID) | 0000180D-0000-1000-8000-00805F9B34FB | Standard heart rate service UUID for heart rate monitoring devices. |
  | Characteristic UUID (BLE_CHARACTERISTIC_UUID) | 00002A37-0000-1000-8000-00805F9B34FB | Standard heart rate measurement characteristic UUID for transmitting heart rate data. |
  | Descriptor UUID (BLE_DESCRIPTOR_UUID) | 00002902-0000-1000-8000-00805F9B34FB | Standard client characteristic configuration descriptor UUID for controlling the subscription status for server characteristic notifications or indications. |
  | Manufacturer ID (CUSTOM_MANUFACTURE_ID) | 0x027D | Custom ID. It can be used to configure scan result filtering rules when the client starts a BLE scan. |
  | Manufacturer data | [0x01, 0x02, 0x03, 0x04] (mask [FF,FF,00,00]) | Custom data. It can be used to configure scan result filtering rules when the client starts a BLE scan. |
4. When advertising is complete (for example, the target device is scanned), call stopAdvertising() to stop advertising.
  ```
  /**
   * Stop BLE advertising and disable Bluetooth (for demo cleanup).
   */
  stopAdvertiser() {
    if (!this.mGattServer) {
      Logger.warn('[BluetoothServerModel] stopAdvertiser invoked but GATT server is not initialized.');
      return;
    }
    this.offBTStateChange();
    try {
      ble.stopAdvertising();
    } catch (err) {
      Logger.error(`stopAdvertiser: err = ${JSON.stringify(err)}`);
    }
    this.releaseGattServer();
    this.cachedDeviceId = '';
    this.notifyDeviceIdChanged();
  }
  ```

**On the Client Side**

1. To use the Bluetooth function on the client, you also need to enable Bluetooth. The method of enabling Bluetooth is the same as that on the server.
  After Bluetooth is enabled, call [startBLEScan()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#blestartblescan) to initiate BLE scanning. During scanning, configure **Array<[ScanFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#scanfilter)>** and [ScanOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#scanoptions) to scan for BLE devices of a specific type.
  ```
  /**
   * Start BLE scan with custom filter;
   * @returns `StartBLEScanResult` status code.
   */
  startBLEScan(): StartBLEScanResult {
    clearTimeout(this.mTimeoutID);
    this.mTimeoutID = -1;
    if (!this.isBluetoothEnabled()) {
      Logger.info('startBLEScan: bluetooth is disable');
      this.enableBluetooth();
      return StartBLEScanResult.BLUETOOTH_ENABLING;
    }
    this.onBLEDeviceFind();
    const ret = this.startBLEScanInner();
    if (ret) {
      // BLE Scanning Timeout Protection
      this.startScanTimeoutCountdown();
    }
    return ret ? StartBLEScanResult.SUCCESS : StartBLEScanResult.FAILURE;
  }
  ```
  ```
  /**
   * Internal helper to start scanning using a custom filter.
   * @returns True if scan started successfully.
   */
  private startBLEScanInner(): boolean {
    try {
      const scanFilter = this.createCustomScanFilter();
      const scanOptions: ble.ScanOptions = {
        interval: 500,
        dutyMode: ble.ScanDuty.SCAN_MODE_LOW_POWER,
        matchMode: ble.MatchMode.MATCH_MODE_AGGRESSIVE
      }
      ble.startBLEScan([scanFilter], scanOptions);
      return true;
    } catch (err) {
      Logger.error(`startBLEScanInner: err = ${JSON.stringify(err)}`);
    }
    return false;
  }
  
  /**
   * Create a custom scan filter that matches the demo server's manufacturer data and service UUID.
   * @returns ble.ScanFilter object.
   */
  private createCustomScanFilter(): ble.ScanFilter {
    // Manufacturer data broadcast by the server.
    const manufactureValueBuffer: Uint8Array = new Uint8Array([1, 2, 3, 4]);
    // Mask: 0xFF means match required, 0x00 means ignore that position.
    const manufactureDataMask: Uint8Array = new Uint8Array([0xFF, 0xFF, 0x00, 0x00]);
    const scanFilter: ble.ScanFilter = {
      serviceUuid: BLE_SERVICE_UUID,
      manufactureId: CUSTOM_MANUFACTURE_ID,
      manufactureData: manufactureValueBuffer.buffer,
      manufactureDataMask: manufactureDataMask.buffer
    }
    return scanFilter;
  }
  ```
  When initiating a BLE scan and building a [ScanFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#scanfilter), you are advised to set filter criteria based on specific service requirements to accurately capture qualified advertising packets. Typical filtering dimensions include but are not limited to the following:
  - Manufacturer ID (manufactureId), manufacturer data (manufactureData), and mask (manufactureDataMask)
  - Service UUID (serviceUuid) and mask (serviceUuidMask)
  - Service data (serviceData) and mask (serviceDataMask)
  Additionally, you are not advised to use the actual MAC address (**deviceId**) as a filter condition for the following reasons:
  - Address obfuscation: The BLE layer obfuscates the actual MAC address to generate a virtual random address. Using the actual MAC address as a filter criterion in code will prevent device matching.
  - Dynamic address change: The random MAC address resets when the device is unpaired or Bluetooth is disabled, resulting in filter failure.
  In summary, you can configure filter parameters appropriately to reduce invalid data reception, improve scanning efficiency, and lower system resource consumption.
  In the **onBLEDeviceFind** API, use [ble.on('BLEDeviceFind')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#bleonbledevicefind) to subscribe to BLE device scan result reporting events and store the discovered devices in the available device list.
  ```
  /**
   * Device discovery handler; de-duplicates, update and insert devices.
   * @param arr List of scan results.
   */
  private BLEDeviceFindFunc = (arr: Array<ble.ScanResult>): void => {
    if (!arr.length) {
      return;
    }
    for (const result of arr) {
      let deviceId: string = result.deviceId;
      if (!deviceId) {
        continue;
      }
      let deviceName: string = result.deviceName;
      if (!deviceName) {
        try {
          let data: ArrayBuffer = result.data;
          deviceName = util.TextDecoder.create('utf-8', {
            ignoreBOM: true
          }).decodeToString(new Uint8Array(data), { stream: false });
        } catch (error) {
          Logger.error(`decode deviceName fail: ${JSON.stringify(error)}`);
        }
      }
      this.upsertAvailableDevice(deviceId, deviceName);
    }
  }
  
  /**
   * Subscribe to BLE device discovery events.
   */
  private onBLEDeviceFind() {
    try {
      ble.on('BLEDeviceFind', (arr: Array<ble.ScanResult>) => {
        this.BLEDeviceFindFunc(arr);
      });
    } catch (err) {
      Logger.info(`onBLEDeviceFind: err = ${JSON.stringify(err)}`);
    }
  }
  ```
2. After device scanning is complete, select the desired Bluetooth device for connection.
  ```
  /**
   * Internal helper to connect, set listeners, and update state to CONNECTING.
   * @param gattClientDevice Target GATT client device.
   * @returns True if connect() call was issued without throwing.
   */
  private connectInner(gattClientDevice: ble.GattClientDevice): boolean {
    try {
      if (!gattClientDevice) {
        return false;
      }
      this.onBLEConnectionStateChange();
      this.onBLECharacteristicChange();
      this.markConnectionState(ConnectionState.STATE_CONNECTING);
      gattClientDevice.connect();
      return true;
    } catch (err) {
      Logger.error(`connectInner: err = ${JSON.stringify(err)}`);
      return false;
    }
  }
  ```
3. Call stopBLEScan() to stop Bluetooth scanning as required.
  ```
  /**
   * Stop BLE scanning and remove discovery callbacks.
   * @returns `StopBLEScanResult` status code.
   */
  stopBLEScan(): StopBLEScanResult {
    clearTimeout(this.mTimeoutID);
    this.mTimeoutID = -1;
    this.offBLEDeviceFind();
    // This method calls ble.stopBLEScan() to stop the BLE scan.
    const ret = this.stopBLEScanInner();
    return ret ? StopBLEScanResult.SUCCESS : StopBLEScanResult.FAILURE;
  }
  ```

To optimize resource utilization and reduce power consumption, you should stop BLE scanning and advertising in a timely manner. Appropriate trigger points include but are not limited to:

- When the target device is discovered and a connection is established, scanning should be terminated immediately. For the server side, advertising frequency may be reduced or advertising may be stopped entirely after a successful connection is made.
- When the user leaves the device list page, scanning should be terminated and the GATT connection closed, as implemented in the sample code within the client's aboutToDisappear() lifecycle method.
- When the timeout is reached. When setting a scan timeout mechanism to prevent abnormal resource leaks, a reasonable scan timeout threshold (for example, the SCAN_TIMEOUT_MS constant in the sample code) should be configured to stop scanning automatically.
- When users perform explicit operations. There should be UI components (such as a button for stopping scanning) to allow manual termination of the process by users.

**Recommendation**: Proactive management of BLE scanning and advertising start/stop timing can effectively reduce device power consumption and mitigate exceptions such as memory leaks and connection conflicts. You are advised to establish a comprehensive closed-loop resource management framework that incorporates state monitoring, timeout handling, and user interaction based on specific service scenarios.

#### Bluetooth Connection State Management

#### When to Use

Bluetooth connection state management enables real-time monitoring of Bluetooth connection quality, including metrics such as signal strength, data transfer rate, and bit error rate. After Bluetooth devices are connected, connection state changes between server and client often occur. For example, after the client is connected, the server may stop advertising, causing the connection to drop. To address this issue, connection state management must be implemented during Bluetooth device development.

When using BLE communication services, users expect a seamless experience of "one-time pairing with persistent connectivity", rather than repeating the pairing process each time. For this scenario, BLE connection state management can implement an intelligent auto-reconnection mechanism by persisting the virtual MAC address of the peer device. After an application is restarted or the system is recovered, the application can quickly reconnect to previously paired Bluetooth devices without requiring users to rescan and re-establish connections manually. This greatly enhances the application's professionalism and usability, while delivering a stable and reliable BLE connection experience.

#### How to Implement

During connection between the server and client, register corresponding event listeners to monitor events, such as Bluetooth state change events and BLE connection state change events. In the case of state changes, invoke the callback function to process the corresponding service logic.

**Key Technologies**

On the server side:

1. Call on('stateChange') to subscribe to Bluetooth state change events.
2. Call on('connectionStateChange') to subscribe to GATT connection state change events.

On the client side:

1. Call on('stateChange') to subscribe to Bluetooth state change events.
2. Call on('BLEConnectionStateChange') to subscribe to GATT connection state change events.
3. If the state returned by on('BLEConnectionStateChange') is STATE_CONNECTED, call addPersistentDeviceId() to persistently store the virtual MAC address of the Bluetooth device.
4. When an application is started or a page is displayed, call getPersistentDeviceIds() to obtain the virtual MAC address stored persistently and initiate a connection to the peer device.

#### How to Develop

**On the Server Side**

1. Call access.on('stateChange') to subscribe to Bluetooth state change events.
  Listen for Bluetooth state changes to ensure BLE services are available when Bluetooth is enabled. If Bluetooth is disabled, release GATT service resources promptly to prevent resource waste and abnormal states.
  ```
  /**
   * Internal: Bluetooth adapter state change handler to reflect enable/disable.
   * @param data Current Bluetooth state.
   */
  private stateChangeFunc = (data: access.BluetoothState): void => {
    if (data === access.BluetoothState.STATE_ON) {
      this.cachedBluetoothEnable = true;
      this.notifyBluetoothEnableChanged(true);
    } else if (data === access.BluetoothState.STATE_OFF) {
      this.cachedBluetoothEnable = false;
      this.notifyBluetoothEnableChanged(false);
      this.notifyEnabledMap.clear();
      this.cachedDeviceId = '';
      this.notifyDeviceIdChanged();
    }
  }
  
  /**
   * Register Bluetooth state change listener.
   */
  private onBTStateChange() {
    if (this.isStateChangeListening) {
      return;
    }
    try {
      access.on('stateChange', this.stateChangeFunc);
      this.isStateChangeListening = true;
    } catch (err) {
      this.isStateChangeListening = false;
      Logger.error(`onBTSateChange: err = ${JSON.stringify(err)}`);
    }
  }
  ```
2. Call on('connectionStateChange') to subscribe to GATT connection state change events.
  Listen for connection state changes through the **GattServer** instance. When a device connects or disconnects, the server updates the internal state and notifies the UI layer. Specifically, upon successful device connection, the server records the client device ID to prepare for subsequent data transmission (such as heart rate notifications). When a device disconnects, the server clears relevant state and displays a user-friendly disconnection prompt.
  ```
  /**
   * Internal: Connection state change handler to track the connected device id.
   * @param data Connection state payload.
   */
  private connectionStateChangeFunc = (data: ble.BLEConnectionChangeState): void => {
    if (data) {
      if (data.state === constant.ProfileConnectionState.STATE_CONNECTED) {
        let deviceId = data.deviceId;
        this.notifyEnabledMap.set(deviceId, false);
        this.cachedDeviceId = deviceId;
        this.notifyDeviceIdChanged();
      } else if (data.state === constant.ProfileConnectionState.STATE_DISCONNECTED) {
        const deviceId = data.deviceId;
        this.notifyEnabledMap.delete(deviceId);
        this.cachedDeviceId = '';
        this.notifyDeviceIdChanged();
        CommonUtils.showToast(CommonUtils.getUIContext(), $r('app.string.disconnection_prompt'));
      }
    }
  }
  
  /**
   * Register connection state change listener on GATT server.
   */
  private onConnectStateChange() {
    if (!this.mGattServer || this.isConnectStateChangeListening) {
      return;
    }
    try {
      this.mGattServer.on('connectionStateChange', this.connectionStateChangeFunc);
      this.isConnectStateChangeListening = true;
    } catch (err) {
      Logger.error(`connectInner: err = ${JSON.stringify(err)}`);
      this.isConnectStateChangeListening = false;
    }
  }
  ```

**On the Client Side**

1. Call access.on('stateChange') to subscribe to Bluetooth state change events.
  When Bluetooth is enabled, the device scanning process is automatically triggered, avoiding manual operations. When Bluetooth is disabled, the discovered device list and current connection state are cleared to prevent UI display inconsistency. This ensures the application's behavior aligns with the system Bluetooth state, delivering a seamless user experience.
  ```
  /**
   * Bluetooth adapter state change listener.
   * @param data New Bluetooth state.
   */
  private stateChangeFunc = (data: access.BluetoothState): void => {
    if (data === access.BluetoothState.STATE_ON) {
      this.bluetoothEnabled = true;
      this.notifyBluetoothStateChanged(true);
      this.startBLEScan();
    } else if (data === access.BluetoothState.STATE_OFF) {
      // Clear discovered device list and current connection status.
      // ...
    }
  }
  
  /**
   * Subscribe to Bluetooth adapter state changes.
   */
  private subscribeBTStateChange() {
    if (this.isBTStateChangeSubscribed) {
      return;
    }
    try {
      access.on('stateChange', this.stateChangeFunc);
      this.isBTStateChangeSubscribed = true;
    } catch (err) {
      this.isBTStateChangeSubscribed = false;
      Logger.error(`onBTSateChange: err = ${JSON.stringify(err)}`);
    }
  }
  ```
2. Use on('BLEConnectionStateChange') to subscribe to GATT connection state change events and call addPersistentDeviceId() to store the virtual MAC address of the Bluetooth device persistently.
  You can listen for connection state changes through the **GattClientDevice** instance. When the connection is successful, the virtual MAC address of the peer device is fixed to the system storage through [addPersistentDeviceId()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-access#accessaddpersistentdeviceid16). This step is critical. It enables an application to directly use the saved device ID to initiate a connection without rescanning upon the next startup, significantly improving the connection efficiency. In addition, the characteristic notification function will be enabled for subsequent data transmission.
  ```
  /**
   * Handler for connection state changes emitted by ble.GattClientDevice.
   * @param data BLE connection state payload.
   */
  private BLEConnectionStateChangeFunc = async (data: ble.BLEConnectionChangeState): Promise<void> => {
    let state: constant.ProfileConnectionState = data.state;
    if (data) {
      if (state === constant.ProfileConnectionState.STATE_CONNECTED) {
        await this.handleGattConnected();
      } else if (state === constant.ProfileConnectionState.STATE_DISCONNECTED) {
        this.handleGattDisconnected();
        Logger.warn(`GATT link disconnected. GattDisconnectReason reason code: ${data.reason}`);
      } else if (state === constant.ProfileConnectionState.STATE_CONNECTING) {
        Logger.info(`GATT link is connecting.`);
      }
    }
  }
  ```
  ```
  /**
   * Subscribe to connection state changes on the current GATT client device.
   */
  private onBLEConnectionStateChange() {
    if (!this.mGattClientDevice) {
      return;
    }
    try {
      this.mGattClientDevice.on('BLEConnectionStateChange', this.BLEConnectionStateChangeFunc);
    } catch (err) {
      Logger.error(`onBLEConnectionStateChange: err = ${JSON.stringify(err)}`);
    }
  }
  
  /**
   * Handle successful GATT connection: update state, persist device and enable notifications.
   */
  private async handleGattConnected(): Promise<void> {
    this.markConnectionState(ConnectionState.STATE_CONNECTED);
    this.mLastConnectedDevice = this.cloneDevice(this.mConnectBluetoothDevice);
    this.notifyLastConnectedDeviceChanged();
    this.savePersistentDeviceId(this.mConnectBluetoothDevice.deviceId);
    // Stop scanning after connection.
    this.stopBLEScan();
    await this.enableHeartRateNotification();
  }
  
  /**
   * Save a random device id to system persistent list if valid and not already saved.
   * @param deviceId Random device address to persist.
   */
  private savePersistentDeviceId(deviceId: string | undefined) {
    // Validate whether the deviceId to be persisted is legal.
    // ...
    access.addPersistentDeviceId(deviceId)
      .then(() => {
        this.syncPersistentDeviceIds();
      })
      .catch((err: BusinessError) => {
        Logger.warn(`Failed to persist Bluetooth device virtual MAC address, error info: ${JSON.stringify(err)}`)
      })
  }
  ```
3. Use the getPersistentDeviceIds() method to obtain the virtual MAC address stored persistently for BLE reconnection.
  On application launch or page redisplay, the client fetches all persisted device IDs from the system and prioritizes connecting to the most recently paired device. It automatically handles connection timeout and retry logic, with real-time connection state feedback on the UI. This mechanism enables fast reconnection. Users do not need to remember previously connected devices or repeatedly scan and pair the device, greatly boosting application usability. Invalid persisted IDs are automatically cleared on connection failure to prevent future attempts to connect to non-functional devices.
  ```
  /**
   * Try to auto-reconnect using system persistent device ids.
   * Only attempts the first id to keep behavior predictable.
   * @returns True if a connection attempt was initiated.
   */
  async tryAutoReconnect(): Promise<boolean> {
    // Prevent multiple concurrent reconnection attempts
    let isReconnecting: boolean = false;
    if (this.mIsAutoReconnecting) {
      return isReconnecting;
    }
    this.mIsAutoReconnecting = true;
    try {
      // Retrieves the previously persisted Bluetooth virtual MAC addresses by calling the `getPersistentDeviceIds()` method.
      const ids = this.syncPersistentDeviceIds();
      // ...
      // Get the most recent device ID
      const targetId = ids[0];
      // Retrieve device name and update UI state related
      // ...
      try {
        this.mGattClientDevice = ble.createGattClientDevice(targetId);
        const ret = this.connectInner(this.mGattClientDevice);
        isReconnecting = ret;
        if (!ret) {
          this.resetConnectionState();
        }
      } catch (error) {
        Logger.error(`BluetoothClientModel, createGattClientDevice failed, error info: ${JSON.stringify(error)}`);
      }
    } catch (error) {
      Logger.error(`[BluetoothClientModel.tryAutoReconnect] ${JSON.stringify(error)}`);
    } finally {
      this.mIsAutoReconnecting = false;
    }
    return isReconnecting;
  }
  ```

#### Bluetooth Device Characteristic Synchronization

#### When to Use

In BLE communication, characteristics are the basic units of data – entities used for storing or transmitting specific types of data. Many Bluetooth devices require real-time data transmission, such as fitness sensors transmitting accelerometer and gyroscope data to mobile apps. If characteristics are not properly synchronized, data may experience delays, losses, or incorrect sequencing. This can prevent the receiving end (like a mobile application) from accurately analyzing motion states. For example, in step counting applications, this could result in over-counting or under-counting steps.

#### How to Implement

After successful connection between the server and client, the server actively notifies the client of characteristic changes by calling relevant APIs. The client needs to subscribe to characteristic changes from the server. In the case of characteristic changes, the client can then receive the corresponding change events. In addition, during BLE communication, ensuring the correct API calling sequence is the key for data transmission reliability. An incorrect call sequence can lead to operation blocking or communication failures.

**Key Technologies**

On the server side:

1. Call notifyCharacteristicChanged() to notify the connected client of characteristic changes.

On the client side:

1. Call on('BLEConnectionStateChange') to subscribe to GATT connection state change events.
  - Process the service logic based on the connection state returned by the callback.
  - If the value of ProfileConnectionState is STATE_CONNECTED:
    - Call getServices() to discover services and obtain all services supported by the server.
    - Then, call setCharacteristicChangeNotification() to enable the capability of receiving notifications about characteristic changes on the server.
    - After that, call the read or write APIs, such as readCharacteristicValue(), readDescriptorValue(), writeCharacteristicValue(), writeDescriptorValue(), setCharacteristicChangeNotification(), and setCharacteristicChangeIndication().
  - If the value of ProfileConnectionState is STATE_DISCONNECTED:
    - Update the connection state.
    - Print the reasons for GATT disconnection.
2. Call on('BLECharacteristicChange') to subscribe to BLE characteristic change events.
  - Listen for and process BLE characteristic changes (such as heart rate changes) in characteristic change events.

**Process sequence summary**

| Step | Operation | Prerequisites | Impact If Not Met |
| --- | --- | --- | --- |
| 1. Establishing a connection | [on('BLEConnectionStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#onbleconnectionstatechange) -> [STATE_CONNECTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-constant#profileconnectionstate) | Create a [GattClientDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#gattclientdevice) instance. | All subsequent operations cannot be performed. |
| 2. Registering a notification listener | [setCharacteristicChangeNotification()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#setcharacteristicchangenotification) | 1. Call [getServices()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#getservices) to obtain all services supported by the server, and ensure that the UUID of the specified characteristic is included. 2. Call the read or write APIs only after receiving an asynchronous callback. | Notifications cannot be triggered, and the operation is blocked. |
| 3. Writing a characteristic or descriptor | [writeCharacteristicValue()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#writecharacteristicvalue) or [writeDescriptorValue()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#writedescriptorvalue) | 1. Establish a GATT connection. 2. Register a listener for characteristic changes. 3. The previous asynchronous operation is complete, including notifying, reading, and writing. 4. Write data in the correct format. | The communication fails or the configuration is ignored. |

#### How to Develop

**On the Server Side**

1. Call notifyCharacteristicChanged() to notify the connected client of characteristic changes.
  ```
  /**
   * Notify a connected client with a heart rate value.
   * @param deviceId Target device random address.
   * @param heartRate Heart rate (bpm) to send.
   */
  notifyCharacteristicChanged(deviceId: string, heartRate: number) {
    // Validate deviceId and GattServer for legitimacy
    // ...
    const sanitizedHeartRate = Math.max(0, Math.min(255, heartRate));
    const notifyCharacteristic: ble.NotifyCharacteristic = {
      serviceUuid: BLE_SERVICE_UUID,
      characteristicUuid: BLE_CHARACTERISTIC_UUID,
      characteristicValue: CommonUtils.byteArray2ArrayBuffer([0x00, sanitizedHeartRate]),
      confirm: false
    }
    this.mGattServer.notifyCharacteristicChanged(deviceId, notifyCharacteristic, (err: BusinessError) => {
      if (err) {
        Logger.error(`notifyCharacteristicChanged callback failed: err = ${JSON.stringify(err)}`);
      } else {
        Logger.info(`[BluetoothServerModel] Heart rate notify success, device=${deviceId}, value=${sanitizedHeartRate}`);
      }
    })
  }
  ```

**On the Client Side**

1. Call setCharacteristicChangeNotification() to set a notification for characteristic changes.
  ```
  /**
   * Handler for connection state changes emitted by ble.GattClientDevice.
   * @param data BLE connection state payload.
   */
  private BLEConnectionStateChangeFunc = async (data: ble.BLEConnectionChangeState): Promise<void> => {
    let state: constant.ProfileConnectionState = data.state;
    if (data) {
      if (state === constant.ProfileConnectionState.STATE_CONNECTED) {
        await this.handleGattConnected();
      } else if (state === constant.ProfileConnectionState.STATE_DISCONNECTED) {
        this.handleGattDisconnected();
        Logger.warn(`GATT link disconnected. GattDisconnectReason reason code: ${data.reason}`);
      } else if (state === constant.ProfileConnectionState.STATE_CONNECTING) {
        Logger.info(`GATT link is connecting.`);
      }
    }
  }
  ```
  ```
  /**
   * Subscribe to connection state changes on the current GATT client device.
   */
  private onBLEConnectionStateChange() {
    if (!this.mGattClientDevice) {
      return;
    }
    try {
      this.mGattClientDevice.on('BLEConnectionStateChange', this.BLEConnectionStateChangeFunc);
    } catch (err) {
      Logger.error(`onBLEConnectionStateChange: err = ${JSON.stringify(err)}`);
    }
  }
  
  /**
   * Handle successful GATT connection: update state, persist device and enable notifications.
   */
  private async handleGattConnected(): Promise<void> {
    // ...
    // Stop scanning after connection.
    this.stopBLEScan();
    await this.enableHeartRateNotification();
  }
  
  // ...
  
  /**
   * Enable heart rate notifications by toggling notification and writing CCC descriptor.
   */
  private async enableHeartRateNotification(): Promise<void> {
    const device = this.mGattClientDevice;
    if (!device) {
      Logger.warn('[BluetoothClientModel.enableHeartRateNotification] GATT client device unavailable.');
      return;
    }
    try {
      const services: ble.GattService[] = await device.getServices();
      // Perform filtering operations to precisely locate target characteristic values and their configuration descriptors within the GATT service structure
      // ...
      const descriptorObj: BLEDescriptor = {
        serviceUuid: descriptor.serviceUuid,
        characteristicUuid: descriptor.characteristicUuid,
        descriptorUuid: descriptor.descriptorUuid,
        descriptorValue: CommonUtils.byteArray2ArrayBuffer([0x01, 0x00])
      };
      device.setCharacteristicChangeNotification(characteristic, true, (err: BusinessError) => {
        if (err) {
          Logger.error(`NotifyCharacteristicChanged callback failed, error info: ${JSON.stringify(err)}`)
        } else {
          device.writeDescriptorValue(descriptorObj).then(() => {
            Logger.info(`The descriptor for the BLE peripheral device has been successfully written.`);
          }).catch(() => {
            Logger.warn(`Failed to writes the descriptor of a BLE peripheral device.`);
          })
        }
      });
      Logger.info('[BluetoothClientModel.enableHeartRateNotification] Notification enabled successfully.');
    } catch (error) {
      Logger.error(`BluetoothClientModel, enableHeartRateNotification failed, error info:${JSON.stringify(error)}`);
    }
  }
  ```
2. Subscribe to BLE characteristic changes through on('BLECharacteristicChange'). To receive notifications from the server, call setCharacteristicChangeNotification() to set a notification for characteristic changes or setCharacteristicChangeIndication() to set an indication for characteristic changes.
  ```
  /**
   * Characteristic change handler that parses a simple HR Measurement (Flags, HR).
   * @param data Characteristic payload event.
   */
  private BLECharacteristicChangeFunc = (data: ble.BLECharacteristic): void => {
    let characteristicValue: ArrayBuffer = data.characteristicValue;
    let byteArr = CommonUtils.arrayBuffer2ByteArray(characteristicValue);
    if (!byteArr || byteArr.length < 2) {
      Logger.warn(`[BluetoothClientModel.BLECharacteristicChangeFunc] Invalid heart rate payload: ${JSON.stringify(byteArr)}`);
      return;
    }
    let heartRate = byteArr[1];
    this.currentHeartRate = heartRate;
    this.notifyHeartRateChanged(heartRate);
  }
  
  /**
   * Register a listener for characteristic value changes.
   */
  private onBLECharacteristicChange() {
    if (!this.mGattClientDevice) {
      return;
    }
    try {
      this.mGattClientDevice.on('BLECharacteristicChange', this.BLECharacteristicChangeFunc);
    } catch (error) {
      Logger.error(`BluetoothClientModel, onBLECharacteristicChange failed, error info:${JSON.stringify(error)}`);
    }
  }
  ```

#### FAQs

#### What should I do if I cannot obtain service data using getServices() after a successful connection between the server and the client?

Subscribe to GATT connection state change events via [on('BLEConnectionStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#onbleconnectionstatechange). A return value of **STATE_CONNECTED** for [ProfileConnectionState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-constant#profileconnectionstate) indicates a successful profile connection between the local and peer Bluetooth devices. Subsequently, call [getServices()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-ble#getservices-1) to retrieve all service capabilities supported by the server.

#### What should I do if the deviceId obtained from scanning is different from the actual address?

For security purposes, the device addresses obtained are virtual MAC addresses.

Since API version 16, HarmonyOS provides the [access.addPersistentDeviceId()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-access#accessaddpersistentdeviceid16) API to persist Bluetooth virtual MAC addresses.

The MAC address of an unpaired or non-persistent device (see the notes below) obtained by the application via Bluetooth scanning is a virtual random address. To prevent this virtual random address from changing, call [addPersistentDeviceId()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-access#accessaddpersistentdeviceid16) to store it persistently.

1. To use the API for persisting the Bluetooth virtual MAC address, you need to apply for the ohos.permission.PERSISTENT_BLUETOOTH_PEERS_MAC permission and obtain ACL authorization.
2. When using this API, ensure that the actual address of the peer Bluetooth device corresponding to the virtual random address remains unchanged. If the address of the peer device changes, the persisted address information will become invalid and cannot be used.
3. Imagine your favorite coffee shop issues exclusive membership cards (analogous to virtual MAC addresses) to regular customers:
  - Non-persistent scenario: Each time you visit, the staff gives you a randomly new card (virtual address changes), and you have to repeatedly prove your identity as a regular customer (requiring rescanning and reconnection).
  - Persistent scenario: The staff records your membership card number in the system permanently (addPersistentDeviceId()). From then on, you can directly use your original card (persisted virtual address) when entering the store. The system automatically identifies your identity (fast reconnection) and you do not need to apply for a new membership card (no rescanning).

#### What should I do if Bluetooth data transmission fails?

Check the application logic and ensure that the new message sent by dual-end communication waits for the previous operation callback to complete. For example, pay attention to the following scenarios:

- getServices() must be called first after the GATT connection is established. The subsequent characteristic or descriptor operations (such as read, write, subscription, and notification) can be performed only after service discovery is complete.
- The next read or write operation, such as readCharacteristicValue(), readDescriptorValue(), writeCharacteristicValue(), writeDescriptorValue(), setCharacteristicChangeNotification(), and setCharacteristicChangeIndication(), can be called only after the asynchronous callback result of setCharacteristicChangeNotification() is returned.
- The next read or write operation, such as readCharacteristicValue(), readDescriptorValue(), writeCharacteristicValue(), writeDescriptorValue(), setCharacteristicChangeNotification(), and setCharacteristicChangeIndication(), can be called only after the asynchronous callback result of writeCharacteristicValue() or writeDescriptorValue() is returned.

#### How do I cancel device pairing using code after successful device pairing initiated using connection.pairDevice()?

For information security purposes, the pairing cannot be canceled by code. If pairing cancellation is required, guide users to access the Bluetooth settings page to perform the operation manually. The method to open the system Bluetooth settings page is as follows:

```
/**
 * Opens the system Bluetooth settings page.
 * This method uses HarmonyOS Ability framework to launch the system settings ability specifically for Bluetooth configuration.
 */
private openBlueToothSettingsPage() {
  const context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  const want: Want = {
    bundleName: 'com.huawei.hmos.settings',
    abilityName: 'com.huawei.hmos.settings.MainAbility',
    uri: 'bluetooth_entry'
  };
  context.startAbility(want).catch((err: BusinessError) => {
    console.error(`Failed to open bluetooth settings, error info: ${JSON.stringify(err)}`);
  });
}
```

#### Sample Code

- Device Communication Using BLE
