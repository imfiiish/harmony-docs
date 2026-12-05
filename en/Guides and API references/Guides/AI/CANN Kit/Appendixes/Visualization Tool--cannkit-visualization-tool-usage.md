---
title: "Visualization Tool"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-visualization-tool-usage
fileName: cannkit-visualization-tool-usage
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Appendixes"
updated: "2026-12-02 11:46:42"
---
# Visualization Tool

#### Overview

[Netron](https://github.com/lutzroeder/netron/tags) is a neural network model visualization tool that supports the visualization of many mainstream AI framework models. [Netron](https://github.com/lutzroeder/netron/tags) 5.1.6 and later versions support .om model visualization. As shown in the following figure, after an .om model is loaded using Netron, its topology structure, graph, and node information are displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/9PdoMlhTROyPpYF1_zUogg/en-us_image_0000002828550631.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B721A716CB8813E394C681EED8159B9EFEFB5F1C9A5C37B8F073794CE053A47)

#### Function Description

- Load .om models.
- Display the topology structure and data flow shape.
- View model parameters such as the format, input, and output.
- View the subgraph and operator device information of a compiled model.
- View information about nodes such as NODE PROPERTIES, ATTRIBUTES, INPUTS, and OUTPUTS.
- Save and export the visualization result as an image.

#### Using the Visualization Tool

#### Installing the Tool

1. Download the latest [Netron](https://github.com/lutzroeder/netron/tags).
2. Install Netron.
  - macOS: Download the .dmg file or run the brew cask install netron command.
  - Linux: Download the .AppImage file or run the snap install netron command.
  - Windows: Download the .exe file or run the winget install netron command.
  - Python server: Run pip install netron to install Netron, and then run the netron [FILE] or netron.start('[FILE]') to load a model.
  - Browser: Open the web-based Netron and you can use it without the need to install it.
3. After the installation is complete, drag the model to the window to open it.

#### Viewing Subgraphs

View the subgraphs of a compiled model as follows:

1. Drag the compiled model to the [Netron](https://netron.app/) tool to open it.
2. Click the subgraph node, go to **ATTRIBUTES->subgraph** on the right, and click the attribute value of **subgraph**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/DyTV-WOHRQmDV4p2UORJvg/en-us_image_0000002828670563.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=C040595424EC617AC35741457098D2294A6B88C33577BA59004E5469F24D8C49)
3. View information about subgraph nodes, such as **NODE PROPERTIES**, **ATTRIBUTES**, **INPUTS**, and **OUTPUTS**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/_LsOTkfjSwq3N-s6-9YUOg/en-us_image_0000002800270676.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C890DEFCE7C67C79D4491977AB4A164663E73130BE895E8C9800252A1530AEB)
4. Click the arrow in the upper left corner to return to the main graph.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/5NAlU74YQJ-SO6DQUxYRmw/en-us_image_0000002800110740.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=079E0D6B8AFB9A393628A38BF632EBD1838C4B79DF4E01215076BB831C6814EB)
