---
title: "Basic Knowledge of an Atomic Service Bundle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-package-basics
fileName: atomic-service-package-basics
lang: en
section: "Development and testing > Atomic service development > Guides > Atomic Service Overview"
updated: "2026-11-19 02:50:08"
---
# Basic Knowledge of an Atomic Service Bundle

An atomic service has the same bundle structure as that of a [traditional application](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/application-package-structure-stage) and is also released to an app market in the form of App Pack (.app).

Compared with applications that need to be installed for use, atomic services are more lightweight and convenient. Their bundles provide unique features, such as installation-free, bundle splitting, pre-loading, and aging.

#### Installation-Free

Installation-free means that users do not need to explicitly install an atomic service through an app market. With just a tap, they can use an atomic service as the service is automatically installed by the system program framework in the background.

Harmony Ability Packages (HAPs) and Harmony Shared Packages (HSPs) in atomic services are both installation-free.

#### Bundle Splitting

Each HarmonyOS application bundle (.app) contains multiple bundle files (HAP with the extension .hap or HSP with the extension .hsp). To further limit the size of each HAP or HSP (including all its dependent shared bundles) for quick startup, an atomic service provides bundle splitting to enable multi-bundle development. For details, see [Bundle Splitting](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-subcontract).

#### Preloading

You can configure preloading that enables the system to automatically download and install required bundle modules, improving the access speed of subsequent modules.

For a bundle module with preloading configured, after you click the module and the page is loaded, the system triggers the preloading of associated modules. For details, see [Preloading](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-preparing-for-loading).

#### Aging

Aging refers to the process where the system clears inactive atomic services based on certain policies to release memory space. The aging mechanism is as follows:

- Aging time: The aging is triggered by the system timer. When the total memory space occupied by all atomic services in the system is greater than the specified threshold, aging is started. In addition, the device must be in the screen-off state and the remaining power must be greater than or equal to 10%.
- Aging sequence: The system first ages atomic services that have not been used for a long time or are seldom used and have not been added to the home screen as service widgets.
- Hierarchical aging: Data is sorted by importance and aged hierarchically. If aging timer requirements are met, the system first clears the cache directory of the atomic services and then other directories according to the aging sequence until the total space occupied by all atomic services in the system is less than 80% of the specified threshold. Therefore, you have to properly plan data storage directories and store only unimportant data (such as cached network images) to the cache directory to prevent important data from being frequently aged and deleted.

**Figure 1**Schematic diagram of atomic service aging 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/9TMN3YTfT1i3w4eCkLvJ8g/en-us_image_0000002743963507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130649Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC7DDBDC3C2C0E7EE832E6E8260A99DC57C98F553FFBE69D8A333D90C004328E)

#### Atomic Service Package Update Mechanism

After you release a new version of an atomic service, the system checks for its available new version to update at multiple time points. The update mechanism varies depending on the specific time point. For details, please refer to [Atomic Service Update](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-update).
