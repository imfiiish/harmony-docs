---
title: "Local Test"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-local-test
fileName: ide-local-test
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Conducting Self-Test > Test Framework > Code Test"
updated: "2026-12-03 06:51:43"
---
# Local Test

Currently, testing of C/C++ methods and system APIs is not supported.

#### Creating a Local Test Case

1. Open the .ets file of the HAP, HAR, or HSP module to be tested in the project directory, move the cursor to any position in the code, and then right-click the code and choose **Show Context Actions** > **Create Local Test**, or press **Alt+Enter** (**Option+Enter** on macOS) and click **Create Local Test** in the dialog box displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/uvqay_jdTGehgtlNbnS85A/en-us_image_0000002821823575.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC41A55F628C5704BBFCA9E10F1E75103443430E86E4934641F6E4FAECFB93C3)
2. In the **Create Local Test** dialog box, set the following parameters:
  - Testing library: test type. The default value is DECC-ArkTSUnit.
  - ArkTS name: name of the created test file, which contains test cases. The test file name must be unique in the project directory, and allows only letters, digits, underscores (_), and dots (.).
  - Destination package: location where the test file is stored. You are advised to store it in the test directory of the module to be tested.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/6P0BSLZJST2YPRXU30b_uQ/en-us_image_0000002793023610.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=400633FE5EADD1C802AE4005E74D2D0A7495019708D6B2147D93F14AE40F02FB)
3. DevEco Studio automatically generates the corresponding test class in the **test** directory. In the test class, DevEco Studio generates test case templates for involved methods. You need to develop test code that complies with your service logic. For details, see [JsUnit User Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines).
  You can also create a test case under the **test** directory and add the corresponding test class to the **List.test.ets** file.

#### Running Local Test Cases

#### Performing Local Tests in Running Mode

You can run all test cases in a project directory (**test**), run test cases from a file (such as **Index.test.ets**), run all tests associated with a test suite (**describe**), and run a specific test method (**it**). The test entries are as follows:

|  |  |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/sk4akPLpS3uHjycLDxsBsg/en-us_image_0000002793023616.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BFC97619DCE8B0EA997EDF64B6CB0CBE655E88F4B1DAE6EB97CF98FC3316F69) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/u2W3m2XISbaxxKoG66FvPw/en-us_image_0000002793023630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=BED144C3EE91E802EA73364C262906A1DECA33B0B36461228FBDABEA33CBD590) |
| Directory entry | Test file entry |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/68nwMorCQPOSNamukrDdgA/en-us_image_0000002792863642.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB6D0A6604DAEA37EAB575B5C1B63B0FB7AC5DFDD4D83299F03FA2B8A06DB5D2) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/IhMX7k1vSU2prKGeWImotA/en-us_image_0000002821743579.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=3686291FED4867A7593DF6EEDB423FC2D2FD9225502E6BD1FE79A9167606FC87) |
| Test suite entry | Method entry |

The following uses a test file as an example. In the project directory, right-click the target file and choose **Run '*test file name*'** from the shortcut menu.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/GeLk8W6eSjOQ49U_b1Uoow/en-us_image_0000002793023620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=56138F680888A14F5A7A732603EE7333D2538241805BD31D76FC44FB08A7AF80)

You can also perform a local test as follows:

- Choose Run > Run '*test name*'.
- In the upper right corner of DevEco Studio, select a test task and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/bSr1lEX-TEGST6taqkZAVw/en-us_image_0000002792863674.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C50FC55F9E6BDCB2C108A437D78F3E51C01A067CF880E2113E9D450C0B5C9D50) on the right.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/vunEnNG3RiiRWM_VEr7BoA/en-us_image_0000002821823563.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=36D5BC77E3A0A6954DE496A105596FEEE0AC3C2ECBE49F18C12C0FD42D34E71D)

View the test result after the test is complete.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/NRXtkHq6RWa7Pojl5KHvJw/en-us_image_0000002792863660.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E15DF4B85F03F3FCD47C155DC57793FE22AB188DE59115C8925AEDAEAD2ACD7)

#### Performing Local Tests in Debug Mode

Compared with the running mode, the debug mode provides breakpoint management. When a breakpoint is hit, you can perform single stepping, step-in, step-out, and stop-over operations as required. You can also view the thread stacks, variables, and expressions to quickly locate faults.

The following uses a test file as an example. After adding breakpoints, right-click the target file in the project directory and choose **Debug 'Test file name'** from the shortcut menu to perform a test task in debug mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/yhQLtyeFR36h_2jWqzncbg/en-us_image_0000002793023626.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=783FDAA98F3FDAF68AF0B15DC5DF3821E42D04D43252B503D905D1450C130458)

When a breakpoint is hit, the **Debug** window is displayed. You can perform breakpoint management and basic debugging in this window. When a breakpoint is hit, you can view the variables and stack information of the current thread.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/an2YRIJNSB63K58LxzMDnA/en-us_image_0000002821743553.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C795D8B46AEFD54BBBE866539A9D2EBA02F6E0E45B33DEA99F5A3C9E70D0FEE1)

Right-click in the code editor window. The shortcut menu shows the functions specific to the debug mode, including **Evaluate Expression**, **Run to Cursor**, **Force Run to Cursor**, **Add to Watches**, and **Add Inline Watch**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/YswMsfSVTIeEJTN8QRzEiQ/en-us_image_0000002821743581.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAA12A6066E40F98845BD8E4DB368DAF87B208FDD8606C1E09E46213EA7CC01C)

After the test is complete, view the test result on the console.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/iYfGa80lS_C0DQ5q22zReQ/en-us_image_0000002793023604.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=08429EEB97335447C658D78CFA6979B50BB43F0397F13C6699A2DD2384DCC6A2)

#### Performing Local Tests with Code Coverage

DevEco Studio provides the code coverage for local tests. Currently, only ArkTS projects are supported.

You can specify the local files or remote source code HAR packages to be included in or excluded from the coverage statistics. For details, see [Filtering Files for Coverage Testing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ui-test#section13756446154).

As with test cases without coverage, test cases with coverage can also be started from various entries. For example, to start a test case from a test file, use either of the following methods:

- Method 1: In the project directory, right-click a file and choose > Run '*Test file name*' with Coverage from the shortcut menu.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/Jxt9OuxMQr2aKDJOyHDKBw/en-us_image_0000002821743585.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5347895040C93A64AB5E32FAB95DA698974BBD775AEFFC6AAA70B39D8B3A5C4)

- Method 2: In the upper right corner of DevEco Studio, select a test task and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/vBCnxjTRTQemTlS1J4CZnQ/en-us_image_0000002821823577.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=65BB0A09887EE735755B4F1345A0585693FEFD0D8EB4C05B4937C0590025CFE4) on the right.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/JeMScDcKR02UE7pVOIxBPQ/en-us_image_0000002792863670.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=64F75D34ECBA725BBC4FDD9543C0414B0C99A597AFA192817A4EDA9C08CAEC33)

After the test starts, the build process begins, and the **Cover** tab appears at the bottom. Once the build is complete, the **Cover** tab will automatically open. After the test task is finished, the path to the test report will be printed on the tab page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/ZQqRq-LrQW-W_ntB_L0xPg/en-us_image_0000002821823561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8865489C002AD409ED3BA64C19E4DE82BF9074D08C1316B83A0A39C211C6B76A)

Click the path link to open the report and view the code coverage details. For details about the coverage rate, see [Viewing Coverage Reports](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ui-test#section10394362109).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/mw2HFFsYRRSTKLFM6QfElg/en-us_image_0000002793023622.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7D4D14AEC6B76DE876DBCD861B70D08202DC47532C76ADFD96982B5E552C99C)

On the **Cover** tab page, you can click the rerun button to re-execute the test case based on the previous settings.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/W1Y0Qm9xR6SVay6R_CpbYg/en-us_image_0000002792863676.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=38FF5D31B05D363B533422972FA4DC4F6F1304092793E5F16CB884F15CB99900)

#### (Optional) Customizing a Test Case Task

By default, test cases can be run directly. To customize a test case task, perform the following steps:

1. Choose **Run** > **Edit Configurations** from the main menu on the toolbar.
2. On the **Run/Debug Configurations** page, click **+** and choose **Local Test** from the drop-down list.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/-iX1Kw7dT_iMhmHlmyshrQ/en-us_image_0000002821743547.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BF203B370F881C62763D2361439E86627539AE8CB5EB0EA3789B70A65ADCE9C)
3. Set parameters for the task, and click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/ypQIgRJVSe-zV0Y4S-43Gw/en-us_image_0000002821823567.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2012AC7074593903EE881886FF55A8D0ECE5EF11E8CFD5BEF291659D6CE790B9)

#### Running Tests via the CLI

Run the following command in the root directory of the project to perform the local test:

```
hvigorw test -p module={moduleName} -p coverage={true | false} -p scope={suiteName}#{methodName} -p patch={patchPath}
```

- module: module on which the test is performed. By default, the test cases of all modules are performed.
- coverage: whether to generate a coverage report. The default value is true. When this feature is enabled (true), two reports are generated in the *<module-path>*/.test/default/outputs/test/reports directory, one in HTML format (index.html) and the other in JSON format (coverageReport.json). For details, see Viewing Coverage Reports.
- scope: test case, in the format of {suiteName}#{methodName}, or test suite, in the format of {suiteName} for execution. By default, all cases of the current module are executed.
- patch: (optional) path to the code patch file for incremental code coverage statistics. Only absolute paths are supported, and the file suffix must be .patch or .diff. Such files can be generated using commands such as git diff. This field is supported since version 26.0.0.

- Multiple values of module and scope can be specified, separated by commas (,).
- The command cannot be executed on Linux.

Path of the test result file: <module-path>/.test/default/intermediates/test/coverage_data/test_result.txt
