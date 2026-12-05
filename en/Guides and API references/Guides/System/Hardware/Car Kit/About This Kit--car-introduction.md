---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/car-introduction
fileName: car-introduction
lang: en
section: "Guides and API references > Guides > System > Hardware > Car Kit"
updated: "2026-12-02 11:52:40"
---
# About This Kit

Car Kit offers a set of capabilities that can be easily integrated into mobility services. By integrating Car Kit, you can enable users to seamlessly transfer navigation information between their phones and the head unit of Harmony Intelligent Mobility Alliance (HIMA) vehicles, access their phone apps on the head unit of these vehicles through Super Home Screen, or run phone apps on the head unit of HiCar-certified vehicles. All these features are designed to deliver a smoother and smarter mobility experience for users.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/U_T9rEhxRa-K1xDYn_gaSw/en-us_image_0000002800109908.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=849DDE7E7669E7460BCF02E48A99776707832007A6AED97444B2A586F96AC018)

#### Use Cases

Car Kit provides Huawei phone users with two types of solutions in mobility scenarios, one for HIMA vehicles and the other for HiCar-certified vehicles.

#### HIMA Vehicles

The navigation hop and Super Home Screen solutions are provided for users driving a HIMA vehicle (equipped with a dashboard or head-up display).

Navigation hop:

- This solution is used for seamless navigation information transfer between phones and head units in various scenarios. For example, users can transfer navigation and address data from their phones to the head unit, and once they exit the vehicle, navigation automatically switches back to their phones to guide them as they walk.
- By integrating navigation APIs of Car Kit, your app can provide navigation information and respond to hop events to implement the navigation hop service between phones and head units.

Super Home Screen:

- This solution enables users to access their phone apps on the head unit of HIMA vehicles, thereby expanding the reach and richness of the HIMA ecosystem.
- By integrating connectivity APIs of Car Kit for mobility services, your app can obtain the head unit screen information for UI display or use the head unit's camera for enhanced service interaction based on the Super Home Screen connection status.

#### HiCar-Certified Vehicles

The HiCar interconnection solution is provided for users driving a HUAWEI HiCar-certified vehicle.

- HiCar connects mobile devices and HiCar-certified vehicles, leveraging the software and hardware of both vehicles and devices, along with the multi-device interconnection capability, to deliver a smart mobility experience for users.
- By integrating connectivity APIs of Car Kit for mobility services, your app can obtain the screen information of HiCar-certified vehicles for UI display or use the vehicle's camera for enhanced service interaction based on the HiCar connection status.

#### Implementation Principle

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/a_49oKbbToGxTj8dwBDvdw/en-us_image_0000002828549803.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=17D6A91DE65A31A1E2A64E54ECA0BEB144EC701E173C06E98EC8B8846993626E)

Located at the framework layer of HarmonyOS, Car Kit serves as a bridge between ecosystem apps and system apps.

1. System apps subscribe to navigation data changes from Car Kit. When the navigation data of an ecosystem app changes, it notifies Car Kit of the change. Then, Car Kit forwards the change to system apps.
2. Ecosystem apps subscribe to system events from Car Kit. When a system app wants an ecosystem app to execute a task, it notifies Car Kit. Then, Car Kit forwards the system event to the ecosystem app.
3. Ecosystem apps subscribe to smart mobility connection status changes from Car Kit. When the smart mobility connection status changes, Car Kit forwards the current smart mobility connection status to ecosystem apps.

#### Constraints

#### Supported Countries/Regions

Currently, this kit is available only in the Chinese mainland.

#### Supported Devices

This kit is available on mobile phones, and is available on tablets since version 6.1.0(23).

#### Emulator Support

This kit is not supported on the Emulator.
