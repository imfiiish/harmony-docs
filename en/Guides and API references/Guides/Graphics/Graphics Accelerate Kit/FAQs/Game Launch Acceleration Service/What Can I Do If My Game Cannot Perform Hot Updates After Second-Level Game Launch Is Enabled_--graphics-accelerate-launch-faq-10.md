---
title: "What Can I Do If My Game Cannot Perform Hot Updates After Second-Level Game Launch Is Enabled?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-faq-10
fileName: graphics-accelerate-launch-faq-10
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Launch Acceleration Service"
updated: "2026-12-02 11:47:22"
---
# What Can I Do If My Game Cannot Perform Hot Updates After Second-Level Game Launch Is Enabled?

**Cause**: The second-level game launch function enables a game to launch directly from a memory snapshot created for a specific scene during the game's previous exit. This mechanism often bypasses certain steps in the game engine startup process, such as game asset loading and game asset update.

**Solution**: This issue is similar to the scenario where a game runs in the background for a long period and is then switched to the foreground.

1. If your game has hot update detection logic, you can check whether there are remote asset hot updates periodically or in a specific game event. If an asset hot update is detected, display a modal window to notify the player of the update and force the player to exit the game.
2. During second-level startup, a new [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability) is created, and its lifetime is fully executed. You can execute the asset update detection logic in the [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) or other lifetime phases. When hot update assets are detected, you can proactively cancel the second-level startup. After a player exits the game, the system will not create a memory image. The game will run in cold start mode upon the next launch, and the complete asset update process will be executed.
