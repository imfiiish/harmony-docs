---
title: "Collecting Network Statistics"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/net-statistics
fileName: net-statistics
lang: en
section: "Guides and API references > Guides > System > Network > Network Kit > Network Management"
updated: "2026-12-02 11:52:57"
---
# Collecting Network Statistics

#### Introduction

Traffic management provides the capability of collecting traffic data based on the physical network, and supports traffic statistics based on NIC/UID.

Its functions include:

- Supports traffic statistics based on NIC.
- Supports traffic statistics based on app UID.

- To maximize the app running efficiency, most API calls are asynchronous. For asynchronous APIs, both callback and promise modes are provided. The following examples use the promise mode. For details about other modes, see @ohos.net.statistics (traffic management).
- Uplink traffic refers to the amount of data sent from the terminal device to the network side, and downlink traffic refers to the amount of data transmitted from the network side to the terminal device.

The following describes the development procedure specific to each application scenario.

#### How to Develop

1. Import the [statistics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics), [socket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-socket), and error code modules.
  ```
  import { socket, statistics } from '@kit.NetworkKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Get the traffic data of the specified NIC.
  Call [getIfaceRxBytes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics#statisticsgetifacerxbytes-1) and [getIfaceTxBytes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics#statisticsgetifacetxbytes-1) separately, and pass the NIC name to get the downlink and uplink traffic data of the specified NIC since the last startup.
  ```
    // Obtain the real-time downlink data traffic of the primary Wi-Fi NIC. wlan0 is the name of the primary Wi-Fi NIC.
    statistics.getIfaceRxBytes('wlan0').then((stats: number) => {
      hilog.info(0x0000, 'testTag', JSON.stringify(stats));
      // ...
    })
    .catch((err: BusinessError) => {
      hilog.error(0x0000, 'testTag', JSON.stringify(err));
      // ...
    });
    // ...
    // Obtain the real-time uplink data traffic of the primary Wi-Fi NIC. wlan0 is the name of the primary Wi-Fi NIC.
    statistics.getIfaceTxBytes('wlan0').then((stats: number) => {
      hilog.info(0x0000, 'testTag', JSON.stringify(stats));
      // ...
    })
    .catch((err: BusinessError) => {
      hilog.error(0x0000, 'testTag', JSON.stringify(err));
      // ...
    });
  // ...
  ```
3. Obtain the cellular traffic data.
  Call [getCellularRxBytes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics#statisticsgetcellularrxbytes-1) and [getCellularTxBytes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics#statisticsgetcellulartxbytes-1) separately to obtain the cellular downlink and uplink traffic data since the last startup.
  ```
  // Obtain the real-time downlink data traffic of the cellular network.
  statistics.getCellularRxBytes().then((stats: number) => {
    hilog.info(0x0000, 'testTag', JSON.stringify(stats));
    // ...
  })
  .catch((err: BusinessError) => {
    this.logMessage = `Failed to get cellular downstream traffic: ${JSON.stringify(err)}`;
  });
  // ...
  // Obtain the real-time uplink data traffic of the cellular network.
  statistics.getCellularTxBytes().then((stats: number) => {
    hilog.info(0x0000, 'testTag', JSON.stringify(stats));
    // ...
  })
  .catch((err: BusinessError) => {
    this.logMessage = `Failed to get cellular upstream traffic: ${JSON.stringify(err)}`;
  });
  // ...
  ```
4. Obtain the traffic data of all NICs.
  Call [getAllRxBytes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics#statisticsgetallrxbytes-1) and [getAllTxBytes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics#statisticsgetalltxbytes-1) separately to obtain the downlink and uplink traffic data of all NICs since the last startup.
  ```
  // Obtain the real-time downlink data traffic of all NICs.
  statistics.getAllRxBytes().then((stats: number) => {
    hilog.info(0x0000, 'testTag', JSON.stringify(stats));
    // ...
  })
  // ...
  // Obtain the real-time uplink data traffic of all NICs.
  statistics.getAllTxBytes().then((stats: number) => {
    hilog.info(0x0000, 'testTag', JSON.stringify(stats));
    // ...
  })
  // ...
  ```
5. Get the traffic data of the specified app.
  Call [getUidRxBytes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics#statisticsgetuidrxbytes-1) and [getUidTxBytes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics#statisticsgetuidtxbytes-1) separately, and pass the UID to get the downlink and uplink traffic data of the specified app since the last startup.
  Here, the app UID 20010038 is used as an example. Replace it with the actual UID when calling.
  ```
   let UID = 20010038;
  ```
  ```
  // Obtain the real-time downlink data traffic of the specified application.
  // ...
  statistics.getUidRxBytes(UID).then((stats: number) => {
    hilog.info(0x0000, 'testTag', JSON.stringify(stats));
    // ...
  })
  // ...
  // Obtain the real-time uplink data traffic of the specified application.
  // ...
  statistics.getUidTxBytes(UID).then((stats: number) => {
    hilog.info(0x0000, 'testTag', JSON.stringify(stats));
    // ...
  })
  // ...
  ```
6. Obtain the traffic data of the specified socket.
  Call [getSockfdRxBytes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics#statisticsgetsockfdrxbytes11-1) and [getSockfdTxBytes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-statistics#statisticsgetsockfdtxbytes11-1) separately, and pass the socket FD to get the downlink and uplink traffic data of the specified socket.
  ```
  // Obtain the real-time downlink data traffic of the specified socket.
  let tcp: socket.TCPSocket = socket.constructTCPSocketInstance();
  // ...
  tcp.getSocketFd().then((sockfd: number) => {
    statistics.getSockfdRxBytes(sockfd).then((stats: number) => {
      hilog.info(0x0000, 'testTag', JSON.stringify(stats));
      // ...
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'testTag', JSON.stringify(err));
      // ...
    });
  })
  // ...
  // Obtain the real-time uplink data traffic of the specified socket.
  tcp.getSocketFd().then((sockfd: number) => {
    statistics.getSockfdTxBytes(sockfd).then((stats: number) => {
      hilog.info(0x0000, 'testTag', JSON.stringify(stats));
      // ...
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'testTag', JSON.stringify(err));
      // ...
    });
  })
  // ...
  ```
