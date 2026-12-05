---
title: "仪器测试（Instrument Test）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-instrument-test
fileName: ide-instrument-test
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 测试框架 > 代码测试"
updated: "2026-11-28 01:34:10"
---
# 仪器测试（Instrument Test）

#### 创建ArkTS测试用例

#### 创建默认测试用例

1. 在工程目录下打开待测试模块（支持HAP、HAR、HSP模块）下的ets文件，将光标置于代码中任意位置，单击**右键 > Show Context Actions****> Create Instrument Test**或快捷键**Alt+Enter****（macOS为Option+Enter）> Create Instrument Test**创建测试类。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/5D-0_aDXSyye-COejLAE7g/zh-cn_image_0000002792863508.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=885D35F1357C5EF756E0BB1B9DEFC525A463E5AF6089F985A6E3D602A49E9EBE)
2. 在弹出的Create Instrument Test窗口，输入或选择如下参数。
  - Testing library：测试类型，默认为DECC-ArkTSUnit，JS语言默认为DECC-JSUnit。
  - ArkTS name：创建的测试文件名称，测试文件中包含了测试用例。测试文件名称要求在工程目录范围内具有唯一性，仅支持字母、数字、下划线（_）和点（.）。
  - Destination package：测试文件存放的位置，建议存放在待测试模块的test目录下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/-89DCGHmS2SD-1kMet7_Fg/zh-cn_image_0000002792863482.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFEA8B3212B6DFCEDAF7913BE6436D810279FA350B237EF62ABB4662C56F1D30)
3. DevEco Studio在ohosTest/ets/test目录下自动生成对应的测试类。在测试类中，DevEco Studio会生成对应方法的用例模板，具体测试代码需要开发者根据业务逻辑进行开发，具体请参考[自动化测试框架使用指导](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/arkxtest-guidelines)。
  - 您也可以手动在ohosTest > ets > test文件夹下创建测试文件，手动创建后，需要在List.test.ets文件中添加创建的用例类。手动创建的工程或历史工程，ohosTest > ets > test文件夹下所有文件的文件名必须以.test.ets结尾，否则将在运行时弹窗提示“Error: Test files must end with '.test.ets'.”请点击Fix按钮，DevEco Studio将自动对ohosTest > ets > test目录下的文件名进行修改。
  - 首次在HarmonyOS设备上运行UI测试框架需要使用命令“hdc -n shell param set persist.ace.testmode.enabled 1”使能UITest测试能力。

#### 自定义Ability和Resources

从5.0.3.403版本开始，新创建的工程/模块的ohosTest目录下默认不创建testability、testrunner和resources目录，历史工程仍保留这些目录，如果新工程需要使用ability或resources能力，需要开发者自行创建。

如果需要使用ability能力，需要同时创建testrunner目录及OpenHarmonyTestRunner.ets文件。

|  |  |
| --- | --- |
| **新版本** | **历史版本** |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/0TCtkrBFSdyn7PATiqsPEg/zh-cn_image_0000002793023478.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8F222881D225EB11D6A6E53A8F3F24E3027A2AF892D900350BD331EF184EDB7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/s9yoKsMaReKAV75KByiCLA/zh-cn_image_0000002821823391.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=14C84D7DA572B73B72D3A1723D1C9DBE877F3AC5EE3FBAF5085EED81A9FEFD38) |

1. 创建以下目录或文件，文件内容示例可在[运行Instrument Test测试用例](#section1574003717165)后，在对应模块的.test/{productName}/intermediates/src/ohosTest（DevEco Studio 6.1.0 Beta1及以上版本）或build/{productName}/intermediates/src/ohosTest（DevEco Studio 6.1.0 Beta1以下版本）下查看，其中productName是当前生效的product，可以通过点击DevEco Studio右上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/PQ-xKlVqQUq96g40zqFXnQ/zh-cn_image_0000002793023412.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F3EB54D14327B9ECAF75E9E66043EDF4908E3B17085958E0A521B6AE096555B)图标进行查看。
  - testability目录 > TestAbility.ets文件
  - testability目录 > pages目录 > Index.ets文件
  - testrunner目录 > OpenHarmonyTestRunner.ets文件
  - resources目录 > base目录 > element目录 > color.json文件
  - resources目录 > base目录 > element目录 > string.json文件
  - resources目录 > base目录 > profile目录 > test_pages.json文件
2. 在module.json5文件中补充ability配置字段mainElement、pages、abilities，关于字段的具体说明请参考[module.json5配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)。
  ```
  {
    "module": {
      "name": "entry_test",
      "type": "feature",
      "description": "$string:module_test_desc",
      "mainElement": "TestAbility",                                   // 对应下方abilities中的ability name。
      "deviceTypes": [
        "phone",
        "tablet",
        "2in1"
      ],
      "deliveryWithInstall": true,
      "installationFree": false,
      "pages": "$profile:test_pages",                                 // 对应resources目录 > base目录 > profile目录 > test_pages.json文件。
      "abilities": [                                                  // 添加的ability的配置信息。
        {
          "name": "TestAbility",
          "srcEntry": "./ets/testability/TestAbility.ets",
          "description": "$string:TestAbility_desc",
          "icon": "$media:icon",    // 确保引用的资源都存在
          "label": "$string:TestAbility_label",
          "exported": true,
          "startWindowIcon": "$media:icon",
          "startWindowBackground": "$color:start_window_background"
        }
      ]
    }
  }
  ```

#### 运行测试用例

#### 运行模式

使用DevEco Studio运行测试用例前，需要将设备与电脑进行连接，将工程编译成带签名信息的HAP，再安装到真机设备或模拟器上运行，具体请参考[使用本地真机运行应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-run-device)或[使用模拟器运行应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-run-emulator)。

可以采用运行工程目录（test）、测试文件（如Ability.test.ets）、测试套件（describe）、测试方法（it）的方式来运行测试用例：

- 在工程目录中，单击右键 > Run '测试文件名称'，执行测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/pId1APUYTDOyEO5Z8A0EHA/zh-cn_image_0000002792863478.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=60A70FF0B49D9D9472DD7B254467F6413AE68CAAC1BC55F623F28DCA28BF0BC9)
- 打开测试文件，单击测试套件左侧按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/p8U65urFR12dRD9Hv7IdgA/zh-cn_image_0000002792863518.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DF491FEF8FD5BD882C16BD9EE78ADE2357CA82600DE32C568FCF885784323D4)
- 如果要根据自定义的配置执行Instrument Test，在创建测试用例运行任务后，通过如下方式的其中之一，执行Instrument Test：
  - 在工具栏主菜单单击Run > Run '测试名称'。
  - 在DevEco Studio的右上角，选择测试任务，然后单击右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/w0HxkleSSyGJtAua5ZhLpA/zh-cn_image_0000002792863490.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=37C9D0CDC424EAA33E27F2F98DB4B36448D39ECAA20BAFD6D735B2A18FE6EAC0)按钮，执行Instrument Test。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/VwLbUUSFSUuBnmfhWCfbdA/zh-cn_image_0000002792863486.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF375C0D56D25BA125DAAE21C1A597264A815B099EE1AED78729E6A12071F2E0)

执行完测试任务后，查看测试结果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/sJ4AmF1XQNauL246_Dq7RQ/zh-cn_image_0000002792863468.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=80C202D3040E74CE5EEFD0253C0B3830FAC480D86059BE816F1DB4F2CCDCC2DC)

#### 调试模式

调试模式相比运行模式增加了断点管理功能。在断点命中时，可以选择单步执行、步入步出、进入下个断点等方式进行调试，另外可以使用线程堆栈可视化、变量和表达式可视化功能，快速定位问题。

以文件级别为例，在添加断点之后，在工程目录中，选中文件，单击**右键 > Debug '测试文件名称'**，以调试模式执行测试任务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/iAkMLRxrSJ-soghtbp42fA/zh-cn_image_0000002793023432.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=352DD5ACD8343F313FDBAE5A943CE04DACB0A18A1C63801B8F89AE3E4DA6E1D9)

在断点命中时，下方将出现Debug窗口。开发者可在该窗口中进行断点管理与基础调试能力的可视化操作，在断点命中时可查看当前线程的变量和堆栈信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/ZGHXn00uQFa9WTjHtDnZGQ/zh-cn_image_0000002792863514.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=42A5639BFAD3B76FC4506563CDD9B1C59C8AE1DCC4E8CBC640372CE4DC4AC4FA)

断点命中时，在代码编辑器窗口单击右键，在弹出的菜单中将出现调试模式特有功能，如计算表达式、添加变量监视等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/4scM4_SBSuCOCce1X31hDA/zh-cn_image_0000002821743361.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE85CF541B32CE6902F8AA6E7582C1F2E17FAFBDDF6248FC3A532C86D68F7956)

在跳出所有断点后，测试结束，与运行模式相同，在测试窗口查看测试结果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/qPwSFmq-Seu67wcy50EihQ/zh-cn_image_0000002821743355.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=57A874A22BAD5BD63468B1E438168D941EBA525B46DEE553FEC6976220A8D9BC)

DevEco Studio支持设置调试代码类型，具体请参考[设置调试代码类型](#section0164586312)。

#### 覆盖率统计模式

在Instrument Test运行的基础上支持代码覆盖率统计。

开发者可以自定义参与覆盖率测试的本地文件或远程源码har包，具体配置方法请参考[配置覆盖率过滤文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ui-test#section13756446154)。

可以采用运行工程目录（test）、测试文件（如Ability.test.ets）、测试套件（describe）、测试方法（it）的方式来启动代码覆盖率的统计。

以文件级别为例，有两种方式启动测试：

- 方式一：在工程目录中，选中文件，单击右键 > Run '测试文件名称' with Coverage，执行测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/PPA5hTb6TjaSe6Lm1X5yQQ/zh-cn_image_0000002793023442.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=96BD4B270620132C24F9E5F00A69063DE71152F3F6C078C90AAFD8EAFC8D7B42)
- 方式二：在DevEco Studio的右上角，选择测试任务，然后单击右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/Cks7fQR1TuOo7Lhr6IrjBw/zh-cn_image_0000002821743381.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=05AFFFD2D12C5289663CE4588055A6FBE435273E8E785872776473DC441EC9FB)按钮，执行测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/pG1MRaGdRJOdgV_CvkL_nQ/zh-cn_image_0000002793023466.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=B13B4D25D6526244F4598B2DCA2996F8207D152523E47C12EFEE5393C1D89A1D)

启动测试后，进行编译构建，底部将出现Cover窗口，构建结束后自动拉起Cover窗口，测试任务结束后，窗口中会打印测试报告的路径。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/zMXuF12MQoehXxAy1tCGYQ/zh-cn_image_0000002793023484.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF910EF7FC60EBD936614BFC890A62FD4DC27ADB52F3D86B345323CD829BB651)

点击链接可打开报告，查看ArkTS代码覆盖率详情，关于覆盖率的计算方式请参考[查看覆盖率报告](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ui-test#section10394362109)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/kOefU17USBO2cFhKZVmDVA/zh-cn_image_0000002821743429.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=D77A3BDD48BA940CD40C9B78D2599B67A8C7E5056B1C2D32E7FA5F38DFF7C5B9)

在Cover窗口中，单击rerun按钮可以按照之前的设置，重新执行覆盖率用例。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/cLKW8b2xRGivDk8-1IGU_g/zh-cn_image_0000002792863458.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=158AA520B1CACBC769D0676D473F090A7D13D7D106A7A1480B6713B79DFA3864)

#### （可选）自定义测试用例运行任务

默认情况下，测试用例可直接运行，如果需要自定义测试用例运行任务，可通过如下方法进行设置。

1. 在工具栏主菜单单击**Run** >**Edit Configurations**进入Run/Debug Configurations界面。
2. 在**Run/Debug Configurations**界面，单击+按钮，在弹出的下拉菜单中，单击Instrument Test。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/8O1CdwKVRO6Qv5sel4e07Q/zh-cn_image_0000002821823425.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=68DB056CAE360723B68F7B5E0285E1A7C25FD608C2BAD17208E20A0B57FA7A83)
3. 根据实际情况，配置Instrument Test的运行参数。然后单击**OK**，完成配置。
  - 如果模块依赖共享包，请提前设置HAP安装方式，勾选“Keep Application Data”，则表示采用覆盖安装方式，保留应用/元服务缓存数据。
  - 如果工程中HAP/HSP模块直接依赖其他HSP模块（如entry模块依赖HSP模块）或间接依赖其他模块（如entry模块依赖HAR模块，HAR又依赖HSP模块），在测试阶段需要同时安装模块包及其所有依赖模块的包到设备中。此时，可以勾选“Auto Dependencies”，测试时会自动将所有依赖的模块都安装到设备上。该选项默认勾选。
  - 如果不涉及UI测试，勾选“Only OhosTest Package”，则只会推送OhosTest测试包到设备上，不会推送HAP/HSP包，可以缩短推包时间。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/IVQaw3NuQO6aeiGygOUAfA/zh-cn_image_0000002821743403.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A9396EA54B458AF2E3325BA4ADDBE07D873A835DEB1D36870ACC2766D0040BC)

#### 使用过滤条件筛选待运行的测试用例

1. 在用例编写时，通过配置it的第二个入参，为每个用例添加过滤参数。此参数用于为测试用例添加标注，不添加则参数默认为0表示未被标注。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/TkRHKLB6S6yQGwfsMvTkNw/zh-cn_image_0000002821823411.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBDD1C8322DCA4020DA6479C2A94D20284EDAB9E2C18CEDDF04C28A81DF4F2BA)
2. 打开**Run/Debug Configurations**窗口，点击Test Args![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/YSM30iLfT7W9TaXpefGygA/zh-cn_image_0000002821743395.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CFC657A223E005991228069438F18D7D3C15CD4D60EBF96EE2695DFD36C1512)，打开**Test Args**界面，添加测试参数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/zIctqYGZRAKtW2u41J63RQ/zh-cn_image_0000002821743407.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA1A702C004698F1F8EE64638D0F10156E9D944001EED762A4AAAAF675A2E4D3)
  例如将测试参数配置为level=1, size=medium
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/Dms4kx-sRreEuw349FoXRA/zh-cn_image_0000002821823403.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=748D1D1294369194A8E5306E7390977F5AA1AE4DDE671F91457691035F4456C6)
  | Key | 含义说明 | Value取值范围 |
  | --- | --- | --- |
  | level | 用例级别 | "0","1","2","3","4", 例如：-s level 1 |
  | size | 用例粒度 | "small","medium","large", 例如：-s size small |
  | testType | 用例测试类型 | "function","performance","power","reliability","security","global","compatibility","user","standard","safety","resilience", 例如：-s testType function |
3. 完成以上配置后，在运行此项配置对应的测试任务时，只运行过滤后的测试用例。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/KqKyVKesS1C2Adliqm_tFg/zh-cn_image_0000002792863470.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FA083608CD70AEEFFE39728F7F8BEA5B40ADE84CB19CB45A2F8C820B4AD1140)

#### 设置调试代码类型

点击**Run > Edit Configurations**，打开**Run/Debug Configurations**窗口，选择Instrument Test，点击**Debugger**页签，设置Debug type。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/bxl_1MVEQ6iibSyrDaXn_Q/zh-cn_image_0000002821743375.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AEF73A7EC5D1D1F8BCEE1F5B72AA7B69B9DE8236E502612638FF4098143591E)

调试类型Debug type默认为Detect Automatically，关于各调试类型的说明如下表所示：

| 调试类型 | 调试代码 |
| --- | --- |
| Detect Automatically | 自动检测。根据工程模块及其依赖的模块涉及的编程语言，自动启动对应的调试器。 如果检测到是Native模块，出现两个调试窗口（PandaDebugger、Native）；如果不是Native模块，只出现PandaDebugger调试窗口。 |
| ArkTS/JS | 只调试ArkTS/JS，只出现PandaDebugger调试窗口。 |
| Native | 单独调试C++，只出现Native调试窗口。 |
| Dual(ArkTS/JS + Native) | 支持ArkTS/JS和C++混合调试，出现两个调试窗口（PandaDebugger、Native）。 |

调试C++代码时，当前模块及所有依赖的HSP模块的[Address Sanitizer配置](#section8352185341915)要保持一致，若不一致，可能无法进入C++代码的断点处。

#### ASan检测

Instrument Test针对C/C++方法提供ASan检测能力，关于ASan的介绍请参考[ASan检测](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-asan)，当前不支持JS语言。

1. 在运行/调试配置窗口，选择对应的Instrument Test，点击**Diagnostics**页签，勾选**Address Sanitizer**选项，勾选后，测试包和源码包均开启ASan能力。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/jgosVl3vRwaDCCl5Pz_Fpg/zh-cn_image_0000002792863494.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEB2C24685263EFDE2D54630BD9966290B111D7D4BC76BD2528409FC82C53518)
2. 如果有引用本地library，需在library模块的build-profile.json5文件中，配置arguments字段值为“-DOHOS_ENABLE_ASAN=ON”，表示以ASan模式编译so文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/XCM2nYq1QWeMlF0kyHKd6g/zh-cn_image_0000002821823415.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C93CB6D70ECBB50988083120F13CD2C2E8CD9101C320E0929420A8E690CFCD9)
3. 运行测试用例。
4. 当程序出现内存错误时，弹出ASan log信息，点击信息中的链接即可跳转至引起内存错误的代码处。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/IQtO9CLcQGKVzvbptRwWNA/zh-cn_image_0000002793023472.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFE93509A1F18EFC673BA300808F813A927DEBEAC80A0003FE6699667D8CC6BC)

#### 测试C++代码

从DevEco Studio 6.0.0 Beta5版本开始，支持对C++代码进行测试，包括运行/调试C++测试代码、对C++代码进行覆盖率统计。

由于C++的测试so无法直接在设备上运行，需要通过Node-API的方式拉起，即通过ArkTS/JS语言拉起C/C++测试用例。

#### 运行C++测试代码

1. 创建cpp测试目录，鼠标右键单击ohosTest目录，选择New > C/C++ File(Napi)，在ohosTest下生成cpp测试目录，以entry模块为例，目录结构如下。
  - src > ohosTest > cpp > types：用于存放C++的API接口描述文件。
  - src > ohosTest > cpp > types > libentry_test > index.d.ts：描述C++ API接口行为，如接口名、入参、返回参数等。
  - src > ohosTest > cpp > types > libentry_test > oh-package.json5：配置.so三方包声明文件的入口及包名。
  - src > ohosTest > cpp > CMakeLists.txt：CMake配置文件，提供CMake构建脚本。
  - src > ohosTest > cpp > napi_init.cpp：定义C++ API接口的文件。
  DevEco Studio生成的cpp测试目录中不包含C++测试框架，需要开发者自行选择开源测试框架使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/SOxw2cMFT5-PVIBsWn0qFQ/zh-cn_image_0000002793023488.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=425350AAF267C33282EDB25A68BA910594BFF009548440267C712105388D6440)
2. 通过ArkTS测试用例拉起C++测试，示例如下。
  ```
  // ArkTS测试文件Ability.test.ets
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
3. 运行testNative测试用例，查看测试结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/RAsyY0V7QnW1n2DMuZKiug/zh-cn_image_0000002821823419.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6B81CD4A2EB96F548A8B0DE165E4F90AE945E1DE97BE0BACB1AF6B092266F0A)

#### 收集代码覆盖率

DevEco Studio默认不收集C++代码覆盖率，需要通过以下方式开启。

1. 在测试目录下的CMakeLists.txt中添加以下代码，开启覆盖率编译插桩能力。
  ```
  // DevEco Studio 6.0.2 Beta1之前版本
  set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -fprofile-instr-generate -fcoverage-mapping")
  set(CMAKE_C_FLAGS "${CMAKE_C_FLAGS} -fprofile-instr-generate -fcoverage-mapping")
  
  // DevEco Studio 6.0.2 Beta1及以上版本，OHOS_TEST_COVERAGE在覆盖率模式下为true，在调试/运行模式下为false
  if(OHOS_TEST_COVERAGE)
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -fprofile-instr-generate -fcoverage-mapping")
    set(CMAKE_C_FLAGS "${CMAKE_C_FLAGS} -fprofile-instr-generate -fcoverage-mapping")
  endif()
  ```
2. 在napi_init.cpp文件的RunNativeTest方法中，调用__llvm_profile_write_file方法，将覆盖率数据保存到设备的/data/storage/el2/base路径下的c++_coverage.profraw文件中，该路径和文件名不可修改，示例代码如下。
  ```
  extern "C" {
      void __llvm_profile_set_filename(char *);
      int __llvm_profile_write_file(void);
  }
  
  static napi_value RunNativeTest(napi_env env, napi_callback_info info)
  {
      char filename[256];
      snprintf(filename, sizeof(filename), "/data/storage/el2/base/c++_coverage.profraw"); // 覆盖率报告文件路径和文件名，不可修改
      __llvm_profile_set_filename(filename);
      // 开启测试
      // ...
      // 结束测试，保存数据
       __llvm_profile_write_file();
      // ...
  }
  ```
3. 运行覆盖率测试，选中ArkTS测试文件，单击右键 > Run '测试文件名称' with Coverage，执行测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/eYaRC49BRsGBsIH70MbkUA/zh-cn_image_0000002821823371.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=6466E154A0E67BF47DF0F052F626CE9A3DDC2AF4829555A443A8142E23F314B0)
  启动测试后，进行编译构建，底部将出现Cover窗口，构建结束后自动拉起Cover窗口，测试任务结束后，窗口中会打印测试报告的路径。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/ji5I_05GTIa4UQmONl3CVQ/zh-cn_image_0000002792863448.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=41E0314BB9C0D61D39FC77839247F38DF1EFE3E64DC096CAE1ED2A0CF32A3D79)
  点击链接可打开报告，查看C++代码覆盖率详情。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/nM4fnXUUTSasCfc2xXfaYQ/zh-cn_image_0000002821743385.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=941709553C7685644D461B7D182478E4AB1EE800D9E4EAF4CE6E602952E10393)

#### 使用命令行执行测试

通过命令行方式执行Instrument Test，在工程根目录下执行命令：

```
hvigorw onDeviceTest -p module={moduleName} -p coverage={true|false} -p scope={suiteName}#{methodName} -p ohos-debug-asan={true|false} -p patch={patchPath} -p device={SN}
```

- module：执行测试的模块，缺省默认是执行所有模块的用例。
- coverage：是否生成覆盖率报告，缺省默认是true，在<module-path>/.test/default/outputs/ohosTest/reports路径下生成两份报告，一份是html格式（index.html），一份是json格式（coverageReport.json），具体参考查看覆盖率报告。
  如果开启了C++代码覆盖率测试，会生成C++代码的覆盖率报告，路径：<module-path>/.test/default/outputs/ohosTest/cpp_reports/index.html
- scope：格式为{suiteName}#{methodName}或{suiteName}，分别表示测试用例级别或测试套件级别的测试，缺省默认是执行当前模块的所有用例。
- ohos-debug-asan：是否启用ASan检测，缺省默认是false。从DevEco Studio 5.1.1 Beta1版本开始支持。
  ASan日志路径：<module-path>/.test/default/intermediates/ohosTest/coverage_data
- patch：可选参数，指定代码补丁文件路径，用于统计增量代码覆盖率。仅支持绝对路径，后缀必须为.patch或.diff，可以通过git diff等命令生成。从26.0.0版本开始支持。
- device：可选参数，用于连接多个设备时指定某个设备进行测试。设备的SN号可以通过命令hdc list targets获取。缺省时会使用hdc list targets命令返回的第一个设备。从26.0.1版本开始支持。

- 通过命令行执行测试时，不支持配置product，默认为default。
- 多个module和scope之间用逗号隔开。

测试结果文件：<module-path>/.test/default/intermediates/ohosTest/coverage_data/test_result.txt
