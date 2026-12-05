---
title: "Card Ability Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/overview-0000001270004749
fileName: overview-0000001270004749
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide"
updated: "2023-10-13 00:35:57"
---
# Card Ability Overview

Developers use quick app development technology to develop ability cards (including data processing and display logic), and abilities are displayed as cards.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162826.47680537060474821039808271781183:50001231000000:2800:DC50A028B85D3CC8D31B29EBA64E9723A5C5AA136595C28D039ECC09C5A17346.png?needInitFileName=true?needInitFileName=true)

Before developing your ability, please contact our operations team to confirm the desired services of your ability.

Contact us in ways provided in [Consultation and Cooperation](https://developer.huawei.com/consumer/en/doc/distribution/service/contact-0000001225284908#EN-US_TOPIC_0000001225284908__p164049103428).

#### **1. Ability Composition**

Card abilities consist of the following types:

(1) Interaction model: includes user intent and event trigger.

(2) Card: ability presentation mode and entry for interacting with the developer server.

#### **2. Ability Presentation Mode**

Information can be displayed in card mode.

#### **3. Five Steps to Release an Ability**

**Five Steps to Release an Ability**

#### **3.1 Process Flowchart**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162826.94312726492609602713276207550254:50001231000000:2800:16BFB8199777B5DC8A4D699A63FC8E4247E7751DDD555A576FDD0D256058E96E.png?needInitFileName=true?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162826.74766422726431977637404418147013:50001231000000:2800:F9D5D051B569E035DF1BA33E640E1E9270D6EF6A8F7CAFC9F202844AB1443C03.png?needInitFileName=true?needInitFileName=true)

After an ability is submitted for release, HUAWEI AppGallery and HUAWEI Ability Gallery will review it. Then, the touch points (such as HUAWEI Assistant∙TODAY and AI Search) will undergo internal acceptance testing. The ability will be officially released after the acceptance.

#### **3.2 Process Description**

| Phase | Task | Description | Example | Guide |
| --- | --- | --- | --- | --- |
| Design | Design ability functions and experience. | Design the functions intended for users. | Hotel booking ability. Users can view the ability card on HUAWEI Assistant∙TODAY, tap the card to access the page for hotel booking, after which they will receive reminders on the card during check-in and check-out. Users can tap the card to access the details page. Users can be redirected to at least one of a native app, quick app, and HTML5 page. | [Service Introduction to HUAWEI Ability Gallery](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-0000001270084913#section15548162420108) [Ability Function and Performance Guidelines](https://developer.huawei.com/consumer/en/doc/distribution/service/function-performance-0000001269764917#section6455032145817) |
| Design the number of cards, content of each card, and redirection logic(redirect to a native app, quick app, or HTML5 page). Determine the version of the quick app engine to be used. **Note: 1.For an ability presented by icon or card, please take note of and strictly comply with the following requirements for redirection: (1)Users can directly access the ability from the icon or card. Hijacking pages (including the splash ad and home page) are not allowed during page jumping. (2)Users can tap the back button on the landing page of the ability to return directly to the ability icon or card.Multiple jumps or hijacking pages are not permitted.** **2. If a later version of the quick app engine is selected to support more functions, some devices of earlier versions cannot be used.** | There are five status cards for the hotel booking ability: guide, booking,check-in,check-out, and comment. The guide card directs users to bind their accounts when they have subscribed to the ability but have not bound accounts. After an account is bound, the guide card disappears and the booking card appears. Hotel information is not displayed on the booking card. The hotel information and order date together with a hotel photo are displayed on the check-in, check-out, and comment cards. Tap the booking card to go to the booking page of the native app. Tap the check-in or check-out card to go to the details page. Tap the comment card to go to the comment page. |  |  |  |
| Design an interaction model. | Specify the ability triggering mode (by event intent or user intent). | Design two triggering modes. The hotel booking ability is triggered by user intent (after a user says "I want to book a hotel" in AI Voice, the hotel booking card is displayed). After the user books a hotel room, the check-in and check-out cards will be triggered by events. For example, the check-in card is displayed 24 hours before the check-in date. | [Interaction Model Design for Card Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-0000001225604792#EN-US_TOPIC_0000001225604792__p8060118) |  |
| Design account binding. | Specify whether account binding is required and select a binding scenario. | Design account binding in the "Huawei authorizes developer" scenario.After a user binds an account, event information such as check-in and check-out will be pushed to the user. | [Account Binding for Card Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/account-binding-0000001269764937#section4786121921414) |  |
| Design card UX. | Design the card style and reach consensus with Huawei. | Design the card style based on the card template and specifications provided by Huawei. | [UX Guide for Card Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/ux-0000001270084937#EN-US_TOPIC_0000001270084937__p8060118) |  |
| Develop | Develop a card. | Use Huawei IDE to develop a card based on the design. **Note:Cards must meet the UX design specifications. You are advised to use the component dragging function provided by Huawei IDE to develop a card.** | Use Huawei IDE and refer to the sample code to develop the guide,booking,check-in,check-out, and comment cards, and pack the five cards into an RPK package. | [Frame of Card](https://developer.huawei.com/consumer/en/doc/distribution/service/card-introduction-0000001225444856#section5554144883316) [Card Development Process](https://developer.huawei.com/consumer/en/doc/distribution/service/card-development-0000001270004753#section17506341169) [Grid-based HUAWEI Ability Gallery Card Development Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/grid-based-card-development-0000001225764772#section11120913122714) [Card Jump Development Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/card-jump-0000001225604796#EN-US_TOPIC_0000001225604796__p8060118) [Ability Guide Card Development Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/card-development-guide-0000001270084941#section1072050111019) |
| Develop account binding APIs. | Develop the APIs for synchronizing account authorization and unauthorization information, obtaining app-level **AccessToken**, and notifying user account binding and unbinding. | Refer to the operation guide. Develop the five account binding APIs in the"Huawei authorizes developer" scenario, and record the binding relationship between users' Huawei accounts and their hotel service accounts on the server. | [Account Binding for Card Ability](https://developer.huawei.com/consumer/en/doc/distribution/service/account-binding-0000001269764937#section4786121921414) |  |
| Develop an event push API. | Develop an event push API to send users' ability feeds to HUAWEI Ability Gallery as events. | Refer to the operation guide. Develop an event push API to send different event information to HUAWEI Ability Gallery after hotel booking, before check-in, before check-out, and after check-out. | [Event Push](https://developer.huawei.com/consumer/en/doc/distribution/service/event-push-0000001269884921#section783572111324) |  |
| Configure | Create and configure an ability. | On the HUAWEI Developers console, create an ability and configure the interaction model, ability redirection information, account authorization, and ability information. | Refer to the operation guide. Create a card ability named "Hotel Booking"on the HUAWEI Developers console and configure related information. | [Card Ability Configuration Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/configuration-guide-0000001269764941#EN-US_TOPIC_0000001269764941__p8060118) |
| Test | Perform a simulation test. | Use HUAWEI Ability Test Tool to test the card UI and functionality,account binding, and event push. | Refer to the operation guide. Use the tool to test the hotel booking card and hotel information push function, and produce a test report. | [Card Ability Test](https://developer.huawei.com/consumer/en/doc/distribution/service/test-guide-0000001269884929#EN-US_TOPIC_0000001269884929__p2286167457) |
| Release | Submit the ability. | Submit the ability on the HUAWEI Developers console to release it. | Refer to the operation guide. Release the "Hotel Booking"ability on the HUAWEI Developers console. | [Card Ability Release](https://developer.huawei.com/consumer/en/doc/distribution/service/release-guide-0000001270004757#EN-US_TOPIC_0000001270004757__p8060118) |
