---
title: "Function and Performance"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/function-performance-0000001269764917
fileName: function-performance-0000001269764917
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Ability Guidelines"
updated: "2023-10-13 00:35:57"
---
# Function and Performance

#### **1. Function**

1. The ability does not involve interception or illegal surveillance.
2. The ability does not provide function of modifying content such as the data and archives of other abilities.
3. For abilities presented by icon or card, please take note of and strictly comply with the following requirements for redirection:
  (1) Users can directly access the ability from the icon or card. Hijacking pages (including the splash ad and home page) are not allowed during page jumping.
  (2) Users can tap the back button on the landing page of the ability to return directly to the ability icon or card. Multiple jumping or hijacking pages are not permitted.
  For abilities presented by voice, please take note of and strictly comply with the following requirements for redirection:
  The ability does not contain irrelevant ads or content.
4. If your ability needs to be released to HiSuggestion of HUAWEI Assistant, please take note of and strictly comply with the following requirement:
  Cards can only be triggered by user events.
  For example, a departure reminder card can be displayed three hours before the flight departure, and disappear one hour after the flight landing. It is not allowed to recommend air ticket discounts to users who do not follow the flight status.

#### **2. Performance**

Please take note of and strictly comply with the following requirements for ability performance:

1. The transactions per second (TPS) of an API is greater than 2000. (Note: Horizontal expansion can be implemented based on service development requirements.)
2. When the TPS reaches the maximum value, the API delay of 95% requests is shorter than 150 milliseconds.
3. The success rate of calling an API is greater than 99%.
