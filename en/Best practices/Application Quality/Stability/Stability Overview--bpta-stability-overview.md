---
title: "Stability Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-overview
fileName: bpta-stability-overview
lang: en
section: "Best practices > Application Quality > Stability "
updated: "2026-11-23 13:53:29"
---
# Stability Overview

App stability is one of the key factors that affect user experience. Common stability issues include crashes, app freeze, memory leaks, and memory overwriting. HarmonyOS provides a comprehensive stability governance framework and a wide range of tools to support stability governance activities throughout the entire lifecycle of development, debugging, release, and O&M.

The tools used for stability governance activities include logs, app events, call chain tracing, fault management, and observation information analysis. HarmonyOS ecosystem vendors can use the app event tool to obtain fault information and further construct an online O&M system, Application Performance Management (APM), based on app events. During the development phase, developers can use the DevEco Studio debugging and tuning tools to quickly demarcate and locate stability issues. After an app is released, developers can perform various O&M activities, such as fault analysis and handling, metric measurement, and app quality analysis, based on the APM system to improve app stability.

The following best practices of stability, based on the requirements of the HarmonyOS ecosystem, introduce a complete solution for stability governance in the HarmonyOS ecosystem, covering fault stability detection, stability analysis, stability optimization, stability cases, and stability O&M.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/PEZqzPIFT9-LHK81h87Waw/en-us_image_0000002795565380.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=31E06587DD3FDDB9FB29678F63C81C42A857E9288EE0D68F8F6D1DD3F64FC6FA)
