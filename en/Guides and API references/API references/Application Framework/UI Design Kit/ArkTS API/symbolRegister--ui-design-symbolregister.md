---
title: "symbolRegister"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-symbolregister
fileName: ui-design-symbolregister
lang: en
section: "Guides and API references > API references > Application Framework > UI Design Kit > ArkTS API"
updated: "2026-12-02 11:55:33"
---
# symbolRegister

This module provides the capability of registering and loading custom symbol icon and animation parameter resources.

**Start version**: 5.1.1(19)

#### Module Import

```
import { symbolRegister } from '@kit.UIDesignKit';
```

#### symbolRegister.registerSymbol

registerSymbol(ttfSrc: resourceManager.Resource, jsonSrc: resourceManager.Resource): boolean

Registers custom symbol resources.

**System capability**: SystemCapability.UIDesign.Core

**Start version**: 5.1.1(19)

**Parameters**

| **Parameter** | **Type** | Mandatory | Description |
| --- | --- | --- | --- |
| ttfSrc | [resourceManager.Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Custom symbol icon resource. |
| jsonSrc | [resourceManager.Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Custom symbol animation parameter resource. |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Registration result. The options are **true** (successful) and **false** (failed). |

**Error codes**:

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ui-design).

| Error Code | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 801 | Device Type error. |
| 1012600002 | TTF or JSON resource out of size. |
| 1012600003 | TTF or JSON resource content error. |

**Example**:

```
import { symbolRegister } from '@kit.UIDesignKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct test {
  aboutToAppear(): void {
    try {
      // Register custom symbol resources and configure the icon resources in the resource/rawfile directory.
      let result = symbolRegister.registerSymbol($rawfile("symbol/symbol_register.ttf"), $rawfile("symbol/symbol_register.json"));
    } catch (error) {
      let err = error as BusinessError;
      console.error("errCode:" + err.code)
      console.error("error " + err.message);
    }
  }
  build() {
    Column(){
      SymbolGlyph($r('app.string.symbol_custom_phone_fill_1'))
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/WZu6VfvvTW-ke1WeyP3Udg/en-us_image_0000002800111982.png?HW-CC-KV=V1&HW-CC-Date=20261205T130552Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F3B6E0CB03B00B81A36357B77149DA7DDCCB831E471A2AAC734E3C6B38CB91F)
