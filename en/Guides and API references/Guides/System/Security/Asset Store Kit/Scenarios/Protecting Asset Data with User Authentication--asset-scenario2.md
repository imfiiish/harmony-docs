---
title: "Protecting Asset Data with User Authentication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-scenario2
fileName: asset-scenario2
lang: en
section: "Guides and API references > Guides > System > Security > Asset Store Kit > Scenarios"
updated: "2026-12-02 11:53:02"
---
# Protecting Asset Data with User Authentication

The asset data mentioned in this topic refers to sensitive data, including passwords, login tokens, and other critical data (such as credit card numbers).

#### When to Use

Asset Store Kit (ASSET) can be used in the scenario, in which users need to view their bank card numbers using a financial/banking application. To ensure security, you can store bank card numbers in an asset store and enforce a user identity authentication before the bank card number is accessed.

When a user wants to view the bank card number, the application requests an identity authentication (for example, the user needs to enter a lock screen password or pass certain biometric authentication). When the identity authentication is successful, the application obtains the bank card number from ASSET and presents it to the user, greatly improving the user's security experience.

#### Development Process

The following figure illustrates the development process.

UserIAM provides only ArkTS APIs. Therefore, only ArkTS APIs can be used.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/D_PLOiJnTASvaEbkZNRqWg/en-us_image_0000002828669615.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=91E13F537919E5CC2F87A9FA9532D11E5598BAD52600AB6023F219CE0D968252)

1. The service queries an asset and determines whether the asset exists in the asset store based on the query result.
  - For details about the development procedure, see Querying Assets. For details about the sample code, see Querying Attributes of an Asset.
2. If the asset does not exist:
  - Add an asset. For details, see Adding an Asset.
3. If the asset exists, the service can perform any of the following operations based on service requirements:
  - Remove the asset. For details, see Removing Assets.
  - Update the asset. For details, see Updating an Asset.
  - Query the plaintext of the asset. The query process involves preprocessing, user authentication, plaintext query, and postprocessing. For details, see Querying an Asset with User Authentication.
