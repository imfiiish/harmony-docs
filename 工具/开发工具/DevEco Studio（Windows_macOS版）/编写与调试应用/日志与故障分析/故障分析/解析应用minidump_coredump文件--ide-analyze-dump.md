---
title: "解析应用minidump/coredump文件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-analyze-dump
fileName: ide-analyze-dump
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 日志与故障分析 > 故障分析"
updated: "2026-11-28 01:33:52"
---
# 解析应用minidump/coredump文件

从26.0.0版本开始，DevEco Studio支持对应用minidump/coredump文件进行解析，展示堆栈信息，帮助开发者快速定位问题。

#### 获取dump文件

- minidump文件：获取方式请参考OH_HiAppEvent_SetEventConfig接口说明。
- coredump文件
  1. 应用需要在module.json5中配置ohos.permission.ALLOW_COREDUMP权限，配置方式请参考声明权限。
  2. 在2in1设备的任务管理器中右键应用进程，选择创建转储文件。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/CFFW63QsSSybXXU4SmVZOA/zh-cn_image_0000002793023912.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=61F30CB7AB849E22096700472AC0AFF8E924F87CF45A210D0C16317269E71C5F)
  3. 创建成功后，会提示coredump文件的保存位置。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/bRsFGCX4SDmhexWDO0Um8w/zh-cn_image_0000002793023910.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8727130758E69A0D83E07053888A90D6F0EAA6DD38A2EDB321373D38F0F57A25)

#### 解析dump文件

1. 打开DevEco Studio的Log窗口，点击AnalyzeDump页签打开界面，选择要解析的dump文件和带调试信息的so目录（默认是模块下的build/{product}/intermediates/libs/{target}/{abi}，其中product和target默认是default，{abi}是设备CPU架构类型，如arm64-v8a），点击Start Analyze开始解析。
  应用产生的dump，需要借助同一次构建生成的so文件中的符号信息才能解析。若使用源码变更后重新构建生成的so目录，可能会因符号不一致导致解析结果不准确或解析失败。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/zzaUjImVR2u2ssDQmSnXiQ/zh-cn_image_0000002821823857.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=92A20CEA75D61B46E23232957DDEDD25724A066A03E188F5B9E301844AB8552A)
2. 等待解析成功后，默认会展示异常线程和对应的堆栈，展开堆栈可查看变量信息，支持切换查看不同线程的堆栈，点击堆栈中的超链接可以跳转到对应的源码。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/8-v_o51ATLSCcY20wZopWQ/zh-cn_image_0000002821823863.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=82384BAFE825F0E579490D7569C23AEE22FE5311FA76CE1F46A6FB6B5AEFFFE1)
3. 支持查看指定地址的内存，填写内存地址，点击View即可查看。也可以直接右键点击变量查看内存。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/RxLEZ5QsSO2dEqToVv0mbw/zh-cn_image_0000002821823859.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=93888323BD786D0F4DEF5728BE8295EB9F3BED0C562D17F8F90F000B1E81DAAB)
  点击**Settings**，可设置进制、偏移量和展示的内存字节数量。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/vsGgZWupQICSFZRm33ICHg/zh-cn_image_0000002793023914.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=591D61B559FB8797C67AD5DDAB202DA08AC3186A80EA66E735868255CFB322AF)
