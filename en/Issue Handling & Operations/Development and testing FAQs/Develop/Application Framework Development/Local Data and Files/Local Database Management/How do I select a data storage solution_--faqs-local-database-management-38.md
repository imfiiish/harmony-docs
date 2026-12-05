---
title: "How do I select a data storage solution?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-38
fileName: faqs-local-database-management-38
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:58"
---
# How do I select a data storage solution?

**Question**

The OpenHarmony standard system provides data storage forms, including user preferences (**Preferences**), key-value databases (**KV-Store**), and relational databases (**RelationalStore**).

If I want to share state data at the application level or across pages, I need to apply application-level state management. ArkTS provides the following UI state management capabilities based on different features:

**LocalStorage**: page-level UI state storage

**AppStorage**: application-wide UI state storage

**PersistentStorage**: persistent UI state storage

How do I select an appropriate data storage solution based on the following factors: data type, access mode, performance requirements, cost budget, and scalability requirements?

**Answer**

You can select an appropriate data storage solution based on the data type, access mode, and features of each storage solution. Based on data characteristics and use cases, the following storage solutions are available:

|  |  |
| --- | --- |
| [LocalStorage: Storing UI State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage) | Page-level UI state storage used for sharing state data within a UIAbility or between pages. |
| [AppStorage: Storing Application-wide UI State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage) | Singleton **LocalStorage** object within an application, which is created by the UI framework at application startup and provides the central storage for application UI state attributes. |
| [PersistentStorage: Persisting Application State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-persiststorage) | Persistent storage of UI state data. It is used with **AppStorage** to persist selected **AppStorage** attributes to disk so that their values remain available after the application is closed or restarted. |
| [@ohos.data.preferences (User Preferences)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-preferences) | Used for storing lightweight application configuration. Data is stored in a text file on a device. The application loads all data from the text file to the memory, which allows fast and efficient data access. It is not suitable for storing a large amount of data. |
| [@ohos.data.distributedKVStore (Distributed KV Store)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributedkvstore) | Used to store data in the form of key-value (KV) pairs. The key is a unique identifier of a value. It is ideal for storing service data with few data and service relationships. It has been widely used because it poses fewer database version compatibility issues in distributed scenarios and simplifies conflict handling in data sync. Compared with an RDB store, a KV store stands out with higher cross-device and cross-version compatibility. |
| [@ohos.data.relationalStore (RDB Store)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-relationalstore) | Used to store data in rows and columns. It is generally used to process relational data in an application. APIs are provided for adding, deleting, modifying, and querying data. You can also define and use SQL statements for complex service scenarios. |
