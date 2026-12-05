---
title: "Interaction Model Design"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/interaction-model-0000001225604792
fileName: interaction-model-0000001225604792
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide > Design Guide"
updated: "2023-10-13 00:35:57"
---
# Interaction Model Design

The interaction model of a card ability is classified into the user intent,event trigger andresident event. A user intent is a goal or a task that a user would like to achieve, for example, taking a taxi or checking the weather forecast. An event trigger functions by triggering an ability based on time and location, to satisfy the user intent.Permanent intent cards are applicable to HUAWEI Assistant of Huawei phones. If you need a permanent intent card, just create it, with no need to push events.

#### **1. User Intent**

**User Intent**

#### **1.1 Concept**

A user intent is represented by one or more intents in the interaction model. The intent is the input of user request implementation, and the intent includes the following information:

- Intent name
  Intent identifier. An intent name under the same ability must be unique. Intent names are carried during ability fulfillment.
- Intent category
  Category to which an ability belongs.
- Ability trigger mode
  Mode in which a user interacts with an ability. The options are as follows:
  **Keyword**
  An ability is triggered when a user's intent, expressed through texts entered (keywords), matches the ability's definition. For example, a user searches for encyclopedia by entering the word on HiBoard. A user may search for an ability by specifying keywords in the search bar or by identifying keywords with HiTouch, which is triggered by pressing on the selected text with two fingers. Based on the keywords, Huawei finds out the applicable search card template and sends the complete keyword string to the card. During initiation, the card then passes the keywords to the developer's server, which will query and match content and return the found content back for rendering. The method for obtaining the user query statement from the card is **this.hag_searchParam**.
  **Voice**
  An ability is triggered when a user's intent, expressed by voice (keywords), matches the ability's definition. For example, a user checks the weather forecast through HiVoice.
  **Image**
  An ability is triggered when a user's intent, expressed through photos taken by camera, matches the ability. For example, a user uses HiTouch to search for the name of a flower. A user may search for an ability by scanning images or QR codes through AI Lens. During search, Huawei parses the images and QR codes, identifies user intents and search keywords, finds out the applicable ability and card template, and sends the image stream and keywords (optional) to the card. During initiation, the card then passes the image stream and keywords (optional) to the developer's server, which will query and match content and return the found content back for rendering. The method for obtaining the image stream during card initiation is **this.imgData**and that for obtaining the search keywords is **this.hag_searchParam**(optional).

#### **1.2 Design**

Select an appropriate trigger mode based on the interaction mode provided by an ability.

| Interaction Mode | Trigger Mode |
| --- | --- |
| A user can use an ability by entering a keyword, for example, today's weather. | Keyword |
| A user uses an ability by voice, for example, the user asks "What's the weather like today?" | Voice |
| A user uses an ability through images, for example, using an image of a car to identify the brand of the car. | Image |

#### **2. Event Trigger**

**Concept**

An ability is triggered when event conditions (such as time and location) that you have set are met. When an event occurs, HUAWEI Ability Gallery pushes the ability card to users to display event-related information. To add an event, select an event category (Custom eventorPreset event), set the event type, name, description, specify whether to push an event to a specified user, set the duration when the event card will stay visible on the screen, and finally set the display mode.

#### **2.1 Event Category**

Events fall into two categories: custom events and preset events, each of which contains three types.

**(1) Custom Event**

To add a custom event, you can set its name, trigger rules, and stay duration as needed. The event will then be pushed as configured. Custom events are classified into three types: User reminder, Service entry, and Content recommendation. You can configure one card that you have uploaded for each event to display event-related information. Up to 20 User reminder events are allowed; for Service entry and Content recommendation, the upper limit is 10.

**① User reminder event**

- Event description: A User reminder event is triggered when the ability status changes. It can be pushed to a specified user, for example, flight departure reminder; or pushed to all users, for example, typhoon reminder.
- Trigger logic: When a User reminder event will be displayed and how long it will stay can be customized.
- Card example:
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162827.61475365611805377367460911495487:50001231000000:2800:189BCA1FFF1F9DF3DD9BDC34E7CC00A43BA47C323CA7B02E55DA0147BD1EC8E7.png?needInitFileName=true?needInitFileName=true)

**② Service entry event**

- Event description: A Service entry event provides an entry for a service, for example, an entry for booking an airline ticket. The event can push individualized information to a specified user based on his/her preferences, or push general information to all users.
- Trigger logic: When a Service entry event will be displayed and how long it will stay can be customized.
- Card example:
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162827.76833481301936891898647131197014:50001231000000:2800:63533BE2A554A0E683410C221A16C3751C9444717CB027FF2B782E490938C786.png?needInitFileName=true?needInitFileName=true)

**③ Content recommendation event**

- Event description: A Content recommendation event recommends content to users, for example, a recommendation of cheap airline tickets. The event can push individualized information to a specified user based on his/her preferences, or push general information to all users.
- Trigger logic: When a Content recommendation event will be displayed and how long it will stay can be customized.
- Card example:
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162827.72572641377434254426040624706697:50001231000000:2800:9DDFD1453702D1301E9E1D6AB8B3C50F67DD2788A98052ADA1BA888AE855C983.png?needInitFileName=true?needInitFileName=true)

#### **2.2****Preset Event**

The name of a preset event has a fixed prefix, and its trigger rules and stay duration are also fixed. The event will be pushed as preset. Preset events are classified into three types: Account binding guide, Service setting, and Service introduction. At most one preset event can be configured for each type. You can configure one card that you have uploaded for each event to display event-related information. The stay duration has a fixed value of 336 hours.

**(1) Account binding card**

- Event description: When a user subscribes to a service but does not bind any account, an Account binding card event will be pushed from your server to instruct the user to bind an account.
- Trigger logic: The event is triggered when a user subscribes to a service but does not bind any account. The stay duration has a fixed value of 336 hours.
- Card example:
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162827.99089622790301000341838532781911:50001231000000:2800:75CDC9A7C9CFD8E9F87C1CE20049C44D720856DAB5C45D942321405885708D26.png?needInitFileName=true?needInitFileName=true)

**(2) Service setting card**

- Event description: For a service that is available only after user information is set, after a user subscribes the service and binds an account, a Service setting card event will be pushed from your server to instruct the user to set personal information. For example, the express delivery service requires users to provide phone numbers. This event is not required if a service can be used without user information set.
- Trigger logic: The event is triggered when a user has subscribed to a service but does not set personal information (account binding already performed if it is required). The stay duration has a fixed value of 336 hours.
- Card example:
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162827.81712160913501909592051242197235:50001231000000:2800:F2BCAEE6A5375C6AA3F3B8934CC0CE7D6F86D864F74920F27A1F3A351CA27855.png?needInitFileName=true?needInitFileName=true)

**(3) Service introduction card**

- Event description: After a user subscribes to a service, binds an account (if necessary), and sets personal information (if necessary), a Service introduction card event will be pushed from your server to introduce the service content to the user. The event can push individualized information to a specified user based on his/her preferences, or push general information to all users.
- Trigger logic: The event is triggered after a user subscribes to a service, binds an account (if necessary), and sets personal information (if necessary). The stay duration has a fixed value of 336 hours.
- Card example:
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162827.98837997613485189865855889233149:50001231000000:2800:02C4D31C5D61498156DD5ADBD6A1896EFEA16087C80C366A60AD5393475EA97D.png?needInitFileName=true?needInitFileName=true)

#### **2.3 Event Name**

The event name must be carried when your server pushes an event to HUAWEI Ability Gallery. The event name must be unique under the same app ID.

#### **2.4 Event Description**

This is an optional field, which indicates what an event is used for.

#### **2.5 Whether to Push an Event to a Specified User**

If you select Yes, the event will be pushed to a specified user with an account bound; if you select No, the event will be pushed to all users.

#### **2.6 Stay Duration**

This field indicates the duration in which an event card will stay visible on the screen, which is calculated from the event start time.

The event start time is carried in the event notification. If it is not carried in the notification, the stay duration is calculated immediately after the notification is received.

#### **2.7 Display Mode**

This field is mandatory, with a fixed value Custom card. Select a card that you have uploaded to display event-related information.

#### **3. Resident event**

resident event cards are applicable to HUAWEI Assistant of Huawei phones. If you need a permanent intent card, just create it, with no need to push events. The card will be always available in HUAWEI Assistant. It is able to redirect user to your app such as a hotel booking app, or recommend quality content to users, such as hot recipes.

- Event description: The card will be always available in HUAWEI Assistant, if your service has no other events.
- Trigger logic: After a user subscribes to a service, if there is no other event card, the card of the resident event-based ability will stay in HUAWEI Assistant and no event needs to be pushed.
- Card example:
  ![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162827.47615427467348179472573594302586:50001231000000:2800:F18D37AC6307221C28E53E111D54AFC08ED9C0AFF703EE336935533B249C909D.png?needInitFileName=true?needInitFileName=true)
