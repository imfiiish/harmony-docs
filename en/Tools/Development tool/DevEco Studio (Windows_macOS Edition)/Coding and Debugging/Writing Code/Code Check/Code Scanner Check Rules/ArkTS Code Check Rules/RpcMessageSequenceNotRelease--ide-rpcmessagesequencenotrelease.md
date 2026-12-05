---
title: "RpcMessageSequenceNotRelease"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-rpcmessagesequencenotrelease
fileName: ide-rpcmessagesequencenotrelease
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# RpcMessageSequenceNotRelease

Call the **reclaim()** method in a timely manner after use to release the **MessageSequence** object created by calling **rpc.MessageSequence.create()** during RPC or IPC, preventing memory leaks.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "RpcMessageSequenceNotRelease",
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
import rpc from '@ohos.rpc';

/**
 * Positive example: Resources are correctly released.
 */
@Component
export struct TestRelease {
    private rpcData: rpc.MessageSequence | null = null;
    aboutToAppear() {
        this.rpcData = rpc.MessageSequence.create();
    }
    build() {
        Text('Hello TestRelease')
    }
    aboutToDisappear() {
        this.rpcData?.reclaim();
    }
}
```

#### Example of Incorrect Code

```
import rpc from '@ohos.rpc';

/**
 * Negative example: Resources are not released.
 */
@Component
export struct TestNotRelease {
    private rpcData: rpc.MessageSequence | null = null;
    aboutToAppear() {
        this.rpcData = rpc.MessageSequence.create(); // leak
    }
    build() {
        Text('Hello TestNotRelease')
    }
    aboutToDisappear() {
        console.log('Do nothing');
    }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
