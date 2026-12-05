---
title: "Language and Locale Name Localization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/i18n-language-region-display
fileName: i18n-language-region-display
lang: en
section: "Guides and API references > Guides > Application Framework > Localization Kit > Application Internationalization > Name Localization"
updated: "2026-12-02 11:50:36"
---
# Language and Locale Name Localization

#### Function Description

Language and locale name localization means to localize language and locale names on the UI based on local language habits. For example, Simplified Chinese and English are used in an English environment while 简体中文 and 英文 are used in a Chinese environment.

#### How to Develop

For details about the APIs, see [getDisplayCountry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-i18n#getdisplaycountry9) and [getDisplayLanguage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-i18n#getdisplaylanguage9).

1. Import the required module.
  ```
  import { i18n } from '@kit.LocalizationKit';
  ```
2. Usage scenarios:

- Localize language names. Supports obtaining translations of language names in different languages. The following uses obtaining the Chinese translation of the German language name as an example:
  ```
  let displayLanguage = i18n.System.getDisplayLanguage('de', 'zh-Hans-CN'); // displayLanguage = 'German'
  // language: two-letter language code, for example, zh, de, or fr.
  // locale: locale ID, for example, en-GB, en-US, or zh-Hans-CN.
  // sentenceCase: whether the first letter of the language name needs to be capitalized. The default value is true.
  ```
- Localize country/region names. Supports obtaining translations of country/region names in different languages. The following uses obtaining the English translation of the country name Saudi Arabia as an example:
  ```
  let displayCountry = i18n.System.getDisplayCountry('SA', 'en-GB'); // displayCountry = 'Saudi Arabia'
  // country: two-letter country/region code, for example, CN, DE, or SA.
  // locale: locale ID, for example, en-GB, en-US, or zh-Hans-CN.
  // sentenceCase: whether the first letter of the country/region name needs to be capitalized. The default value is true.
  ```
