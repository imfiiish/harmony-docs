---
title: "Can data be returned asynchronously in Inter-Process Communication (IPC)?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ipc-1
fileName: faqs-ipc-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > IPC"
updated: "2026-05-15 01:46:47"
---
# Can data be returned asynchronously in Inter-Process Communication (IPC)?

To return data asynchronously, set **async** in **onRemoteMessageRequest()** of the server. For details, see the code example of overloading [onRemoteMessageRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#onremotemessagerequest9) to process requests asynchronously.

Sample code:

```
import { rpc } from '@kit.IPCKit';

class TestRemoteObject extends rpc.RemoteObject {
  constructor(descriptor: string) {
    super(descriptor);
  }

  async onRemoteMessageRequest(code: number, data: rpc.MessageSequence, reply: rpc.MessageSequence, option: rpc.MessageOption): Promise<boolean> {
    if (code === 1) {
      console.log("RpcServer: async onRemoteMessageRequest is called");
    } else {
      console.log("RpcServer: unknown code: " + code);
      return false;
    }
    await new Promise((resolve: (data: rpc.RequestResult) => void) => {
      setTimeout(resolve, 100);
    })
    return true;
  }
}
```

**Reference**

[IPC and RPC Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ipc-rpc-development-guideline)
