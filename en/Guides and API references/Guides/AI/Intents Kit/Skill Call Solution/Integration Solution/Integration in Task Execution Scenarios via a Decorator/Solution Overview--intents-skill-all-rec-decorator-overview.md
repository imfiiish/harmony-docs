---
title: "Solution Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-skill-all-rec-decorator-overview
fileName: intents-skill-all-rec-decorator-overview
lang: en
section: "Guides and API references > Guides > AI > Intents Kit > Skill Call Solution > Integration Solution > Integration in Task Execution Scenarios via a Decorator"
updated: "2026-12-02 11:46:44"
---
# Solution Overview

Starting from API version 20, intents can be developed via decorators, allowing existing features to be quickly integrated into system entry points. You can customize intents and quickly integrate your features with them by adding link-, page-, or function-based decorators, easily making these features accessible to users through Intent Kits.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/8m3lnOJVRe21gPeMeGBFiA/en-us_image_0000002828670573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130509Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7C3C3BE5D17460B29BD3C0A3907D7646EFC25A7B7F4048AFEFE3C72EBED82F8)

You can select different types of decorators to declare intents based on the features you want to offer.

- Link-based decorator: @InsightIntentLink
  Add a decorator to an already implemented deep link or app link to open the target function page.
- Page-based decorator: @InsightIntentPage
  Add a decorator to an already implemented page to open the target function page.
- Function-based decorator: @InsightIntentFunction and @InsightIntentFunctionMethod
  Add the **@InsightIntentFunctionMethod** decorator to an already implemented function and add the **@InsightIntentFunction** decorator to the class to which the function belongs to declare the intent. In this way, the function can be executed.
