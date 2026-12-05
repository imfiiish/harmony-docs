---
title: "Contacts Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-contactskit-7001
fileName: js-apidiff-contactskit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# Contacts Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name：contact； API declaration：function selectContact(callback: AsyncCallback<Array<Contact>>): void; Difference：ohos.permission.READ_CONTACTS | Class Name：contact； API declaration：function selectContact(callback: AsyncCallback<Array<Contact>>): void; Difference：NA | api/@ohos.contact.d.ts |
| Permission changed | Class Name：contact； API declaration：function selectContact(): Promise<Array<Contact>>; Difference：ohos.permission.READ_CONTACTS | Class Name：contact； API declaration：function selectContact(): Promise<Array<Contact>>; Difference：NA | api/@ohos.contact.d.ts |
| API added | NA | Class Name：ContactSelectionOptions； API declaration：isAutoDismissOnNavigation?: boolean; Difference：isAutoDismissOnNavigation?: boolean; | api/@ohos.contact.d.ts |
