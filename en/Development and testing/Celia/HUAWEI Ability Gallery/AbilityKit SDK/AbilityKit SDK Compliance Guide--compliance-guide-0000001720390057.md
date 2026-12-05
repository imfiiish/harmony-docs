---
title: "AbilityKit SDK Compliance Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/compliance-guide-0000001720390057
fileName: compliance-guide-0000001720390057
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AbilityKit SDK"
updated: "2023-11-09 07:48:47"
---
# AbilityKit SDK Compliance Guide

Since the *Personal Information Protection Law of the People's Republic of China* was released on November 1, 2021, supervisory authorities, industry participants, and consumers have become increasingly concerned about user privacy protection. Moreover, supervisory authorities have formulated standards and regulations to effectively govern illegal collection and use of personal information by apps.

As a developer providing services for end users, you acknowledge and agree that you will comply with applicable laws, regulations, and standards, including but not limited to the *Personal Information Protection Law of the People's Republic of China*, *Cybersecurity Law of the People's Republic of China*, and *Data Security Law of the People's Republic of China*, to fulfill your obligation of personal information protection, and that you will process users' personal information in accordance with the principles of legality, legitimacy, necessity, and good faith.

This document helps you familiarize yourself with and compliantly use the AbilityKit SDK (hereinafter referred to as "AbilityKit" or this "SDK"). It is only applicable when your service region is the Chinese mainland.

#### **1. Basic Requirements**

Your product and service must respect user privacy and comply with applicable data protection laws and regulations. Do not engage in any activities that may disrupt, interfere with, damage, or trespass on any devices, servers, or networks.

#### **1.1 Privacy Policy Requirements**

You shall release a privacy policy in your own name in accordance with applicable laws, and obtain users' consent or other legal bases for the processing of their personal information. The privacy policy requirements include but are not limited to the following:

1. The privacy policy must be a separate document, and cannot be a part of the user agreement.
2. Before your app collects and processes users' personal information for the first time, you must remind, in a noticeable manner, users to read the privacy policy. You must make the privacy policy easy for users to view, for example, by consecutively tapping or dragging your app's main function screen no more than four times.
3. The privacy policy must contain language that is clear and readable, and avoid ambiguity.
4. The privacy policy content must include the purpose, method, and scope for your product and service to collect personal information, as well as the name and contact information of the personal information processor.
5. If your product and service need to share personal information with third parties or have integrated third-party SDKs, you need to disclose this to users in the privacy policy and obtain their authorization or consent.

#### **1.2 Personal Information Processing Requirements**

When processing users' personal information, your product and service must comply with requirements including but not limited to the following:

1. Personal information must be processed based on the purpose of use and following the data minimization principle.
2. The scope and purpose of collected and processed personal information must be consistent with those specified in the privacy policy.
3. The personal information collection frequency must be consistent with that specified in the privacy policy. Collecting personal information more frequently than specified is prohibited.
4. There must be a clear mechanism for deleting expired personal information, and the personal information retention period must be consistent with that specified in the privacy policy. Personal information shall be deleted or anonymized upon expiration.
5. If personal information of a minor under the age of 14 needs to be processed, you shall obtain consent from the minor's parents or legal guardians.
6. If personal information needs to be processed for personalized recommendation or big data analysis, you shall notify end users and obtain their consent in advance.
7. If sensitive personal information needs to be processed, you shall obtain separate consent from end users.
8. If personal information needs to be transferred across borders, you shall perform a security assessment and comply with all regulations and requirements issued by relevant supervisory authorities. In addition, you shall obtain separate consent from end users.
9. Users can conveniently exercise their rights as personal information subjects, such as viewing, copying, modifying, and deleting personal information.

#### **2. Personal Information Processing**

If you are a developer, ensure that before accessing and using the services of this SDK, your app provides users with the following information about this SDK in its privacy policy: SDK name, SDK provider name, categories of personal information to be collected, purpose of use, and a link to the privacy policy. **You also need to inform users about network connection necessity in the privacy policy** and obtain users' consent or other legal bases. You can display the aforementioned information in either of the following forms:

- In text form
  **Third-party SDK**: AbilityKit SDK
  **Provider**: Huawei Software Technologies Co., Ltd.
  **Categories of personal****information to be collected:**device identifier, device information, device model, OS, app information, app usage information, and network information
  **Purpose of use:** We will recommend relevant services for you. To do so, we need to collect the aforementioned information to help us with our recommendations.
  **Privacy policy: [SDK Privacy Statement](https://developer.huawei.com/consumer/en/doc/doccenter-celia/privacy-statement-0000001720390349)**
- In table form
  | Third-Party SDK | Provider | Category of Personal Information to Be Collected | Purpose of Use | Privacy Policy |
  | --- | --- | --- | --- | --- |
  | AbilityKit SDK | Huawei Software Technologies Co. Ltd. | Device identifier, device information, device model, OS, app information, app usage information, and network information | We will recommend relevant services for you. To do so, we need to collect the aforementioned information to help us with our recommendations. | [SDK Privacy Statement](https://developer.huawei.com/consumer/en/doc/doccenter-celia/privacy-statement-0000001720390349) |

#### **3. Required Permissions**

This SDK requires minimum system permissions to provide services. You need to apply for relevant system permissions based on the SDK capabilities you use, and notify users and obtain their consent.

| Permission | Description | Purpose of Use |
| --- | --- | --- |
| android.permission.ACCESS_NETWORK_STATE | Permission to obtain the network status. | Used by the Analytics SDK to determine whether a device is connected to a network and to obtain the current network access status. |
| android.permission.INTERNET | Permission to access the internet. | For service distribution, personalized recommendation, and intent framework data donation. |

#### **4. Associated App Startup**

The Service Center app may automatically start when you use relevant services provided by this SDK on your device. If you are a developer, you shall state in the privacy policy that this SDK may automatically start Service Center and obtain users' consent or other legal bases. You can refer to the following content to make your statement about associated app startup:

The Service Center app may automatically start when you use relevant services provided by the AbilityKit SDK on your device, tasking the app's processes to provide **network connection** capabilities to ensure normal service running.

#### **5. Delayed Initialization**

This SDK may be initialized and collect personal information before the end user gives their consent to the app that has integrated this SDK. To prevent this from happening, this SDK provides the **initSync** API, which can be called to initialize this SDK only after the app has obtained end users' consent.

#### **6. Minimum Function Use**

This SDK allows you to enable or disable extended functions and processing of optional personal information as needed.

- How to enable or disable extended functions

(1) Developers are allowed to set the value of the **personalizedRecommentSwitch** parameter in the **getRecommendCardView** API to enable or disable the personalized recommendation function.

| Method | Description |
| --- | --- |
| void getRecommendCardView(Context context, String requestMsg, DispatchCommonCallBack dispatchCallBack) | Coupled with the awareness capability of the smart distribution service, recommends HarmonyOS service APIs to users more accurately. |

| Parameter | Type | Description |
| --- | --- | --- |
| requestMsg | String | Entry request in JSON format. |
| -version | String | API version. |
| -callerInfo | Object | Caller information. |
| --personalizedRecommentSwitch | String | Personalized switch status passed through the entry. **0** (default value): Disables the switch. **1**: Enables the switch. |
| … | … | … |

(2) Developers are allowed to set the value of the **pirvacyImproveSwitch** parameter in the **reportFeedbackInfo** API to enable or disable the function of intent framework data donation.

| Method | Description |
| --- | --- |
| void reportFeedbackInfo(Context context, String feedbackMsg) | Provides the capability API for user behavior data donation. |

| Parameter | Type | Description |
| --- | --- | --- |
| feedbackMsg | String | Entry request in JSON format. |
| -feedbackMsgVer | String | API version. |
| -callerInfo | Object | Caller information. |
| --pirvacyImproveSwitch | String | Experience improvement switch status passed through the entry. **0** (default value): Disables the switch. **1**: Enables the switch. |
| -fusionData | String | Convergent training data (such as user interest tags) passed through the entry. |
| … | … | … |

- How to enable or disable processing of optional personal information

Developers are allowed to set the value of the **fusionData** parameter in the **reportFeedbackInfo** API to enable or disable the collection of optional personal information.

#### **7. Rights Protection for Personal Information Subjects**

To ensure that users can easily access, copy, modify, or delete personal information, this SDK provides relevant APIs for your app to respond to the requests by users to access, copy, modify, or delete the personal information.

- How to delete users' data

You can call the **removeFeedbackData** API to delete end users' data.

#### **8. Version Updates**

To provide developers with the latest and secure services, we will update the SDK from time to time. We strongly recommend that developers integrate and use the latest version of this SDK, which can be downloaded [here](https://developer.huawei.com/consumer/en/doc/doccenter-celia/sdk-overview-0000001720349161).
