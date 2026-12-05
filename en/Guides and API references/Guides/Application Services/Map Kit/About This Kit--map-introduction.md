---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-introduction
fileName: map-introduction
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit"
updated: "2026-12-02 11:48:10"
---
# About This Kit

Map Kit provides powerful and convenient map capabilities for developers, empowering global developers to effortlessly create customized map experiences by offering robust functions such as personalized map display, location search, and route planning. You can easily integrate map-related functions into HarmonyOS apps or atomic services to improve user experience.

Map Kit provides 320 million points of interest (POIs) worldwide. A POI on a map can be a store, an office building, a landmark, and so on.

Map Kit is constantly optimized to improve the level of detail in its maps. For example, in terms of POI and road network information display, users are presented with more relevant such information at different zoom levels based on POI attribute information and regional road network differences. Gestures including zoom, rotation, moving, and tilt are supported to ensure smooth interaction experience.

#### Use Cases

Sites in the Chinese mainland, Hong Kong (China), and Macao (China) use the GCJ02 coordinate system, and sites in Taiwan (China) and outside China use the WGS84 coordinate system. For details, please refer to [Coordinate Rectification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-convert-coordinate).

Map Kit provides the following functions, which can meet most map development requirements:

- [Displaying a Map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-presenting): Creates map components, sets map attributes, and customizes the map.
- [Control Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-controls-and-interaction): Controls the interaction gestures and buttons on the map.
- [Marker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-marker): Adds map elements such as location markers, overlays, and various shapes.
- [POI Search](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-site-search): Offers diverse POI query capabilities, forward geocoding, and reverse geocoding.
- [Travel Route Planning](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-navi-routes): Plans walking, cycling, and driving routes.
- [Static Map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-static-diagram): Obtains a map image.
- [Place Details Display](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-location-details): Provides the place details display control, location selection control, and administrative division selection control.
- [Navigation and Other Capabilities Provided by the Map App](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-petalmaps): Provides capabilities including viewing location details, viewing route planning, initiating navigation, and initiating place search.
- [Coordinate Rectification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-convert-coordinate): Describes the two coordinate systems used in Map Kit, including their application regions and conversion methods.

#### Constraints

#### Supported Countries/Regions

For details, please refer to [Supported Countries/Regions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-supported).

#### Supported Devices

| Capability | Supported Devices |
| --- | --- |
| [Creating a Map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-presenting) | Supports phones, tablets, PCs/2-in-1 devices, and wearables. **NOTE** The [indoor map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-presenting#indoor-map) function supports phones, tablets, and PCs/2-in-1 devices. |
| [Map Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-controls-and-interaction) | Supports phones, tablets, PCs/2-in-1 devices, and wearables. |
| [Drawing on a Map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-marker) | Supports phones, tablets, PCs/2-in-1 devices, and wearables. The [vector overlay](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-mvt-overlay) function supports phones, tablets, and PCs/2-in-1 devices. The [flow field overlay](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-flow-field) function supports phones, tablets, and PCs/2-in-1 devices. |
| [Location Search](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-site-search) | Supports phones, tablets, PCs/2-in-1 devices, and wearables. |
| [Route Planning](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-navi-routes) | Supports phones, tablets, PCs/2-in-1 devices, and wearables. |
| [Static Map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-static-diagram) | Supports phones, tablets, PCs/2-in-1 devices, and wearables. |
| [Map Picker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-location-details) | Supports phones, tablets, and PCs/2-in-1 devices. |
| [Navigation and Other Capabilities Provided by the Map App](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-petalmaps) | Supports phones, tablets, and PCs/2-in-1 devices. **NOTE** Opening the ride hailing screen of the map app can be performed on phones and tablets. |
| [Offline Map](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-offlinemapdata) | Supports phones, tablets, and PCs/2-in-1 devices. |
| [Map Calculation Tool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-convert-coordinate) | Supports phones, tablets, PCs/2-in-1 devices, and wearables. |

#### Sample Code

Refer to the [sample code](https://gitcode.com/HarmonyOS_Samples/map-kit_-sample-code_-demo-arkts) of Map Kit for details.

#### Emulator Support

- General differences: For details, please refer to Differences Between the Emulator and the Real Device.
- Emulator: The my location function, functions related to navigation and other capabilities implemented through a map app, and functions related to offline maps are not supported.
- All Map Kit functions cannot run on wearable devices with the x86 emulator.
