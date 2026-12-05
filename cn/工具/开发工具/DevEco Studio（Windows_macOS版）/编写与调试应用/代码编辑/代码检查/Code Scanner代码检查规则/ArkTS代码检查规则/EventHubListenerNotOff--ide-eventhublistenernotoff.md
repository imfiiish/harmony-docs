---
title: "EventHubListenerNotOff"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-eventhublistenernotoff
fileName: ide-eventhublistenernotoff
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Scanner代码检查规则 > ArkTS代码检查规则"
updated: "2026-11-28 01:34:47"
---
# EventHubListenerNotOff

[EventHub](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-eventhub)是基于发布-订阅模式的事件通信机制，主要用于UIAbility组件与UI的数据通信，在.on()方法使用完毕后，需及时调用对应的.off()方法注销监听，避免导致内存泄漏。

调用.on()监听接口后，只要存在对应的.off()调用（即取消全部或部分监听），不产生告警；仅当代码中不存在任何.off()调用时，才产生告警。

#### 规则配置

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "EventHubListenerNotOff",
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
import { Callback, emitter } from '@kit.BasicServicesKit';
import UIAbility from '@ohos.app.ability.UIAbility';

/**
 * 正例：正确释放资源
 */
@Component
struct TestRelease {
  eventFunc1() {
    console.info('eventFunc1 is called');
  }
  eventFunc2() {
    console.info('eventFunc2 is called');
  }
  eventFunc3() {
    console.info('eventFunc3 is called');
  }
  aboutToAppear() {
    getContext(this).eventHub.on('myEvent1', this.eventFunc1);
    this.getUIContext().getHostContext()?.eventHub.on('myEvent2', this.eventFunc2);
    this.getUIContext().getHostContext()?.eventHub.on('myEvent3', this.eventFunc3);
  }
  build() {
    Text('EventHubComponent')
  }
  aboutToDisappear() {
    getContext(this).eventHub.off('myEvent1', this.eventFunc1);
    this.getUIContext().getHostContext()?.eventHub.off('myEvent2', this.eventFunc2);
    getContext(this).eventHub.off('myEvent3');
  }
}
```

#### 反例

```
import { Callback, emitter } from '@kit.BasicServicesKit';
import UIAbility from '@ohos.app.ability.UIAbility';

/**
 * 反例：未释放资源
 */
@Component
struct TestNotRelease {
  eventFunc1() {
    console.info('eventFunc1 is called');
  }
  eventFunc2() {
    console.info('eventFunc2 is called');
  }
  eventFunc3() {
    console.info('eventFunc3 is called');
  }
  aboutToAppear() {
    getContext(this).eventHub.on('myEvent1', this.eventFunc1); // leak
    this.getUIContext().getHostContext()?.eventHub.on('myEvent2', this.eventFunc2); // leak
    this.getUIContext().getHostContext()?.eventHub.on('myEvent3', this.eventFunc3); // leak
  }
  build() {
    Text('EventHubComponent')
  }
}
```

Code Scanner代码检查规则的配置指导请参考[1.6.3 代码检查工具（codescanner）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codescanner)
