---
title: "How Do I Hide the Official Account Sign-In Option on the Game Sign-In Screen?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-faq-3
fileName: gameservice-faq-3
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > FAQs About Game Service Kit > Basic Game Service"
updated: "2026-12-02 11:49:35"
---
# How Do I Hide the Official Account Sign-In Option on the Game Sign-In Screen?

When your game calls the [unionLogin()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API, pass an empty array for the **thirdAccountInfos** parameter. In this way, the multi-provider sign-in panel will not be displayed when a player signs in to the game, and the player will be signed in using a HUAWEI ID by default.
