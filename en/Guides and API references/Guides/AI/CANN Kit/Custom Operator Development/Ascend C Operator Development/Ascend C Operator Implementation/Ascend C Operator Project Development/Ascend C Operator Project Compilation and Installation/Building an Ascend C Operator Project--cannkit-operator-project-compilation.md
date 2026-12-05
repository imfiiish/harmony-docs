---
title: "Building an Ascend C Operator Project"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-operator-project-compilation
fileName: cannkit-operator-project-compilation
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C Operator Implementation > Ascend C Operator Project Development > Ascend C Operator Project Compilation and Installation"
updated: "2026-12-02 11:46:51"
---
# Building an Ascend C Operator Project

After an operator is developed on the kernel and host, you need to build the operator project and deploy the custom operator to the ATC tool. The build operations are as follows:

- Compile the code implementation file *.cpp on the kernel of the Ascend C operator, which can be released in source code or binary mode.
  - Source release: The kernel implementation of the operator is not compiled, and the kernel source code file *.cpp of the operator is retained. This mode supports the offline compilation scenario of models.
  - Binary release: Compile the kernel implementation of the operator and generate the JSON file *.json and operator binary file *.o that describe the operator information. If the operator needs to be directly called in binary mode during operator calling, use this compilation mode. Currently, this mode is not supported for deployment.
- Compile the code implementation files *.cpp and *.h of the the Ascend C operator on the host.
  - Compile the prototype definition and shape derivation implementation into the operator prototype definition dynamic library libcustom_op.so, and generate the external API op_proto.h of the operator prototype.
  - Compile the operator information library definition into the information library definition file *.json.

The following figure shows the build process.

**Figure 1** Building an operator project

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/EQdUk7eWSy6pqnkDjMQN6A/en-us_image_0000002828670545.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=85542C02CD92F9641684DBB923DDE4033706359D19B7E99C22653338983775D6)

#### Build Procedure

1. Complete the project build configuration.
  Modify **cacheVariables** in **CMakePresets.json** under the project directory. The content of the **CMakePresets.json** file is as follows:
  ```
  {
      "version": 1,
      "cmakeMinimumRequired": {
          "major": 3,
          "minor": 19,
          "patch": 0
      },
      "configurePresets": [
          {
              "name": "default",
              "displayName": "Default Config",
              "description": "Default build using Unix Makefiles generator",
              "generator": "Unix Makefiles",
              "binaryDir": "${sourceDir}/build_out",
              "cacheVariables": {
                  "CMAKE_BUILD_TYPE": {
                      "type": "STRING",
                      "value": "Release"
                  },
                  "ASCEND_COMPUTE_UNIT": {
                      "type": "STRING",
                      "value": "kirin9020"
                  },
                  "vendor_name": {
                      "type": "STRING",
                      "value": "customize"
                  },
                  "ASCEND_PYTHON_EXECUTABLE": {
                      "type": "STRING",
                      "value": "python3"
                  },
                  "CMAKE_INSTALL_PREFIX": {
                      "type": "PATH",
                      "value": "${sourceDir}/build_out"
                  }
              }
          }
      ]
  }
  ```
  **Table 1** Common parameters to be configured by developers
  | Parameter | Description | Default Value |
  | --- | --- | --- |
  | CMAKE_BUILD_TYPE | Build mode options: - **Release**: release version, which does not contain debugging information. The final release version is compiled. - **Debug**: debug version, which contains debugging information for you to develop and debug. | Release |
2. Run the following command in the operator project directory to build the operator project:
  ```
  ./build_and_install.sh
  ```
  After the build is successful, the **build_out directory** is created in the current directory, and the custom operator deliverables generated in the **build_out** directory are installed in the ATC tool.
  To save build process logs, use the environment variable **ASCENDC_BUILD_LOG_DIR** to control the storage path.
  ```
  # To store build logs in **/home/build_log/**, do as follows and disable log storage by default.
  export ASCENDC_BUILD_LOG_DIR=/home/build_log/
  ```
