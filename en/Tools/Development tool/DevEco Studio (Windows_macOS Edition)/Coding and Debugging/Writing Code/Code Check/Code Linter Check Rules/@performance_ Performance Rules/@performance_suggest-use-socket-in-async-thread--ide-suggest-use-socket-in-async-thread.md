---
title: "@performance/suggest-use-socket-in-async-thread"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-suggest-use-socket-in-async-thread
fileName: ide-suggest-use-socket-in-async-thread
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/suggest-use-socket-in-async-thread

Establish socket connections in an asynchronous thread or a child thread instead of the UI main thread to avoid excessive time consumption and performance degradation.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/suggest-use-socket-in-async-thread": "warn",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
import { socket } from '@kit.NetworkKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Concurrent
async function doSocketTask(address: string, port: number, message: string): Promise<string> {
  let tcp = socket.constructTCPSocketInstance();

  try {
    // Establish a connection in a subthread.
    await tcp.connect({ address: { address: address, port: port } });
    await tcp.send({ data: message });
    return "Message sent successfully and response received";
  } catch (err) {
    let error = err as BusinessError;
    throw new Error(`Socket Error: ${error.code} - ${error.message}`);
  } finally {
    await tcp.close();
  }
}
```

#### Example of Incorrect Code

```
import { socket } from '@kit.NetworkKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct SocketBadExample {
  @State message: string = 'Waiting to send...';

  build() {
    Column() {
      Text(this.message).fontSize(20).margin(20)
      Button('Send Data').onClick(() => {
        this.message = 'Connecting...';
        let tcp = socket.constructTCPSocketInstance();

        tcp.connect({ address: { address: '192.168.1.100', port: 8080 } })
          .then(() => {
            this.message = 'Connected successfully';
            return tcp.send({ data: 'Hello, HarmonyOS!' });
          })
          .then(() => {
            this.message = 'Data sent';
          })
          .catch((err: BusinessError) => {
            this.message = 'Error:' + err.message;
          });
      })
    }
    .width('100%')
    .height('100%')
  }
}
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
