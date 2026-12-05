---
title: "Design Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/concept-0000002353669657
fileName: concept-0000002353669657
lang: en
section: "Design > App design > Device Design > Computer"
updated: "2025-10-31 09:16:55"
---
# Design Overview

Computers integrate the touchscreen and keyboard and mouse interactions, which ensures portability and maximizes productivity, helping users efficiently complete tasks.

To design excellent computer applications or services, you need to be familiar with and make full use of the hardware features, usage methods, interaction modes, and application scenarios.

|  |  |
| --- | --- |
| Hardware Features | Screen: a large screen with medium to high resolution and large aspect ratio. Camera: a good front camera. Audio: advanced audio I/O capabilities. Biometric authentication: fingerprint and face authentication. Others: gyroscope, which obtains information about the device motion state. |
| Usage Modes | A computer is usually used in a stable workplace with a workbench. The device is placed on the desk with a distance of 500 mm to 600 mm from the user. The operation hot zone of a computer in touch mode is close to that of a tablet in support mode. For a computer in keyboard and mouse mode, there is no obvious operation dead zone. |
| Interaction Modes | Computers feature various interaction modes, among which the keyboard and mouse and touchpad modes are preferred. |
| Applicable Scenarios | Computers have a wide range of usage scenarios, covering from office scenarios to entertainment scenarios. They are suitable for concentrated usage over an extended period and frequent operations on files. Moreover, computers are often used in conjunction with other devices. |

#### Experience Design Requirements

Use the following methods to help you design apps/services and provide excellent user experience.

#### Ensuring Basic Experience

To design applications and services, you must comply with some basic experience requirements. Otherwise, user experience will be undermined. For example, if the touch target of a UI element is too small, users may struggle to interact with it successfully, making it difficult for them to complete the intended task. For details, see [Application UX Standards](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-overview-0000001760867048).

#### Designing Application and Service Experience

- Use system components: Use standard components such as menus, title bars, and dialog boxes provided by the system to reduce the design and development workload while ensuring good basic experience. Customize the style and size of components only when necessary to align with brand features.
- Adopt an appropriate architecture: Choose application architectures based on functional requirements. For example, a content application usually uses a side tab to implement quick switching between different types of content, and an efficiency application usually uses a two-column and three-column arrangements to implement quick and efficient browsing.
- Consider layout with more content: Utilize the large screens of computers and use the responsive layout to respond to size changes in real time, ensuring an optimal layout. For more information on application layout, see Application Layout.
- Consider multitasking: Enable multitasking to allow users to focus on the current task based on the screen to improve productivity.
- Support more interaction modes: In proper scenarios, a computer can connect to some accessories to improve interaction efficiency and bring better experience, for example, a keyboard and a mouse. For details about the interaction modes supported by a computer, see Human-Machine Interaction.

#### Balancing Multi-Device Form Experience

Computer screens come in various sizes. To ensure a seamless user experience, applications should adapt to the device's screen characteristics and maintain consistent operations and experiences.

- Screen size compatibility: Use appropriate methods to adjust application content layouts on the screen when its size changes during state transition.
- Continuous application running: Make sure that applications keep running properly during state transition.
- Dual-screen collaboration: The upper and lower screens on a folded device supports collaboration, meeting multitasking or primary-secondary task collaboration requirements.
- More scenarios: Different device forms meet users' experience requirements in different scenarios. Users can switch between different device forms freely, whether they are working outside or in a fixed office.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171654.83584931150813625131835135938953:50001231000000:2800:E0D80AA24E549E0659F53E4129A50B826A3678E1077B84593F22E6E2C4221F4B.png)

For more information about the adaptation of foldable computers, see [Foldable Computer](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/foldable-pc-0000002322600098).

#### Supporting System Features

- Comply with experience requirements of system features: When accessing system features, applications and services must comply with the experience requirements of system features. Some system features are used to meet users' overall requirements on the system. Applications and services must also comply with the rules of system features. For example, when a user switches to the dark mode, the user expects that all applications/services in the system can be switched to the dark mode in real time according to the system settings. In addition, if the screen or column is split, applications/services should support responsive layout.

#### Available System Features

- Notifications
- Dark Mode
- PiP
- Audio Control Panel

#### System Capabilities

- Share
- HUAWEI ID Web Login Function
- Preview
