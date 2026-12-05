---
title: "Using Inspector Bidirectional Preview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-previewer-inspector
fileName: ide-previewer-inspector
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Previewing the UI"
updated: "2026-12-03 06:51:10"
---
# Using Inspector Bidirectional Preview

DevEco Studio provides bidirectional preview between the UI preview pages and source code files in .ets format. To enable bidirectional preview, click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/_2cQEnqUTxOdkbYc8vm1GQ/en-us_image_0000002821822895.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=2687738B2A6BDBE3A0275DBF2AC2495AE206C332D5D35826C5B54EB901BC5AE1) icon on the menu bar.

Bidirectional preview is not supported for service widgets.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/izOi05jzSXyJA5dmsqyM0A/en-us_image_0000002821822893.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=96B56BB686A7F51B9AEEFFF12D473E64B7B9FE109F94C55DBDBBD6A11558C10E)

When this feature is enabled, the code editor, UI, and component tree become interconnected:

- When a component on the UI is selected, the corresponding component in the component tree is selected, and the matching code block in the layout file within the code editor is highlighted.
- When a code block in the layout file is selected, the corresponding component is highlighted on the UI, and the matching node in the component tree is marked as selected.
- When a component in the component tree is selected, both the corresponding code block and the UI component are highlighted.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/CG1B6Vu6Q9OdseV7KI2iRA/en-us_image_0000002821822891.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC11D3E24DD65387BFDF7B4A525BAC4C74644A1C9573DE46E317A874247C9187)

With the Previewer, you can modify component attributes or styles on the attribute panel. Saving your modifications will automatically update your source code in the code editor and refresh the UI in real time. Similarly, saving your modifications in source code editor will update the UI, component tree, as well as component attributes in real time.

- If there is data binding in a component, its attributes cannot be modified from the attribute panel.
- If a component involves animations, its attributes cannot be modified from the attribute panel.
- Bidirectional preview is not supported during multi-device preview.
