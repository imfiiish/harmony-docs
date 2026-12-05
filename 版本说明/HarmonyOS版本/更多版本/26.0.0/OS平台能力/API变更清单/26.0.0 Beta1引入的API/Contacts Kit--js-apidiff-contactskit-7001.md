---
title: "Contacts Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-contactskit-7001
fileName: js-apidiff-contactskit-7001
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta1引入的API"
updated: "2026-11-30 09:44:19"
---
# Contacts Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 权限变更 | 类名：contact； API声明：function selectContact(callback: AsyncCallback<Array<Contact>>): void; 差异内容：ohos.permission.READ_CONTACTS | 类名：contact； API声明：function selectContact(callback: AsyncCallback<Array<Contact>>): void; 差异内容：NA | api/@ohos.contact.d.ts |
| 权限变更 | 类名：contact； API声明：function selectContact(): Promise<Array<Contact>>; 差异内容：ohos.permission.READ_CONTACTS | 类名：contact； API声明：function selectContact(): Promise<Array<Contact>>; 差异内容：NA | api/@ohos.contact.d.ts |
| 新增API | NA | 类名：ContactSelectionOptions； API声明：isAutoDismissOnNavigation?: boolean; 差异内容：isAutoDismissOnNavigation?: boolean; | api/@ohos.contact.d.ts |
