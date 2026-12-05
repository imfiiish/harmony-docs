---
title: "编译报错“Cannot read properties of undefined (reading 'split')”问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/compiling-and-building-faq-0015
fileName: compiling-and-building-faq-0015
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建 > 常见问题"
updated: "2026-10-27 03:15:25"
---
# 编译报错“Cannot read properties of undefined (reading 'split')”问题排查

**Q：当前使用的DevEco Studio版本与SDK版本不配套，导致DevEco Studio抛出异常：“TypeError: Cannot read properties of undefined (reading 'split')”，如何解决？**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/wPYjBlPbQ5SBDt4_0r2RRg/zh-cn_image_0000002772204844.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD3721D57C4ADA673C2F999FDFA9FFAAC15E249D88676E78F3640683A600ADAA)

**A**：解决措施如下：

1. 访问华为开发者官网下载最新版DevEco Studio。
2. 使用新版本DevEco Studio打开待迁移项目。
3. 根据DevEco Studio自动弹出的迁移提示进行操作。
  - 点击“Migrate Assistant”功能。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/NjddGryGRCWJ9A16Preo6g/zh-cn_image_0000002801444643.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=185D7BB5272D12AD99D87D70CCA1D2F63F58B95D04B2451955E6AAF24C595FF5)
  - 从版本列表中选择目标迁移版本。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/KjZz-GF3QCSAiwOTiOT2-w/zh-cn_image_0000002772044894.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1C2E390A6C10212B2384496EB530125B8F454F74C125554D9C9DBA76D6C2686)
  - 按照向导完成项目迁移流程。

**Q：当工程级 build-profile.json5 文件未配置工程外模块依赖，而模块级 oh-package.json5 声明了工程外模块依赖并在代码中实际引用时，编译阶段会抛出异常：“Error: Cannot read properties of undefined (reading 'split')”，如何解决？**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/-Lupx7COTJqsQw9VUpiScQ/zh-cn_image_0000002801444657.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=784102548426362E328E3E094632234836CD6394C321AF597C9FAD50C098DCDD)

**A**：解决措施如下：

1. 检查下报错子模块中所引用的依赖，确保目标模块已在工程级 build-profile.json5 文件的 modules 字段中正确声明。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/klbnNiuOQ8eLL25al0nZ6A/zh-cn_image_0000002801324795.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0BD0D5FAEFCF7B3600DF4383FEF1668085F72EDAA64C431E9383C4E3C4FB15F)
2. 确认当前子模块的 oh-package.json5 中，该模块已添加到 dependencies 依赖列表。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/-psJsVHqQqucxdPp6jeYsw/zh-cn_image_0000002772204922.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=E749005128D98E5EF62F01356443EFA6D363AE7FF2887D93B9B27C5AB0873B24)
3. 若发现配置缺失，请手动补充完整。删除项目中的 oh_modules 缓存目录，然后重新执行编译。

**Q：在HAP依赖字节码HAR进行编译的场景下，当import语句中的模块别名与dependencies中声明的别名大小写不一致时，编译系统将无法正确识别该依赖为字节码HAR，进而导致编译错误，如何解决？**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/uJ5WD5cJT6isBFzTwSLyaA/zh-cn_image_0000002772204930.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3D90379A3C71A245F99588E58B0C7E31BDAEDA59B4A03B9EFDA525F07D93B26)

**A**：请检查并确保所有import语句的模块别名与其在dependencies中的声明保持完全一致的大小写格式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/mB3pEqrITZa1ugcnit393g/zh-cn_image_0000002801444725.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=2ED8D6ADF1B607040140900082F50F93C5BA335B9111012EDDBA00992A136FB2)

**Q：在编译字节码HAR时，若将依赖配置于devDependencies下，hvigor构建系统在编译阶段不会收集devDependencies中的依赖项，导致依赖解析失败并引发编译错误，如何解决？**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/qf6fsZMWSHGTIr_LlgQzAA/zh-cn_image_0000002772044970.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=D309C3AA556E5CC026FEB256B36AA69C8E2E791D98E2743B176BD946B67C8013)

**A**：请将依赖项从devDependencies移至dependencies。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/Zu3Dc66NTXmkeJlU0IzMlQ/zh-cn_image_0000002801324813.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C361EAD5E878A60EB121B8D96EA95E18BE640B3BD3511BA190605B12457AFCE)
