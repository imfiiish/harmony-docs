---
title: "Developing a Dynamic Shared Package"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hsp
fileName: ide-hsp
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > Developing, Publishing, and Managing Shared Packages"
updated: "2026-12-03 06:51:40"
---
# Developing a Dynamic Shared Package

DevEco Studio supports the development of [Harmony Shared Packages (HSPs)](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp). They are designed to allow for dynamic, on-demand downloading of functionalities for apps/atomic services, and loading of required packages for atomic services. When there are multiple installation packages that require resource sharing, HSPs can also be utilized to reduce the repetitive packing of common resources and code.

- In-app HSP: a type of HSP that is closely coupled with an application bundle name (bundleName) during compilation and can be used only by the specified application.
- Integrated HSP: a type of HSP that is not coupled with any specific application bundle name during the build and release processes and whose bundle name can be automatically replaced by the toolchain with the host application bundle name.

#### Constraints

- The HSP and its invoking modules must be in the stage model of API version 10 or later.
- The HSP and its invoking modules must use the modular compilation mode. For details, see Using Modular Compilation.
- Since DevEco Studio 6.0.1 Beta1, you can specify the C++ language standard when creating an HSP module.

#### Creating an HSP Module

1. Add a module to a project using either of the following methods:
  - Right-click the top of the project directory and choose New > Module from the shortcut menu.
  - Select any file in the project directory and choose File > New > Module on the menu bar.
2. Set the template type to **Shared Library** and click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/kQb9-h03SgOvNwtILmjz6w/en-us_image_0000002821822695.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=D784FA708E266DD428DD2DA8C90C8C5BCCD7D07360AF69888F0CF52AFCF99929)
3. On the **Configure New Module** page, set the following parameters and click **Finish** to create an HSP module.
  - Module name: name of the new module, for example, library.
  - Device type: supported device type.
  - Enable native: whether to create a module for invoking C++ code.
  - C++ Standard: C++ standard library, which can be Toolchain Default, C++11, or C++14. This parameter is required only when Enable native is toggled on. This field is supported since DevEco Studio 6.0.1 Beta1.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/tNQ7NuhkRdKDqXThxCpC4A/en-us_image_0000002793022758.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=652351CA374E9B157531FE69CC0221E47A6DB9E5430747EBF1E25F7460A4F419)
  After the creation is complete, the HSP module and related files are generated in the project directory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/6PUlGClvRJWPqA0GP04yHQ/en-us_image_0000002821822689.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=73CCDFAFCF20E2108E5254CE934EA05F5FB13EB8B86B807E40320EC833E77178)

#### Building an HSP Module

If [obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-obfuscation) is not enabled for the HSP, the HSP will not be obfuscated when it is integrated.

When you have developed the [in-app HSP module](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp), select the module name and choose **Build** > **Make Module *${libraryName}** on the menu bar to build an HSP.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/miu5SCKmTOyasqiuT7tm0g/en-us_image_0000002793022754.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=26A9D5276FCFEC25F622A43F33AFC8BC613380C2642C3EFCB7B0DC2F92A5B8AE)

By default, a HAR is created automatically with an HSP. Therefore, you can find the .har and .hsp files in the **build** folder of the module directory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/PmSdDoKRSieyX4XsPjyN3A/en-us_image_0000002792862786.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FDA8290F17610D94CA529192F6940AE0FE847FE1B33959649B91C65E7A706A1)
