---
title: "如何获取ArkTS状态管理框架代理前的原始对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-367
fileName: faqs-arkui-367
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:46"
---
# 如何获取ArkTS状态管理框架代理前的原始对象

使用getTarget接口获取状态管理框架代理前的原始对象。

参考示例如下：

```
import { UIUtils } from '@kit.ArkUI';

@Observed
class UserInfo {
  name: string = 'Tom';
}

@Entry
@Component
struct GetTargetDemo {
  @State info: UserInfo = new UserInfo();

  build() {
    Column() {
      Text(`info.name: ${this.info.name}`)
      Button('Change the properties of the proxy object')
        .onClick(() => {
          this.info.name = 'Alice'; // The Text component can refresh
        })
      Button('更改原始对象的属性')
        .onClick(() => {
          let rawInfo: UserInfo = UIUtils.getTarget(this.info);
          if (rawInfo) {
            rawInfo.name = 'Bob'; // The Text component cannot be refreshed
          }
        })
    }
  }
}
```

参考链接

[getTarget接口：获取状态管理框架代理前的原始对象](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-new-gettarget)
