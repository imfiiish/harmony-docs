---
title: "Architecture Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-app-architecture-overview
fileName: bpta-app-architecture-overview
lang: en
section: "Development and testing > Solution design > Application Architecture "
updated: "2026-11-23 13:48:24"
---
# Architecture Overview

As use scenarios expand and service requirements become more complex, code complexity inevitably increases. This underscores the necessity for a well-designed application architecture to ensure maintainability, scalability, and testability.

Common challenges in application development include:

- Unclear code organization and high coupling between modules. Changes to one module may affect others, increasing maintenance complexity.
- Inadequate application scalability. Adding new functionalities often requires extensive modifications to the existing code.

To address these challenges, the following architecture designs can be employed:

- Layered architecture design: The application architecture is defined with three layers: product customization layer, basic feature layer, and common capability layer, to minimize layer dependency and improve code maintainability. This design provides a clear and structured development framework that defines layer-specific responsibilities and interaction mechanism across layers.
- Modular design: An application is divided into multiple functional modules, each responsible for a specific functionality. This design enhances code readability and reusability, streamlines application feature expansion and maintenance, and reduces inter-system module coupling.

For details about the layered architecture design and modular design of HarmonyOS, see [HMOS World](https://gitcode.com/HarmonyOS_Samples/hmosworld).
