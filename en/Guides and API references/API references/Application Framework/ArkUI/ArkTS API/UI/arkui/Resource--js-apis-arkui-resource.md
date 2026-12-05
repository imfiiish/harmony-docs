---
title: "Resource"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-resource
fileName: js-apis-arkui-resource
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > arkui"
updated: "2026-12-02 12:00:15"
---
# Resource

Provides APIs for accessing application and system resources. For details about resource types and usage, see [Resource Categories and Access](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access).

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### $r

$r(value: string, ...params: any[]): Resource

Accesses application or system resources. During compilation, the toolchain converts **$r** into a [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#resource9) object. For details about how to access application or system resources using **$r**, see [Resource Categories and Access](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access).

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | string | Yes | Resource identifier in the format of belonging.type.name. **belonging**: resource source. Values: **sys**, **app**, or **[hsp_name]**. **type**: resource type. Values: **boolean**, **color**, **float**, **intarray**, **integer**, **pattern**, **plural**, **strarray**, **string**, or **media**. **name**: resource name. Application resource names are defined in the project's **resources** directory. For details about system resource names, see [Resource Categories and Access](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access). |
| ...params | any[] | No | Additional parameters passed by you. |

**Return value**

| Type | Description |
| --- | --- |
| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#resource9) | Resource object containing the package name, module name, resource ID, and more. |

**Example**

```
@Entry
@Component
struct Page {
  build() {
    Row() {
      Column() {
        Text($r('app.string.app_name'))
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

For sample code about how to access resources in an HSP, see [Cross-HAP/HSP Resources](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access#cross-haphsp-resources).

#### $rawfile

$rawfile(value: string): Resource

Obtains information about resources in the **rawfile** directory of the project. **$rawfile** is converted by the toolchain into a [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#resource9) object during compilation. To access resources in the **rawfile** directory through **$rawfile**, see [Resource Categories and Access](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access).

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | string | Yes | Relative path in the **rawfile** directory. The file name must contain a file name extension, and the path cannot start with a slash (/). |

**Return value**

| Type | Description |
| --- | --- |
| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#resource9) | Resource object containing the package name, module name, resource ID, and more. |

**Example**

```
// Add startIcon.png to the src/main/resources/rawfile directory.

@Entry
@Component
struct Page {
  build() {
    Row() {
      Column() {
        Image($rawfile("startIcon.png"))
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

For sample code about how to access resources in an HSP, see [Accessing Resources Across HAPs/HSPs](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access#cross-haphsp-resources).
