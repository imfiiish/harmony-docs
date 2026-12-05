---
title: "Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-glossary
fileName: intents-glossary
lang: en
section: "Guides and API references > Guides > AI > Intents Kit"
updated: "2026-12-02 11:46:39"
---
# Glossary

#### C

#### Cloud-Side Intent

An intent whose data processing and response generation, such as intent invocation or intent sharing, occur on the developer's cloud-side server.

#### Cloud-Side Intent Invocation

After HarmonyOS interprets the user's intent, it requests information or data from the developer's cloud-side server and presents the results to the user through methods like text, cards, or voice output.

#### Cloud-Side Intent Sharing

A mechanism through which developers share intent-related event data from the server to Intents Kit for event-based notifications.

#### D

#### Device-Side Intent

An intent whose data processing and response generation, such as intent invocation or intent sharing, occur within the developer's app or atomic service.

#### Device-Side Intent Invocation

An intent execution request initiated by HarmonyOS on the device side toward the developer's app or atomic service, which processes the request locally and returns the result.

#### Device-Side Intent Sharing

A mechanism through which developers share intent-related entity data with Intents Kit for services such as habit-based recommendations or content search.

#### E

#### Event-based Notification

A notification mechanism that surfaces reminder cards to designated users through the Celia Suggestions entry when an event changes and meets the configured rules.

#### Execution Mode

Execution method of an intent, including foreground execution (launching the app UI) and background execution (processing within the app process). Developers declare the mode in the intent configuration file.

#### Event Revoking

Removal of events whose data has exceeded the validity period, preventing them from being further pushed to users.

#### H

#### Habit-based Recommendation

A recommendation mechanism that surfaces service cards to a user through the Celia Suggestions entry when the user's behavioral habits match the configured rules.

#### I

#### Intent

A business capability integrated by developers according to the Intents Kit specification. HarmonyOS recommends and executes intents at appropriate moments based on the current context. For example, when a developer declares a transfer function as an intent, Celia launches the corresponding app's transfer page when the user explicitly expresses a transfer request.

#### Intent Invocation

Execution of a developer-exposed business capability, based on the interpreted user intent, to complete the task loop defined by the Intents Kit specification.

#### Intent Registration

Process in which developers edit and save implemented cloud-side or device-side intents on the Celia Open Platform. Intents Kit then intelligently distributes the registered intents using HarmonyOS's AI capabilities, including the foundation model and multi-dimensional device awareness.

#### Intent Sharing

A mechanism through which developers donate intent-related data to Intents Kit via the intent sharing API, enabling convenient direct access experiences for users.

#### L

#### Location-based Recommendation

A recommendation mechanism that surfaces location-related service cards to a user through the Celia Suggestions entry when the user's location information matches the configured rules.

#### S

#### Skill Invocation

A capability of Intents Kit that uses HarmonyOS's AI foundation model capabilities to interpret user intent and map the intent to functions or content within an app or atomic service, completing the task loop.

#### Smart Distribution

An AI-driven distribution mechanism in which Intents Kit uses HarmonyOS's foundation model and multi-dimensional device awareness capabilities to intelligently deliver developer-implemented intents to system entry points such as Celia Chat, Celia Search, and Celia Suggestions.

#### SID

An association ID linking a third-party account with a HUAWEI ID. Intents Kit uses this ID to associate events with users and push events to designated users.
