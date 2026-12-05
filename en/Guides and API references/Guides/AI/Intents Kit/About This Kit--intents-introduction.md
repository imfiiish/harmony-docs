---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-introduction
fileName: intents-introduction
lang: en
section: "Guides and API references > Guides > AI > Intents Kit"
updated: "2026-12-02 11:46:37"
---
# About This Kit

Intents Kit for HarmonyOS defines standards for intents, linking features of apps or atomic services.

It helps you intelligently distribute features of apps or atomic services to system entry points. This process is called smart distribution. The system entry points include Celia Chat, Celia Search, and Celia Suggestions.

The following figure shows the relationships among system entry points, Intents Kit, and the HarmonyOS ecosystem.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/hTJX_AbOSN6e7sumqJgO_Q/en-us_image_0000002828670569.png?HW-CC-KV=V1&HW-CC-Date=20261205T130509Z&HW-CC-Expire=31536000000&HW-CC-Sign=316A82DE4852DBDBE440ABA13AB8163C1E9393C47585F09CDF0EAEF10169EB3F)

#### Intents Kit Advantages

Intents Kit can use AI capabilities such as foundation models and multi-dimensional device awareness in HarmonyOS to accurately and promptly obtain users' explicit or implicit intents, implementing personalized, multi-modal, accurate, and smart distribution of features.

#### Smart Distribution

To facilitate integration, various smart distribution feature categories are available. Currently, habit-based recommendation, event-based notification, location-based recommendation, skill invocation (through voice input), and local search have been open. The following table lists the typical system entry point and distribution logic supported by each feature category.

| **Feature Category** | **System Entry Point** | **Distribution Logic** |
| --- | --- | --- |
| Habit-based recommendation | Celia Suggestions | Apps or atomic services share intents with the system. Then the system learns the intent patterns and recommends services at the proper time. For example, after your app or atomic service shares intent data with the system about user browsing news, Celia Suggestions can learn habitual patterns and recommend suitable browsing services and content to the user at the right time. |
| Event-based notification | Celia Suggestions | Apps or atomic services share intents with the system. Then the system extracts events from the intents and recommends services to users based on information such as the time and location. For instance, after your app or atomic service shares a user's movie ticket order data with the system, the system can extract key information such as time and location. Celia Suggestions will then inform the user of the movie at the appropriate time. |
| Location-based recommendation | Celia Suggestions | Powered by Huawei's Intents Kit and the location recognition capability of Petal Maps, the location-based recommendation capability delivers timely, context-aware services in the form of widgets via smart entry points like Celia Suggestions. It integrates multiple location technologies, such as GNSS, WLAN, and base stations, to define circular or polygonal geofences, enabling high-precision positioning both indoors and outdoors. |
| Skill invocation (through voice input) | Celia Chat | The system tries to understand users' explicit or implicit intents based on their input by using the AI foundation model and helps users access appropriate features of apps or atomic services. For instance, if a user asks "How much is a flight from Shenzhen to Beijing?" in a conversation with Celia, it can understand the user's intent to search for flight tickets, invoke the flight ticket search intent provided by your app or atomic service, obtain relevant data, and present the data to the user. |
| Local search | Celia Search | Apps or atomic services share intents with the system. Then the system builds local indexes for the entities contained in the intents to satisfy users' search requirements. For example, after your app or atomic service shares news related to HUAWEI DEVELOPER CONFERENCE with the system, a user can enter keywords through the entry point to search for relevant news in your app or atomic service. |

#### Intent Execution Logic

In the interaction between HarmonyOS and apps or atomic services, there are two intent execution modes: intent invocation and intent sharing.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/Ng7G7pvKTh2Vcwr5PJBFRg/en-us_image_0000002800270682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130509Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3A78FF53330F9777C07B67146E53A05DD9D5CA9E45DB5EDD4C5995E897C6EA3)

| **Intent Execution Mode** | **Initiated By** | **Description** |
| --- | --- | --- |
| **Intent sharing** | Apps or atomic services | Apps or atomic services proactively share intents with HarmonyOS. The intents can be used by HarmonyOS to build local content indexes and learn user behavior patterns to support local search and provide proactive suggestions. Intent sharing involves two aspects: actions and entities. Actions contain two statuses: executed and expected. - Executed: User intents have been executed, and shared data can be used for local search and system recommendations. - Expected: Intents are predicted based on user behavior, and shared data can be used for local search. Intents Kit also allows you to share auxiliary entities, such as location information, with the system, to enhance scenario-based recommendation and other smart distribution features. |
| **Intent invocation** | HarmonyOS | HarmonyOS proactively invokes features of apps or atomic services. After a user inputs information at a system entry point or the system proactively recommends content, the system can invoke features of apps or atomic services, such as playing music, viewing travel tips, or searching for videos. |

#### Constraints

#### Supported Devices

This kit is available for phones, tablets, and PCs/2-in-1 devices.

#### Supported Countries/Regions

Currently, this kit is available only in the Chinese mainland.

#### Supported OS Versions

This kit is available for HarmonyOS 5.0 or later.

#### Supported Developers

This kit is available only for enterprise developers. Individual developers cannot perform operations such as applying for Intents Kit or registering intents.

#### Emulator Support

This kit is not supported on the Emulator.
