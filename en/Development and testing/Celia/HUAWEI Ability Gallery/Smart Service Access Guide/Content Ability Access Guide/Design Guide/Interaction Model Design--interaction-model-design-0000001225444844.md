---
title: "Interaction Model Design"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/interaction-model-design-0000001225444844
fileName: interaction-model-design-0000001225444844
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Content Ability Access Guide > Design Guide"
updated: "2023-10-13 00:35:57"
---
# Interaction Model Design

The interaction model of a content ability can be a user intent or event trigger. A user intent is a goal or a task that a user would like to achieve, such as taking a taxi or checking the weather forecast. An event trigger functions by triggering an ability based on the time and location to satisfy the user intent.

#### **1. User Intent**

**User Intent**

#### **1.1 Concept**

A user intent is represented by one or more intents in the interaction model. The intent is the input of user request implementation, and the intent includes the following information:

- Intent name

Intent identifier. An intent name under the same ability must be unique. Intent names are carried during ability fulfillment.

- Intent category

Category which an ability belongs to.

- Ability trigger mode

Mode in which a user interacts with an ability. The options are as follows:

- Keyword

An ability is triggered when a user's intent that is expressed through text keywords matches the ability's definition. For example, a user searches the encyclopedia by entering a word in HUAWEI Assistant.

- Voice

An ability is triggered when a user's intent that is expressed through voice keywords matches the ability's definition. For example, a user uses HiVoice to check the weather forecast.

- Picture

An ability is triggered when a user's intent that is expressed through pictures taken by a camera matches the ability. For example, a user uses HiTouch to search for the name of a flower.

- Bar code

A user expresses an intent by scanning a bar code. If the expression matches with an intent associated with an ability, the ability is triggered.

#### **1.2 Design**

Select an appropriate trigger mode based on the interaction mode provided by an ability.

| Interaction Mode | Trigger Mode |
| --- | --- |
| A user uses an ability by entering a keyword. For example, the user enters today's weather as the keyword. | Keyword |
| A user uses an ability by voice. For example, the user asks "What's the weather like today?" | Voice |
| A user uses an ability through pictures. For example, the user uses a picture of a car to identify the brand of the car. | Picture |
| A user uses an ability by scanning a bar code. For example, the user scans a bar code to purchase the corresponding commodity. | Bar code |

#### **2. Event Trigger**

**Event Trigger**

#### **2.1 Concept**

An ability is triggered when event conditions (such as the time and location) set by the developer are met. When an event occurs, HUAWEI Ability Gallery pushes ability card information to users. An event contains the following information:

- Event name

Event identifier. The event name must be carried when the developer's server pushes an event message to HUAWEI Ability Gallery. The event name must be unique under the same app ID.

- Event description

Event usage.

- Event type

Events are classified into user events and common events.

Custom Event: custom event defined by the developer

Preset Event: preset event defined by HUAWEI Ability Gallery, now Service Guide Event is supported. Choose this if you need service guide function.

- 1.User event
  Events related to individuals must be sent by user.
- 2.Public event
  If the event is a public event and is not for specific individuals. Only one global event needs to be sent for an event that is not related to individuals.
- 3.End time
  End time of an event notification. The system notifies the user of the event ending M minutes (hours) before or after.

#### **2.2 Design**

The key information about an event contains:

(1) **Event type**: If an event is oriented to the public instead of specific users, such as a special weather warning, select **Common event**. If an event is related to specific events, such as a train ticket reminder, select **User event**.

(2) **End time**: The end time for presenting an event card is the event occurrence time plus the specified offset. If you would like the card to stop presenting after an event occurs, select delay. Otherwise, select advance.

If your ability will be triggered by events and requires user interactions, account authorization is required. For details, please refer to [Account binding](https://developer.huawei.com/consumer/en/doc/distribution/service/account-binding-0000001225284868#section138383143112).
