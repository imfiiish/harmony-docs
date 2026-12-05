---
title: "Protecting Asset Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-scenario1
fileName: asset-scenario1
lang: en
section: "Guides and API references > Guides > System > Security > Asset Store Kit > Scenarios"
updated: "2026-12-02 11:52:54"
---
# Protecting Asset Data

The asset data mentioned in this topic refers to sensitive data, including passwords, login tokens, and other critical data (such as credit card numbers).

#### When to Use

Asset Store Kit (ASSET) is used in the logins of the users who select **Remember password** on the login page. The application/browser stores the user passwords in an asset store, which ensures the password security.

When a user opens the login page again, the application/browser obtains the user password from the asset store and automatically fills the password in the **Password** text box. The user only needs to tap the **Log In** button to complete the login.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/EfqcVP1FSde_wTDo-DKpQA/en-us_image_0000002800109792.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=46ABE97C9240870E4DB287577B997D518CCC7F00ADC55EA35434F04BCBA829A5)

#### Development Process

The following figure illustrates the development process for using Asset Store Kit to protect the passwords (hereinafter referred to as assets).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/hJOS6hcoRQaJeY3ZfP6BnQ/en-us_image_0000002828549687.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF5E218E1C57899474F3F73C27607BBA072480C217859D16A013BD88A179A46D)

1. The service queries an asset and determines whether the asset exists in the asset store based on the query result.
  - For details about the development procedure, see Querying Assets (ArkTS)/Querying Assets (C/C++). For details about the sample code, see Querying Attributes of an Asset (ArkTS)/Querying Attributes of an Asset (C/C++).
2. If the asset does not exist:
  - Add an asset. For details, see Adding an Asset (ArkTS)/Adding an Asset (C/C++).
3. If the asset exists, the service can perform any of the following operations based on service requirements:
  - Remove the asset. For details, see Removing Assets (ArkTS)/Removing Assets (C/C++).
  - Update the asset. For details, see Updating an Asset (ArkTS)/Updating an Asset (C/C++).
  - Query the plaintext of the asset. For details, see Querying Assets (ArkTS)/Querying Assets (C/C++). For details about the sample code, see Querying the Plaintext of an Asset (ArkTS)/Querying the Plaintext of an Asset (C/C++).
