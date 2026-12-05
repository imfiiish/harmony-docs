---
title: "Fulfillment Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/fulfillment-development-0000001269884913
fileName: fulfillment-development-0000001269884913
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Content Ability Access Guide > Development Guide"
updated: "2023-10-13 00:35:57"
---
# Fulfillment Development

Ability fulfillment can be configured in web service mode.

#### **1. Requirements**

Abilities provided by developers must comply with the API specifications of HUAWEI Ability Gallery, including performance, security, privacy, and status code specifications. For details, please refer to[Ability Guidelines](https://developer.huawei.com/consumer/en/doc/distribution/service/content-0000001225764748#section54091314145516)[https://developer.huawei.com/consumer/en/doc/distribution/service/5060801](https://developer.huawei.com/consumer/en/doc/distribution/service/5060801).

#### **2. API Definition**

Generally, a fulfillment API definition consists of two structures: general structure and ability category structure. The general structure contains information such as the session and device. For details, please refer to [Fulfillment API](https://developer.huawei.com/consumer/en/doc/distribution/service/fulfillment-api-0000001225764764#section814016256120) . The ability category structure contains information such as the request slot and service data of an ability category. For details, please refer to [Ability Category Schema Definition](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-category-schema-0000001269764933#section18426142613510).

#### **3. Development Process**

HUAWEI Ability Gallery supports many ability categories, such as music, video, audio, news, sports, weather, food, travel, and encyclopedia. The development process varies according to the ability category.

(1) For ability categories with complicated service processes, such as express delivery and audio, HUAWEI Ability Gallery needs to interact with the developer's server multiple times to provide abilities for users.

(2) For ability categories using general data, HUAWEI Ability Gallery provides a set of standard schemas and general cards. For details, please refer to [Ability Development Under a General Category](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-development-0000001270004745#EN-US_TOPIC_0000001270004745__p8060118) .

(3) For ability categories using complicated data, such as weather, food, and taxis hailing, developers need to perform development based on the corresponding schemas. For details, please refer to [Ability Category Schema Definition](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-category-schema-0000001269764933#section18426142613510) .
