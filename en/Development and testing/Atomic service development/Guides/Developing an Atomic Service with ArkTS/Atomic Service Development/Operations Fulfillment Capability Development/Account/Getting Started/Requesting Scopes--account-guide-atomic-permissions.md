---
title: "Requesting Scopes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-permissions
fileName: account-guide-atomic-permissions
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Getting Started"
updated: "2026-11-19 02:50:25"
---
# Requesting Scopes

Create an atomic service and use DevEco Studio to create an atomic service project. For details, please refer to [Preparing for Atomic Service Development](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-dev-preparation).

If your atomic service needs the scope for obtaining the mobile number and that for obtaining the shipping address, request the scopes by following the instructions below. Otherwise, you can skip this topic.

#### Self-Check Before Request

Before submitting a scope request, review **Table 1** to understand what the scope supports and how it is intended to be used. Then, go through **Tables 2 and 3** to verify that your information such as the **device type and developer type** meet the request criteria. Requests that do not meet the criteria will be declined.

The scope for obtaining the mobile number and that for obtaining the shipping address are available only to enterprise developers.

**Table 1** Scope description

| Scope | Description | Supported Developer Type | Supported Device Type |
| --- | --- | --- | --- |
| Obtain a user's mobile number | Allows an atomic service to obtain either the **mobile number** bound to a user's HUAWEI ID or **an alternative mobile number** chosen by the user. | Enterprise developers | Phones, tablets, and PCs/2-in-1 devices |
| Obtain the shipping address | Allows an atomic service to obtain a user's **shipping address**, which can be used for receiving or shipping goods. | Enterprise developers | Phones, tablets, and PCs/2-in-1 devices |

**Table 2** Self-check before requesting the scope for obtaining a user's mobile number

| No. | Self-Check Item |
| --- | --- |
| 1 | You must be an enterprise developer. |
| 2 | Release the atomic service on AppGallery. If it is not released on AppGallery, specify the reason. |
| 3 | Check whether the atomic service has any recent violations. If yes, your scope request will be denied, or if the scope is already granted, it may be revoked. |
| 4 | If a user reports, or Huawei discovers, that you are using the scope improperly, Huawei reserves the right to revoke it. |

**Table 3** Self-check before requesting the scope for obtaining a user's shipping address

| No. | Self-Check Item |
| --- | --- |
| 1 | You must be an enterprise developer. |
| 2 | Release the atomic service on AppGallery. If it is not released on AppGallery, specify the reason. |
| 3 | Check whether the atomic service has any recent violations. If yes, your scope request will be denied, or if the scope is already granted, it may be revoked. |
| 4 | If a user reports, or Huawei discovers, that you are using the scope improperly, Huawei reserves the right to revoke it. |

#### Application Procedure

1. In AppGallery Connect, go to [Apps and atomic services](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/myApp), and select the atomic service for which you want to request a scope.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/DhjcfcYHSFyZBjWKYxHA-A/en-us_image_0000002816146925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6F7A892289D41735FAD1B987EF267FD80A2DEEFE5250DAA9BBB4D8B277BD64B)
2. In the navigation pane on the left, choose **Basic services > Project settings**, click **Manage open capabilities**, select a scope you want to request, and click **Request**.
  Currently, the **Request** button is available only to enterprise developers.
  The image is for reference only. Please refer to the actual UI.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/i0qGTVQOQdO295zCp6HJkQ/en-us_image_0000002787187400.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=774195A6ED35A79C87B466B006B1FE0E245120F9C1DBB780A15F482BBA69764F)
3. On the **New request** page, specify required information, including the request reason.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/oSD1vlNuTvO-WEAA-jiXug/en-us_image_0000002787027454.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=C35D9B680094DFDD3FD71357A1B23967F24C6F8C8E5B82B6D8F28FF7D242DF0E)
  Template for filling in the request reason:
  - **App introduction**: Specify the atomic service type. For example, "XXX is a [type] atomic service."
  - **Usage scenario**: Describe how a scope will be used. For example, "In [scenario], the atomic service requires access to [capability]." Refer to **Table 4** for scenario types. If your use case does not fall under the listed types, please describe it based on actual usage.
  - **Request purpose**: Explain the intended use of a scope. For example, "After using [feature], users perform [action] to receive [service]."
  **Table 4** Usage scenario types
  | **Scenario Type** | **Scenario Description** |
  | --- | --- |
  | Online ride-hailing | Available services include online taxi booking service and on-call cruising taxi service. |
  | Instant communications | Available services include online instant communications with text, image, audio, and video. |
  | Online community | Available services include topic discussions, information sharing, and follow interactions on blogs/forums and in communities. |
  | Online payment | Available services include online payment, withdrawal, and transfer. |
  | Online shopping | Available services include purchase of goods. |
  | Food delivery | Available services include food purchase and delivery. |
  | Mail and express | Available services include delivery services for letters, parcels, printed matter, and other items. |
  | Transportation ticketing | Available services include transportation–related ticketing and itinerary management, such as ticket purchase, rescheduling, refunds. |
  | Dating and matchmaking | Available services include online dating and matchmaking. |
  | Job search and recruitment | Available services include the exchange of job search and recruitment information. |
  | Online lending | Available services include personal loan services provided through online platforms for consumption, daily business operations, and other purposes. |
  | Real estate rental and sales | Available services include listing personal real estate information and renting or selling houses. |
  | Used car trading | Available services include the exchange of used car trading information. |
  | Online medical consultation and appointment booking | Available services include online medical consultations and appointment bookings. |
  | Travel services | Available services include the publication and booking of travel products. |
  | Hotel services | Available services include hotel reservations. |
  | Education and learning services | Available services include online tutoring, online classes, and other educational resources. |
  | Local life services | Available services include daily life services such as house cleaning/maintenance/decorating and second-hand goods trading. |
  | Vehicle services | Available services include shared bicycles, shared cars, car rentals, and other vehicle–related services. |
  | Investment and financial management | Available services include stocks, futures, funds, bonds, and other investment and financial services. |
  | Mobile banking | Available services include bank account management, information inquiry, transfer, and remittance through mobile devices such as smartphones. |
  | Email and cloud storage | Available services include email and cloud storage. |
  | Remote conferencing | Available services include audio or video conferencing via the Internet. |
  | Performance ticketing | Available services include ticket purchasing for performances. |
4. Once the request is submitted, you are automatically taken to the interaction center, where you will see a message stating the request is awaiting review.
  The review result will be sent to the [interaction center](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/interactive) through an internal message within three working days.
5. The scopes will take effect within 25 hours after being approved.
  **(Optional)** You can change the value of **versionCode** in **app.json5** of your project to validate the scope.
  **Figure 1** Before modification
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/F1R59I5dQm6j7gFHQyvdug/en-us_image_0000002816266849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=39E181728B55E68032E94B5B8255AE5FDE9761F6D2BA301DFBFB928E33DDB4FB)
  **Figure 2** After modification
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/cOKbjlczREmcZH5hfLvtIQ/en-us_image_0000002816146927.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=E24EA6E6A435A937BC5D21CA2F7F18CD39F60FB065D6CB2EBA5D9371B82CAD2D)
