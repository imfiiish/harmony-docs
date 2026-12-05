---
title: "Interaction Model Design"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/interaction-model-design-0000001225604820
fileName: interaction-model-design-0000001225604820
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Voice Access Guide > App Ability Access Guide > Design Guide"
updated: "2023-10-13 00:35:57"
---
# Interaction Model Design

The interaction model of an app ability can only be a user intent. A user intent is a goal or a task that a user would like to achieve, such as taking a taxi or checking the weather forecast.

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

**√ Keyword**

An ability is triggered when a user's intent that is expressed through text keywords matches the ability's definition. For example, a user searches the encyclopedia by entering a word in HUAWEI Assistant.

**√ Picture**

An ability is triggered when a user's intent that is expressed through pictures taken by a camera matches the ability. For example, a user uses HiTouch to search for the name of a flower.

**√ QR code**

A user expresses an intent by scanning a QR code. If the expression matches with an intent associated with an ability, the ability is triggered.

#### **1.2 Design**

Select an appropriate trigger mode based on the interaction mode provided by an ability.

| Interaction Mode | Trigger Mode |
| --- | --- |
| A user uses an ability by entering a keyword. For example, the user enters today's weather as the keyword. | Keyword |
| A user uses an ability through pictures. For example, the user uses a picture of a car to identify the brand of the car. | Picture |
| A user uses an ability by scanning a QR code. For example, the user scans a QR code to unlock the corresponding shared bicycle. | QR code |
