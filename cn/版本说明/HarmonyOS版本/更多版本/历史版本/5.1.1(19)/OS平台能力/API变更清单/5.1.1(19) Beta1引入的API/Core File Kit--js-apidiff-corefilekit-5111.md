---
title: "Core File Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-corefilekit-5111
fileName: js-apidiff-corefilekit-5111
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.1(19) > OS平台能力 > API变更清单 > 5.1.1(19) Beta1引入的API"
updated: "2026-11-30 09:44:37"
---
# Core File Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 删除错误码 | 类名：fileShare； API声明：function checkPersistentPermission(policies: Array<PolicyInfo>): Promise<Array<boolean>>; 差异内容：201 | 类名：fileShare； API声明：function checkPersistentPermission(policies: Array<PolicyInfo>): Promise<Array<boolean>>; 差异内容：NA | api/@ohos.fileshare.d.ts |
| 权限变更 | 类名：fileShare； API声明：function checkPersistentPermission(policies: Array<PolicyInfo>): Promise<Array<boolean>>; 差异内容：ohos.permission.FILE_ACCESS_PERSIST | 类名：fileShare； API声明：function checkPersistentPermission(policies: Array<PolicyInfo>): Promise<Array<boolean>>; 差异内容：NA | api/@ohos.fileshare.d.ts |
| 类新增可选成员 | 类名：global； API声明： 差异内容：NA | 类名：DocumentSelectOptions； API声明：isEncryptionSupported?: boolean; 差异内容：isEncryptionSupported?: boolean; | api/@ohos.file.picker.d.ts |
