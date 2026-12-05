---
title: "WebSocketListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-websocketlistenernotoff
fileName: ide-websocketlistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# WebSocketListenerNotOff

Call the corresponding **.off()** method in a timely manner after using **.on()** on the [@ohos.net.webSocket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-websocket) module (providing bidirectional connection capabilities between WebSocket clients and servers) to unregister the listener and prevent memory leaks.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "WebSocketListenerNotOff",
          "severity": "error",
          "skip": false
        }
      ]
    }
  }
}
```

#### Example of Correct Code

```
import { webSocket } from '@kit.NetworkKit';
import { BusinessError } from '@kit.BasicServicesKit';
import Ability from '@ohos.app.ability.Ability';

/**
 * Positive example: Resources are correctly released.
 */
class TestRelease extends Ability {
    private ws: webSocket.WebSocket = webSocket.createWebSocket();
    private ws2: webSocket.WebSocket = webSocket.createWebSocket();
    private webSocketCallbackOpen = (err: BusinessError, value: Object) => {
        console.info('on open');
    }
    private webSocketCallbackMessage = (err: BusinessError, value: Object) => {
        console.info('on message');
    }
    private webSocketCallbackError1 = (err: BusinessError) => {
        console.info('1 on error');
    }
    private webSocketCallbackError2 = (err: BusinessError) => {
        console.info('2 on error');
    }
    onCreate(): void {
        this.ws.on('open', this.webSocketCallbackOpen);
        this.ws.on('message', this.webSocketCallbackMessage);
        this.ws.on('error', this.webSocketCallbackError1);
        this.ws.on('error', this.webSocketCallbackError2);
        this.ws2.on('error', this.webSocketCallbackError2);
    }
    onDestroy(): void {
        this.ws.off('open', this.webSocketCallbackOpen);
        this.ws.off('message', this.webSocketCallbackMessage);
        this.ws.off('error', this.webSocketCallbackError1);
        this.ws.off('error', this.webSocketCallbackError2);
        this.ws2.off('error', this.webSocketCallbackError2);
    }
}
```

#### Example of Incorrect Code

```
import { webSocket } from '@kit.NetworkKit';
import { BusinessError } from '@kit.BasicServicesKit';
import Ability from '@ohos.app.ability.Ability';

/**
 * Negative example: Resources are not released.
 */
export class TestNotRelease extends Ability {
    private ws: webSocket.WebSocket = webSocket.createWebSocket();
    private ws2: webSocket.WebSocket = webSocket.createWebSocket();
    private webSocketCallbackOpen = (err: BusinessError, value: Object) => {
        console.info('on open');
    }
    private webSocketCallbackMessage = (err: BusinessError, value: Object) => {
        console.info('on message');
    }
    private webSocketCallbackError1 = (err: BusinessError) => {
        console.info('1 on error');
    }
    private webSocketCallbackError2 = (err: BusinessError) => {
        console.info('2 on error');
    }
    onCreate(): void {
        this.ws.on('open', this.webSocketCallbackOpen);
        this.ws.on('message', this.webSocketCallbackMessage);
        this.ws.on('error', this.webSocketCallbackError1); // leak
        this.ws.on('error', this.webSocketCallbackError2);
        this.ws2.on('error', this.webSocketCallbackError2); // leak
    }
    onDestroy(): void {
        this.ws.off('open', this.webSocketCallbackOpen);
        this.ws.off('message', this.webSocketCallbackMessage);
        this.ws.off('error', this.webSocketCallbackError2);
    }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
