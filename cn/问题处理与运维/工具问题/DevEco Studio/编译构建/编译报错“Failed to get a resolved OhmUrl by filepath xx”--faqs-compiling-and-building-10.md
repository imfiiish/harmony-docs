---
title: "编译报错“Failed to get a resolved OhmUrl by filepath xx”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-10
fileName: faqs-compiling-and-building-10
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:14:43"
---
# 编译报错“Failed to get a resolved OhmUrl by filepath xx”

- 场景一：
  **问题现象**
  如果工程在本地可编译成功，压缩后拷贝到其他环境中再打开该工程编译构建失败，提示 “ERROR: ArkTS:ERROR Failed to get a resolved OhmUrl by filepath xx”。
  **解决措施**
  该问题源于工程中存在oh_modules目录。由于oh_modules中包含软链接，压缩后软链接失效，导致在其他环境中编译时无法找到对应的文件。
  删除工程中的oh_modules，执行File > Sync and Refresh Project。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/ItiKNsAEQuCgMyUoiU_N5Q/zh-cn_image_0000002654837783.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC5C4B2FF4F0ED9E8702750D55CBFEA55790369FB7BC4097F0DB4C4BEE273AB4)
- 场景二：
  **问题现象**
  当配置第三方包依赖时，如果将依赖配置到devDependencies，而源码中又引用了这些依赖中的 API，会导致编译失败。例如，第三方包@hms-security/ucs-appauth将依赖@network/gr配置在devDependencies中，源码中使用了@network/gr的 API 时，编译会失败，提示错误信息：“ERROR: ArkTS:ERROR Failed to get a resolved OhmUrl by filepath xxx”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/2X5vpAOZTOGFerjYwSdThQ/zh-cn_image_0000002624478476.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E9C9795C91290EB4E84C0FF35EAC403E74E87C4AB4830DFF8E2CD2265E50847)
  问题确认
  1. 进入上面标黄色的源码文件中，可以看到依赖有红色告警信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/t7yy4yNHR9y0UUIPo5j1dA/zh-cn_image_0000002654797837.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=B52B34E91DBD22CE992753A7FF29DBA5116582E4B70690C19E70E1A2B4B7D92C)
  2. 进入包下的oh-package.json5文件，查看依赖配置为devDependencies。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/pGSsGdSgS_6CxDAm_F3tMw/zh-cn_image_0000002624638382.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=53E66E6E7B0AA42B20E7874D665CAA0A81A0273B5FAC3CB64AFE242500D5469B)
  **解决措施**
  - 向开发团队建议：运行时的依赖不应配置在devDependencies中。
  - 在依赖上层引入对应的devDependencies中的第三方包规避此问题。

- 场景三：
  **问题现象**
  DevEco Studio编译失败，提示“ERROR: ArkTS:ERROR Failed to get a resolved OhmUrl by filepath xxx”。
  **问题确认**
  检查工程目录下的build-profile.json5文件中modules字段配置的srcPath路径是否与实际路径不同，以及是否存在大小写不一致的问题。
  **解决措施**
  将build-profile.json5文件中modules字段的srcPath路径与真实路径保持一致。
- 场景四：
  **问题现象**
  工程A以相对路径引用了工程B的模块，这种引用会导致报错。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/lTyw8bKbRxqGbzVauZG9kg/zh-cn_image_0000002654837785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=69BF246EBA7B9F62512F664803C5080254F33537659635A2A06CEE8B6666A1F4)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/ssExB4c6QOez26Fb8-6KlA/zh-cn_image_0000002624478478.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=42FA733C0597742BF3CB4AC476C8F1B70041386BBFE00747FB934BAA30170856)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/Zi6-aAT_SGCLVX4Lmbb9kg/zh-cn_image_0000002654797839.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=12C9CCC86633C3CEFD24AA79379C8A876BEA947797D566689F9843E99A746EBF)**处理措施**
  - 将工程B的har转换为工程A的一个模块引用。
  - 把工程B的har提前打包，在A中 以.har的方式引用。
  - 上传到仓库，以版本号的方式引用。
- 场景五：
  **问题现象**
  DevEco Studio编译失败，提示“Error Message: Failed to get a resolved OhmUrl for 'hvigor\_ignore\_xxxxx' imported by xxx”。
  **处理措施**
  如果hvigor_ignore_xxxxx所在的模块是一个har模块，需要排查oh-package.json5中是否存在“"packageType": "InterfaceHar"”，如果存在，请删除“"packageType": "InterfaceHar"”。
  如果hvigor_ignore_xxxxx所在的模块是一个hsp模块，需要排查${模块路径}\build\default\cache\default\default@CompileArkTS\esmodule\${debug/release}\filesInfo.txt文件中是否存在hvigor_ignore_xxxxx路径，如果存在，可将hvigor_ignore_xxxxx路径所在的模块或包添加到当前编译模块oh-package.json5的dependencies中临时规避。
- 场景六：
  **问题现象**
  DevEco Studio编译失败，提示“Failed to get a resolved OhmUrl for‘xxx’imported by‘yyy’”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/BOmzgbyyQoSeZZEe5VFtLg/zh-cn_image_0000002624638384.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF1A1F44DA2D59BE90853BFD21F3008F175811131D44B96D23B8CB416BFC9B73)
  **问题确认**
  1. 检查yyy所在模块是否为字节码HAR，并查看工程级build-profile.json5的useNormalizedOHMUrl是否为true（缺省默认值为false）。如果为true，则默认构建字节码har。
  2. 如果yyy模块是字节码har，请检查xxx依赖是否已配置在工程级oh-package.json5的dependencies中，但未配置在yyy模块级oh-package.json5的dependencies中。
  **处理措施**
  - 将xxx依赖配置到yyy模块oh-package.json5的dependencies中。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/zviYiCiOQle5tdM5JMr-og/zh-cn_image_0000002654837789.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE2D5AA17053BF1656F423ECCC1242F7872D9D8D7A78AAD4FFC1F46805F8B304)
  - 将yyy模块改为非字节码har，在模块级build-profile.json5文件中添加byteCodeHar字段并设置为false。

- 场景七：
  请确认当前使用的DevEco Studio和SDK版本是配套的，点击菜单栏**Help > About DevEco Studio**，**Help > About HarmonyOS SDK**分别查看DevEco Studio和SDK版本，版本配套关系请参考[版本概览](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/overview-502-release)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/Srz_5jUlSh6XpXIMFxU_lQ/zh-cn_image_0000002624478480.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA4025E11760283228CF8219E13803599EB36243A241E41D5A26574D863B1D56)
- 场景八：
  **问题现象：**
  DevEco Studio编译失败，提示“ERROR: ArkTS:ERROR failed to execute es2abc ERROR: ArkTS:ERROR Failed to get a resolved OhmUrl by filepath xxx”。
  **处理措施**
  该问题由工程中引用了非标准模块目录（目录内无module.json5）引起，如下图所示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/lJf5gYycQ2auul0j3U6sSg/zh-cn_image_0000002654797841.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=E79C39BC785D3206D456E5C542CB35329F50F5DD1B4D764F7D9BA0C94C644C9F)
  请新建Static Library模块，并将utils/common里面的代码迁移至Static Library模块内，并使用HAP引用HAR方式进行模块间引用。
