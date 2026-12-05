---
title: "Importing and Referencing a Module"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-import-module
fileName: ide-import-module
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules"
updated: "2026-12-03 06:51:18"
---
# Importing and Referencing a Module

You can import a module from another project in either of the following ways:

1. Copy the feature code of other HarmonyOS modules to the current project by using the Import Module feature. Currently, only modules of the FA model can be imported into projects of the FA model, and only modules of the stage model can be imported into projects of the stage model.
2. Configure the relative path under the srcPath field to reference a module from another project. This method only references the module information but does not copy the module code to the local project. Currently, the HAR and HSP modules from other projects can be referenced.

#### Importing a Module

1. On the menu bar, choose **File** > **New** > **Import...** > **Import Module**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/822IPpQ3St-D7QPDdM0Uzg/en-us_image_0000002821822977.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB55D68D45FB40A56B17A8A5C524C0B61E427ABB9DDA0DA9203BB188BDB80CB1)
2. Select the module to import.
  Select the path to the module, which can be a folder or a .zip file, and click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/mPn70mdCS02MUz0eox6IRQ/en-us_image_0000002793023030.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=071960FADF87D69D9866C2106DF655E680EBC2D5DD4C75FC42D43C73014F019C)

#### Referencing a Module

In the project-level **build-profile.json5** file, configure the relative path of the module outside the project under the **modules** > **srcPath** field, as shown in the following figure. The module information is referenced, but the module code is not copied to the project. Currently, the HAR and HSP modules from other projects can be referenced.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/0OmsW0vETB2TnKFbkM9SFQ/en-us_image_0000002793023026.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=F48B4650D1EDA1B0C62B3CFB5C409B73B8CE136EB1D3D2A8AF08E6B324724DD5)
