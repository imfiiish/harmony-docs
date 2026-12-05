---
title: "Application State Management Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-application-state-management-overview
fileName: arkts-application-state-management-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm State Management > State Management V1 > Application State Management"
updated: "2026-12-02 11:52:13"
---
# Application State Management Overview

The decorators introduced in the component state management chapter can only share state variables within a page, that is, on a single component tree. If you want to implement application-level state data sharing or share state across multiple pages, you need to implement application-level state management. ArkTS provides various application state management capabilities based on different characteristics:

- [LocalStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage): API for storing the UI state, usually used for state sharing within a [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) or between pages.
- [AppStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage): app-level UI state storage, created by the UI framework upon app startup, which provides central storage for app UI state attributes.
- [PersistentStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-persiststorage): API for persisting application attributes. It is usually used together with AppStorage to persist selected AppStorage attributes to the disk so that their values are the same upon application re-start as they were when the application was closed.
- [Environment](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-environment): a range of environment parameters regarding the device where the application runs. The environment parameters are synchronized to AppStorage and can be used together with AppStorage.
