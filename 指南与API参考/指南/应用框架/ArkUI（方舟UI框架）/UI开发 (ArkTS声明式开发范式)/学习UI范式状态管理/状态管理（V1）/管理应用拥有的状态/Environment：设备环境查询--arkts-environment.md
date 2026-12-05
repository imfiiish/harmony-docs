---
title: "Environment：设备环境查询"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-environment
fileName: arkts-environment
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (ArkTS声明式开发范式) > 学习UI范式状态管理 > 状态管理（V1） > 管理应用拥有的状态"
updated: "2026-11-30 07:13:48"
---
# Environment：设备环境查询

如果开发者需要获取应用程序运行设备的环境参数（如多语言、深浅色模式等）以进行不同的场景判断，可以使用Environment设备环境查询。

Environment是ArkUI框架在应用程序启动时创建的单例对象，为[AppStorage](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-appstorage)提供应用程序运行状态的属性。所有属性都是不可变的简单类型。

Environment提供了读取系统环境变量并将其值写入AppStorage的功能。开发者需要通过AppStorage获取环境变量的值。详细信息请参阅 [Environment 内置参数](#environment内置参数)。

在阅读本文档前，建议提前阅读：[AppStorage](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-appstorage)。

#### Environment内置参数

| 键 | 数据类型 | 描述 |
| --- | --- | --- |
| accessibilityEnabled | string | 是否启用无障碍屏幕阅读。'true'表示启用，'false'表示不启用。 |
| colorMode | [ColorMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-state-management-environment-variables#colormode) | 色彩模式类型。 - ColorMode.LIGHT：浅色。 - ColorMode.DARK：深色。 |
| fontScale | number | 字体大小比例。开发者需要配置configuration，设置fontSizeScale为"followSystem"，具体配置步骤可参考[configuration](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/app-configuration-file#configuration标签)使fontScale跟随系统变化。 默认值跟随系统默认参数。 |
| fontWeightScale | number | 字体粗细缩放比例。在不同的系统或者机型中，fontWeightScale的取值范围可能会有所不同。 默认值跟随系统默认参数。 |
| layoutDirection | [LayoutDirection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-state-management-environment-variables#layoutdirection) | 布局方向类型： - LayoutDirection.LTR：从左到右。 - LayoutDirection.RTL：从右到左。 |
| languageCode | string | 当前系统语言值，取值必须为小写字母（例如：zh）。 默认值跟随系统默认参数。 |

#### 限制条件

Environment和[UIContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uicontext)相关联，需要在UIContext明确的时候才可以调用Environment的接口，可以通过在[runScopedTask](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#runscopedtask)里调用明确上下文。如果不是在UIContext明确的地方调用，将导致无法查询到设备环境数据。

```
import { UIAbility } from '@kit.AbilityKit';
import { window } from '@kit.ArkUI';

export default class EntryAbility extends UIAbility {
  onWindowStageCreate(windowStage: window.WindowStage) {
    windowStage.loadContent('pages/Index');
    let mainWindow = windowStage.getMainWindow();
    mainWindow.then(mainWindowInstance => {
      let uiContext = mainWindowInstance.getUIContext();
      // Environment在UIContext.runScopedTask里调用明确上下文
      uiContext.runScopedTask(() => {
        Environment.envProp('languageCode', 'en');
      });
    });
  }
}
```

#### 使用场景

#### 从UI中访问Environment参数

- 使用Environment.[envProp](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-state-management#envprop10)将设备运行的环境变量存入AppStorage中。
  ```
  // 将设备的languageCode存入AppStorage，默认值为en
  Environment.envProp('languageCode', 'en');
  ```
- 在自定义组件中通过[@StorageProp](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-appstorage#storageprop)获取languageCode的值。
  ```
  @StorageProp('languageCode') lang: string = 'en';
  ```

设备环境到Component的更新链：Environment --> AppStorage --> Component。

应用无法修改环境变量参数，因此使用@StorageProp获取。这样即使在组件内修改，也不会同步回AppStorage中，影响其他组件处获取环境变量的结果。

```
// 将设备languageCode存入AppStorage中
Environment.envProp('languageCode', 'en');

@Entry
@Component
struct UiEnvironment {
  @StorageProp('languageCode') languageCode: string = 'en';

  build() {
    Row() {
      Column() {
        // 输出当前设备的languageCode
        Text(this.languageCode)
          .fontSize(20)
          .margin(10)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/_Cm5YTtNRDuU1olPSBcQkQ/zh-cn_image_0000002797991014.png?HW-CC-KV=V1&HW-CC-Date=20261205T121141Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7F8B0AF523860C19EE5CB1C1ECB0D7706F395EFDF1BBBF6D3FC2F07E6859107)

#### 应用逻辑使用Environment

```
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN = 0x0001;
const TAG = 'environmentalProject';

// 使用Environment.envProp将设备运行languageCode存入AppStorage中
Environment.envProp('languageCode', 'en');
// 从AppStorage获取单向绑定的languageCode的变量
const lang: SubscribedAbstractProperty<string> = AppStorage.prop('languageCode');

if (lang.get() === 'zh') {
  // 请将$r('app.string.AppliedLogic_Hello')替换为实际资源文件，在本示例中该资源文件的value值为"你好"
  hilog.info(DOMAIN, TAG, `${$r('app.string.AppliedLogic_Hello')}`);
} else {
  hilog.info(DOMAIN, TAG, 'Hello!');
}
```
