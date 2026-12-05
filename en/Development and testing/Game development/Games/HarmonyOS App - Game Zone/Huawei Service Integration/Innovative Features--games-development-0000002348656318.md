---
title: "Innovative Features"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-development-0000002348656318
fileName: games-development-0000002348656318
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > Huawei Service Integration"
updated: "2026-11-17 12:20:02"
---
# Innovative Features

#### Game Controller Peripherals

Games can adapt to controller peripherals (currently, only gamepads are supported) to solve player control problems and ensure user experience. By integrating this kit, you can easily implement functions such as monitoring controller online/offline events and listening for button and axis events.

For details about how to adapt to game controller peripherals, please refer to [Game Controller Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/game-controller-kit). For details about C APIs, please refer to [C API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/game-controller-c).

#### Nearby Transfer

Nearby transfer allows devices to exchange game data, such as game resource packages or game installation packages, when they are in close proximity.

For details about the development guidelines for nearby transfer, please refer to [Game Nearby Transfer](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/gameservice-nearbytransfer-dev). For details about ArkTS APIs, please refer to [gameNearbyTransfer (Nearby Transfer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer).

#### Resource Package Background Download

The resource package background download function silently downloads resource files, such as level packages, 3D character models, and textures, to user devices, minimizing the time users have to wait for resource download after launching a game. This addresses the problem of slow game launch, providing users with an instant play experience.

For details about the development guidelines for resource package background download, please refer to [Resource Package Background Download](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-service). For details about ArkTS APIs, please refer to [ArkTS API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-arkts).

When using Huawei CDN to download resource packages, you can create a background download task for the resource package on the HarmonyOS Developer Center page or through the REST API. For details about how to use the REST API to create a background download task for a resource package, please refer to [Resource Package Background Download Using Connect APIs](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agcapi-res-pkg-preload-0000002362269981).

#### Tap to Transfer

Tap to Transfer allows users to initiate cross-device sharing by tapping the tops of the sending and receiving devices together. This feature enables image transfer, Wi-Fi sharing, and more.

For details about the development guidelines for Tap to Transfer, please refer to [Tap to Transfer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share). For details about ArkTS APIs, please refer to [ArkTS API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-arkts).
