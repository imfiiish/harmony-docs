---
title: "仪器测试（Instrument Test）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-instrument-test
fileName: ide-hmos-instrument-test
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 开发自测试"
updated: "2026-11-28 01:35:27"
---
# 仪器测试（Instrument Test）

鸿蒙电脑DevEco Studio支持应用/元服务测试框架，提供测试用例执行能力，提供用例编写基础接口，输出测试结果，支持用户开发简洁易用的自动化测试脚本，支持代码覆盖率统计。当前支持Instrument Test，测试用例存放在ohosTest测试目录下，需要运行在设备上。Instrument Test支持ArkTS/JS语言。

覆盖率测试不支持开启混淆。

#### 创建ArkTS测试用例

1. 手动在ohosTest > ets > test文件夹下创建测试文件，文件名以.test.ets结尾，具体测试代码需要开发者根据业务逻辑进行开发，具体请参考自动化测试框架使用指导。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/ZqHhPDigTCW_mOTCMF4f4Q/zh-cn_image_0000002792001162.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=00F73F140A4B6991B1AC6ADA2F3BAD63164D7D1B0E8732D220BDA0496E6E69D7)
2. 在List.test.ets文件中添加创建的用例类，例如用例类abilityTest。
  ```
  import abilityTest from './Ability.test';
  
  export default function testsuite() {
    abilityTest();
  }
  ```
  - 手动创建的工程或历史工程，ohosTest > ets > test文件夹下所有文件的文件名必须以.test.ets结尾。
  - 测试文件名称应保持唯一性，并且不能使用逗号、横线、空格以及\ / : * ? “”< > | （）&等特殊字符。
  - 首次在HarmonyOS设备上运行UI测试框架需要使用命令“hdc -n shell param set persist.ace.testmode.enabled 1”使能UITest测试能力。

#### 运行测试用例

#### 运行模式

使用DevEco Studio运行测试用例前，需要将设备与电脑进行连接，将工程编译成带签名信息的HAP，再安装到真机设备上运行，具体请参考[应用/元服务运行](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-run-device)。

可以采用运行工程目录（test）、测试文件（如Ability.test.ets）、测试套件（describe）、测试方法（it）的方式来运行测试用例：

- 在工程目录中，单击右键 > 运行 '测试文件名称'，执行测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/zgrArNAwSGWCQt5x9_v0WA/zh-cn_image_0000002792001144.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=6903B731742390BFDDF191F25A2AE6D20177DF4BC89858D1379F61257460E5E4)
- 打开测试文件，单击测试套件左侧按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/6iUAe14vRq6Pzs2_5yxKgQ/zh-cn_image_0000002792001154.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2134FB5CD19890DEB13415DB16020D071FDAC0F6259D16EB35D10A54B4CB77C)
- 如果要根据自定义的配置执行Instrument Test，在创建测试用例运行任务后，点击DevEco Studio的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/CF0Vb6fuStGy5zSBYagq9Q/zh-cn_image_0000002820721117.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=54C23D78DD1E8D2C93612A2AAA60E1BE208890F28EF59A7B629A5246617493C9)图标选择测试任务，然后单击右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/A1c5N6MlRaWI3evhKAym8A/zh-cn_image_0000002820721129.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B1183A0A36FAB47559A157A786B089EB4E17DD2C7A7DBB8FE5FB7703EA91879)按钮执行Instrument Test。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/D9TDULmARDqgl7Id5p0fCw/zh-cn_image_0000002792001148.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=0160A0CEB3E79735721B91E6F2DA32FA735D8C2FEF52627FCF0C9FE13B8351F5)

执行完测试任务后，查看测试结果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/taTJj-1FSMGZ8dMfWsiYBQ/zh-cn_image_0000002792001164.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2C387A33EAD7BFC0B131A5606F3579384F7B716B0B56679EDCD2A80DDF6420E)

#### 调试模式

调试模式相比运行模式增加了断点管理功能。在断点命中时，可以选择单步执行、步入步出、进入下个断点等方式进行调试，另外可以使用线程堆栈可视化、变量和表达式可视化功能，快速定位问题。

以文件级别为例，在添加断点之后，有两种方式启动测试：

- 方式一：在工程目录中，选中文件，单击右键 > 调试 '测试文件名称'，以调试模式执行测试任务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/TTdDXE8rRvK07m0aP3KaQw/zh-cn_image_0000002791841180.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=25CA2181BEDE153C4977E1A4A99C93544E11E891F840123F37B1534EB115C605)
- 方式二：点击右上角![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/Rz1VCUkdRJ6DV3rb-UBXNA/zh-cn_image_0000002820681117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6F07B2C9EA768AD8635465535C459159A57C8E021D03E484C5079FC2007E11F)图标执行测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/fqwMynAgQdyhQFeNFw4QTg/zh-cn_image_0000002792001150.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FB547C6EF8228F4E0D84EB85C6A1CB2BE2E0C2A702EACB6A932095C42897EF6)

在断点命中时，下方将出现调试器窗口。开发者可在该窗口中进行断点管理与基础调试能力的可视化操作，在断点命中时可查看当前线程的变量和堆栈信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/gAzDTW4pSNKRTIfcoKyIKw/zh-cn_image_0000002820721123.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=855194528EA44CCDEDDF3B7D12B8C76D6140C03E4B3C37CB384EB9BDEFF1C5E5)

断点命中时，在调试窗口中将出现调试模式特有功能，如计算表达式、添加变量监视等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/J783lDeMQjSDIdH_2neWFA/zh-cn_image_0000002820721119.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=64414B359562BCB787DA755E1D406B5900668E47B04F09EFE75F492BBD5FB208)

在跳出所有断点后，测试结束，与运行模式相同，在测试窗口查看测试结果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/rxp88SLAQyqP9mAP74d81g/zh-cn_image_0000002820721111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4F491864B11B564EB91493623B308A91B99B0F6BE239DA8A8B472C883848691)

DevEco Studio支持设置调试代码类型，具体请参考[设置调试代码类型](#section386512457406)。

#### 覆盖率统计模式

源码文件的命名不可为“test.ets”、“xx.test.ets”、“test.ts”和“xx.test.ts”，该命名的文件不会生成报告。

在Instrument Test运行的基础上支持代码覆盖率统计。

可以采用运行工程目录（test）、测试文件（如Ability.test.ets）、测试套件（describe）、测试方法（it）的方式来启动代码覆盖率的统计。

以文件级别为例，有两种方式启动测试：

- 方式一：在工程目录中，选中文件，单击右键 > 使用覆盖率运行 '测试文件名称' ，执行测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/Gjf5b0wOSzWW4WqR6x1zZw/zh-cn_image_0000002820721121.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=62F04BF21DFCEF2276CA3C70FBD36DA7CEB53068C329A07CA21A479DEB5F78C1)
- 方式二：点击右上角![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/_UTS8NSkQ_uIrMP87ZRDWA/zh-cn_image_0000002791841182.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEE1F434B91B95C2261BF2652A4F9B2643FF37734D73E14B34029DB3BDDACE06)图标执行测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/QjU39o9gQKmNYzX7TWPx_w/zh-cn_image_0000002791841168.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC5E6F8EAC48D1867F7D39C59B0B9045D7FA5684D94AD02AF6CC503962B2BC00)

启动测试后，进行编译构建，构建结束后自动拉起测试窗口，测试任务结束后，窗口中会打印测试报告的路径。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/gxfHCjAmQXuJ3-4wGeL3Mg/zh-cn_image_0000002820681121.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=50783EA17D28D6557A173490886CA47BB11BFE76F4157F9E216217E2D4276ACE)

在本地找到报告后鼠标右键快速查看，打开报告，查看ArkTS代码覆盖率详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/wu4F02cWSKutv2lkw_xC3Q/zh-cn_image_0000002820721109.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=34D8CBF0893EE57444DE11155EA1C4199D43B4B438701D16D2C3FC6C12AB8FA3)

#### （可选）自定义测试用例运行任务

默认情况下，测试用例可直接运行，如果需要自定义测试用例运行任务，可通过如下方法进行设置。

1. 点击编辑器顶部![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/TVyMCdCqSQO2t5WIuSUejQ/zh-cn_image_0000002792001146.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C7F11296D6A5546E1B6F9F4BD008FBDBABD1A61D7FEB78496A17960E283FDF6)图标，选择管理配置进入配置管理界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/_ZRZkvgZT_G9HYpltmKcFQ/zh-cn_image_0000002820681103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5D3CA4DC43E55A89628C7FFC8ACA0AF4BDDC6C9DADF52DADE76D08051E13B1D)
2. 在管理配置界面，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/stuc4WgAS_i-oeRMX7VBGA/zh-cn_image_0000002820721113.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1D456D683F501D584DEF121A95991A01A9BBD748A4594A07AAB03C166BEB098)按钮，在弹出的下拉菜单中，点击Test，输入名称后点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/wYt7gxVpSJy3_pjpNBW1eQ/zh-cn_image_0000002820721107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F87153CA587E94C245FB4D718DF37421D300D5562DCB7BC3536D2BF7936187C6)图标打开配置面板。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/REYBGqHETXC2AsXPnb0YtQ/zh-cn_image_0000002792001142.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D94C7F92E6FFF305CFD265B96CA82908F1E44615F9FBE74903CEE7BD247FE47)
3. 根据实际情况，配置Instrument Test的运行参数。
  - 如果模块依赖共享包，请提前设置HAP安装方式，勾选保留应用数据，则表示采用覆盖安装方式，保留应用/元服务缓存数据。
  - 如果工程中HAP/HSP模块直接依赖其他HSP模块（如entry模块依赖HSP模块）或间接依赖其他模块（如entry模块依赖HAR模块，HAR又依赖HSP模块），在测试阶段需要同时安装模块包及其所有依赖模块的包到设备中。此时，可以勾选自动依赖，测试时会自动将所有依赖的模块都安装到设备上。该选项默认勾选。
  - 如果不涉及UI测试，勾选Only OhosTest Package，则只会推送OhosTest测试包到设备上，不会推送HAP/HSP包，可以缩短推包时间。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/HPzouszySAOzBKAzQ3dLjw/zh-cn_image_0000002792001160.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=74EA9DABF2ED682CDEC11B4FC51838E8F1980888B2486064B117E8BA80765536)

#### 使用过滤条件筛选待运行的测试用例

1. 在用例编写时，通过配置it的第二个入参，为每个用例添加过滤参数。此参数用于为测试用例添加标注，不添加则参数默认为0表示未被标注。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/Qkemr6nPS_OJJu4PCy-DFQ/zh-cn_image_0000002792001156.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=19D49D5392A6510E65C63990913F9959550F62FB696795F7DB3845BEA343C212)
2. 打开运行/调试配置窗口，在Test Args输入框中添加测试参数。例如将测试参数配置为level=1; size=medium。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/BkvKKokDQuGrt9xmEacuYA/zh-cn_image_0000002792001152.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC806C16BD1AAE0DE7624B9C457FCE03E52D6CC9210F8296EAA6CAD3FE49D478)
  | Key | 含义说明 | Value取值范围 |
  | --- | --- | --- |
  | level | 用例级别 | "0","1","2","3","4", 例如：-s level 1 |
  | size | 用例粒度 | "small","medium","large", 例如：-s size small |
  | testType | 用例测试类型 | "function","performance","power","reliability","security","global","compatibility","user","standard","safety","resilience", 例如：-s testType function |
3. 完成以上配置后，在运行此项配置对应的测试任务时，只运行过滤后的测试用例。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/qo5sOZxOQxKTgY7dz0s_1g/zh-cn_image_0000002820721115.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF769CFE8F9CCEDE57D7035E7454A26072398D6DF0E8927CDD98FD7E48B3B2DF)

#### 设置调试代码类型

打开**测试配置**窗口，点击**调试器**页签，设置调试类型。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/TfmOUC9VQ02947fZv_MZ5w/zh-cn_image_0000002791841186.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=36EC47DBA41558DAE99847445C1666C1C13E4527EFE8A111408954839663CED8)

调试类型默认为Detect Automatically，关于各调试类型的说明如下表所示：

| 调试类型 | 调试代码 |
| --- | --- |
| **Detect Automatically** | 新建工程默认调试器选项。根据工程模块及其依赖的模块涉及的编程语言，自动启动对应的调试器。 |
| **ArkTS/JS** | 调试ArkTS代码调试JS代码 |
| **Native** | 仅调试C/C++代码 |
| **Dual(ArkTS/JS + Native)** | 调试C/C++工程的ArkTS/JS和C/C++代码 |

调试C++代码时，当前模块及所有依赖的HSP模块的[Address Sanitizer配置](#section8352185341915)要保持一致，若不一致，可能无法进入C++代码的断点处。

#### ASan检测

Instrument Test针对C/C++方法提供ASan检测能力，关于ASan的介绍请参考[ASan检测](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-asan)，当前不支持JS语言。

1. 在运行/调试配置窗口，选择对应的Instrument Test，点击诊断页签，勾选Address Sanitizer选项，勾选后，测试包和源码包均开启ASan能力。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/zo4cmLbQQOaRmEP-C6nIrw/zh-cn_image_0000002820681119.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A674DF172BA0E0314E3336DD969FE45F8D7157653E033887FAE262BE3C3BEAB)
2. 如果有引用本地library，需在library模块的build-profile.json5文件中，配置arguments字段值为“-DOHOS_ENABLE_ASAN=ON”，表示以ASan模式编译so文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/PeTCttGOTeua1l0b2k-pXQ/zh-cn_image_0000002820721127.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=73D6C28FE7C055762F2BAE636DD83DB2C92F49FC78CE18A1913218FE675BD8C3)
3. 运行测试用例。
4. 当程序出现内存错误时，弹出ASan log信息，点击信息中的链接即可跳转至引起内存错误的代码处。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/vmp4HVMXT_KUCWRONnU3PA/zh-cn_image_0000002820721131.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=132FAA40D60DA003C909BA340328C4241DC3EE1C189320310106EFC4BF761C87)
