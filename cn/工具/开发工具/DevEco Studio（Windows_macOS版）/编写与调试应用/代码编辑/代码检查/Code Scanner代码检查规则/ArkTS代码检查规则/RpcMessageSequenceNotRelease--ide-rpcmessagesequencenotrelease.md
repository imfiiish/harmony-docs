---
title: "RpcMessageSequenceNotRelease"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-rpcmessagesequencenotrelease
fileName: ide-rpcmessagesequencenotrelease
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Scanner代码检查规则 > ArkTS代码检查规则"
updated: "2026-11-28 01:34:48"
---
# RpcMessageSequenceNotRelease

在RPC或IPC过程中，通过rpc.MessageSequence.create()创建的MessageSequence对象，使用完毕后，需及时调用reclaim()方法释放对象，避免内存泄漏。

#### 规则配置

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

#### 正例

```
import rpc from '@ohos.rpc';

/**
 * 正例：正确释放资源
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

#### 反例

```
import rpc from '@ohos.rpc';

/**
 * 反例：未释放资源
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

Code Scanner代码检查规则的配置指导请参考[1.6.3 代码检查工具（codescanner）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codescanner)
