---
title: "App Ability Introduction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/app-ability-introduction-0000001225284860
fileName: app-ability-introduction-0000001225284860
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Instant Access Guide > App Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# App Ability Introduction

App abilities are presented by icon, and developers must provide deep links to the associated apps.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162808.57571119946117112153637369381177:50001231000000:2800:B515E92B1B6472E2E35C145C9673B12B05F466466619212C796985469F77EABB.png?needInitFileName=true?needInitFileName=true)

Before developing your ability, please contact our operations team to confirm the desired services of your ability.

Contact us in ways provided in [Consultation and Cooperation](https://developer.huawei.com/consumer/en/doc/distribution/service/contact-0000001225284908#EN-US_TOPIC_0000001225284908__p164049103428).

#### **1. Ability Composition**

App abilities consist of the following parts:

(1) Interaction model: user intent.

(2) Deep link: redirection link to an APK or RPK.

#### **2. Ability Presentation Mode**

App abilities are presented by icon, and deep links can be used to redirect users from the abilities to apps.

#### **3. Five Steps to Releasing an Ability**

Five Steps to Releasing an Ability

#### **3.1 Process Flowchart**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162808.55764957501546599502254599402429:50001231000000:2800:1BE9D1F4FE814C9E5A7EE37BCB0FD883ED3C5A5507803C5F86A1C6F3CF8349E4.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162808.02531198483630578175015385802498:50001231000000:2800:2E7A3416C134A176FF77DF3B1F85716ADDD7A9C23CBF882B40D356C407316358.png?needInitFileName=true?needInitFileName=true)

After an ability is submitted for release, HUAWEI AppGallery and HUAWEI Ability Gallery will review it. Then, the ability entries (such as HUAWEI Assistant and Global Search) will undergo internal acceptance testing. The ability will be officially released after the acceptance.

#### **3.2 Process Description**

| Phase | Task | Description | Example | Guide |
| --- | --- | --- | --- | --- |
| Design | Design ability functions and experience. | Design the functions intended for users. Note: For an ability presented by icon or card, please take note of and strictly comply with the following requirements for redirection: (1) Users can directly access the ability from the icon or card. Hijacking pages (including the splash ad and home page) are not allowed during page jumping. (2) Users can tap the back button on the landing page of the ability to return directly to the ability icon or card. Multiple jumps or hijacking pages are not permitted. | Hotel booking ability. Users can tap the pinned ability icon in HUAWEI Assistant or the hotel booking icon found in Global Search to go to the hotel booking page. Users can be redirected to at least one of a native app and quick app | [Service Introduction to HUAWEI Ability Gallery](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-0000001270084913#section15548162420108) [Ability Function and Performance Guidelines](https://developer.huawei.com/consumer/en/doc/distribution/service/function-performance-0000001269764917#section6455032145817) |
| Design an interaction model. | An app ability is triggered by user intent. | Design a hotel booking ability triggered by user intent (after users enter Hotel in Global Search, the ability icon is displayed). Users can also directly access the ability by tapping the hotel booking icon in HUAWEI Assistant. | [Interaction Model Design for App Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-design-0000001269764921#EN-US_TOPIC_0000001269764921__p8060118) |  |
| Design icons. | Design the icon style. | Design 72 x 72 and 160 x 160 icons for the hotel booking ability. | [Ability Release Guidelin...](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-release-0000001270004733#EN-US_TOPIC_0000001270004733__li3706553161210) |  |
| Develop | Develop a deep link. | Develop a deep link for redirecting to the landing page. | Develop a deep link for directly going to the hotel booking page. | [App Ability Deep Link Development](https://developer.huawei.com/consumer/en/doc/distribution/service/development-guide-0000001270004737#EN-US_TOPIC_0000001270004737__p8060118) |
| Configure | Create and configure an ability. | On the HUAWEI Developer console, create an ability and configure the interaction model, link, and ability information. | Refer to the operation guide. Create an app ability named "Hotel Booking" on the HUAWEI Developer console and configure related information. | [App Ability Configuration Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/configuration-guide-0000001225444840#EN-US_TOPIC_0000001225444840__p8060118) |
| Test | Perform a simulation test. | Use HUAWEI Ability Test Tool to test the interaction model and redirection function. | Refer to the operation guide. Use the tool to check that the hotel booking ability can be triggered and redirected properly, and produce a test report. | [App Ability Test](https://developer.huawei.com/consumer/en/doc/distribution/service/test-guide-0000001225604780#EN-US_TOPIC_0000001225604780__p2486812143819) |
| Release | Submit the ability. | Submit the ability on the HUAWEI Developer console to release it. | Refer to the operation guide. Release the "Hotel Booking" ability on the HUAWEI Developer console. | [App Ability Release](https://developer.huawei.com/consumer/en/doc/distribution/service/release-guide-0000001270084925#EN-US_TOPIC_0000001270084925__p8060118) |
