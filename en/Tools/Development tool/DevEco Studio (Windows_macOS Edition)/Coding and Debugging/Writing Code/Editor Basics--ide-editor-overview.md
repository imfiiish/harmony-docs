---
title: "Editor Basics"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-editor-overview
fileName: ide-editor-overview
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code"
updated: "2026-12-03 06:50:29"
---
# Editor Basics

DevEco Studio allows you to develop apps/atomic services in multiple programming languages, including ArkTS, JS, and C/C++. When writing code, make most of the following editor tips to improve your work productivity.

#### Syntax/Semantic Highlighting

The editor displays code in different colors by keyword, operator, string, class, identifier, comment, and more. To customize the color scheme, choose **File** > **Settings** on the menu bar (on macOS, choose **DevEco Studio** > **Preferences**/**Settings**) and then choose **Editor** > **Color Scheme** from the left pane. The color scheme configured under **Language Defaults** applies to projects of all programming languages. To set the color scheme specific to a programming language, select the language from the left pane, and deselect **Inherit values from** on the right pane.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/tgWiqISAQr61V_dKNnyngg/en-us_image_0000002821823777.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=F458D2B608CEF40666E43845EDCDF9F866F58482176B174055E38FE1ACF0454A)

#### Code Navigation

You can move about your code with ease. To jump to the definition of a symbol, such as a class, method, parameter, or variable, just click it while pressing and holding **Ctrl** (**Command** on macOS). To find references to a symbol, simply click the symbol. If there is only one reference, you'll be redirected straightaway to it. If there is a list of references, you can choose which one you want to navigate to.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/uHAbhSYnR_Si2j9raLVHmQ/en-us_image_0000002792863874.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=2059A7A523B45BEADF48FF68E55ED2CF80CCBECA43A3F07D6BD8C7A5D276B953)

#### Cross-Language Navigation

If your code file (such as d.ts) contains a declaration of or a reference to a C/C++ function, you can navigate to that function easily. Just right-click a symbol name and choose **Go To** > **Implementation(s)** from the shortcut menu (or press **Ctrl+Alt+B**; press **Command+Option+B** on macOS).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/3mjv_DNMRf2UqzxhpnCaSA/en-us_image_0000002821743771.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=3475B8F79BC3BCF2566ACBA220AEA2646D75D3270421A5970D6653343574088F)

#### Code Formatting

The editor can format your code to make it easier to read according to the preset code style settings. You can also apply custom code style settings to the specified files as follows: Under **File** > **Settings** > **Editor** > **Code Style** (**DevEco Studio** > **Preferences**/**Settings** > **Editor** > **Code Style** on macOS), select a file type, for example, **ArkTS**, and customize the code style settings.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/Tf3xKGJER76Hp6CKqBkkZQ/en-us_image_0000002792863880.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=981ED4052C8B0CC0C9F9B6458FC7E674F07F1E5319741870892B870BE782F930)

You can use shortcut keys **Ctrl+Alt+L** (**Option+Command+L** on macOS) to quickly format selected code snippets.

To exclude certain code snippets from the automatic formatting scope, perform the following:

1. Choose **File** > **Settings** > **Editor** > **Code Style** (**DevEco Studio** > **Preferences**/**Settings** > **Editor** > **Code Style** on macOS), click **Formatter**, and select **Turn formatter on/off with markers in code comments**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/u24HymhXShCewFuh208rsg/en-us_image_0000002793023804.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2B33921FF89728AFB659630A2B0EFAA8FCA63346BBF72EFD58D8B3D520C2D3C)
2. To exclude a code snippet from formatting, add **//@formatter:off** and **//@formatter:on** to the start and end of the code snippet, respectively.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/IZHavBvwSg-i5vzREFgDkw/en-us_image_0000002821743751.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=D35CB73F2E762F8AE8E62F93F1A24E7556769DDF56CDCC2121053E7361283D79)

If the project already has a **code-linter.json5** file configured, right-click the file and select **Apply CodeLinter Style Rules**. The code formatting rules will then be consistent with the rules defined in the configured **code-linter.json5** file. For details about how to configure the **code-linter.json5** file, see [Configuring Code Check Rules](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter#section19310459444).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/8hReewihROef00Bq2M3epg/en-us_image_0000002821823741.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A023AA7C14A4BFD9F333AE5F410DABED3B63F8B20F9296A2279426603021FCC)

#### Code Folding

You can collapse or fold blocks of code while you are not working on them. To quickly collapse or expand a block of code, just click the collapse or expand button on the left sidebar of the editor. Better yet, you can right-click a block of code and choose how you want to collapse it, including **Collapse**, **Collapse Recursively**, and **Collapse All**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/JXUPlWLxTxCwF7LzZuW5rA/en-us_image_0000002793023784.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=33AC10DFB222F9286B7BA2C0CE329E4340B986C416CE58F435540E9A96EC27B7)

#### Code Comments

You can press **Ctrl+/** (**Command+/** on macOS) to quickly comment out a selected block of code. Press **Ctrl+/** (**Command+/** on macOS) again to uncomment.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/H4ptmnRCRHWnRl6st-ciPQ/en-us_image_0000002821743783.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=2944132F50287F56FD60699FAC1866F4FE1EF3D23C1CDC08DAC0992583DA2579)

#### Code Structure Tree

Press **Alt+7** or **Ctrl+F12** (**Command+7** on macOS) to open the code structure tree, where you can easily locate code elements, such as global variables, functions, class member variables, and methods, and quickly navigate to the corresponding code in the editor.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/rXfP3_SlQ26l1J3PGt-YYw/en-us_image_0000002821743777.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DFDBCDCDDE0204E1AF30471E2FC92C9802EB8205987EB97A16BB4D1D4B96B2C)

#### Code Usage Search

With the Find Usages feature, you can search for the references of a code element, such as a variable, function, or class, throughout the codebase. This is useful for subsequent code refactoring and can greatly improve development efficiency.

Usage: Right-click the code element for which you want to find usage, and choose **Find Usages** from the shortcut menu or press **Alt+F7** (**Option+F7** for macOS). Click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/-oZPAssbSnSx-XRcx6hC0Q/en-us_image_0000002792863850.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=B57BD0BEDED82679A26CE012BC9092F119FB232ECADCDBFAA4E263355A6372DE) icon to view where the variable is assigned, and click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/Y7FlLPcXTzi2eHKegtzibg/en-us_image_0000002821823731.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=429909D35A1252DCB1B906ED8D1477C794F3A8CA332EF5644E216655E0C1E4AB) icon to see where the variable is referenced.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/OfwaFg_2T1yF5sl2jFyzkw/en-us_image_0000002793023782.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=26920A76D9AF3B9680F257704163C13E10B950327E3A5F0D0E86C535DD9E4F40)

#### Code Comment Generation

An easy-to-use code comment generator is in place to help you quickly create comments for your code. In front of the code block of a function definition, enter **/** and press **Enter** to insert a commented line.

In C++ files you can also enter **//!** and press **Enter** to quickly generate comments.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/7GNMKyNMT2G19ZsQdmCFOA/en-us_image_0000002821743739.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=09CFB795E6A3364AA21B4BB3B09A8503A5F26E8483BE253DE8DB405A6452C1E0)

#### Code Search

You can navigate through code by navigating between symbols, classes, or files. You can examine the call and type hierarchies and explore the structure of source files. Just press **Shift** twice to open the code search page, and enter the keywords in the search box. The search results are displayed in the lower part of the page in real time. Click a search result to go to where it is located.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/HyXMcFd_R1qsg4LCVvyuXw/en-us_image_0000002821823769.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F5A653FEAF9234C36A9F16F2C312D6A2F2C75684DB7AA666C2AEBF50DC41192)

#### Quickly Accessing API and Component Reference Documents

Since DevEco Studio 6.0.2 Beta1, the Show in API Reference feature supports shortcut key access.

The editor provides instant access to reference documents for ArkTS/JS APIs or components, without the hassle of navigating to a specified web page.

Hover the mouse over an API or a component to display a popup with information about its parameters and other details across different API versions. To obtain the complete API reference document, click **Show in API Reference** in the lower-right corner of the popup, or right-click an API or a component and choose **Show in API Reference** from the shortcut menu (keyboard shortcut: **Alt+A** on Windows; **Option+A** on macOS).

The API reference documents integrated in DevEco Studio may not be up to date. To obtain the latest version, see [HarmonyOS API References](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/development-intro-api).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/nh774bbIRFi4yaq4kI8kqQ/en-us_image_0000002821823745.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=59FBE147BF612B5942F2D7F86648E7224A467E85C6F63EC35465650BED08AB2E)

In the popup, the following information is available:

1. Whether the API requires any permission declaration and whether it is available only in the test framework.
2. Status of the API: The deprecated tag indicates that the API is no longer recommended and may be removed in a future release. For such an API, use the API marked useinstead.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/_ayceEOJT6a7BFPeoukxiQ/en-us_image_0000002792863882.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A9E75C97E2B6A64AA5BC73E7B091046C1F473E12BFBEB35EE95F5CFEB17D728)

#### Optimize Imports

The editor's Optimize Imports feature helps you remove unused imports and merge or sort imports based on preset rules. Select a file or directory and press **Ctrl+Alt+O** (**Control+Option+O** on macOS), or choose **Code** > **Optimize Imports** from the menu bar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/GIfn30zUT2e16ORqQObZEQ/en-us_image_0000002821823733.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=863CBF3CA3E37E7A703C7519DECEEE6E22ED3F3C48EEF9B9817284E304E7C1F4)

To modify the optimization settings, choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Editor** > **Code Style** and select a programming language (ArkTS is used as an example here). On the **Imports** tab page, set the fields based on your needs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/jUNp3snKQ9yrvZYB_FRXTQ/en-us_image_0000002793023828.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCADA50FC905F6D2D0871DDB707A6E3C3B3D0B77DDA87875B02AB573315E1906)

#### API Change Query

Starting from version 5.1.0 Release, DevEco Studio provides the capability to query and compare behavioral changes in the ArkTS APIs used by the current project since a specified SDK version, along with adaptation guide links to facilitate code modification.

Since DevEco Studio 5.1.1 Release, this feature supports C APIs and provides the cross-version change query capability.

Since DevEco Studio 6.0.2 Beta1, a scan progress indicator has been added. The specific locations of changed APIs in your code can be viewed in **Code Location**.

Since DevEco Studio 6.1.0 Beta2, the API change query feature has been integrated with CodeGenie's quick Q&A. CodeGenie provides modification suggestions for incompatible APIs based on your code files and change documents, and supports API change type filtering.

#### Constraints

- Currently, this feature is available only in the Chinese mainland.
- Deprecated APIs are excluded from the API change scanning scope.

- During ArkTS API function calls, the change query feature is not supported when you use APIs involving generic type parameters with the extends or keyof keywords. Example:
  ```
  // API definition
  interface ProgressInterface {
    <Type extends keyof ProgressStyleMap>(options: ProgressOptions<Type>): ProgressAttribute<Type>;   // Change query is not supported for APIs with extends or keyof keywords.
  }
  // API calling
  Progress({ value: 10, type: ProgressType.Capsule })
  .style({content:'Install'})
  ```

- Querying for changes to API functions implemented in C++ is not supported. Example:
  ```
  template <class _Rep, class _Period>
  cv_status condition_variable::wait_for(unique_lock<mutex>& __lk,const chrono::duration<_Rep, _Period>& __d)  // Querying for changes to API functions implemented in C++ is not supported.
  ```

- During C API scanning, the presence of functions that share a name with a modified API may cause the tool to report false positives in its change analysis results.
- The change query feature does not support for APIs called in special ways. Example:
  ```
  // Example: via function pointers
  int (*sigptr)(int, const struct sigaction *__restrict, struct sigaction *__restrict) = &sigaction;
  sigptr(NULL,NULL);
  // Example: via callbacks
  callback(sigaction);
  // Example: via custom macros
  #define MySig sigaction
  MySig(NULL,NULL);
  ```

#### Procedure

**Perform the following steps if DevEco Studio 6.0.0 Release or later is used:**

1. On the menu bar, choose **Tools** > **API Change Assistant**. On the **API Change Assistant** tab, select the SDK version range for comparison and click **Start Scan** to view the API changes by module. During scanning, a progress bar is displayed, indicating the scan progress.
  The API change query feature uses the selected starting version as a baseline to check for behavioral changes in the APIs used in the current project. For example, when you select SDK versions from 5.0.0(12) Release to 6.0.0(20) Release, the query covers changes introduced between 5.0.1(13) Beta3 and 6.0.0(20) Release, compared with the baseline of 5.0.0(12) Release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/NOY_mcbbQwCEX54oguaW8Q/en-us_image_0000002793023826.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A1FEA2B1823FC227C23EBA4875C0065960EE8CF4C607417EACE50D37F9499FC)
2. Click the code location in the scan results to jump directly to the corresponding code. For details, click the change description highlighted in blue to access the version description document. After modification, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/qcDsKr5pSEKFVrIV06S5cw/en-us_image_0000002821823771.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2B7A3299E7755A30454DD35D6A2B637184B51DACC4570A125FE16A173FB0C7E) to mark the item as fixed. Use the following options to search or filter the API change scan results, and export the data:
  - Search: Enter an API name or a file path in the search box to find specific results.
  - API Version: Set this field to filter the scan results by the selected API version.
  - Language: Set this field to filter the scan results by programming language (ArkTS or C).
  - API ID: Set this field to filter the scan results by API ID.
  - API Change Type: Set this field to filter the scan results by API change type. The options are: All, UX visual Layout Change, UX Interaction Behavior Change, API Behavior Change, API Change Deprecation, and API Definition Change.
  - Fix Status: Set this field to filter the scan results by their fix status (All, Fixed, or Unfixed).
  - Scan Again: Restart the scanning process.
  - Export: Export the API change scan results to the local device.
  - Settings: Configure the maximum heap memory size (in MB) allocated for API scanning. The default value is 3072. Adjust this value to speed up scanning for large, code-heavy projects.
  - Code Location: This panel shows the exact locations of changed APIs in your code files. Click any entry to navigate directly to that line of code. Click Quick Ask to the right of a location to open CodeGenie. In the CodeGenie dialog, click Send. CodeGenie will provide suggestions for modifying incompatible APIs based on the code file and change document. If multiple changes exist in the file, CodeGenie provides suggestions for all incompatible APIs based on all change points.
  After CodeGenie is opened via **Quick Ask**, only the HarmonyOS Ask agent is available for quick Q&A.

**Perform the following steps if a version earlier than DevEco Studio 6.0.0 Release is used:**

1. On the menu bar, choose **Tools** > **API Change Assistant**. On the **API Change Assistant** tab, select the SDK version range for comparison and click **Start Scan** to view the API changes by module.
  The API change query feature uses the selected starting version as a baseline to check for behavioral changes in the APIs used in the current project. For example, when you select SDK versions from 5.0.0(12) Release to 6.0.0(20) Release, the query covers changes introduced between 5.0.1(13) Beta3 and 6.0.0(20) Release, compared with the baseline of 5.0.0(12) Release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/8kPhOA_NRAWrQzWbQKtkrQ/en-us_image_0000002793023818.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=081DEB68A5FED565B91EA2B2E011887FCFA90D583F00C54E2F3AE1BABF2076DC)
2. Click the code address in the **Code Location** column to go to the corresponding code writing location. For more guidance, click the link in the **Guidance link** column to go to the version description document for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/Y0bDRbJyQF2hTVWqYzgdUw/en-us_image_0000002821743743.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=E393BEA2652B0D9732407173FD62EC40CBDD528E213A149AF1AC7F963F3456C5)
3. Click **Export**, select the location for storing API change data, and export the data. You can click **Scan Again** for rescan. You can set the maximum heap memory size allocated for API scanning via the **Settings** button. If the scanning is slow for large projects, increase this value from its default of 3072 MB.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/jsk6KMWYRNSYHEvWBm6row/en-us_image_0000002793023824.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=40A5DDF636258F5181D0D568D65E2C61FA956A9A29FE371B3585E434342E065A)

#### Navigation Between Parent and Child Classes

In the editor you can quickly navigate to the parent or child class of the selected interface, class, method, and property. You can navigate to its parent or child interface or class by clicking the corresponding gutter icons on the left of the code editing area. If there are multiple inheritance relationships, simply select the desired interface or class from the list presented in the popup window.

- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/XEv6naK-Sna36nPftgbBKw/en-us_image_0000002821743745.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0E1F74B2A487F19486E771FD8AEABEB3E8A7AB0C15E9D326840F965E9EC2390) Implemented: navigates to the corresponding implementation classes or sub-interfaces and their respective properties and methods.
- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/e0hpZwZyRfqmAWl1nQKrVw/en-us_image_0000002793023820.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B7804900DF93787B6335BB7572358FC9D0E2CF26E3183F857194DD7D4BCCFAA) Implementing: navigates to the corresponding parent interface or its properties and methods.
- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/CtuGnrRsQiWLkIkMi6Or_w/en-us_image_0000002821823765.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=50A05EC58180834CA5D713002C95D393E2E9214EF24A19BB3661F49DC5C5E47F) Overridden: navigates to the corresponding child class or the properties/methods of the child class.
- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/FvFWCkcVQf-xS0VIZ26Nqg/en-us_image_0000002792863828.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9F31BBB15BC87DDAFBA26154C8F44BBA617EC04CAEE5BBD765728A4812FDCAE) Overriding: navigates to the corresponding parent class or the properties/methods of the parent class.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/2EDwvfmqTPiUaORYP6nwIw/en-us_image_0000002792863838.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8B65C0F4C1734AF0FF8677CEE6AA296F3A097B498F01033E406E427AC5355AE)

The preceding features under **Gutter Icons** are enabled by default. To enable or disable these features, choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Editor** > **General** > **Gutter Icons** from the menu bar, and select or deselect the check boxes as needed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/RcQlEmYcSl6wFQ5twYtTfg/en-us_image_0000002821823775.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=C06764A1A0E6FAA8B23362332036DC0063994DF1647B05AF36E288B8D582C387)

#### Inheritance Hierarchy View

In the editor you can examine the hierarchy of interfaces and classes. Select the desired class or interface name or hover the cursor over it, then press **Ctrl+H** (**Control+H** on macOS) or choose **Type Hierarchy** on the **Navigate** tab page. In the displayed **Hierarchy** window, view the inheritance hierarchy of the class or interface.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/zPsHZxc5Ti6re09VqjuxKA/en-us_image_0000002792863878.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=684350E41F57E25B75F208635FCFA88B9AD197C7D09C7BB69330B1AF4877B88F)

The table below describes the icons in the **Hierarchy** window.

| Icon | Description |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/V-0WYk9FSNaIkPgYn7KPVQ/en-us_image_0000002792863860.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB73D9B23B922113B5D4B428D6F92A004F181BF2F237D202CD50A1AFB5407B86) | Displays the parent and child classes of the selected class. This feature does not support the query of inheritance relationships. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/8MahWOC1RzWnNZZOMWiB6g/en-us_image_0000002792863856.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8D9F8275EDDDBEC7F755694062FEF6E597CC94C7A4B7FD3721BEDBC81CD8A40) | Displays the parent class of the selected class or interface. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/I4waZAqrSeGUF7fUURTk6w/en-us_image_0000002821743757.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=88BEFF1F946DBE6D9B9E9E9FDB17417858EB171C274D90B3863063622B860599) | Displays the child class of the selected class or interface. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/X9mydg0sTk2zvTb71Ia5eg/en-us_image_0000002792863868.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4823ED976EA2A03F63ABD3E0094CFF507C2DF713CF55B69CB92C10BF2E6DD3F) | Sorts all sibling elements in the inheritance structure tree alphabetically. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/ZZlVy3pcRjaTpkxq0h0aRA/en-us_image_0000002821823751.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D4759B8DBDB9CF7CE6CD76498E11E287AB1D687F06AC5529E13A8485AC03809) | Refreshes the inheritance structure for all classes or interfaces. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/b5QHdyp4RFutvKAlDz24Hw/en-us_image_0000002821743735.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=D02070C77544885177397DA95262122BFE3EA0E9ACBF707A84B96E11338F16ED) | Enables you to navigate to the code location of a class or interface in the editor with a single click of the class or interface name in the structure tree. By default, a double-click is needed for the navigation. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/Q2eooEaNRrKtE1fMCpIjAw/en-us_image_0000002821743759.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C2390F114AFBCCF7FB385B89E32E10EB07E6CDCB51E99D0E6F36AE84309CB8E) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/C977a9-GRQW2riFpbNUDBg/en-us_image_0000002793023812.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBA48AF1832D49E29B7BD8ED159D7BACC308ACD743BE22B5CF459D9FA30836FF) | Expands or collapses the inheritance structure. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/OwPX_TgcRDGluVCaVgLzRQ/en-us_image_0000002793023836.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C684C83399145E6432AA7CDEEDDF60570FF1E55658437CF30E57B4F005C7DFA) | Locks the current **Hierarchy** window to stay on top of the editor window. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/ZOD1jZx_QGu7n_hsaDc4wQ/en-us_image_0000002793023792.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D2CD98047140BC25ED1327A5D554F1180500E73AD8166F21E01B1072E759CEE) | Exports the inheritance structure of the selected class or interface to a text file. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/E3i1TzItQUye7fONfxjIUg/en-us_image_0000002793023822.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=160C76298BCC73C37C317F3CAE765A5B1CC31FDDB7E41DBA7F200BF9FBA940C9) | Closes the window. |

#### View Binding Relationships of ArkUI Component State Variables

Since 26.0.0, the editor allows you to view the binding relationships of state variables. Right-click the decorator or variable attribute definition and choose **Show State Variable Binding Relationship** from the shortcut menu. In the **State Variables** dialog box, view the binding relationships of ArkUI component state variables.

The following types of state variable binding relationships are currently supported:

- Binding relationship between @Provide and @Consume
- Binding relationship between LocalStorage, @LocalStorageProp, and @LocalStorageLink, or between any two of them
- Binding relationship between AppStorage, @StorageProp, and @StorageLink or between any two of them
- Binding relationship between PersistentStorage, @StorageProp, and @StorageLink or between any two of them
- Binding relationship between @State, @Prop, and @Link or between any two of them
- Binding relationship between @Local and @Param
- Binding relationship between state variables of the AppStorageV2 global UI
- Binding relationship between state variables of PersistenceV2
- Binding relationship when state variables from V1 are passed to state variables of custom components in V2
- Binding relationship when state variables from V2 are passed to state variables of custom components in V1

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/KoXeho15QxivkPhs_QK3QA/en-us_image_0000002793023788.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=5839C58B060CF94E81CD8E4D303D96A9E661EDA1B2D5E7B752955A9B17333049)

The table below describes the icons in the **State Variables** window.

| Icon | Description |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/Q5p6rpHjRXeAnwcC_8RLoA/en-us_image_0000002792863830.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=2310CE69D92D0626C953D85CFDE0A4DA6B7B5C7BD4B075CBC9316F5999CFACCA) | Refreshes all state variable relationships. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/mcZK1VUTSvG1qEBmvVSIlg/en-us_image_0000002821743763.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=554D1FC69100BBEE43B3E6B3C4294BDD9F743097011B226144F489CC06F50A72) | Jumps to the previous node. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/RZv54NRmTTGfrmfQfvmeKg/en-us_image_0000002792863876.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0B2056C03463C8317338C2624F29D21CD56F46BDC485014A813F28771E4E879) | Jumps to the next node. |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/N0qf1hAAQMGdw5KvFXJzbA/en-us_image_0000002821823773.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BAE12229BF82B426BDB8FF7D1CED833D7675ECBCE2A6DC3E9D0F05030710FAB) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/ZP6-oXcnRVGO0VeqlROqNw/en-us_image_0000002821743775.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=52449C5C43C756395FF1E1B29897A28AC5E6F8293C041EC8AF68D52E600A0A9B) | Expands or collapses state variable relationships. |

#### Enabling Inlay Hints

Since DevEco Studio 6.0.0 Beta2, enabling inlay hints during editing provides code description information such as parameter names and types, improving code readability.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/RYDcqPg_S2u3acKewb_6TA/en-us_image_0000002821823757.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=D52C14767BFA0DBF612D0181A02C3258B33966D54C0008EB8FF8102ED01BAC07)

Go to **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Editor** > **Inlay Hints**, configure and check the variable name, property, parameter, and return value types you want to display, and click **OK** for the settings to take effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/QoB0HL4ER9OOKWUgdnFElw/en-us_image_0000002792863844.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F3C7B9009DFF97746EEB0B5113FAF9A83D48B0EF15AFAB2878C14FD9519707F)

#### Copy Reference

Copy reference is supported since DevEco Studio 6.0.0 Beta2. On the editing page, select code lines or names of classes, methods, parameters, and variables, right-click and select **Copy / Paste Special** > **Copy Reference**. This will automatically copy the address of the definition. Once copied, the address can be searched in the search box that pops up by a double-press on Shift, helping you quickly locate the definition of the API.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/LMGXe9K-R1KezNgzc0sfRQ/en-us_image_0000002821743779.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DEA7A1698ABF0272651BB142BD85D56FEFAD0AAEB300F9556F2FA22C0F7B866)
