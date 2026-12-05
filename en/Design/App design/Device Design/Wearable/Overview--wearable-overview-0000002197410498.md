---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/wearable-overview-0000002197410498
fileName: wearable-overview-0000002197410498
lang: en
section: "Design > App design > Device Design > Wearable"
updated: "2026-02-13 07:49:28"
---
# Overview

Complementing mobile phones, wearables have become essential personal devices in users' lives, serve as life assistants, health managers, and fitness coaches.

To design excellent wearable applications, you need to be familiar with and make full use of the hardware features, usage methods, interaction modes, and applicable scenarios.

|  |  |
| --- | --- |
| Hardware Features | Screen: compact screen with mid-to-high resolution. Audio: advanced audio I/O capabilities. Geographical location: obtained using technologies such as GPS. Sensors: heart rate monitor, pulse oximeter, and more. Others: gyroscope, accelerometer, and more for obtaining the motion status of the device. |
| Usage Methods | Watches are typically worn on either wrist and interactions can be performed in the following ways: · Cross-hand control: touchscreen operation using the opposite hand · One-handed control |
| Interaction Modes | Wearables primarily utilize touchscreen gestures and physical buttons — such as crowns and side buttons — to implement interaction. With advancements in voice recognition and AI capabilities, voice-based interaction has become increasingly prevalent, particularly in scenarios requiring hands-free operation. For scenarios where both hands are occupied, the device can be operated by the wearing hand. |
| Applicable Scenarios | Wearables primarily serve as multifunctional tools for daily life management, fitness tracking, and health monitoring, while also functioning as sophisticated fashion accessories. |

#### Application Design

When designing applications on wearables, adopt the following approaches to deliver exceptional user experiences. Given their unique usage scenarios and compact form factors, adapt your design to fit these constraints.

#### Ensuring Basic Experience

- Real-time notifications: Leverage wearables' inherent portability (minimizing time/space constraints) for timely alerts while implementing adaptive filtering mechanisms to suppress redundant or irrelevant notifications through context-aware delivery based on wearing status.
- Lightweight interaction: Prioritize core functionalities optimized for compact displays, positioning wearables as mobile complements — not replacements — to devices with larger screens. Design your UI with streamlined navigation and minimal-step workflows tailored to screen sizes and primary usage contexts.

#### Designing Application Experience

- Leverage system components: Utilize standard system-provided components (such as navigation bars, buttons, and navigation points) to ensure baseline usability while minimizing design and development efforts. Customize the style and size of components only when necessary to align with brand features. For details, see components in Overview.
- Adopt an appropriate architecture: Choose application architectures based on functional requirements. For single-purpose applications, employ flat hierarchies (horizontal/vertical layouts) to prioritize core features on the home screen. For details, see Application Architecture.
- Ensure display compatibility: Design your UI based on wearable screen shapes to prevent visual truncation and maintain functional clarity.
- Maximize crown and button utility for interaction: Complement touchscreen gestures with tactile interactions for operation efficiency, such as starting or pausing workouts via taps on the crown. For details, see Crown.
- Design for one-handed control: Implement focus-driven navigation and thumb-zone optimization to enable one-handed completion of key tasks during constrained scenarios. For details, see Smart Gestures.
- Enable cross-device continuity: Maintain task continuity between paired devices, such as a phone and a watch, to deliver a seamless user experience. When a task is in progress, guide users through steps to switch to the paired device and perform required operations there. During task execution, synchronize the task states and keep the display consistent across multiple paired devices. For example, initiating eSIM activation on the watch should trigger the corresponding screen to open on the paired phone.

#### Supporting System Features

- Leverage system features: HarmonyOS provides several system features designed to enhance user experience. Applications can access these features based on their service attributes to better engage users. For example, a travel application can use service widgets to notify users of real-time status. For details, see Available System Features.
- Comply with UX requirements of system features: When accessing system features, applications must comply with the UX requirements of those features.

#### Available System Features

- Notifications
- Live View
- Service Widget

#### Complying with the Unified HarmonyOS Design Specifications

- Colors: Wearable applications require customized adaptations of specific colors, for example, system colors, to align with the characteristics of wearables. For details, see Color.
- Application icons: While application icons on wearables generally adhere to the HarmonyOS application icon design guidelines, they follow distinct rendering specifications, for example, circular icon shapes. For details, see Application Icons.
- System icons: While adhering to the HarmonyOS system icon design guidelines, wearable implementations prioritize filled and solid-style icons over outlined variants for enhancing legibility on compact screens. For details, see System Icons.
