---
title: "Preferred Language"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/i18n-preferred-language
fileName: i18n-preferred-language
lang: en
section: "Guides and API references > Guides > Application Framework > Localization Kit > Application Internationalization > Language and User Preferences"
updated: "2026-12-02 11:50:36"
---
# Preferred Language

#### Use Cases

Multi-language users usually set the system language to one language (for example, Chinese) and the language of a specific application to another language (for example, English). When application resources are loaded on the UI, it is expected that the resources be displayed in the language set for the application. To address this issue, you can set a preferred language in locale settings so that resources are loaded in the preferred language when the application is launched. Currently, only one preferred language can be set for an application.

#### How to Develop

For details about the API usage and description, see the API documentation of [getAppPreferredLanguage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-i18n#getapppreferredlanguage9). The sample code is as follows:

1. Import the required module.
  ```
  import { i18n } from '@kit.LocalizationKit';
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  ```
2. Usage scenarios.

- Obtain the preferred language of the app.
  ```
  let appPreferredLanguage = i18n.System.getAppPreferredLanguage(); // Obtain the app preferred language.
  ```
- Set the preferred language of the app. After the preferred language of the app is set to the target language, the app UI switches to the target language. This affects only the app itself, not the system language settings.
  ```
  try {
    i18n.System.setAppPreferredLanguage('zh-Hans'); // Set the preferred language of the application to zh-Hans.
  } catch (error) {
    let err: BusinessError = error as BusinessError;
    console.error(`call System.setAppPreferredLanguage failed, error code: ${err.code}, message: ${err.message}.`);
  }
  ```
- Clear the preferred language of the app. After the preferred language of the app is set to **default**, the app UI follows the system language. This feature takes effect after the app is restarted.
  ```
  try {
    i18n.System.setAppPreferredLanguage ('default'); // Clear the preferred language of the application.
  } catch (error) {
    let err: BusinessError = error as BusinessError;
    console.error(`call System.setAppPreferredLanguage failed, error code: ${err.code}, message: ${err.message}.`);
  }
  ```
