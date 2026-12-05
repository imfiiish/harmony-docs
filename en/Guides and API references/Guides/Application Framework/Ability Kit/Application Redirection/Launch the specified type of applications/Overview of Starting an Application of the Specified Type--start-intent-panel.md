---
title: "Overview of Starting an Application of the Specified Type"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-intent-panel
fileName: start-intent-panel
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Redirection > Launch the specified type of applications"
updated: "2026-12-02 11:50:08"
---
# Overview of Starting an Application of the Specified Type

This topic describes how to implement application redirection by specifying an application type instead of a specific application. The following methods are available:

- Using startAbilityByType to Start a Vertical Domain Panel: You can call the startAbilityByType API to start a vertical domain panel based on a specific business category, such as navigation, finance, email, flight, and express. The panel displays all the vertical applications available on the device, and users can choose to open one of them.
- Using mailto to Redirect to an Email Application: The mailto protocol allows for the creation of hyperlinks linked to email addresses, enabling users to swiftly navigate to their email applications from hyperlinks present within websites or applications.
- Using startAbility to Open a File: You can call the startAbility API to open a file of a specific type.

#### Using startAbilityByType to Start a Vertical Domain Panel

#### Working Principles

You can call the **startAbilityByType** API to start a vertical domain panel based on a specific business category, such as navigation, finance, and email. The panel displays all the vertical applications available on the device, and users can choose to open one of them.

The vertical domain panel provides secure and trusted applications available on the device, while reducing the access cost of the caller.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/2Nnj7O6AR2CZFsBrJyMTCA/en-us_image_0000002828548543.png?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7D664A0B44BEA762752FADAF9EC7B1CFC07EE0C47BEBE64E04576004CE76B6F)

#### Matching Rules

The [UIAbilityContext.startAbilityByType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startabilitybytype11) and [UIExtensionContentSession.startAbilityByType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession#startabilitybytype11) APIs can be used to start a vertical domain panel based on the business category specified by the caller. The vertical applications available on the device are displayed on the panel.

Based on the **type** and **wantParams.sceneType** values passed in the **startAbilityByType** API, the system matches the target application that declares the corresponding [linkFeature](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#skills) in the **module.json5** file based on the following mappings.

| Function | Caller Application (Input Parameter of startAbilityByType) | Target Application (Value of linkFeature in the Configuration File) |
| --- | --- | --- |
| Route planning | - type: navigation - wantParams.sceneType: 1 | RoutePlan |
| Navigation | - type: navigation - wantParams.sceneType: 2 | Navigation |
| Place search | - type: navigation - wantParams.sceneType: 3 | PlaceSearch |
| Transfer | - type: finance - wantParams.sceneType: 1 | Transfer |
| Credit card repayment | - type: finance - wantParams.sceneType: 2 | CreditCardRepayment |
| Email writing | - type: mail - wantParams.sceneType: 1 | ComposeMail |
| Query flights by flight number | - type: flight - wantParams.sceneType: 1 | QueryByFlightNo |
| Query flights based on origin and destination | - type: flight - wantParams.sceneType: 2 | QueryByLocation |
| Express delivery query | - type: express - wantParams.sceneType: 1 | QueryExpress |

#### Using mailto to Redirect to an Email Application

You can create hyperlinks that link to email addresses through mailto, so that users can easily access email clients by touching the hyperlinks present within websites or applications. For details, see [Using mailto to Start an Email Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-email-apps-by-mailto).

#### Using startAbility to Open a File

You can call the **startAbility** API to search for an installed application that meets the requirements to open a specific type of file. For details, see [Using startAbility to Start a File Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/file-processing-apps-startup).
