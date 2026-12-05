---
title: "Canceling a Network Request (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-communication-netcancle-arkts
fileName: remote-communication-netcancle-arkts
lang: en
section: "Guides and API references > Guides > System > Network > Remote Communication Kit > Network Communication Using HTTP > Initiating an HTTP Request and Obtaining a Response"
updated: "2026-12-02 11:53:27"
---
# Canceling a Network Request (ArkTS)

In the framework of Remote Communication Kit, you can call the **session.cancel** method to cancel all ongoing requests or a specific one by passing the target request as an argument. This feature offers granular control over the execution of network requests for you.

#### Constraints

The network request cancellation capability supports phones, 2-in-1 devices, tablets, and wearables. Starting from version 5.1.1(19), it is also supported on TVs.

#### API Description

For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#cancel).

| API | Description |
| --- | --- |
| cancel(requestToCancel?: [Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#request)\| [Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#request)[]): void | - Cancels a specified network request by passing the target request as an argument. No value is returned in this case. - Cancels all network requests, without the need to pass any argument. No value is returned in this case. |

#### Example

1. Import the required modules.
  ```
  import { rcp } from '@kit.RemoteCommunicationKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Create one session and two requests, send the requests separately, and cancel the requests.
  - Cancel a specified request.
    ```
    // Create a session.
    const session = rcp.createSession();
    // Create request1 and request2. The requested URL is an example. Modify it as needed.
    let request1 = new rcp.Request('https://www.example.com');
    let request2 = new rcp.Request('https://www.example.com');
    
    // Initiate the requests one by one.
    session.fetch(request1).then((response: rcp.Response) => {
      console.info(`The response1 code is ${response.statusCode}`);
    }).catch((err: BusinessError) => {
      console.error(`Request1 error code is ${err.code}, error data is ${err.data}`);
    })
    
    session.fetch(request2).then((response: rcp.Response) => {
      console.info(`The response2 code is ${response.statusCode}`);
    }).catch((err: BusinessError) => {
      console.error(`Request2 error code is ${err.code}, error data is ${err.data}`);
    })
    
    // Cancel request1 and request2 separately.
    session.cancel(request1);
    session.cancel(request2);
    ```
  - Cancel all requests.
    ```
    // Create a session.
    const session = rcp.createSession();
    // Create request1 and request2. The requested URL is an example. Modify it as needed.
    let request1 = new rcp.Request('https://www.example.com');
    let request2 = new rcp.Request('https://www.example.com');
    
    // Initiate the requests one by one.
    session.fetch(request1).then((response: rcp.Response) => {
      console.info(`The response1 code is ${response.statusCode}`);
    }).catch((err: BusinessError) => {
      console.error(`Request1 error code is ${err.code}, error data is ${err.data}`);
    })
    
    session.fetch(request2).then((response: rcp.Response) => {
      console.info(`The response2 code is ${response.statusCode}`);
    }).catch((err: BusinessError) => {
      console.error(`Request2 error code is ${err.code}, error data is ${err.data}`);
    })
    // Cancel all requests.
    session.cancel();
    ```
