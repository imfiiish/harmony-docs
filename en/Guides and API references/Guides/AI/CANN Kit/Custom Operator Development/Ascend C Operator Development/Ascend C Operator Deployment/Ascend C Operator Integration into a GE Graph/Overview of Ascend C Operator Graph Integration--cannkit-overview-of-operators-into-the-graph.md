---
title: "Overview of Ascend C Operator Graph Integration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overview-of-operators-into-the-graph
fileName: cannkit-overview-of-operators-into-the-graph
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C Operator Deployment > Ascend C Operator Integration into a GE Graph"
updated: "2026-12-02 11:46:49"
---
# Overview of Ascend C Operator Graph Integration

Graph mode is a run mode of a neural network model. In this mode, you can construct the model computing process into a graph, and then deliver the graph to the Kirin hardware through the GE. Compared with the eager mode, the graph mode can accelerate model execution and reduce model memory usage through GE technologies such as computational graph optimization, multi-stream parallelism, memory reuse, and model offload.

The following figure shows the process of integrating operators into a graph. After an operator project is created, define the operator prototype based on the project code framework, implement the operators on the kernel, implement tiling on the host, and integrate the operators into the graph. Use the project build script to build and deploy the operators. Then, execute the operators based on the graph IR, for example, call custom operators through single-operator model execution or IR graph construction. Follow the development process based on [Project-based Operator Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overview-of-engineering-operator). In addition to the operator implementation file described in [Operator Implementation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-operator-prototype-definition), the code file for integrating operators into the graph also needs to be delivered.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/XA45Dl_2RjSAloI5oTguxA/en-us_image_0000002800270658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF29B140402A3BCCDDF590B93570BA302C1FD9A1DD81C41D2B5C53B8DFD582C6)

1. Set up the environment.
  1. For details about how to install the CANN software pacakge, see Environment Setup.
  2. Creating an Operator Project Create an operator development project based on the project template in the recipe repository of the HarmonyOS CANN community.
2. Implement operators.
  - Operator Prototype Definition and Implementation The operator prototype describes the input, output, attributes, and other information of the operator, as well as its implementation information on the AI processor, and associates the operator with functions such as tiling implementation.
  - Implement the operator on the kernel and implement tiling on the host. For details, see Operator Implementation. In project-based operator development, you can call tiling APIs to perform tiling development based on the programming framework provided by the DDK, and you can also call corresponding APIs on the kernel to obtain tiling parameters. For details, see Operator Implementation on the Kernel and Tiling Implementation on the Host. The additional restrictions are also described in the preceding sections.
3. [Development Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-development-process) In this scenario, the implementation of adaptation functions such as shape inference needs to be provided.
4. [Operator Build and Installation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-operator-project-compilation) Use the project build script to build and install the operators.
5. Execute the operator. Execute operators based on graph IR, for example, call custom operators through single-operator model execution or IR graph construction.
  Currently, HarmonyOS Next does not support graph build and execution. Operators can only be integrated through [AI Framework Operator Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overview-of-ai-framework-operator).
