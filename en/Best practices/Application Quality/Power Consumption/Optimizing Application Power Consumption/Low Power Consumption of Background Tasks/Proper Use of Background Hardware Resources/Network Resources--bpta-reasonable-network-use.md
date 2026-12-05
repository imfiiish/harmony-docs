---
title: "Network Resources"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-reasonable-network-use
fileName: bpta-reasonable-network-use
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Background Tasks > Proper Use of Background Hardware Resources"
updated: "2026-11-23 13:53:26"
---
# Network Resources

Applications without continuous tasks should proactively release the TCP and UDP connections when they are switched to the background.

#### Constraints

The system will forcibly release the TCP connection if the application does not proactively release the socket connection. After the application is switched to the foreground, it needs to re-establish the connection.

#### Example

#### HTTP Data Request

```
import { UIAbility } from '@kit.AbilityKit';
import { http } from '@kit.NetworkKit';

export default class EntryAbility extends UIAbility {
  // ...
  onForeground(): void {
    // Create an HTTP request based on the service requirements at the foreground
    let httpRequest: http.HttpRequest = http.createHttp();
    // ...
  }

  onBackground(): void {
    // ...
    // Go back to the background and release the http request
    httpRequest.destroy();
  }
}
```

For details about how to use APIs related to HTTP data requests, see [Using HTTP for Network Access](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/http-request).

#### Socket Connection

```
import { UIAbility } from '@kit.AbilityKit';
import { socket } from '@kit.NetworkKit';
import { BusinessError } from '@kit.BasicServicesKit';

export default class EntryAbility extends UIAbility {
  // ...
  tcp: socket.TCPSocket = socket.constructTCPSocketInstance();

  onForeground(): void {
    /**
     * In the foreground, create a socket connection and send service data as required, for example:
     * this.tcp.bind(ipAddress, (err: BusinessError) => {})
     * this.tcp.connect(tcpConnect, (err: BusinessError) => {})
     * this.tcp.send(tcpSendOptions, (err: BusinessError) => {})
     */
  }

  onBackground(): void {
    // Go back to the background and close the socket connection
    this.tcp.close((err: BusinessError) => {})
  }
}
```

For details about how to use network socket APIs, see [Socket Connection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/socket-connection).

#### WebSocket Connection

```
import { UIAbility } from '@kit.AbilityKit';
import { webSocket } from '@kit.NetworkKit';
import { BusinessError } from '@kit.BasicServicesKit';

export default class EntryAbility extends UIAbility {
  // Create a websocket based on service requirements
  ws: webSocket.WebSocket = webSocket.createWebSocket();

  onForeground(): void {
    // Send data through websocket in the foreground
    this.ws.on('open', (err: BusinessError, value: Object) => {
      console.log("onopen,status:" + JSON.stringify(value));
      // When an on ('open') event is received, you can communicate with the server through the send() method
      this.ws.send("Hello,server!", (err: BusinessError, value: boolean) => {
        if (!err) {
          console.log("Messagesentsuccessfully");
        } else {
          console.log("Failedtosendthemessage.Err:" + JSON.stringify(err));
        }
      });
    });
  }

  onBackground(): void {
    // Backstage closes websocket
    this.ws.close((err: BusinessError) => {});
  }
}
```

For details about how to use WebSocket APIs, see [Using WebSocket for Network Access](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/websocket-connection).
