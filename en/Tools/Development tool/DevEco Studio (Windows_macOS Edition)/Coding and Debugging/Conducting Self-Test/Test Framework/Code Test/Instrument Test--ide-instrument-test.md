---
title: "Instrument Test"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-instrument-test
fileName: ide-instrument-test
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Conducting Self-Test > Test Framework > Code Test"
updated: "2026-12-03 06:51:39"
---
# Instrument Test

#### Creating an ArkTS Test Case

#### Creating a Default Test Case

1. Open the .ets file of the HAP, HAR, or HSP module to be tested in the project directory, move the cursor to any position in the code, and then right-click the code and choose **Show Context Actions** > **Create Instrument Test**, or press **Alt+Enter** (**Option+Enter** on macOS) and click **Create Instrument Test** in the dialog box displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/0aN6k9b3SO-x6AZ96jCbTA/en-us_image_0000002792863508.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFEF0B61919956DCFCF4988BC1B5197FD4FECA8942703F0A01B23DF595C93FA2)
2. In the **Create Instrument Test** dialog box, set the following parameters:
  - Testing library: test type. The default value is DECC-ArkTSUnit for an ArkTS project and DECC-JSUnit for a JS project.
  - ArkTS name: name of the created test file, which contains test cases. The test file name must be unique in the project directory, and allows only letters, digits, underscores (_), and dots (.).
  - Destination package: location where the test file is stored. You are advised to store it in the test directory of the module to be tested.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/ps8MN_XESOif9kKIM5MocQ/en-us_image_0000002792863482.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=365535000E987D19F9CD8CC9C222263FFC1D3E5CF6FF8A4C0BD49AAE0FB5BDE6)
3. DevEco Studio automatically generates the corresponding test class in the **ohosTest/ets/test** directory. In the test class, DevEco Studio generates the case template of the corresponding method. You need to develop the specific test code based on the service logic. For details, see [Automated Test Framework User Guides](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkxtest-guidelines).
  - You can also manually create a test file under ohosTest/ets/test and add the corresponding test class to the List.test.ets file. All the files in the ohosTest/ets/test directory must end with .test.ets. Otherwise, "Error: Test files must end with '.test.ets'." will be displayed when the files are executed. If this occurs, click Fix. DevEco Studio automatically corrects the file names in the directory.
  - If it is your first time to run UITest on a HarmonyOS device, run the hdc -n shell param set persist.ace.testmode.enabled 1 command to enable UITest capabilities.

#### Defining Custom Ability and Resources

Since 5.0.3.403, the **ohosTest** directory in newly created projects and modules no longer includes the **testability**, **testrunner**, and resources directories by default. (These directories are retained in existing projects.) If new projects require the use of abilities or resources, you need to create them manually.

To use ability capabilities, you must also create the **testrunner** directory and the **OpenHarmonyTestRunner.ets** file.

|  |  |
| --- | --- |
| **New version** | **Old version** |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/J7PLX_TZQZWZkueSsKscBQ/en-us_image_0000002793023478.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE233B2090A3FADA4DFFF9BC830C5AD7D4669879386931AFB9634CCFDE74921E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/_qdU_oXfTte36lNBWsb1WA/en-us_image_0000002821823391.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA74F62CFB324CD8BB9EC5E816C7F174D9311BFF449DF6F69555249A1CF381AF) |

1. Create the following directories or files. After [running the instrument test case](#section1574003717165), you can view sample file contents in the **.test/*{productName}*/intermediates/src/ohosTest** directory (for DevEco Studio 6.1.0 Beta1 or later) or the **build/*{productName}*/intermediates/src/ohosTest** directory (for versions earlier than DevEco Studio 6.1.0 Beta1) of the corresponding module. *{productName}* specifies the currently effective product, which can be viewed by clicking ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/Y0FX0ONBR5OKGWF77vImVw/en-us_image_0000002793023412.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5DA50AB52B5B3472EF3A4149BF7C1365C3BD15C4D9D19A3FFE53E950456B03D) in the upper-right corner of DevEco Studio.
  - testability > TestAbility.ets
  - testability > pages > Index.ets
  - testrunner > OpenHarmonyTestRunner.ets
  - resources > base > element > color.json
  - resources > base > element > string.json
  - resources > base > profile > test_pages.json
2. Add the ability configuration fields **mainElement**, **pages**, and **abilities** to the **module.json5** file. For details about the fields, see [module.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file).
  ```
  {
    "module": {
      "name": "entry_test",
      "type": "feature",
      "description": "$string:module_test_desc",
      "mainElement": "TestAbility",                                   // Corresponds to the ability name in the abilities section below.
      "deviceTypes": [
        "phone",
        "tablet",
        "2in1"
      ],
      "deliveryWithInstall": true,
      "installationFree": false,
      "pages": "$profile:test_pages",                                 // Corresponds to the test_pages.json file under resources > base > profile.
      "abilities": [                                                  // Configuration of the ability to add.
        {
          "name": "TestAbility",
          "srcEntry": "./ets/testability/TestAbility.ets",
          "description": "$string:TestAbility_desc",
          "icon": "$media:icon",    // Ensure that the referenced resources exist.
          "label": "$string:TestAbility_label",
          "exported": true,
          "startWindowIcon": "$media:icon",
          "startWindowBackground": "$color:start_window_background"
        }
      ]
    }
  }
  ```

#### Running a Test Case

#### Performing Local Tests in Running Mode

Before running test cases, connect the device and your PC, build your project into a signed HAP, and install and run the HAP on the device or Emulator. For details, see [Running Your App on a Local Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device) or [Running Your App on the Emulator](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-emulator).

You can run all test cases in a project directory (

test

), run test cases from a file (such as

Ability.test.ets

), run all tests associated with a test suite (

describe

), and run a specific test method (

it

).

- To run test cases in a project directory, right-click the project directory and choose Run '*test file name*' from the shortcut menu.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/SuzcLFalQyCgFRioIf1NGA/en-us_image_0000002792863478.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CBBE53CE00EE8836D4C2E7C0AB125744CF0DBF6A8A537A3B4A9D1166C338B68)
- To run test cases from a file, open the file and click the green button on the left of the test suite.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/mJdqCBukQ9my_RIVwYAeyQ/en-us_image_0000002792863518.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=59357B61DBC63F08269B21B7B6DC23F632593C4CFE9933F8C95EEC635ED58A80)
- To perform an instrument test based on custom configuration, create a test case task and perform either of the following operations:
  - Choose Run > Run '*test name*'.
  - In the upper right corner of DevEco Studio, select a test task and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/tSyaXdO2ShKeEFgwoUzNMw/en-us_image_0000002792863490.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=79951BE73F7A5117574EB1AFBA2D9379F5307CC9387FCB9657E49232376138C3) on the right.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/l7YB0ZSBQouSRfDAh1mCJw/en-us_image_0000002792863486.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=7041843B9E539A511F0D2D728EEBE5FD5FF6265C2B0AF582B5CA67BC03005011)

View the test result after the test is complete.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/9Yy4RM2RT4e3vFOO845STQ/en-us_image_0000002792863468.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=93C6675F9C8FE927714F65DA872F271E708C777F398B3BD6745C122CD1E02F74)

#### Performing Instrument Tests in Debug Mode

Compared with the running mode, the debug mode provides breakpoint management. When a breakpoint is hit, you can perform single stepping, step-in, step-out, and stop-over operations as required. You can also view the thread stacks, variables, and expressions to quickly locate faults.

The following uses a test file as an example. After adding breakpoints, right-click the target file in the project directory and choose **Debug '*test file name*'** from the shortcut menu to perform a test task in debug mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/H3veVtfJTmi1b_tGzM_oqQ/en-us_image_0000002793023432.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=41DD362E6684C52BAB59AE145D7686DDF2B2F065A0ED57F5F4B1FA93A378D4D6)

When a breakpoint is hit, the **Debug** window is displayed. You can perform breakpoint management and basic debugging in this window. When a breakpoint is hit, you can view the variables and stack information of the current thread.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/7uaEkFMySI-L0feM-lNOsw/en-us_image_0000002792863514.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB2D6506AE5C796F8E6BEB0D97DE39B39B7C10EC49FD819A51E3D05AD78C7EFC)

Right-click in the code editor window. The shortcut menu shows the functions specific to the debug mode, including **Evaluate Expression**, **Run to Cursor**, **Force Run to Cursor**, **Add to Watches**, and **Add Inline Watch**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/ntYQ9-ufQ_6ZpPaBH5sZrg/en-us_image_0000002821743361.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F3D2A8128ED6307CDC3CF158B16131322766FE8E210CB2AA3E4B97698ACECF7)

After the test is complete, view the test result on the console.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/jXESkyggRAWxUfPKnkNXvw/en-us_image_0000002821743355.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=86631087635981934A52D851C1BD23C2C7DE3BBCC32A5B782F472FD742593032)

You can set the type of code to be debugged in DevEco Studio. For details, see [Setting the Debug Type](#section0164586312).

#### Performing Instrument Tests with Code Coverage

DevEco Studio provides the code coverage for instrument tests.

You can specify the local files or remote source code HAR packages to be included in or excluded from the coverage statistics. For details, see [Filtering Files for Coverage Testing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ui-test#section13756446154).

You can run all test cases in a project directory (**test**), run test cases from a file (such as **Ability.test.ets**), run all tests associated with a test suite (**describe**), and run a specific test method (**it**).

To run test cases from a file, use either of the following methods:

- Method 1: In the project directory, right-click a file and choose > Run '*Test file name*' with Coverage from the shortcut menu.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/kuGq2PtARlOcGfmyUgmhqg/en-us_image_0000002793023442.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=79AD6A784F37EE934A7B017CE4F1FA7F833EFF2A6A2E8F23914A69DAF59CF9B7)
- Method 2: In the upper right corner of DevEco Studio, select a test task and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/F_BHv292Q4u7DSU91jJOmw/en-us_image_0000002821743381.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=89E021B4886F25ADFABD41C06ABE5401841B961621378D9084ACFE15469DED75) on the right.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/5TMX05esSdOnI_mWTjVaHg/en-us_image_0000002793023466.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B288EE9C878C1F3A06FC8A54C30A8FA5506CCCE090C807F79D40D55164E541F)

After the test starts, the build process begins, and the **Cover** tab appears at the bottom. Once the build is complete, the **Cover** tab will automatically open. After the test task is finished, the path to the test report will be printed on the tab page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/LDcBdfIgSLG18ZXlHbZBSQ/en-us_image_0000002793023484.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CB0133643A5EDBB2968040F5A4084181461BCFFB9FC85AEDBDD9227F91A7D51)

Click the path link to open the report and view the ArkTS code coverage details. For details about the coverage rate, see [Viewing Coverage Reports](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ui-test#section10394362109).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/0ojBVAGiQU6RqzZPKAO_Mg/en-us_image_0000002821743429.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D6F75E2C9658BC6ADA503676D4C4F1E61347A5F03CF33E9BF76F8A7E335FA84)

On the **Cover** tab page, you can click the rerun button to re-execute the test case based on the previous settings.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/u9e_ofVYTMqN4bXwoPEC7w/en-us_image_0000002792863458.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=81E7AC0386F30390170C4B684872E796ADBDE82BC0423CE6908BAEEB7875EC7D)

#### (Optional) Customizing a Test Case Task

By default, test cases can be directly executed. To customize a test case task, perform the following steps:

1. Choose **Run** > **Edit Configurations** from the main menu on the toolbar.
2. On the **Run/Debug Configurations** page, click **+** and choose **Instrument Test** from the drop-down list.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/8JYWlHVHTQCICOvEG6aglA/en-us_image_0000002821823425.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B425230D2CECFB5E89D5EB56543D6DDDFB2A7FF9D52A5AE298CCFACF32D499E0)
3. Set parameters, and click **OK**.
  - If the module depends on a HAP, set the HAP installation mode in advance to Keep Application Data. This way, the HAP will be installed in overwrite mode, ensuring that the app/atomic service cache data is retained.
  - When your project involves HAP/HSP modules that directly depend on other HSP modules (for example, an entry module depending on an HSP module) or indirectly depend on other modules (for example, an entry module depending on a HAR module that depends on an HSP module), you must install both the module packages and all their dependencies on the device during testing. In this case, you can select Auto Dependencies, which ensures that all required dependencies are automatically installed on the device. This feature is enabled by default for convenience.
  - If UI testing is not involved, select Only OhosTest Package. This ensures that only the OhosTest package is sent to the device, omitting the HAP/HSP package. As a result, the time taken for package deployment is significantly shortened.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/79Kk6oCGQEe_vpjjplBe5Q/en-us_image_0000002821743403.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=97FDF4B6DD6B33E0713F60C5BDBD30138EFF2DC4BAEEC1BCFBAB6F5D52D153B5)

#### Filtering Test Cases

1. Set a filter parameter for your test cases via the second parameter of **it()** when writing test cases. This parameter is used to add annotations to a test case. The default value **0** indicates that the test case has no annotation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/21Hioq0NQi6R6o06EQPwAw/en-us_image_0000002821823411.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=14FAB7C09C9C41F96C508204AC3F7E05383C97B031EB8690FAD1ED6C01249E8A)
2. On the **Run/Debug Configurations** page, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/aJ80S1wRRqq20hl0DutwRg/en-us_image_0000002821743395.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=34A0531D8CF52CF93A5084EEEB48DA20CECB01B077F304D0E297405D6FBD976E) in **Test Args** and add test parameters in the **Test Args** dialog box displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/fJrgo50fRRqzM22QI1N7Mg/en-us_image_0000002821743407.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=3167ED922DA6C35A81F608D7FBAA376D3140BC98D8D1548DEB2AF2A2E2464D0A)
  For example, set **level** to **1** and **size** to **medium**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/9LOsnu1JRh-MGeLUcZJ0AA/en-us_image_0000002821823403.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=599A931C6E7E8EADD7A1557310135DEB90B6901FB143028B9075A2F157A46303)
  | Key | Description | Value Range |
  | --- | --- | --- |
  | level | Level of the test case. | 0 to 4, for example, **-s level 1**. |
  | size | Granularity of the test case. | **small**, **medium**, or **large**, for example, **-s size small**. |
  | testType | Type of the test case. | **function**, **performance**, **power**, **reliability**, **security**, **global**, **compatibility**, **user**, **standard**, **safety**, or **resilience**, for example, **-s testType function**. |
3. Run the test cases. Only the test cases that match the filter criteria will be executed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/jc4jDHH6S1ObeZ7vU0TpoA/en-us_image_0000002792863470.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E18848F885ABEB90D925D7616ED4B853F9FFA5522932D07D2D70A79802C0132)

#### Setting the Debug Type

Choose **Run** > **Edit Configurations**. In the **Run/Debug Configurations** dialog box, select **Instrument Test**, click the **Debugger** tab, and set **Debug type**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/FOWbS9Q8QpmkXx6HM3JYoQ/en-us_image_0000002821743375.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8CF61AA3B233CF35271336FC0E80038513D7A26E380F2488AD98655187E5601)

By default, the debug type is **Detect Automatically**. The table below describes the debug types.

| Debug Type | Code Type |
| --- | --- |
| Detect Automatically | Code automatically detected. The debugger is selected based on the programming languages involved in the project module and its dependent modules. If a native module is detected, both the **PandaDebugger** and **Native** debug windows are displayed; if no native module is detected, only the **PandaDebugger** debug window is displayed. |
| ArkTS/JS | ArkTS/JS. The **PandaDebugger** debug window is displayed. |
| Native | C++. The **Native** debug window is displayed. |
| Dual(ArkTS/JS + Native) | ArkTS/JS and C/C++. Both the **PandaDebugger** and **Native** debug windows are displayed. |

When debugging C++ code, ensure that the [Address Sanitizer](#section8352185341915) configuration of the current module is the same as that of all dependent HSP modules. Otherwise, the breakpoint of the C++ code may fail to be entered.

#### ASan Detection

In instrument tests, you can run ASan detection for C/C++ methods. For details about ASan, see [ASan](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-asan). This feature does not apply to JavaScript.

1. In the **Run/Debug Configurations** window, select an instrument test, click the **Diagnostics** tab, and select **Address Sanitizer**. Then both the test package and the source package will have ASan enabled.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/Es4u32OpQiaxbToLvV1z0w/en-us_image_0000002792863494.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=01382F5BD890D4CBDBCC968855D1593C855D232AD9E00B8AD3D32658D2BB44E0)
2. If a local library is referenced, set **arguments** to **-DOHOS_ENABLE_ASAN=ON** in the **build-profile.json5** file of the library module. This allows the .so file to be compiled in ASan mode.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/GfHW9q_YS0q_woqGYjfdxA/en-us_image_0000002821823415.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=22CB9E8F1EBF3C5A4C722DE49D7EDE458847E68FE71B214A5FE4440917B83EB4)
3. Execute test cases.
4. When a memory error occurs, the ASan log information will be displayed. You can click the link in the information to go to the code that causes the memory error.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/U5LVknCfSJGtWKJJ86s0NQ/en-us_image_0000002793023472.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5F0F2FC38BF24FF45A6D3DAFB26564FF9DBBE57B846A7C8F88FC35238CE98DD)

#### Testing C++ Code

As of DevEco Studio 6.0.0 Beta5, support for testing C++ code has been added, including the ability to run or debug C++ test code and collect code coverage statistics for C++.

Since the C++ test shared library (.so) cannot be executed directly on the device, it must be launched via Node-API from ArkTS/JS code to run the C/C++ test cases.

#### Running C++ Test Code

1. To create a C++ test directory, right-click the ohosTest directory and choose New > C/C++ File(Napi) from the shortcut menu. This will generate the C++ test directory under ohosTest. Taking the entry module as an example, the resulting directory structure is as follows:
  - src > ohosTest > cpp > types: a collection of C++ API description files.
  - src > ohosTest > cpp > types > libentry_test > index.d.ts: file that describes the C++ API behavior, such as the API name, input parameters, and output parameters.
  - src > ohosTest > cpp > types > libentry_test > oh-package.json5: configuration of the entry to the .so third-party package declaration file and third-party package names.
  - src > ohosTest > cpp > CMakeLists.txt: CMake configuration file, which provides CMake build scripts.
  - src > ohosTest > cpp > napi_init.cpp: file that defines C++ APIs.
  The C++ test directory generated by DevEco Studio does not include a C++ testing framework. You need to select and use an open-source testing framework.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/BLoDTE5iRDGwj_Sp7KF_Rw/en-us_image_0000002793023488.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=72AF589EC67AA78031D0B1203C01585D74C90B3A2D7176721AA5C43D306D5A98)
2. Launch the C++ test via ArkTS test cases. The example is as follows:
  ```
  // ArkTS test file Ability.test.ets
  import entryTest from 'libentry_test.so';
  export default function abilityTest() {
    describe('ActsAbilityTest', () => {
      // ...
      it('testNative', 0, () => {
        hilog.info(0x0000, 'testTag', '%{public}s', 'testNative it begin');
        let result = entryTest.runNativeTest();
        hilog.info(0x0000, 'testTag', '%{public}s', result)
        expect(result).assertContain("ended");
      })
    })
  }
  ```
3. Run the testNative test cases and check the test results.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/uQCZnwrcScK86bKIS-q8rQ/en-us_image_0000002821823419.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A6C527E8A9B399E90A51F42D635A6A748F2C77766D797C9B5D41D231C68DFA6)

#### Collecting Code Coverage

DevEco Studio does not collect C++ code coverage by default and needs to be enabled as follows:

1. Add the following code to CMakeLists.txt in the test directory to enable coverage compilation instrumentation.
  ```
  // For versions earlier than DevEco Studio 6.0.2 Beta1
  set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -fprofile-instr-generate -fcoverage-mapping")
  set(CMAKE_C_FLAGS "${CMAKE_C_FLAGS} -fprofile-instr-generate -fcoverage-mapping")
  
  // For DevEco Studio 6.0.2 Beta1 and later versions, OHOS_TEST_COVERAGE is true in coverage mode and false in debug/run mode.
  if(OHOS_TEST_COVERAGE)
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -fprofile-instr-generate -fcoverage-mapping")
    set(CMAKE_C_FLAGS "${CMAKE_C_FLAGS} -fprofile-instr-generate -fcoverage-mapping")
  endif()
  ```
2. In the **RunNativeTest** method of the **napi_init.cpp** file, call the **__llvm_profile_write_file** method to save the coverage data to the **c++_coverage.profraw** file under the **/data/storage/el2/base** path on the device. This path and file name cannot be modified. Example code is as follows:
  ```
  extern "C" {
      void __llvm_profile_set_filename(char *);
      int __llvm_profile_write_file(void);
  }
  
  static napi_value RunNativeTest(napi_env env, napi_callback_info info)
  {
      char filename[256];
      snprintf(filename, sizeof(filename), "/data/storage/el2/base/c++_coverage.profraw"); // Coverage report file path and file name, which cannot be changed.
      __llvm_profile_set_filename(filename);
      // Start the test.
      // ...
      // End the test and save the data.
       __llvm_profile_write_file();
      // ...
  }
  ```
3. Right-click the ArkTS test file and choose Run '*Test file name*' with Coverage from the shortcut menu to run the coverage test.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/U6Njd8d0QZSXzHgBYUH5mA/en-us_image_0000002821823371.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCA7E7193E0BBB504CB270115024A659983CB1AD1BF9A067A5BCA36DBA5E4884)
  After the test starts, the build process begins, and the **Cover** tab appears at the bottom. Once the build is complete, the **Cover** tab will automatically open. After the test task is finished, the path to the test report will be printed on the tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/f-JbTtjcS32BuF9HMHaNwQ/en-us_image_0000002792863448.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F874E4E7708665C8B5A4EA796FCBBA7260C62575304EF0D669167E55363CC7CE)
  Click the link to open the report and view details of C++ code coverage.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/LSbPWYjQS6qirtYNMAAqPg/en-us_image_0000002821743385.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B27A7D5783DC1F554FA3A8BE492A717DBF32A68633517D0F0E496119F601F023)

#### Running Tests via the CLI

Run the following command in the root directory of the project to perform the instrument test:

```
hvigorw onDeviceTest -p module={moduleName} -p coverage={true|false} -p scope={suiteName}#{methodName} -p ohos-debug-asan={true|false} -p patch={patchPath} -p device={SN}
```

- module: module on which the test is performed. By default, the test cases of all modules are performed.
- coverage: whether to generate a coverage report. The default value is true. When this feature is enabled (true), two reports are generated in the *<module-path>*/.test/default/outputs/ohosTest/reports directory, one in HTML format (index.html) and the other in JSON format (coverageReport.json). For details, see Viewing Coverage Reports.
  If C++ code coverage testing is enabled, a coverage report will be generated at the path: **<*module-path*>/.test/default/outputs/ohosTest/cpp_reports/index.html**.
- scope: test case, in the format of {suiteName}#{methodName}, or test suite, in the format of {suiteName} for execution. By default, all cases of the current module are executed.
- ohos-debug-asan: whether to enable ASan detection. The default value is false. This field is supported since DevEco Studio 5.1.1 Beta1.
  ASan log path: **<module-path>*/.test/default/intermediates/ohosTest/coverage_data**
- patch: (optional) path to the code patch file for incremental code coverage statistics. Only absolute paths are supported, and the file suffix must be .patch or .diff. Such files can be generated using commands such as git diff. This field is supported since version 26.0.0.
- device: (optional) device for testing when multiple devices are connected. You can run the hdc list targets command to obtain SNs of connected devices. By default, the first device returned by the hdc list targets command is used. This parameter is supported since version 26.0.1.

- When you run tests via the CLI, the product parameter cannot be configured and defaults to default.
- Multiple values of module and scope can be specified, separated by commas (,).

Path of the test result file: <module-path>/.test/default/intermediates/ohosTest/coverage_data/test_result.txt
