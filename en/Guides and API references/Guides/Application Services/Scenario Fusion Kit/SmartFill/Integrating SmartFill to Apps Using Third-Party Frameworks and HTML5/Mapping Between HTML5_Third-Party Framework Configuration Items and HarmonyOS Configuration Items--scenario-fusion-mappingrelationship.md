---
title: "Mapping Between HTML5/Third-Party Framework Configuration Items and HarmonyOS Configuration Items"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-mappingrelationship
fileName: scenario-fusion-mappingrelationship
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > SmartFill > Integrating SmartFill to Apps Using Third-Party Frameworks and HTML5"
updated: "2026-12-02 11:49:37"
---
# Mapping Between HTML5/Third-Party Framework Configuration Items and HarmonyOS Configuration Items

#### Mapping Between HTML5 autocomplete and HarmonyOS ContentType

| Input Scenario | [HTML5] autocomplete | [ArkUI] ContentType | Description |
| --- | --- | --- | --- |
| Nickname | nickname | NICKNAME | Nickname, for example, **Vivian**. |
| Name | name | PERSON_FULL_NAME | Full name, for example, **John Smith**. |
| Last name | family-name | PERSON_LAST_NAME | Last name, for example, **Smith**. |
| First name | given-name | PERSON_FIRST_NAME | First name, for example, **John**. |
| Mobile number | tel-national | PHONE_NUMBER | Mobile number, for example, **188**. |
| Email address | email | EMAIL_ADDRESS | Email address, for example, **a****t@huawei.com**. |
| ID card number | id-card-number | ID_CARD_NUMBER | ID card number, for example, **3201***********123**. |
| Address | street-address | FULL_STREET_ADDRESS | Detailed address with street information, for example, **No. 98 Yulan Road, Yuhua Street**. |
| Nationality | country | COUNTRY_ADDRESS | Nationality, for example, **China**. |
| Passport number | passport-number | PASSPORT_NUMBER | Passport number, for example, **G*******1**. |
| Expiration date | validity | VALIDITY | Expiration date, for example, **2025-1-1**. |
| Place of issue | issue-at | ISSUE_AT | Place of issue, for example, **Guangdong**. |
| License plate number | license-plate | LICENSE_PLATE | License plate number, for example, **A*****1**. |
| Name | organization | ORGANIZATION | Organization name, for example, **Shenzhen XX Co., Ltd**. |
| Tax ID | tax-id | TAX_ID | Tax ID, for example, **2020***********000**. |

**Note:**

For **autocomplete**, **name** and the combination of **family-name** and **given-name** cannot be used in the same form at the same time, except the scenario of passport information filling.

#### Mapping Between React Native textContentType and HarmonyOS ContentType

| Input Scenario | [React Native] textContentType | [ArkUI] ContentType | Description |
| --- | --- | --- | --- |
| Nickname | nickname | NICKNAME | Nickname, for example, **Vivian**. |
| Name | name | PERSON_FULL_NAME | Full name, for example, **John Smith**. |
| Last name | familyName | PERSON_LAST_NAME | Last name, for example, **Smith**. |
| First name | givenName | PERSON_FIRST_NAME | First name, for example, **John**. |
| Mobile number | telephoneNumber | PHONE_NUMBER | Mobile number, for example, **188**. |
| Email address | emailAddress | EMAIL_ADDRESS | Email address, for example, **a****t@huawei.com**. |
| ID card number | idCardNumber | ID_CARD_NUMBER | ID card number, for example, **3201***********123**. |
| Full address | formatAddress | FORMAT_ADDRESS | Full address, for example, **No.98 Yulan Road, Yuhua Street, Yuhuatai District, Nanjing City, Jiangsu Province, China**. |
| Detailed address with street information | fullStreetAddress | FULL_STREET_ADDRESS | Detailed address with street information, for example, **No. 98 Yulan Road, Yuhua Street**. |
| Detailed address | detailInfoWithoutStreet | DETAIL_INFO_WITHOUT_STREET | Detailed address without street information, for example, **No. 98 Yulan Road**. |
| Nationality | countryName | COUNTRY_ADDRESS | Nationality, for example, **China**. |
| Passport number | passportNumber | PASSPORT_NUMBER | Passport number, for example, **G*******1**. |
| Expiration date | validity | VALIDITY | Expiration date, for example, **2025-1-1**. |
| Place of issue | issueAt | ISSUE_AT | Place of issue, for example, **Guangdong**. |
| License plate number | licensePlate | LICENSE_PLATE | License plate number, for example, **A*****1**. |
| Name | organization | ORGANIZATION | Organization name, for example, **Shenzhen XX Co., Ltd**. |
| Tax ID | taxId | TAX_ID | Tax ID, for example, **2020***********000**. |

**Note:**

For **textContentType**, **name** and the combination of **familyName** and **givenName** cannot be used in the same form at the same time, except the scenario of passport information filling.
