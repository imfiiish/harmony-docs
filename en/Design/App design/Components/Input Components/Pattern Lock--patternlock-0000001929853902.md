---
title: "Pattern Lock"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/patternlock-0000001929853902
fileName: patternlock-0000001929853902
lang: en
section: "Design > App design > Components > Input Components"
updated: "2025-10-31 08:48:12"
---
# Pattern Lock

The pattern lock is a component that allows users to unlock by drawing a pattern. For details about the APIs for development, see [PatternLock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-patternlock).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164811.52045089337378959176308299565632:50001231000000:2800:2D90B6223C277727DDD43F8E5C50927CE0810253454101E837774C5114A30D38.jpg)

#### How to Use

**As an input component, the pattern lock is different from other input components in that it uses gestures to draw graphics as the input mode.** It can be used for locked screen, private folders, or password verification. It can also be used together with other password types. For example, facial recognition and fingerprint can be used together with the pattern lock to unlock the screen.

**A brief text description** is required for the use of the pattern lock to let the user know the current unlock status. For example, it shows whether the entered password is correct and the number of attempts to enter the password.

**Proper color styles are customized based on application scenarios.** The pattern lock can be used in any UI. For pure-color UIs, immersive UIs, and dark/light UIs, you need to match the colors of the corresponding application scenarios to ensure the UI appearance.

#### Basic Components and Scenarios

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164811.11736009608687661809618129847344:50001231000000:2800:DCFF699A26A6D2BD6AF13ECDF4B0E465FA28CF40ACDD108CEC2F39C8B466188E.png)

|  |  |  |
| --- | --- | --- |
| No. | Title | Description |
| 1 | Operation prompt text | It is located above the pattern lock dots to give prompts. |
| 2 | Pattern lock dots | They are dots used to form a pattern. |
| 3 | Minor operation prompt text | It is located below the pattern lock dots and is often used to prompt abnormal operations. |

**Screen lock scenario**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164811.78278855715244141052837000766829:50001231000000:2800:41828E01D8EEE5B9E1C8F3F85076CECB0BFD8B439F9A6F391374CBD3658EB299.png)

**Pattern input scenario**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164812.38230206820542578514467120961823:50001231000000:2800:7C8CDFE072C839946EB7FD4F71A980C33F3FCE8B2B632029E782B6F06AB35BEE.png)

#### Development Documents

[PatternLock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-patternlock)
