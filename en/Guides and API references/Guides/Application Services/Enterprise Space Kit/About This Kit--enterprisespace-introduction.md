---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-introduction
fileName: enterprisespace-introduction
lang: en
section: "Guides and API references > Guides > Application Services > Enterprise Space Kit"
updated: "2026-12-02 11:48:09"
---
# About This Kit

Enterprise Space Kit offers APIs for [enterprise workspace management](#basic-features-of-enterprise-digital-workspace-space) and cross-workspace data transfer management to enterprise [MDM](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit) apps, enabling enterprises to implement centralized management and remote configuration based on MDM apps. This ensures that the enterprise digital workspace adapts to enterprise service scenarios and meets data transfer security requirements.

#### Basic Features of Enterprise Digital Workspace Space

Enterprise Digital Workspace is one of the core features of the Qingyun series enterprise edition. It divides a single physical device into separate personal and enterprise workspaces. The enterprise workspace centrally manages work data, ensuring data security, while a personal workspace handles external work and personal affairs, striking a balance between data security and employee productivity.

**Cross-workspace transfer:** A dedicated app for the enterprise digital workspace that supports file sharing across different spaces. Enterprises can centrally manage and control data transfer to ensure data security and achieve efficient collaboration.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/DxEREF9wRp-C8EIvjXxW5A/en-us_image_0000002828670183.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=0180776F484C0F99D3B1D77C90B03017DE84BBDCB82354C2105A97B2553D39FD)

**Space switching:** Users can switch between two spaces smoothly by swiping four fingers horizontally or using shortcut keys. During the switching, the identity, network, and data are switched as a whole.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/OWAcgIcmT-aKn5RPJwj5cQ/en-us_image_0000002800270292.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=76871BDF355BB104B1ACE5D36F71C0C5E783AAF5C1992D822681FA163B9352EF)

**Space opening:** An enterprise can open an enterprise digital workspace through HEM or MDM.

#### Use Cases

Enterprise Space Kit provides the following functions to meet the development requirements of enterprise digital workspaces:

- [File outbound control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-file-transfer-control): Provides the capabilities of setting and obtaining approval information and configuring the single-pass or dual-pass cross-workspace transfer policies.
- [Workspace management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-lifecycle-management): Provides the capabilities of enabling the enterprise digital workspace feature and creating, querying, and deleting workspaces.
- [Workspace configuration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-workspace-configuration): Provides the capabilities of setting workspace information, profile pictures, local names, and status bar icons.
- [Workspace event subscription](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-event-subscription): Provides the capabilities of subscribing to and unsubscribing from workspace events.
- [Process access restriction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-process-access-restriction): Provides the capabilities of setting system service processes that cannot access background user data, and obtaining, adding, and deleting the list of system service processes that cannot access background user data.
- [Deep freeze policy](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-lockdown-exemptionapps): Provides the capabilities of setting and querying the deep freeze exemption list.
- [Enterprise account authentication](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-workspace-authentication): Provides the capabilities of enterprise authentication and obtaining enterprise app tokens.
- [Cross-workspace message notification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-cross-space-notification): Provides the capability of configuring cross-workspace message notifications.

#### Constraints

#### Supported Countries and Regions

Currently, this kit is available only in the Chinese mainland.

#### Supported Devices

Currently, only PCs/2-in-1 devices are supported. The following table lists the details.

| Device Type | Device Model |
| --- | --- |
| PC/2-in-1 device | Qingyun series |

#### Access Restriction

After Enterprise Space Kit is enabled, data in [public directories](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-device-file-explorer#section975311314172) of background workspaces may become inaccessible after space switches.

#### Emulator Support

This kit is not supported on the Emulator.
