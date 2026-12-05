---
title: "Layered Architecture Design"
source: https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design
fileName: bpta-layered-architecture-design
lang: en
section: "Development and testing > Solution design > Application Architecture "
updated: "2026-11-23 13:48:24"
---
# Layered Architecture Design

Based on a set of code projects, the layered architecture design by HarmonyOS aims to support Huawei 1+8 all-scenario devices, such as phones and PCs/2-in-1 devices, achieving one-time development for multi-device deployment.

The layered architecture, comprising the product customization layer, basic feature layer, and common capability layer, is clear, efficient, and scalable.

This section will describe the design rules from the aspects of [logic model](#section2075132511213), [development model](#section1191910571522), and [deployment model](#section1117721715317).

#### Logic Model

**Figure 1**Logic model 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/s6_74HoVQPCvVXXGMeq4vw/en-us_image_0000002824005071.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC45540BCB2CF1D3592FDD7E1D5D7196A700C545A791D4EDE2DF214973E5B090)

- Product customization layer
  This layer is designed to meet personalized requirements of different devices or scenarios, including UI design, resources and configurations, interaction logic, and functionalities.
  It enables independent operations among its functional modules while relying on the basic feature layer and common capability layer to implement specific functionalities.
  As the entry point of the application and the UI for user interaction, this layer can be flexibly adjusted and extended to accommodate various scenarios.
- Basic feature layer
  This layer is above the common capability layer and stores relatively independent functional UIs and service logic implementations. Each functional module features high cohesion, low coupling, and customizability, enabling flexible deployment across products.
  This layer delivers a suite of stable and basic features, including UI components and basic services, while the common capability layer provides common functionalities and services for it.
  Functionalities at the basic feature layer are modularized to enhance system scalability and maintainability. For example, each option on the bottom navigation bar of an application represents an independent service module.
- Common capability layer
  This layer stores common basic capabilities, such as common UI components, data management, external interaction, and tool library for cross-application use.
  Its stable and reliable functionalities ensure the stability and maintainability of applications.
  The capabilities are described as follows:
  - Common UI components: common and highly reusable, ensuring consistent user experience across application modules. These components provide standard and user-friendly UIs to implement common interactions, including prompts, warnings, and loading status, improving development efficiency and user satisfaction.
  - Data management: manages data storage and access within applications, including application data and system data. You can use unified data management APIs to simplify data read and write operations, facilitating data maintenance and ensuring data consistency and security.
  - External interaction: interaction between applications and external systems, including network requests, file I/O, and device I/O. You can use unified external interaction APIs to implement network communication, data storage, and hardware access, accelerating development and ensuring application stability and performance.
  - Tool library: includes a series of common tool functions and classes for string processing, date and time processing, encryption and decryption, and data compression and decompression, improving coding efficiency and quality.

#### Development Model

**Figure 2**Development model 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/48lj1_WjQzaMR30t1dEgrg/en-us_image_0000002795565038.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D3E5FCC0246C914F16166F30556A573CD15EC9020F02AD8922EC3E2D38687CA)

- Product customization layer
  Subdirectories at the product customization layer are compiled into an [entry HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package) as the main entry of the application. This layer integrates functionalities and features for various devices, and consists of multiple functional modules. Each module is designed for a specific device or use scenario, and the functionalities and interactions are customized based on product requirements.
  - At the product customization layer, you can choose to generate the same or different HAPs (or HAP combination) at a time based on the UX design and functionalities of applications corresponding to different devices and specific service scenarios.
  - You can customize multi-target builds to compile the HAPs of your applications into .app files for release to AppGallery Connect.
- Basic feature layer
  At the basic feature layer, functional modules are classified into two types based on deployment requirements. The functionality carried by **Ability** can be designed as a [feature HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package). Depending on whether on-demand loading is required, the functionality that does not need to be carried by **Ability** can be designed as a [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package) or [HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp) module, which is then compiled into the HAR or HSP respectively.
- Common capability layer
  Subdirectories at the common capability layer are compiled into HARs. Only the product customization layer and basic feature layer can depend on the subdirectories. Reverse dependency is not allowed. This layer aims to extract modular common basic capabilities and provide standard APIs and protocols for the upper layer to improve the overall reuse rate and development efficiency.

#### Deployment Model

**Figure 3**Deployment model (customization for different devices) 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/k1d_0baZTxSOkQiE02l-pg/en-us_image_0000002824005073.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4125ED465C760F69DED4D30178C0CB3DBC2120F0B3275C9E127218362C36B91)

An application (.app file) is unpacked into multiple entry HAPs and feature HAPs in the pipeline or AGC. They are flexibly deployed across diverse devices based on the device type and use scenario, implementing unified user experience.

Entry HAPs and feature HAPs, along with their dependent HSPs, are distributed and deployed on the corresponding devices.

In the deployment model, each entry HAP represents the entry of an application, and the feature HAP encapsulates a specific functional module of the application. Therefore, applications can be adapted and deployed in a modular manner to meet the requirements of different devices and scenarios.

The deployment model optimizes the application's organizational structure and ensures consistency across various devices and scenarios. By distinguishing and deploying different HAPs based on device types and use scenarios, it delivers a seamless and high-quality user experience.
