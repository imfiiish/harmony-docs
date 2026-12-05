---
title: "Application Link Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-uri-config
fileName: app-uri-config
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Redirection > Launch the Specified Application"
updated: "2026-12-02 11:51:11"
---
# Application Link Description

#### Description of uris

**uris** declared in [skills](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#skills) of the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) contains the following fields.

- **scheme**: scheme name, for example, **http**, **https**, **file**, and **ftp**. Custom values are also supported.
- **host**: domain name or IP address, for example, developer.huawei.com or 127.0.0.1.
- **port**: port number, for example, 80 in developer.huawei.com:80.
- **path**: directory or file path on the DNS. It is valid only when the scheme exists. The **path** field does not support wildcards. If wildcards are required, use **pathRegex**.
- **pathStartWith**: prefix of the directory or file path on the DNS. It is used for prefix matching.
- **pathRegex**: regular expression of the directory or file path on the DNS. It is used for regular expression matching. It is valid only when the scheme exists.
- [linkFeature](#description-of-linkfeature): application's function type (such as file opening, sharing, and navigation). The value is a string with a maximum of 127 bytes.

- When an application page is opened using a browser, the browser automatically converts uppercase letters in scheme and host in uris to lowercase letters, causing a failure to match the application. Therefore, it is recommended that scheme and host do not contain uppercase letters.
- Do not add slashes (/) before and after the values of path, pathStartWith, and pathRegex. For example, for the application link https://developer.huawei.com/consumer/en/support, set path to consumer/en/support, pathStartWith to consumer/en, and pathRegex to ^consumer/en/support$.

#### Basic URL Format

URIs can be expressed in different formats based on the available fields. Among them, **scheme** is mandatory. Other fields are valid only when **scheme** is configured.

- Only **scheme** is configured: **scheme://**
- The combination of **scheme** and **host** is configured: **scheme://host**
- The combination of **scheme**, **host**, and **port** is configured: **scheme://host:port**
- When **path**, **pathStartWith**, or **pathRegex** is configured, the formats are as follows.
  - Full path expression: scheme://host:port/path
  - Prefix expression: scheme://host:port/pathStartWith
  - Regular expression: scheme://host:port/pathRegex

- The scheme configured for a third-party application component must not duplicate that of a system application. Otherwise, the third-party application component cannot be launched through the URI.
- If multiple applications have the same URL configuration and multiple applications are matched during application redirection, an application selection dialog is displayed. For a better user experience, developers can use the path field of the link to distinguish different applications under the same domain name. For example, the link https://www.example.com/path1 launches target application 1, and the link https://www.example.com/path2 launches target application 2.

#### Description of linkFeature

The number of **linkFeature** declared in a bundle cannot exceed 150.

The use of the **linkFeature** field enables an application to deliver a more user-friendly redirection experience. (The declaration of the **linkFeature** field must be reviewed by the application market before being released.) The use scenarios are as follows:

1. Identification of applications of the same type: When the caller starts a vertical application (for example, navigation applications), the system identifies the matched applications based on the **linkFeature** field and displays the applications on the vertical domain panel.
  | Value | Description |
  | --- | --- |
  | AppStorageMgmt | Clears cache data in the application sandbox directory. For details about the use scenario, see [Clearing Application Sandbox Cache Data](#clearing-application-sandbox-cache-data). |
  | FileOpen | Opens a file. For details about the use scenario, see [Using startAbility to Start a File Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/file-processing-apps-startup). |
  | Navigation | Provides navigation. For details about the use scenario, see [Using startAbilityByType to Start a Navigation Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-navigation-apps). |
  | RoutePlan | Plans a route. For details about the use scenario, see [Using startAbilityByType to Start a Navigation Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-navigation-apps). |
  | PlaceSearch | Searches a location. For details about the use scenario, see [Using startAbilityByType to Start a Navigation Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-navigation-apps). |
  | DetailLocation | Indicates the location details feature. For the usage scenario, see [launching navigation class applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-navigation-apps). |
  | Transfer | Indicates the transfer and remittance feature. For the usage scenario, see [launching finance class applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-finance-apps). |
  | CreditCardRepayment | Indicates the credit card repayment feature. For the usage scenario, see [launching finance class applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-finance-apps). |
  | ComposeMail | Indicates the compose email feature. For the usage scenario, see [launching email class applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-email-apps). |
  | QueryByFlightNo | Indicates the feature of querying flights by flight number. For the usage scenario, see [launching flight class applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-flight-apps). |
  | QueryByLocation | Indicates the feature of querying flights by departure and arrival locations. For the usage scenario, see [launching flight class applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-flight-apps). |
  | QueryExpress | Indicates the express query feature. For the usage scenario, see [launching express class applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-express-apps). |
  | AppNotificationMgmt | Indicates the in-app notification settings feature. |
  | PrimaryContactMgmt | Starting from API version 23, this field is newly supported. Indicates the "important contacts list" settings feature of social communication class applications. |
2. Skip the confirmation dialog when an application of a specified type is launched: Normally, when an application of a specified type is launched, a dialog asking whether to open the application is displayed. If your application provides login, sharing, or payment capabilities to other applications, you can declare the corresponding LinkFeature in the application (see the following table for values). After the application passes the review and is published, no dialog will be displayed when other applications launch your application.
  | Value | Description |
  | --- | --- |
  | Login | Common login and authorized login. |
  | Pay | Payment and cashier. |
  | Share | Sharing. |

#### Examples

#### Clearing Application Sandbox Cache Data

You can go to **Settings > Storage** to access the application details page of a specific application. By default, this page includes a **Clear cache** option to clear all cached data of the current application.

If you have implemented a custom data clearing page and want to provide a redirection entry on the application details page, you can configure the **linkFeature** field.

1. In the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file), add the following skills configuration to the ability that implements data clearing.
  The **linkFeature** field must be set to **AppStorageMgmt**, and other field values should be set based on project requirements.
  ```
  {
    "name": "ClearAbility",
    "srcEntry": "./ets/clearability/ClearAbility.ets",
    "description": "$string:ClearAbility_desc",
    "icon": "$media:layered_image",
    "label": "$string:ClearAbility_label",
    // ···
    "skills": [
      {
        "uris": [
          {
            "scheme": "storage",
            "host": "developer.huawei.com",
            "path": "clearcache",
            "linkFeature": "AppStorageMgmt"
          }
        ]
      }
    ]
  }
  ```
2. Verify the function.
  1. On the phone, go to Settings > Storage, and select the current application to access the application details page.
  2. Tap Clear data in xx to go to the corresponding cache data clearing page.

The following figures show the effects.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/VX9o8PzJRY-s1vrhE-P33g/en-us_image_0000002800108648.png?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AB16F9686B0028F50C3DE3AAC4A5B244C0F1F1781B0A613D6D067CA50BABBDB)

#### Skipping the Confirmation Dialog When an App of a Specified Type Is Launched

The following uses the login scenario as an example to describe how to skip the confirmation dialog when an app of a specified type is launched.

1. Set the linkFeature attribute to declare the feature supported by the current app, so that the system can find the app that supports this feature among the apps installed on the device. In the login scenario, linkFeature is fixed to Login.
2. Set the scheme, host, port, and path/pathStartWith attributes to match the uri in Want, so as to distinguish different functions. Set linkFeature to Login.
  ```
  "uris": [
    {
      "scheme": "https",
      "host": "developer.huawei.com",
      "path": "consumer",
      "linkFeature": "Login"
    }
  ]
  ```
3. Parse the parameters and perform the corresponding processing.
  ```
      UIAbility.onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void
  ```
  The parameter want.uri carries the uri corresponding to the linkFeature configured by the target party.
