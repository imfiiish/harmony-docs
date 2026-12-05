---
title: "What Can I Do If Third-Party SDK Functions Are Abnormal in a Game Launched from a Memory Snapshot?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-faq-3
fileName: graphics-accelerate-launch-faq-3
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Launch Acceleration Service"
updated: "2026-12-02 11:47:16"
---
# What Can I Do If Third-Party SDK Functions Are Abnormal in a Game Launched from a Memory Snapshot?

After the second-level startup function is enabled, if the user swipes up to quit the game, the system will perform deep freezing and memory swapping for the game process. In this case, the game process, [ArkTS Runtime](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-runtime-overview), and [AbilityStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage) will not be destroyed. Only the [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability) will go through the complete lifecycle from creation to destruction. Therefore, global variables, static variables, [AppStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage) variables, **globalThis** variables, and singleton objects defined by ArkTS will not be destroyed or reset.

The lifecycle of a third-party SDK is usually the same as that of the process. When the process is not destroyed, the created SDK instance is always retained in the memory. If the SDK initialization logic is executed again during the next second-level startup, the function may be abnormal due to repeated creation of the SDK instance. Therefore, you are advised to maintain the SDK initialization status flag (for example, global status variable or singleton status) on the app side to record whether the SDK has been initialized. When the app is started or an ability is created, check whether the SDK has been initialized. If not, initialize the SDK. If yes, reuse the existing instance to avoid repeated creation.

In this way, you can ensure that the SDK initialization logic is executed only once in the second-level startup scenario, thereby avoiding exceptions caused by repeated initialization.
