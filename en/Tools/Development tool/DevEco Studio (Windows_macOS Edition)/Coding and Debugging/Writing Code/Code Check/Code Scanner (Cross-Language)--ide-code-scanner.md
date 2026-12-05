---
title: "Code Scanner (Cross-Language)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-scanner
fileName: ide-code-scanner
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check"
updated: "2026-12-03 06:51:26"
---
# Code Scanner (Cross-Language)

Since version 26.0.0, DevEco Studio has introduced Code Scanner to detect resource leaks in the entire project. You can manually fix code defects based on the warning prompts in the check results to guarantee code quality during development.

#### Constraints

Currently, this feature is available only in the Chinese mainland.

#### Procedure

1. On the menu bar, choose **Code** > **Code Scanner** > **Config** and select the required scanning rules. The scanning rules are categorized into ArkTS and CPP.
  Click a scanning rule name to view its rule description and code examples (including positive and negative examples) on the right. You can modify the project code based on the provided recommendations. In the **Severity** field, you can configure the severity level (**error**, **warn**, or **fatal**) for the rule; the default level is **error**.
  After completing the selection and configuration, click
  OK
  to save the rule configuration, or click
  Save and Run
  to save the configuration and start code scanning immediately.
  For ArkTS projects, select the scanning rules under **ARKTS**; for C++ projects, select the rules under **CPP**.
2. On the menu bar, choose **Code** > **Code Scanner** > **Scan** to start full code scanning.
3. Once the code check is complete, the check results are displayed at the bottom of the tool.
  The **Severity** section displays the counts of warnings by severity level. You can click **All**, **Fatal**, **Error**, or **Warn** to view the specific details of the corresponding severity level. Clicking the **Filter by scene** drop-down list allows you to filter the check results by rule. Click a warning file to view the warning information and its associated rule configuration. Double-clicking a warning entry navigates to the corresponding code defect. When a warning entry is selected, you can view the warning cause and the possible execution flow from the problem source to the occurrence point in the **Execution Trace** pane on the right.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/x1sXzBrPTfybOpYds928JA/en-us_image_0000002821742583.png?HW-CC-KV=V1&HW-CC-Date=20261205T130402Z&HW-CC-Expire=31536000000&HW-CC-Sign=707235152EE1FB1A53F5257A175AC738C16CE90730B94DE36AAAACDB37A8F18F)
