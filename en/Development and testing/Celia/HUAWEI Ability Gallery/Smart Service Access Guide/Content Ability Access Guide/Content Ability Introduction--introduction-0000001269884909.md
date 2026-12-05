---
title: "Content Ability Introduction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/introduction-0000001269884909
fileName: introduction-0000001269884909
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Content Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Content Ability Introduction

HUAWEI Ability Gallery obtains data from developers' servers through APIs and provides content abilities for Huawei products. Huawei products then present the abilities as defined.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162814.88038459181808317865535707542692:50001231000000:2800:D0FC85857D906FF7AD6F3F369C84B645AFE8A6BF0B9B28603E6EF96927DBD731.png?needInitFileName=true?needInitFileName=true)

Before developing your ability, please contact our operations team to confirm the desired services of your ability.

Contact us in ways provided in [Consultation and Cooperation](https://developer.huawei.com/consumer/en/doc/distribution/service/contact-0000001225284908#EN-US_TOPIC_0000001225284908__p164049103428).

#### **1. Ability Composition**

Content abilities consist of the following parts:

(1) Interaction model: includes user intent and event trigger.

(2) Fulfillment: ability fulfillment, which can be configured in web service mode.

#### **2. Ability Presentation Mode**

Content abilities can be presented by card or voice.

This document describes how to create a content ability.

#### **3. Five Steps to Releas an Ability**

**Five Steps to Releas an Ability**

#### **3.1 Process Flowchart**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162814.21284117684096168412589533943174:50001231000000:2800:42485409B7285182A5DC9D028E0542BC4CD52C3CEDB740B61B67E7EB1D134C73.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162814.59233912222411941476594028532700:50001231000000:2800:AB16D78374069743E6CBF33858674FB2BCE64760A98C4BAB9DB5FD4677BE758E.png?needInitFileName=true?needInitFileName=true)

After an ability is submitted for release, HUAWEI AppGallery and HUAWEI Ability Gallery will review it. Then, the touch points (such as AI Voice and AI Search) will undergo internal acceptance testing. The ability will be officially released after the acceptance.

#### **3.2 Process Description**

| Phase | Task | Description | Example | Guide |
| --- | --- | --- | --- | --- |
| Design | Design ability functions and experience. | Design the functions intended for users. **Note: An ability represented by voice should not contain any irrelevant content, such as ads.** | Music listening ability. Users can search for a song name to trigger the ability and play the song. | [Service Introduction to HUAWEI Ability Gallery](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-0000001270084913#section15548162420108) [Ability Function and Performance Guidelines](https://developer.huawei.com/consumer/en/doc/distribution/service/function-performance-0000001269764917#section6455032145817) |
| Design an interaction model. | Specify the ability triggering mode (by user intent or not). | Set the triggering mode to user intent. Users can express the intent of listening to a song by searching for the song name in AI Search or speaking it in AI Voice to trigger the ability. | [Interaction Model Design for Content Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-design-0000001225444844#EN-US_TOPIC_0000001225444844__p8060118) |  |
| Design account binding. | Specify whether account binding is required and select a binding scenario. | Design accounting binding in the "developer authorizes Huawei" scenario. After binding accounts,Huawei device users can access the paid song library on the developer's server. | Account Binding Design for Content Ability |  |
| Design content data synchronization. | Specify whether content data synchronization is required and which data needs to be synchronized. | To improve the hit rate of song query, the song library is synchronized to HUAWEI Ability Gallery every day. | [Content Data Synchronization](https://developer.huawei.com/consumer/en/doc/distribution/service/content-data-synchronization-0000001269764929#EN-US_TOPIC_0000001269764929__p8060118) |  |
| Develop | Develop the fulfillment API. | Select the API response message template for a specific category, develop the response API, or adapt the response API by online code editing. **Note:You can choose to either develop or adapt the response API. If the ability API is available, you can edit the code online on the HUAWEI Developers website to adapt the API. Alternatively, develop a response API based on the API response template provided by Huawei.** | Choose to edit code online for adaptation. Currently, there are APIs that provide music services. To match Huawei API specifications, use the Huawei online code hosting platform to perform API adaptation based on the response message template provided by Huawei and develop an ability that complies with the API specifications of HUAWEI Ability Gallery. | [Fulfillment Development](https://developer.huawei.com/consumer/en/doc/distribution/service/fulfillment-development-0000001269884913#EN-US_TOPIC_0000001269884913__p8060118) [Ability Development Under a General Category](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-development-0000001270004745#EN-US_TOPIC_0000001270004745__p8060118) |
| Develop account binding APIs. | Develop the API for user authorization and the APIs for obtaining and refreshing **AccessToken** and **RefreshToken**. | Refer to the operation guide. Develop the three account binding APIs in the "developer authorizes Huawei" scenario, and allocate **AccessToken** and **RefreshToken** to Huawei device users. | [Account Binding for Content Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/account-binding-0000001225284868#section138383143112) |  |
| Develop the API for content data synchronization. | Develop the API for content data synchronization. | Refer to the operation guide. Develop the synchronization API to synchronize the supported song library to HUAWEI Ability Gallery once a day. | [Content Data Synchronization](https://developer.huawei.com/consumer/en/doc/distribution/service/content-data-synchronization-0000001269764929#EN-US_TOPIC_0000001269764929__p8060118) |  |
| Configure | Create and configure an ability. | Create an ability in the HUAWEI Developers console and configure the interaction model,fulfillment,personal data permission, account authorization, output capability, and ability information. | Refer to the operation guide. Create a content ability named "Listen to Music" on the HUAWEI Developers console, and configure related information. | [Content Ability Configuration Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/configuration-0000001225444848#EN-US_TOPIC_0000001225444848__p8060118) |
| Test | Perform an API test. | Test the fulfillment API. | Refer to the operation guide. Test the API functions of the music listening ability online on the Huawei Developers website,and produce a test report. | [Content Ability Test Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/test-0000001225604788#EN-US_TOPIC_0000001225604788__p8060118) |
| Perform a simulation test. | Use HUAWEI Ability Test Tool to test the account binding function and the interaction model. | Refer to the operation guide. Use the tool to test the music listening ability,and produce a test report. | [Content Ability Test Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/test-0000001225604788#EN-US_TOPIC_0000001225604788__p8060118) |  |
| Release | Submit the ability. | Submit the ability on the HUAWEI Developers console to release it. | Refer to the operation guide. Release the "Listen to Music" ability on the HUAWEI Developers console. | [Content Ability Release Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/release-0000001270084933#EN-US_TOPIC_0000001270084933__p8060118) |
