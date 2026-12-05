---
title: "Code Indexing (clangd)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-clangd
fileName: ide-clangd
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code"
updated: "2026-12-03 06:51:11"
---
# Code Indexing (clangd)

When a large C/C++ project is opened, code indexing takes a long time and continuously consumes CPU and memory resources, forcing you to wait before coding, which compromises the development efficiency.

Since version 26.0.0, DevEco Studio allows you to switch between C/C++ code indexing modes to accommodate different project sizes and development requirements. The available code indexing modes are **No index**, **Lightweight index**, and **Full index** (default).

- No index: Does not rely on clangd background indexing. Resource usage is minimized, and loading speed is the fastest. This indexing mode affects features such as code navigation, reference search, code renaming, and Safe Delete.
- Lightweight index: Focuses on core symbols and builds a streamlined index, reducing indexing time and improving indexing efficiency. This indexing mode affects features such as code navigation, reference search, code renaming, and Safe Delete in template scenarios.
- Full index: Builds a global symbol index, providing accurate and efficient language services at the cost of longer indexing time and higher resource overhead.

The configuration takes effect persistently for the current project.

Choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Advanced Settings** > **Clangd** to switch the indexing mode. After mode switching, restart DevEco Studio.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/aTaGPMXBT4Gv89WrBbqKmg/en-us_image_0000002793022866.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1071C037F3FD08F22F248B235012369FA78444201106ECDD09A19ADC76613B6)

When a large C/C++ project is opened, a prompt will appear in the lower-right corner of DevEco Studio, recommending that you switch the indexing mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/WBb8VmIHQt2TK25i3HnTpw/en-us_image_0000002821742805.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E831A3FC513DD3DB12B676AA8F1B26A9DDEAB9659F4D482B8A800804ECB49E1)
