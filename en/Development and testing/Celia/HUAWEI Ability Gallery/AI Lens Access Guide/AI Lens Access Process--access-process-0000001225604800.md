---
title: "AI Lens Access Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/access-process-0000001225604800
fileName: access-process-0000001225604800
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Lens Access Guide"
updated: "2023-10-13 00:35:57"
---
# AI Lens Access Process

#### **1. Service Overview**

AI Lens can access HUAWEI Ability Gallery via content abilities, which are presented by card.

#### **2. Ability Composition**

Content abilities consist of the following parts:

(1) Intent: such as user intent

(2) Fulfillment: ability fulfillment, which is configured in Web Service mode.

#### **3. Process Flowchart**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162847.47133731994505108142517740086163:50001231000000:2800:51D1AB02E8E52F29C0AD396E35D282158414B4A701BDAB9D98B8AA989C2DFC62.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162847.25711083226983043060791914527360:50001231000000:2800:14473818770EA5C2DE8F701F75EA7CF94E31EF555042DA590799601E393AB26C.png?needInitFileName=true?needInitFileName=true)

After an ability is submitted for release, HUAWEI Ability Gallery will review it. After the ability is approved, the touch point (AI Lens) will undergo internal acceptance testing. The ability will be officially released to the touch point after the acceptance.

#### **4. Process Description**

| Phase | Task | Description | Example | Guide |
| --- | --- | --- | --- | --- |
| Design | Design ability functions and experience. | Design the functions intended for users. Note: For an ability presented by card, take note of and strictly comply with the following requirements for redirection: (1) Users can directly access the ability from the card. Hijacking or transition pages (such as the splash ad and home page) are not allowed during page jumping. (2) Users can tap the back button on the landing page of the ability to return directly to the ability card. Multiple jumps are not permitted, and hijacking or transition pages are not allowed. | Users scan plants using AI Lens. | [Service Introduction to HUAWEI Ability Gallery](https://developer.huawei.com/consumer/en/doc/distribution/service/hag-0000001225284852#section6330144213114) [Ability Function and Performance Guidelines](https://developer.huawei.com/consumer/en/doc/distribution/service/function-performance-0000001269764917#section6455032145817) |
| Develop | Develop APIs. | Select the response message template of APIs for a specific category, develop the response API, or adapt the response API by online code editing. Note: You can either develop or adapt a response API. If the ability API is available, you can edit the code online on the HUAWEI Developers website to adapt the API. Alternatively, develop a response API based on the API response template provided by Huawei. | Develop an ability that complies with the API specifications of HUAWEI Ability Gallery based on HUAWEI Photo Recognition by editing code online and referring to the response message template provided by Huawei. | 1. [Fulfillment Development](https://developer.huawei.com/consumer/en/doc/distribution/service/fulfillment-development-0000001269884913#EN-US_TOPIC_0000001269884913__p8060118) 2. [Content Ability Development for a General Category](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-development-0000001270004745#EN-US_TOPIC_0000001270004745__p8060118) 4. [Ability Development Under a General Category](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-development-0000001270004745#EN-US_TOPIC_0000001270004745__p8060118) 5. Ability Development Under a Personalized Category 6. Ability Development Under the Express Category 7. Ability Development Under the Voice Category |
| Configure | Create and configure an ability. | On the HUAWEI Developers console, enter ability information, add intents, add fulfillment, and configure personal data permissions. | Create a photo recognition ability and configure it. | [Content Ability Configuration Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/configuration-0000001225444848#EN-US_TOPIC_0000001225444848__p8060118) |
| Test | Perform API tests. | Test the APIs. | Test the API of the image recognition ability. | [Content Ability Test Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/test-0000001225604788#EN-US_TOPIC_0000001225604788__p8060118) |
| Release | Submit the ability. | Submit the ability on the HUAWEI Developers console to release it. | Release the image recognition ability. | [Content Ability Release](https://developer.huawei.com/consumer/en/doc/distribution/service/release-0000001270084933#EN-US_TOPIC_0000001270084933__p8060118) |
