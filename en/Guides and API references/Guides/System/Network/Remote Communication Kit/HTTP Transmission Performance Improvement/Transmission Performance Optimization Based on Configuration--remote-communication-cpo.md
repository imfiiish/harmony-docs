---
title: "Transmission Performance Optimization Based on Configuration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-communication-cpo
fileName: remote-communication-cpo
lang: en
section: "Guides and API references > Guides > System > Network > Remote Communication Kit > HTTP Transmission Performance Improvement"
updated: "2026-12-02 11:53:06"
---
# Transmission Performance Optimization Based on Configuration

#### Constraints

The capability of transmission performance optimization based on configuration supports phones, 2-in-1 devices, tablets, and wearables. Starting from version 5.1.1(19), it is also supported on TVs.

#### Modules to Import

```
import { rcp } from '@kit.RemoteCommunicationKit';
import { BusinessError } from '@kit.BasicServicesKit';
```

#### Request Preprocessing Phase

- A high-concurrency network framework based on session abstraction is available.
- Multiple sessions can be created.
- Requests can be canceled dynamically.
- Sessions can be closed.
- Resources in a session are independent of each other.
- Apps can achieve optimal network performance based on sessions.
  ```
  const session1 = rcp.createSession({
    requestConfiguration: {
      transfer: {
        timeout: {
          connectMs: 5000,
          transferMs: 5000
        }
      }
    }
  });
  // 'https://example.com' is only an example. Modify it as needed.
  const request1 = new rcp.Request('https://example.com');
  const request2 = new rcp.Request('https://example.com');
  session1.fetch(request1).then((response) => {
    console.info(`Request1 succeeded, message is ${JSON.stringify(response)}`);
    // ...
  }).catch((err: BusinessError) => {
    console.error(`err1: error code is ${err.code}, error data is ${err.data}`);
  });
  session1.fetch(request2).then((response) => {
    console.info(`Request2 succeeded, message is ${JSON.stringify(response)}`);
    // ...
    session1.close();
  }).catch((err: BusinessError) => {
    console.error(`err2: error code is ${err.code}, error data is ${err.data}`);
    session1.close();
  });
  session1.cancel(request1); // Cancel request1.
  ```

#### DNS Phase

An app can [customize DNS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-communication-customdnsconfig) request rules, such as by specifying DNS servers and overriding DNS resolution functions, to achieve the best DNS performance.

```
// Customize the DNS resolution function.
const session = rcp.createSession();
// 'https://example.com' is only an example. Modify it as needed.
const request = new rcp.Request('https://example.com');
request.configuration = {
  dns: {
    dnsRules: (host: string, port: number): rcp.IpAddress[] => {
      // 'example.com' is an example domain name. '192.168.1.1' and '192.168.1.2' are sample IP addresses. Modify them as needed.
      if (host === 'example.com') {
        return ['192.168.1.1', '192.168.1.2'];
      }
      return [];
    }
  }
};
// ...
session.fetch(request).then((response) => {
  console.info(`Request succeeded, message is ${JSON.stringify(response)}`);
  // ...
}).catch((err: BusinessError) => {
  console.error(`err: error code is ${err.code}, error data is ${err.data}`);
  // ...
});
```

```
// Customize a DNS server.
const session = rcp.createSession();
// 'https://example.com' is only an example. Modify it as needed.
const request = new rcp.Request('https://example.com');
request.configuration = {
  dns: {
    // '192.168.1.1' is a sample IP address, and 53 is a sample port number. Modify them as needed.
    dnsRules: [
      {
        ip: '192.168.1.1',
        port: 53,
      },
    ]
  }
};
// ...
session.fetch(request).then((response) => {
  console.info(`Request succeeded, message is ${JSON.stringify(response)}`);
  // ...
}).catch((err: BusinessError) => {
  console.error(`err: error code is ${err.code}, error data is ${err.data}`);
  // ...
});
```

#### Connection Phase

You can dynamically adjust the connection pool size based on resource characteristics.

```
const session = rcp.createSession({
  connectionConfiguration: {
    maxConnectionsPerHost: 16,
    maxTotalConnections: 1024,
  }
});
for (let i = 0; i < 1024; ++i) {
  // The URL to request is only an example. Modify it as needed.
  session.get('https://example' + i.toString() + '.com/image.png').then((response) => {
    console.info(`Request succeeded, message is ${JSON.stringify(response)}`);
    // ...
  }).catch((err: BusinessError) => {
    console.error(`err: error code is ${err.code}, error data is ${err.data}`);
    // ...
  });
}
```

#### HTTP Request Phase

- A response body can be returned in chunks to save memory.
- A response can be directly written to a file to save memory.
- A request body can be uploaded in chunks to save memory.
  ```
  // Write the response body directly to the file.
  const session = rcp.createSession();
  try {
    // 'https://example.com/video.mp4' is an example. Modify it as needed.
    const response = await session.get('https://example.com/video.mp4', {
      kind: 'file',
      file: '/data/storage/el2/base/entry/temp/videoMp4',
    });
    console.info(`Request succeeded, message is ${JSON.stringify(response)}`);
    // ...
  } catch (err) {
    console.error(`err: error code is ${err.code}, error data is ${err.data}`);
    // ...
  } finally {
    session.close();
  }
  ```
  ```
  // Upload data by chunk.
  const session = rcp.createSession();
  try {
    // 'https://example.com/video.mp4' is an example. Modify it as needed.
    const response = await session.post('https://example.com/video.mp4', (maxSize: number) => {
      return new ArrayBuffer(maxSize);
    });
    console.info(`Request succeeded, message is ${JSON.stringify(response)}`);
    // ...
  } catch (err) {
    console.error(`err: error code is ${err.code}, error data is ${err.data}`);
    // ...
  } finally {
    session.close();
  }
  ```

#### HTTP Response Phase

Obtain the time consumed at each phase of the response to dynamically determine the network quality, and adjust requests accordingly (for example, request resources of different qualities and reduce the number of cached resources). For more detailed examples, see [Time Points in the HTTP Request Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-communication-tpms#time-points-in-the-http-request-process).

```
// Obtain the consumed time of each phase.
const session = rcp.createSession({requestConfiguration: {tracing: tracingConfig}});
try {
  // 'https://example.com' is only an example. Modify it as needed.
  const response = await session.get('https://example.com');
  console.info(response.timeInfo?.nameLookupTimeMs.toString());
  console.info(response.timeInfo?.connectTimeMs.toString());
  console.info(response.timeInfo?.tlsHandshakeTimeMs.toString());
  console.info(response.timeInfo?.preTransferTimeMs.toString());
  console.info(response.timeInfo?.startTransferTimeMs.toString());
  console.info(response.timeInfo?.totalTimeMs.toString());
  console.info(response.timeInfo?.redirectTimeMs.toString());
  // ...
} catch (err) {
  console.error(`err: error code is ${err.code}, error data is ${err.data}`);
  // ...
} finally {
  session.close();
}
```
