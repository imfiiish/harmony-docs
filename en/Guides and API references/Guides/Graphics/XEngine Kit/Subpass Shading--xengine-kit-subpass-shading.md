---
title: "Subpass Shading"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/xengine-kit-subpass-shading
fileName: xengine-kit-subpass-shading
lang: en
section: "Guides and API references > Guides > Graphics > XEngine Kit"
updated: "2026-12-02 11:47:07"
---
# Subpass Shading

As game scenes become more complex, an increasing number of lighting effects are applied to games, leading to substantial lighting computation and bandwidth consumption. Currently, methods such as tile-based deferred rendering (TBDR) and Forward+ can address the problem of rendering time consumed by numerous lighting effects. However, the problem of excessive bandwidth usage remains unresolved. The subpass shading capability primarily reduces bandwidth consumption by minimizing read and write operations during the computation process.

The following figures show how Subpass Shading saves one read and write bandwidth from the device memory for Render Pass 1 and Compute Pass.

**Figure 1** Forward+ read process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/uaHme_scRj2tAedWJhVpkw/en-us_image_0000002800110250.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C826E86D1C647E9881256EC5DB5306C0B9DA85C1EA92A5DC18B80A9C0782F5C)

**Figure 2** Subpass Shading read process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/DROY1WTXQOKcrhzwgBjz4Q/en-us_image_0000002828550145.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DD590534702783152911A2392F46D4D7BFB13AB9BB84B288ECA04B0D2ADFBB1)

#### Constraints

Phones are supported. Additionally, tablets and PCs/2-in-1 devices are supported since version 5.0.2(14), and TVs are supported since version 5.1.0(18).

#### API Description

This kit provides the Subpass Shading API through the Vulkan extension API [VK_HUAWEI_subpass_shading](https://registry.khronos.org/vulkan/specs/latest/man/html/VK_HUAWEI_subpass_shading.html). This extension supports the use of Compute Shaders within a Subpass and allows for direct data read from the Tile buffer using **SubpassLoad** within the Compute Shader. It is designed to reduce DDR bandwidth and is suitable for TBDR and Forward+ pipelines.

For details about how to use the Subpass Shading capability, please refer to [Demo (XEngine Kit-Subpass Shading)](https://gitcode.com/harmonyos_samples/xengine-samplecode-subpass-shading-demo-cpp).
