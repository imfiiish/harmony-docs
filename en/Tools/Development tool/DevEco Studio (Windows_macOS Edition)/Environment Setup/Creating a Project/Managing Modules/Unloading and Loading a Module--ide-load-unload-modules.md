---
title: "Unloading and Loading a Module"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-load-unload-modules
fileName: ide-load-unload-modules
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules"
updated: "2026-12-03 06:51:23"
---
# Unloading and Loading a Module

#### Function Description

During the development of a large project with numerous modules, high memory consumption and slow code indexing may occur, impairing development efficiency.

Since version 26.0.0, DevEco Studio provides the Load/Unload Modules feature, allowing you to load modules on demand to reduce memory consumption and boost code indexing performance. Note that this feature may affect [code editing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-edit) capabilities. See the table below for details.

| Load/Unload Modules | Code Editing Capability | Availability |
| --- | --- | --- |
| Loaded modules | Syntax/Semantic highlighting | Available |
| Syntax/Semantic inspection | Available |  |
| Code completion | Available |  |
| Code navigation | Available |  |
| Usage search | Available (References in unloaded modules cannot be found.) |  |
| Code search (by double-pressing **Shift**) | Available |  |
| Code refactoring | Available (Code in unloaded modules is not modified during refactoring.) |  |
| Module build | Available |  |
| Unloaded modules | Syntax/Semantic highlighting | Available |
| Syntax/Semantic inspection | Unavailable |  |
| Code completion | Unavailable |  |
| Code navigation | Partially available (Navigation to definitions in files on the direct or indirect reference chain of loaded modules works normally.) |  |
| Usage search | Unavailable |  |
| Code search (by double-pressing **Shift**) | Available |  |
| Code refactoring | Unavailable |  |
| Module build | Available |  |

#### Procedure

1. Right-click the root directory of the project or module and choose **Load/Unload Modules...** from the shortcut menu. The **Load/Unload Modules** GUI is displayed.
2. The **Loaded Modules** pane shows the currently loaded modules, and the **Unloaded Modules** pane shows the currently unloaded modules.
  In the **Loaded Modules** pane, select a module and click **Unload** to add the module to the list of unloaded modules. In the **Unloaded Modules** pane, select a module and click **Load** to add the module to the list of loaded modules.
  Click **Unload All** to add all loaded modules to the list of unloaded modules. Click **Load All** to add all unloaded modules to the list of loaded modules.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/PqSj5XUSQr2Ktdra7aDQyA/en-us_image_0000002792862880.png?HW-CC-KV=V1&HW-CC-Date=20261205T130355Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D85141215D9667094EEF49F525B6CD998345A1090A4974B413B97DA87B183FF)
3. Click **OK**. The project is initialized based on the configured loaded/unloaded modules.
  You can view the information about the unloaded modules in the **[projectPath]/.idea/.deveco/unload/unload.modules.json** file.
