---
title: "Creating an Ascend C Operator Project"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-creating-an-operator-project
fileName: cannkit-creating-an-operator-project
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C Operator Implementation > Ascend C Operator Project Development"
updated: "2026-12-02 11:46:50"
---
# Creating an Ascend C Operator Project

You can create an operator development project using a project template provided in the recipe repository of the HarmonyOS CANN community. A project contains the **operator code implementation file on the host**, **operator code implementation file on the kernel**, and **project build configuration file**.

**Remarks**

Before creating an operator project, install the driver firmware and CANN package by referring to [Environment Setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-environment-preparation) to set up the development environment and operating environment.

In addition, you need to configure the environment variables of the CANN package. The following is an example:

```
source ${install_path}/cann-${cann_version}/set_env.sh
```

To create an operator development project, perform the following steps:

1. Obtain the project template.
  Obtain the operator project template from the [HarmonyOS CANN community recipe repository](https://gitcode.com/cann/cann-recipes-harmony-infer/blob/master/README.md) and copy the sample single-operator project (for example, the **AddCustom** operator in the **ops/ascendc/src/add_custom** directory) in the repository to the local host as the operator development project.
  ```
  git clone https://gitcode.com/cann/cann-recipes-harmony-infer.git
  cp -r ./cann-recipes-harmony-infer/ops/ascendc/src/add_custom ./AddCustom
  ```
  For more information about the recipe repository of the HarmonyOS CANN community, see [Repository Project Template Description](https://gitcode.com/cann/cann-recipes-harmony-infer/blob/master/README.md).
2. Take the **AddCustom** operator as an example. The directory structure of the copied operator project is as follows:
  ```
  AddCustom
  ├── CMakeLists.txt // CMakeLists.txt script of the operator project
  ├── CMakePresets.json // Compilation configuration items
  ├── framework // Directory for storing the implementation file of the operator plugin. The generation of single-operator model files does not depend on the operator plugin and can be ignored.
  ├── op_host // Implementation file on the host
  │   ├── **add_custom_tiling.h** // Tiling definition file of the operator
  │   ├── **add_custom.cpp** // Content file for operator prototype registration, shape derivation, information library, and tiling implementation.
  │   ├── CMakeLists.txt
  ├── op_kernel // Implementation file on the kernel
  │   ├── CMakeLists.txt
  │   ├── **add_custom.cpp** // Operator code implementation file
  └── scripts // Directory of scripts used for custom operator project packing
  ```
  - You simply need to pay attention to the files in bold during subsequent development. The actual directory structure of the sample project is subject to the project in the repository.
  - When developing other operators, you are advised to adjust the project name, file name, and operator name based on the sample project to ensure that the project name is consistent with the operator name. In this way, you can obtain the development project of the new operator.

**op_kernel** and **op_host** in the project directory contain the core implementation files of the operator. **op_kernel** stores [Kernel-side Operator Implementation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-operator-implementation-on-the). **op_host** stores the host-side code implementation, including [Operator Prototype Definition and Implementation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-operator-prototype-definition) and [Host-side Tiling Implementation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-tiling-implementation-on-the-host). For details about the operator implementation on the kernel and tiling implementation on the host, see [Operator Implementation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-operator-implementation-overview). This section focuses on the programming mode and API usage after the DDK framework is connected. You can use the **CMakePresets.json** file in the project directory to configure project compilation and deploy the project.
