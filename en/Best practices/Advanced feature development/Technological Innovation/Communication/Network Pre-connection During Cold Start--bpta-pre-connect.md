---
title: "Network Pre-connection During Cold Start"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-pre-connect
fileName: bpta-pre-connect
lang: en
section: "Best practices > Advanced feature development > Technological Innovation > Communication"
updated: "2026-11-23 13:47:44"
---
# Network Pre-connection During Cold Start

#### Overview

During app cold start, a network request involves multiple connection processes, such as domain name resolution, TCP connection establishment, and TLS handshake. These operations consume a significant amount of time during a complete request, affecting the user experience of first screen loading. Remote Communication Kit (RCP) provides a pre-connection technology that establishes a network connection with the target server in advance. This allows the connection request phase to be executed concurrently with app startup and request preparation operations. As a result, the established connection can be directly used during actual data transmission, significantly improving the first screen loading speed.

Take an image list loading scenario as an example. After an app is launched, multiple network images need to be loaded. In traditional mode, each image request goes through a complete connection establishment process. With the pre-connection technology, a connection to the image server can be established in advance during app launch. When a user swipes through the list, the image data can be quickly downloaded through the established connection.

The core benefits of the pre-connection technology lie in three aspects: performance improvement, user experience optimization, and resource utilization optimization. By executing the connection establishment process in parallel with the service logic, the pre-connection technology typically reduces the network latency by 400–700 ms. This enables faster loading of the content on the first screen, reduces user waiting time, and improves app smoothness and response speed. Under stable network conditions, establishing connections in advance can also fully utilize the network bandwidth and avoid the connection setup wait time for subsequent requests.

#### How to Implement

The core idea of the pre-connection technology is to separate the connection establishment phase from the data transmission phase. By performing operations such as DNS resolution, TCP connection setup, and TLS handshake in advance, you can establish a network connection to the target server. During the app launch phase, the pre-connection process is executed in parallel with the service logic. When a user actually triggers a data request, the established connection is directly used to send the HTTP request, bypassing the connection establishment process. This mechanism relies on the **connectOnly** attribute in the [Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#request) API provided by the RCP capability. When this attribute is set to **true**, the request is executed only to the connection establishment phase. The HTTP request body is not sent, and no response data is received. The connection established by the pre-connection request is cached by the session manager. The system will automatically reuse the established connection.

From the perspective of performance optimization, such connection establishment in parallel removes the connection establishment time from the request execution path. In traditional requests, the connection establishment time is a major part of the total request duration, typically accounting for 40% to 60% of the total time. After pre-connection is used, the connection establishment time is moved to the app launch phase and the establishment process is executed in parallel with the service logic. The actual request duration only includes the data transmission time, saving 200 to 400 milliseconds. In addition, pre-connection makes full use of the idle network bandwidth during app launch, improving the first screen loading speed and user experience.

The following figures show the time sequence comparison between requests with pre-connection and requests without pre-connection.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/4AZQWq0eRV-MdFTGCLnsJA/en-us_image_0000002823964975.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=0568D8850CBCFC840E07E4323A318C98E31D0F750B7379ADB2E14FE6B8F7201A)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/_5FFskttQ6yRpfnwGmLK7A/en-us_image_0000002795404988.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF1921B55513CA32BFE347010828B5C58180336B1A078CBD511A9A628CCCC06E)

#### Network Pre-provisioning During Cold Start

#### When to Use

In the cold start scenario, when a user launches an app for the first time or switches to a new page, a large number of network resources (such as images, videos, and configuration data) need to be loaded. The process of establishing connections for these network requests significantly affects the first screen loading speed, especially in mobile network environments.

Typical scenarios include:

1. Image list loading: After a news or social app is launched, the first screen needs to load a large number of images, each requiring an independent network request.

2. Configuration data pull: When an app is launched, it needs to pull configuration information and user data from the server. The connection establishment delay for these requests affects the first screen display.

3. Video stream media: When a video app is launched, it needs to establish a connection with the media service. Establishing the connection in advance can speed up video playback startup.

In these scenarios, if a network connection to the target server can be established during app launch, the established connection can be directly used when a data request occurs, greatly accelerating the first screen loading speed.

#### How to Develop

The key to the pre-connection technology lies in the **connectOnly** attribute of the RCP request API [Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#request) object. When this attribute is set to **true**, the request is executed only to the connection establishment phase. No HTTP request body is sent, and no response data is received, thereby achieving fast connection establishment. Perform the following steps to configure the RCP API to implement network pre-provisioning:

1. Pre-connection with the target server: Create an HTTP request object and set the **connectOnly** attribute to **true**, indicating that only a connection is established and no data is transmitted. Use [getDefaultSession()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#getdefaultsession) to execute a pre-connection request.

```
try {
  const request = new rcp.Request(item.albumUrl, 'GET');
  request.configuration = {tracing: tracingConfig, security: securityConfig};
  request.connectOnly = true;
  let preConnectSession = getPreConnectSession();
  if (preConnectSession !== undefined) {
    preConnectSession.fetch(request).then((preConnectResponse: rcp.Response) => {
      item.preConnectTimeList = getTimeSpend(preConnectResponse);
    }).catch(() => {});
  }
} catch (err) {
  Logger.error(TAG, `preConnect ${item.targetId} error: the code is ${err.code}, the message is ${err.message}`);
}
```

The following figures show the comparison between the pre-connection request and a normal request without pre-connection when an app is launched.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/lQLDb98bTLqbMZ3veF91wQ/en-us_image_0000002824004963.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=D604C6A55F2405C1EB80513DF15A1094E50EBFE5BD5043C9D30C73F24F4DF9FF)

2. Connection reuse for data obtaining: When an actual data request is initiated, the connection established during the pre-connection phase is directly reused, bypassing the connection establishment process. This allows for dynamic data prefetching from the target server, optimizing resource loading.

```
const request = new rcp.Request(item.albumUrl, 'GET');
request.configuration = {tracing: tracingConfig, security: securityConfig};
// ...
  let preConnectSession = getPreConnectSession();
  if (preConnectSession !== undefined) {
    preConnectSession.fetch(request).then(async (preConnectResponse: rcp.Response) => {
      if (preConnectResponse.statusCode !== 200 || !preConnectResponse.body) {
        item.preConnectCachedImage = IMAGE_UNAVAILABLE;
        throw new Error('Bad response');
      } else {
        const preLinkArrayBuffer = preConnectResponse.body as ArrayBuffer;
        item.preConnectCachedImage = await toPixelMap(preLinkArrayBuffer);
        item.preConnectTimeList = getTimeSpend(preConnectResponse);
      }
    }).catch((err: BusinessError) => {
      item.preConnectCachedImage = IMAGE_DEFAULT;
      Logger.error(TAG, `preConnectSession ${item.targetId} request error: the message is ${err.message}`);
    });
  }
```

The following figures show the comparison between the pre-connection request and a normal request when an app is launched and initiates a request to obtain data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/d4kZIDJ6Trit7jKgbmO0eA/en-us_image_0000002795564928.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=C694D241C4FB4536E350DC120FBF407A44D6601019147A48E19468367F06E796)

#### FAQs

#### Application Scenarios

**Question**

Is the pre-connection technology applicable to all RCP request scenarios?

**Answer**

The pre-connection technology is mainly applicable to cold start scenarios or scenarios where resource URLs can be predicted in advance. In scenarios where URLs cannot be predicted or resources are dynamically generated, the pre-connection effect is limited. You are advised to use pre-connection on fixed resources that are frequently accessed during app startup, such as the configuration server and CDN domain name.

#### Resource Consumption

**Question**

How many resources are consumed by the pre-connection technology in a complete RCP request?

**Answer**

Pre-connection only establishes TCP connections and does not transmit data. Therefore, it consumes fewer resources. Each pre-connection request occupies a TCP connection. You are advised to control the number of concurrent requests based on the actual requirements to prevent excessive connections from occupying system resources.

#### Pre-connection Effect Evaluation

**Question**

How do I quantitatively evaluate the pre-connection effect?

**Answer**

You can evaluate the effect by comparing indicators such as the first screen loading time and connection establishment time before and after pre-connection is used. Configure the attributes for time consumption collection in the [TracingConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#tracingconfiguration) of RCP to obtain detailed network request sequence information, including the DNS resolution time, TCP connection time, and TLS handshake time.

#### Sample Code

- Network Pre-connection
