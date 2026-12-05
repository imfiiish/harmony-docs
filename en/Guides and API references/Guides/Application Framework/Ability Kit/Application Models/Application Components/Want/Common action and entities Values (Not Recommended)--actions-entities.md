---
title: "Common action and entities Values (Not Recommended)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/actions-entities
fileName: actions-entities
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Models > Application Components > Want"
updated: "2026-12-02 11:51:46"
---
# Common action and entities Values (Not Recommended)

Due to the generalized use of the fields **action** and **entities**, the system lacks control over the behavior of applications declaring **action** and **entities**. This loophole allows malicious applications to make false declarations, hijacking traffic and rendering post-redirection features inoperative. As such, the system intends to deprecate unnecessary **action** and **entities**. You are advised to [start an application of the specified type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-intent-panel).

The **action** field specifies the common operation (such as viewing, sharing, and application details) to be performed by the caller. In implicit [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want), you can define this field and use it together with **uri** or **parameters** to specify the operation to be performed on the data, for example, viewing URI data. For example, if the URI is a website and the action is **ACTION_VIEW_DATA**, the application component that supports access to the website is matched. Declaring the **action** field in Want indicates that the invoked application should support the declared operation. The **actions** field under [skills](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#skills) in the configuration file indicates the operations supported by the application. Common **actions** values are as follows. For details, see [action](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-wantconstant#action).

**Common action values**

- **ACTION_HOME**: action of starting the application entry component. It must be used together with **ENTITY_HOME**. The application icon on the home screen is an explicit entry component. Users can touch the icon to start the entry component. Multiple entry components can be configured for an application.
- **ACTION_CHOOSE**: action of selecting local resource data, such as Contacts and Gallery. Generally, the system has corresponding Picker applications for different types of data.
- **ACTION_VIEW_DATA**: action of viewing data. A website URI indicates the action for opening the website. For details, see [Using startAbility to Start a File Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/file-processing-apps-startup).
- **ACTION_VIEW_MULTIPLE_DATA**: action of launching the UI for sending multiple data records.

The **entities** field specifies the additional category information (such as browser and video player) of the target component. It is a supplement to action in implicit [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want). You can define this field to filter application categories, for example, browser. Declaring the **entities** field in Want indicates that the invoked application should belong to the declared category. The **entities** field under [skills](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#skills) in the configuration file indicates the categories supported by the application. Common **entities** values are as follows. For details, see [entity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-wantconstant#entity).

**Common entities values**

- **ENTITY_DEFAULT**: default category, which is meaningless.
- **ENTITY_HOME**: application components with an icon displayed on the home screen.
- **ENTITY_BROWSABLE**: browser type.
