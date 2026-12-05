---
title: "AI Voice Access Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/access-process-0000001225764784
fileName: access-process-0000001225764784
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Voice Access Guide"
updated: "2023-10-13 00:35:57"
---
# AI Voice Access Process

#### **1. Service Overview**

AI Voice can access HUAWEI Ability Gallery via app abilities and content abilities, which are directly redirected to or presented by card or voice.

#### **2. Content Ability Access**

1. Content abilities consist of the following parts:

(1) Intent: such as user intent

(2) Fulfillment: ability fulfillment, which is configured in Web Service mode.

2. Process Flowchart

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162900.56283729971464627921445323654069:50001231000000:2800:EEEFBEEF2F1E1EC5C5B9C95BAC9B89A8D77D415EFC5C8400E18F7F3BBDD98702.png?needInitFileName=true?needInitFileName=true)

Note: After an ability is submitted for release, HUAWEI Ability Gallery will review it. After the ability is approved, the touch point (AI Voice) will undergo internal acceptance testing. The ability will be officially released to the touch point after the acceptance.

3. Process Description

| Phase | Task | Description | Example | Guide |
| --- | --- | --- | --- | --- |
| Design | Design ability functions and experience. | Design the functions intended for users. **Note: For an ability presented by card, take note of and strictly comply with the following requirements for redirection: (1) Users can directly access the ability from the card. Hijacking or transition pages (such as the splash ad and home page) are not allowed during page jumping. (2) Users can tap the back button on the landing page of the ability to return directly to the ability card. Multiple jumps are not permitted, and hijacking or transition pages are not allowed.** | Users scan plants using AI Lens. | [Service Introduction to HUAWEI Ability Gallery](https://developer.huawei.com/consumer/en/doc/distribution/service/hag-0000001225284852#section6330144213114) [Ability Function and Performance Guidelines](https://developer.huawei.com/consumer/en/doc/distribution/service/function-performance-0000001269764917#section6455032145817) |
| Develop | Develop APIs. | Select the response message template of APIs for a specific category, develop the response API, or adapt the response API by online code editing. **Note: You can either develop or adapt a response API. If the ability API is available, you can edit the code online on the HUAWEI Developers website to adapt the API. Alternatively, develop a response API based on the API response template provided by Huawei.** | Develop an ability that complies with the API specifications of HUAWEI Ability Gallery. | 1.[Fulfillment Development](https://developer.huawei.com/consumer/en/doc/distribution/service/fulfillment-development-0000001269884913#EN-US_TOPIC_0000001269884913__p8060118) 2.[Content Ability Development for a General Category](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-development-0000001270004745#EN-US_TOPIC_0000001270004745__p8060118) 4.[Ability Development Under a General Category](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-development-0000001270004745#EN-US_TOPIC_0000001270004745__p8060118) 5.Ability Development Under a Personalized Category 6.Ability Development Under the Express Category 7.Ability Development Under the Voice Category |
| Configure | Create and configure an ability. | On the HUAWEI Developers console, enter ability information, add intents, add fulfillment, and configure personal data permissions. | Create a voice ability and configure it. | [Content Ability Configuration Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/configuration-0000001225444848#EN-US_TOPIC_0000001225444848__p8060118) |
| Test | Perform API tests. | Test the APIs. | Test the API of the voice ability. | [Content Ability Test Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/test-0000001225604788#EN-US_TOPIC_0000001225604788__p8060118) |
| Release | Submit the ability. | Submit the ability on the HUAWEI Developers console to release it. | Release the voice ability. | [Content Ability Release](https://developer.huawei.com/consumer/en/doc/distribution/service/release-0000001270084933#EN-US_TOPIC_0000001270084933__p8060118) |

#### **3. App Ability Access**

App abilities consist of the following parts:

(1) Intent: user intent

(2) Redirection link to an APK, RPK, or HTML5 page

1. Process Flowchart

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162900.38454324939726299569174494203917:50001231000000:2800:6167E49AA75DA87EF08AC2A44B6CBFFC9AA14E893E23C995F9902E3A3BD17788.png?needInitFileName=true?needInitFileName=true)

Note: After an ability is submitted for release, HUAWEI Ability Gallery will review it. After the ability is approved, the ability touch point will undergo internal acceptance testing. The ability will be officially released to the touch point after the acceptance.

2. Process Description

| Phase | Task | Description | Example | Guide |
| --- | --- | --- | --- | --- |
| Design | Design ability functions and experience. | Design the functions intended for users. **Note: For an app ability, take note of and strictly comply with the following requirements for redirection: (1) Users can directly access the ability. Hijacking or transition pages (such as the splash ad and home page) are not allowed during page jumping. (2) Users can tap the back button on the landing page of the ability to return directly to the ability icon. Multiple jumps are not permitted, and hijacking or transition pages are not allowed.** | Hotel booking ability. | [Service Introduction to HUAWEI Ability Gallery](https://developer.huawei.com/consumer/en/doc/distribution/service/hag-0000001225284852#section6330144213114) [Ability Function and Performance Guidelines](https://developer.huawei.com/consumer/en/doc/distribution/service/function-performance-0000001269764917#section6455032145817) |
|  | Design icons. | Design the icon style. | Design the icon style based on the specifications. | [Ability Release](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-release-0000001270004733#EN-US_TOPIC_0000001270004733__li3706553161210) |
| Develop | Develop a deep link. | To redirect to a native app or quick app, a deep link needs to be developed. To redirect to an HTML5 page, an HTML5 address is required. | Develop a deep link for redirecting to the booking page of a hotel. | [App Ability Deep Link Development](https://developer.huawei.com/consumer/en/doc/distribution/service/development-guide-0000001270004737#EN-US_TOPIC_0000001270004737__p8060118) |
| Configure | Create and configure an ability. | On the HUAWEI Developers console, create an ability and configure its information, intent, and fulfillment. | Create a hotel booking ability and configure it. | [App Ability Configuration Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/configuration-guide-0000001225444840#EN-US_TOPIC_0000001225444840__p8060118) |
| Test | Perform a simulation test. | Use the HUAWEI Ability test tool to test the interaction model and redirection function. | Use the tool to check whether the hotel booking ability can be triggered and redirect to the landing page properly. | [App Ability Test Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/test-guide-0000001225604780#EN-US_TOPIC_0000001225604780__p2486812143819) |
| Release | Submit the ability. | Submit the ability on the HUAWEI Developers console to release it. | Release the hotel booking ability. | [App Ability Release](https://developer.huawei.com/consumer/en/doc/distribution/service/release-guide-0000001270084925#EN-US_TOPIC_0000001270084925__p8060118) |
