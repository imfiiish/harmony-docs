---
title: "Clang-Tidy Code Inspection (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-clang-tidy
fileName: ide-clang-tidy
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check"
updated: "2026-12-03 06:51:29"
---
# Clang-Tidy Code Inspection (C/C++)

DevEco Studio features built-in Clang-Tidy and supports custom Clang-Tidy for static analysis of C/C++ code. You can also configure check rules to quickly locate defects in C++ code.

#### Configuring Check Rules

Three approaches are available to configure Clang-Tidy check rules.

#### Method 1: Configuring via Clang-Tidy Checks

1. On the menu bar, choose **File** > **Settings...** (**DevEco Studio** > **Preferences**/**Settings...** on macOS) > **Languages & Frameworks** > **C/C++** and select **Use clang-tidy via clangd to enable the following checks**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/WgHjNX_kTE6Y17VJfIqZ8Q/en-us_image_0000002821823173.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=58F3469DC8A33CCE4744ABD1BAA9E825F516024E3E40FD8178EE2BAACBD890EF)
2. Add check rules under the option, and separate multiple rules with commas (,). For details about the check rules, visit the [Clang-Tidy Checks website](https://releases.llvm.org/19.1.0/tools/clang/tools/extra/docs/clang-tidy/checks/list.html).
  When adding rules, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/-3N34OraTAiee1yWDot09g/en-us_image_0000002793023226.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=615464FE6684D0D06906334B765713D884419039393773C60176C4ECE20EA892) to expand the rule input field and add rules in separate lines. Upon completion, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/eK9_PjFGR6SZ1_wiFNt8tQ/en-us_image_0000002792863270.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=097D3726D20AFA13189657F5E2FA2612960613117FD39B5559943729F73B07AD). Multiple rules will be automatically separated by commas (,).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/gKGEVl2nT7yBQUYfxJqCtQ/en-us_image_0000002792863274.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C544381DF8D5E0B7F96B9A2234E471A177EB6BB1FCC4432CA71586AF6A2A9D6)

#### Method 2: Configuring via the .clang-tidy File

1. Locate and open the **.clang-tidy** file in the project root directory or via the editor search function.
2. Add check rules to the **Checks** field, and separate multiple rules with commas (,). For details about the check rules, visit the [Clang-Tidy Checks website](https://releases.llvm.org/19.1.0/tools/clang/tools/extra/docs/clang-tidy/checks/list.html).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/z7qcVA3fT66lk72IL11DXw/en-us_image_0000002821743183.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A0F001D817B91FDFDEAC61097C2FE2CC02C1D9A5F28BEFCB5BA6601A064011A)

#### Method 3: Configuring in Inspections-checks

1. Use either of the following methods to access Inspect Code:
  - Right-click the top of the project directory or any file in the project directory and choose Inspect Code… from the shortcut menu.
  - On the menu bar, choose Code > Inspect Code....
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/vOT0tB_7QrCpAHY6TefvmA/en-us_image_0000002793023228.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E5862FEBA7107DC54135C61FD66D3B68392AA5789C95091105793438D910DEB)
2. Click **Configure...** > **CPP** > **clang-tidy** and add rules in **checks** with comma separation. For details about inspection rules, visit the [Clang-Tidy Checks website](https://releases.llvm.org/19.1.0/tools/clang/tools/extra/docs/clang-tidy/checks/list.html).
  When adding rules, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/hrz9V6E_QuePzKGCEzHWEw/en-us_image_0000002792863268.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD0E87A5C33019F271BAEB535E384B3EFD4A4D097A38E95857076B92430A343E) to expand the rule input field and add rules in separate lines. Upon completion, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/FHWMQMCNRXGpR3dbaVM-3w/en-us_image_0000002793023238.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=88BE9DD7697725AE78CAC9400288B5ED750D2B883A0CB368DCA0A8F2643E3F02). Multiple rules will be automatically separated by commas (,).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/1BWc7DpGRj2abGXDHvx6mA/en-us_image_0000002821743179.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=33BAE2024A7BBC4C30D108DA7763378135F7AF805BA80A07032B5D5FCB1DDE47)

#### Performing Code Inspection with Built-in Clang-Tidy

The built-in Clang-Tidy supports real-time automatic code inspection and manual code inspection.

#### Performing Real-Time Automatic Code Inspection

**Effective rules**

If **live update (show in "Current File")** is selected, the rules configured in [Clang-Tidy Checks](#section386618116187), the [.clang-tidy file](#section158716295189), and [Inspection-checks](#section841663417181) take effect during real-time automatic inspection. If **live update****(show in "Current File")** is not selected, only rules from [Clang-Tidy Checks](#section386618116187) and the [.clang-tidy file](#section158716295189) take effect during real-time automatic inspection.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/0axw8Z0wSMaHXuUiagTjyA/en-us_image_0000002792863260.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CB62DA3924D6F825829E1CB6BC03029609219A711AA58C3133796708CB8C20F)

**Procedure**

During code editing, the tool automatically flags syntax errors and other issues. Hover over the problematic code to view detailed error information.

#### Performing Manual Code Inspection

**Effective rules**

During manual inspection, only the rules configured in [Inspection-checks](#section841663417181) take effect.

**Procedure**

1. Use either of the following methods to access manual code inspection:
  - Right-click the top of the project directory or any file in the project directory and choose Inspect Code… from the shortcut menu.
  - On the menu bar, choose Code > Inspect Code....
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/hB0J20fjR1qMtBHai1Yi4g/en-us_image_0000002821743177.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=4956A3F9B134F0FE4E49DD48B5B3C60A51D62D8B0CC6053A8E06285A7FFCF45F)
2. Specify the inspection scope (such as the entire project, a specific module, or an individual file) and click **Analyze** to execute code inspection.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/82CQsRSbQ_KWtDnLrLGvag/en-us_image_0000002821743169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A2805372C548DA6F0485F098DB66D380E117A76FE9699718F234AC416FC1F88)
3. After inspection, warning files and information are displayed in the lower-left pane. Click a warning entry to jump to the corresponding source code. You can then edit and modify code in the code area at the lower-right or upper portion of the UI.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/Tb2EUxsWS3SKAfnCI_d3lA/en-us_image_0000002792863272.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=D52F88E75006641EC88160A40F041BE8CAE3A5CFF243F3148A8DAAAEA984935A)

#### Performing Code Inspection with Custom Clang-Tidy

Since version 26.0.0, you can use custom Clang-Tidy to perform real-time automatic and manual code inspections.

**Effective rules**

1. When Prefer .clang-tidy files over IDE settings is selected, the rules configured in the .clang-tidy file take effect during real-time automatic and manual inspections.
2. When Prefer .clang-tidy files over IDE settings is not selected, the rules configured in Inspection-checks take effect during real-time automatic and manual inspections.

**Procedure**

1. On the menu bar, go to **File** > **Settings...** (**DevEco Studio** > **Preferences**/**Settings...** on macOS) > **Languages & Frameworks** > **C/C++**, select **Use external Clang-Tidy instead of the built-in one**, and add the **clang-tidy.exe** program file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/18j5Ns5_RPig4MjQWiBNFA/en-us_image_0000002821743181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC1C56AFB20E1D3277265BDCA1BEE42939A9D0BB78636E64E79DFB8A1E698C7B)
  You can obtain **clang-tidy.exe** from the DevEco Studio installation directory.
2. Configure effective rules and enable real-time inspection.
  - On the clang-tidy page, if Prefer .clang-tidy files over IDE settings is selected, the rules configured in the .clang-tidy file take effect. If Prefer .clang-tidy files over IDE settings is not selected, the rules configured in Inspection-checks take effect.
  - If live update (show in "Current File") is selected, real-time automatic inspection is enabled. Otherwise, conduct manual inspection. For details, see Performing Manual Code Inspection.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/dr5L6QqOQb2ybS-OMbfkYg/en-us_image_0000002821823175.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=D418C660AD692BB00BD7ABF05E8901DD917B6D125D631E8A81F73DE1CCF1FCFA)
