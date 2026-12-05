---
title: "编译元服务"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/compile-atomic-service
fileName: compile-atomic-service
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 获取ASCF开发工具 > ASCF插件 > ASCF DevEco Studio Plugin"
updated: "2026-11-27 07:15:05"
---
# 编译元服务

开发者点击右上角运行按钮，就可以自动编译运行元服务。重新构建也会重新编译元服务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/8luPEWdZT9-Q3iGqul9fLw/zh-cn_image_0000002825599437.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=D43A7BF44DF9B68ECBC9437A5DC0657D473874A5DF712C4FDAA6D41D4F845CAC)

#### ASCF构建产物说明

ASCF构建后会将ascf/ascf_src的内容编译到entry/src/main/resources/rawfile，分包编译到ascf_build目录下。

然后使用hvigor，在release模式下将项目编译为APP包（默认保存位置为build/outputs/default/AscfTodo-default-signed.app）。在debug模式下将项目编译为HAP/HSP（如果存在分包，主包默认保存位置在entry/build，分包默认保存位置在ascf_build/subPkgName/build下面的HAP和HSP）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/hEh2loe7QyaAL4JXAMTSoQ/zh-cn_image_0000002825519471.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=061A6643B9E1059DA594D8F878479F60585F91D343628414D922AA599D4A07FC)

- ASCF构建产物为HarmonyOS元服务的HAP/HSP/APP包，产物遵循HarmonyOS的[注意事项](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-compile-build)。
- 请注意代码资产保护。ascf/ascf_src目录编译时会被打包进rawfile产物中，由于构建产物中包含JS源码，因此请勿将敏感信息存放在该目录下。
- 以debug模式构建的包中的js默认会包含sourcemap内容，可以使用命令行指令中devtool参数关闭。请勿将debug包发给不信任的人，避免源码泄露。

控制编译元服务的行为，可以通过修改项目根路径下hvigorfile.ts文件中plugins字段的ascfPlugin方法中添加参数。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/YkQPo3SQSX6iNf0G64vTJw/zh-cn_image_0000002797159472.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5933510B329460C701BD08C00F8523B101C463AA385CCFE4C96BB153A998C4F)

使用参数可以参考[命令行指令选项](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/run-ascf-cli#命令行指令选项)。

compilerOptions参数表示编译模式，默认为babel模式，目前还支持swc模式。

skipAscfCompile参数可以跳过hvigor插件编译，防止覆盖命令行编译的结果。
