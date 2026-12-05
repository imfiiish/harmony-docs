---
title: "Ability Guide Card Development Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/card-development-guide-0000001270084941
fileName: card-development-guide-0000001270084941
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide > Development Guide"
updated: "2023-10-13 00:35:57"
---
# Ability Guide Card Development Guide

#### **1. What is a Guide Card?**

A guide card directs users to bind their accounts when they have subscribed to an ability but have not bound accounts.

Guide card template:

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162840.71915330268205199849147884467191:50001231000000:2800:990050F00A6B79FFB59AF64FBD8D00583DB501313019C4D4ADF628EE59C250E1.png?needInitFileName=true?needInitFileName=true)

Tap the content area to go to the account binding screen. Tap a button to go to the corresponding function screen. (Whether to set buttons depends on ability requirements.)

The guide card will disappear in 24 hours after it is triggered if no account is bound.

#### **2. How to Develop a Guide Card?**

**How to Develop a Guide Card?**

#### **2.1 Developing a Guide Card**

1. Design a guide card according to the guide card template and the [Card UX Guidelines](https://developer.huawei.com/consumer/en/doc/distribution/service/ux-0000001270084937#EN-US_TOPIC_0000001270084937__p8060118).

2. Develop the guide card according to the [Card Ability Development Guide](https://developer.huawei.com/consumer/en/doc/distribution/service/card-development-0000001270004753#section17506341169).

After the development is complete, add a guide card trigger event in HUAWEI AppGallery Connect for test release according to[the configuration guide for the card ability interaction model](https://developer.huawei.com/consumer/en/doc/distribution/service/interaction-model-0000001225604792#EN-US_TOPIC_0000001225604792__p8060118). Set the event type to Preset event and the event name to HAG_SERVICE_GUIDE_EVENT. The event name can be extended. After the test, the ability needs to be officially released.

#### **2.2 Pushing a Guide Event**

Only one guide event can be pushed for one ability.

The default event name for a guide card is HAG_SERVICE_GUIDE_EVENT. If a guide event needs to be pushed for multiple abilities under a same app ID, the event name can be suffixed like this HAG_SERVICE_GUIDE_EVENT{identifier}, for example, HAG_SERVICE_GUIDE_EVENT_TRAIN.

For details, please refer to [Event Push](https://developer.huawei.com/consumer/en/doc/distribution/service/event-push-0000001225764760#section7115115417819).

**(1) Event Push Logic of a Guide Card**

In an account binding process, the developer's server determines whether the user has bound an account. If not, the server pushes an event notification for the ability guide card.

**(2) Guide Card Triggering Process**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162840.84531184955859246640756205003590:50001231000000:2800:25E725A10AACEDA2D8C5AB5EEDD0BCDE799F69B0CDF9AC6552E8842F1150C581.png?needInitFileName=true?needInitFileName=true)
