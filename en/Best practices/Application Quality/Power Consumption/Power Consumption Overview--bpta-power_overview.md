---
title: "Power Consumption Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-power_overview
fileName: bpta-power_overview
lang: en
section: "Best practices > Application Quality > Power Consumption "
updated: "2026-11-23 13:53:15"
---
# Power Consumption Overview

App power consumption is one of the important considerations when a user uses an app. During development, the power consumption tool development kits cover all app development phases. After apps are released, professional power consumption test tools can be deployed to check and test app power consumption metrics. This topic describes how to use power consumption tools and power consumption optimization solutions to detect, analyze, and address power consumption issues during app development.

#### Process for Locating and Analyzing Power Consumption Issues Using the Power Consumption Tool Set

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/141MO5IgRd2EEtsoKbeS-g/en-us_image_0000002795405444.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F14625CA65A86B13D4AE21640E0B6A4A945DC3FD9ADE6E2DD99FC576C468379)

- HiSmartPerf can quickly collect key information such as the app frame rate, entire system power consumption, and temperature, and generate a test report after the test is complete. This tool is mainly used by development and test personnel to test the power consumption in specific scenarios.
- Profiler is a scenario-based analysis tool integrated in DevEco Studio. It offers real-time monitoring and post-recording analysis to help you measure and optimize app power consumption.

These two tools help developers evaluate the actual power consumption of apps during development, providing a foundation for continuous optimization and improving battery life for users. Running-state power consumption detection is mainly based on [HiAppEvent event subscription](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent). HiAppEvent is a module that provides event logging for apps to log the fault, statistical, security, and user behavior events reported during running. Based on event information, you will be able to analyze how your app works.

[Power consumption analysis](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-application-power-analysis) leverages the preceding tools and capabilities to accurately locate the power consumption hotspots of apps, understand the distribution of power consumption in different scenarios, and evaluate correlations between power consumption, performance metrics (frame freezing and frame rate), and resource usage (CPU, memory, and network), providing data support for subsequent optimization.

[Power consumption optimization](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-application-power-optimization) aims to minimize the invalid energy consumption of apps in various scenarios while ensuring smooth experience of core functions. The best practices focus on optimizing foreground and background tasks.

Power consumption optimization is a continuous iterative process. By using the provided toolchain, you can systematically improve the power consumption performance of apps through the closed-loop process of detection, analysis, and optimization, ultimately delivering a longer battery life for users.
