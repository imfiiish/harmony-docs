---
title: "ContentType Use Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-intelligentfilling-appendix
fileName: scenario-fusion-intelligentfilling-appendix
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > SmartFill"
updated: "2026-12-02 11:49:19"
---
# ContentType Use Scenarios

HUAWEI ID nickname

| Name | Description |
| --- | --- |
| NICKNAME | Nickname, for example, **Vivian**. |

User Name

| Name | Description |
| --- | --- |
| PERSON_FULL_NAME | Full name, for example, **John Smith**. |
| PERSON_LAST_NAME | Last name, for example, **Smith**. |
| PERSON_FIRST_NAME | First name, for example, **John**. |

**Note:**

- PERSON_FULL_NAME and the combination of PERSON_LAST_NAME and PERSON_FIRST_NAME cannot be used in the same form at the same time, except the scenario of passport information filling.
- When collecting sensitive user data, you must clearly state the purpose and necessity of the request directly on the form page.

Contact method

| Name | Description |
| --- | --- |
| PHONE_NUMBER | Mobile number, for example, **188**. |
| EMAIL_ADDRESS | Email address, for example, **a****t@huawei.com**. |

Identity information

| Name | Description |
| --- | --- |
| ID_CARD_NUMBER | ID card number, for example, **3201***********123**. |

**Note:**

- ID_CARD_NUMBER currently supports suggestions and auto-filling only for ID card numbers. To support other certificates, you need to dynamically change the value of ContentType for input boxes based on your needs.
- When collecting sensitive user data, you must clearly state the purpose and necessity of the request directly on the form page.

Passport information

| Name | Description |
| --- | --- |
| COUNTRY_ADDRESS | Nationality, for example, **China**. |
| PASSPORT_NUMBER | Passport number, for example, **G*******1**. |
| VALIDITY | Expiration date, for example, **2025-1-1**. |
| ISSUE_AT | Place of issue, for example, **Guangdong**. |

**Note:**

When collecting sensitive user data, you must clearly state the purpose and necessity of the request directly on the form page.

License plate information

| Name | Description |
| --- | --- |
| LICENSE_PLATE | License plate number, for example, **A*****1**. |

Address information

| Name | Description |
| --- | --- |
| FULL_STREET_ADDRESS | Detailed address with street information, for example, **No. 98 Yulan Road, Yuhua Street**. |
| FORMAT_ADDRESS | Full address, for example, **No.98 Yulan Road, Yuhua Street, Yuhuatai District, Nanjing City, Jiangsu Province, China**. |
| DETAIL_INFO_WITHOUT_STREET | Detailed address without street information, for example, **No. 98 Yulan Road**. |
| ADDRESS_CITY_AND_STATE | Region, for example, **Longgang District, Shenzhen, People's Republic of China**. |

Invoice title information

| Name | Description |
| --- | --- |
| ORGANIZATION | Organization name, for example, **Shenzhen XX Co., Ltd**. |
| TAX_ID | Tax ID, for example, **2020***********000**. |
