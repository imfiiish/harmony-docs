---
title: "Instant Access Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/instant-access-process-0000001225604776
fileName: instant-access-process-0000001225604776
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Instant Access Guide"
updated: "2023-10-13 00:35:57"
---
# Instant Access Process

#### **1. Service Overview**

Instant Access can access HUAWEI Ability Gallery via app abilities, which are presented by icon. Links for redirecting to an APK, RPK, or HTML5 page are provided by you.

#### **2. Ability Composition**

App abilities consist of the following parts:

(1) Intent: user intent

(2) Redirection link to an APK, RPK, or HTML5 page

#### **3. Process Flowchart**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162807.80994315720552499226075102869566:50001231000000:2800:B5DE05AEE6F303025FA6333E4E0FA219848F2DC915C7BF890DE9B371706B268C.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162808.63116174698426815214042240967743:50001231000000:2800:3BAE5361E2700B8DDE7B35B5B02FE02AF87969A1CAE9C1598AB7D85A8876634E.png?needInitFileName=true?needInitFileName=true)

After an ability is submitted for release, HUAWEI Ability Gallery will review it. After the ability is approved, the ability touch point (Instant Access) will undergo internal acceptance testing. The ability will be officially released to the touch point after the acceptance.

#### **4. Process Description**

| Phase | Task | Description | Example | Guide |
| --- | --- | --- | --- | --- |
| Design | Design ability functions and experience. | Design the functions intended for users. **Note: For an app ability, take note of and strictly comply with the following requirements for redirection: (1) Users can directly access the ability. Hijacking or transition pages (such as the splash ad and home page) are not allowed during page jumping. (2) Users can tap the back button on the landing page of the ability to return directly to the ability icon. Multiple jumps are not permitted, and hijacking or transition pages are not allowed.** | Hotel booking ability. | [Service Introduction to HUAWEI Ability Gallery](https://developer.huawei.com/consumer/en/doc/distribution/service/hag-0000001225284852#section6330144213114) [Ability Function and Performance Guidelines](https://developer.huawei.com/consumer/en/doc/distribution/service/function-performance-0000001269764917#section6455032145817) |
| Design icons. | Design the icon style. | Design the icon style based on the specifications. | [Ability Release](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-release-0000001270004733#EN-US_TOPIC_0000001270004733__li3706553161210) |  |
| Develop | Develop a deep link. | To redirect to a native app or quick app, a deep link needs to be developed. To redirect to an HTML5 page, an HTML5 address is required. | Develop a deep link for redirecting to the booking page of a hotel. | [App Ability Deep Link Development](https://developer.huawei.com/consumer/en/doc/distribution/service/development-guide-0000001270004737#EN-US_TOPIC_0000001270004737__p8060118) |
| Configure | Create and configure an ability. | On the HUAWEI Developers console, create an ability and configure its information, intent, and fulfillment. | Create a hotel booking ability and configure it. | [App Ability Configuration Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/configuration-guide-0000001225444840#EN-US_TOPIC_0000001225444840__p8060118) |
| Test | Perform a simulation test. | Use the HUAWEI Ability test tool to test the interaction model and redirection function. | Use the tool to check whether the hotel booking ability can be triggered and redirect to the landing page properly. | [App Ability Test Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/test-guide-0000001225604780#EN-US_TOPIC_0000001225604780__p2486812143819) |
| Release | Submit the ability. | Submit the ability on the HUAWEI Developers console to release it. | Release the hotel booking ability. | [App Ability Release](https://developer.huawei.com/consumer/en/doc/distribution/service/release-guide-0000001270084925#EN-US_TOPIC_0000001270084925__p8060118) |
