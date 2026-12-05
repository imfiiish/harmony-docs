---
title: "Types"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-t
fileName: arkts-apis-photoaccesshelper-t
lang: en
section: "Guides and API references > API references > Media > Media Library Kit > ArkTS APIs > @ohos.file.photoAccessHelper (Album Management)"
updated: "2026-12-02 11:54:36"
---
# Types

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### MemberType

type MemberType = number | string | boolean

Defines the types of the **PhotoAsset** members.

The member types are the union of the types listed in the following table.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Type | Description |
| --- | --- |
| number | The member value is any number. |
| string | The value can be any string. |
| boolean | The member value is true or false. |

#### PhotoAssetParams21+

type PhotoAssetParams = Record<string, MemberType>[]

Defines the array of record types that map file property names to their values.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Type | Description |
| --- | --- |
| Record<string, [MemberType](#membertype)>[] | Array of record types that map file property names to their values. |

#### OperationValueType22+

type OperationValueType = number | string | boolean

Defines the values needed for matching different predicates.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Type | Description |
| --- | --- |
| number | The member value is any number. |
| string | The value can be any string. |
| boolean | The member value is true or false. |
