---
title: "在系统设置修改了应用权限，应用能否监听到权限变化"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-access-control-10
fileName: faqs-access-control-10
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 程序访问控制"
updated: "2026-10-27 03:22:19"
---
# 在系统设置修改了应用权限，应用能否监听到权限变化

使用[on](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-abilityaccessctrl#on18)可以监听应用权限变化，示例代码中监听的是ohos.permission.APPROXIMATELY_LOCATION权限变化，需要在module.json5进行相应的权限声明，参考代码如下：

```
import { abilityAccessCtrl, Permissions } from '@kit.AbilityKit';

@Entry
@Component
struct Index {
  aboutToAppear(): void {
    let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
    let permissionList: Array<Permissions> = ['ohos.permission.APPROXIMATELY_LOCATION'];
    try {
      atManager.on('selfPermissionStateChange', permissionList, (data: abilityAccessCtrl.PermissionStateChangeInfo) => {
        console.info('receive permission state change, data:' + JSON.stringify(data));
      });
    } catch (err) {
      console.error(`catch err->${JSON.stringify(err)}`);
    }
  }

  build() {
    // ...
  }
}
```
