---
title: "Overview of Ascend C Operator Project Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overview-of-engineering-operator
fileName: cannkit-overview-of-engineering-operator
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C Operator Implementation > Ascend C Operator Project Development"
updated: "2026-12-02 11:46:48"
---
# Overview of Ascend C Operator Project Development

Project-based operator development refers to the process of operator implementation, build and deployment, and automatic code generation for single-operator calling based on the **custom operator project**.

You are advised to follow this standard process to develop operators. The development code is more standard, unified, and easy to maintain, and the process integrates single-operator API calling, operator integration into a graph, AI framework calling, and other functions, so that you can easily implement the preceding functions through the DDK framework.

The following figure shows the project-based operator development process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/7w_vqpVWRo6X8a5xUCV2qw/en-us_image_0000002828670543.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A9AF098EAD91CA4CCB9B3BE73536B5C6968CBB99960704901B3E0BB3CF8165E)

1. Set up the environment.
  1. For details about how to install the CANN software pacakge, see Environment Setup.
  2. Creating an Operator Project Create an operator development project based on the project template in the recipe repository of the HarmonyOS CANN community.
2. Implement operators.
  - Operator Prototype Definition and Implementation The operator prototype describes the input, output, attributes, and other information of the operator, as well as its implementation information on the AI processor, and associates the operator with functions such as tiling implementation.
  - Implement the operator on the kernel and implement tiling on the host. For details, see Operator Implementation. In project-based operator development, you can call tiling APIs to perform tiling development based on the programming framework provided by the DDK, and you can also call corresponding APIs on the kernel to obtain tiling parameters. For details, see Operator Implementation on the Kernel and Tiling Implementation on the Host. The additional restrictions are also described in the preceding sections.
3. [Compilation and Deployment](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-operator-project-compilation). Use the project build script to build and deploy the operators.
4. Call an operator. Call the single-operator API to execute the operator based on C language APIs.
