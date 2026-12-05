---
title: "灰度采集"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-gray-scale-collect-0000002619401669
fileName: agc-help-apms-gray-scale-collect-0000002619401669
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 配置管理"
updated: "2026-11-10 08:32:04"
---
# 灰度采集

灰度采集支持圈选故障设备，精准采集故障日志，帮助开发者定位线上问题，适用于需要获取详细故障信息的场景。页面提供创建任务、查看进度和分析故障日志的能力。

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 在左上角的应用列表中选择对应应用/元服务。
3. 左侧导航栏选择“质量和运维 > APMS >配置管理”，进入配置管理主界面。
4. 选择“灰度采集”页签，进入灰度采集管理页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/IY9QGL9FQh2zSj3XTFJnCA/zh-cn_image_0000002815547987.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=87D2CBAE66A6E536860BEC09A9D0BF43B071C03E2FCB8FA1D5EEFC34C19E05E6)
  以下为灰度采集页面对应的筛选条件说明：
  |  |  |
  | --- | --- |
  | **参数** | **说明** |
  | 故障类型 | 支持采集的故障类型，包括： RSS_LEAK：RSS内存泄漏故障JS_LEAK：ArkTs OOM故障FD_LEAK：FD内存泄漏故障GPU_LEAK：GPU内存泄漏故障ION_LEAK：ION内存泄漏故障 |
  | 应用版本 | 应用的版本号 |
  | 设备型号 | 设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro” |
  | 系统版本 | 系统软件版本标识 |
  | 开始时间 | 灰度采集任务的创建时间 |
  | 结束时间 | 灰度采集任务的结束时间 |
  | 计划采集数据 | 计划采集的故障日志数量 |
  | 已采集数量 | 当前已经采集到的故障日志数量 |
  | 状态 | 灰度采集任务执行状态，包括： 已创建：灰度采集任务已经创建成功，等待下发到故障设备已停止：开发者手动停止灰度任务采集中：灰度采集任务已经下发到故障设备采集成功：灰度采集任务已采集到预期故障日志份数，自动停止任务采集失败：灰度采集任务未采集到预期故障日志份数，自动停止任务 |
  | 操作 | 可以对灰度采集任务执行的动作，包括： 终止：主动停止灰度采集任务智能分析：查看故障日志分析结论 |

使用灰度采集功能，需要开发者提前在应用中适配并启用灰度功能，具体配置方法请参见“[性能分析服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/performance-analysis-kit)”。

#### 创建灰度采集任务

1. 点击右上角的“创建任务”按钮，创建新的灰度采集任务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/mEfk7awDTBSS0AxnWMWRFw/zh-cn_image_0000002815539459.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=B729A33654AA41E44C6DD1E953178307443CEF0A7C13824F9417100D4980EFE7)
2. 选择需要分析的“故障类型”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/VJrBzjshSYeflZ2SU4nGww/zh-cn_image_0000002786340418.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=23F97A15C31DB39F26B0211DD073480801A82003595B7AD70E6860A375887634)
3. 如需精准的圈选故障设备，可以补充“应用版本”、“系统版本”、“设备型号”信息。
4. 故障日志默认采集10份，支持调整采集日志份数，最大允许采集20份故障日志。
5. 通过“采集时间”设置灰度采集任务的生效时间，最长时间7天。

- 每个应用只允许有一个灰度采集任务在运行中，如果新建灰度采集任务，需要确保历史灰度采集任务已经结束。
- 每个应用每周最多允许下发3次灰度采集任务，超过3次会创建失败。

#### 查看灰度采集任务状态

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/IwIxWgtYS46gWBSnQSu5hw/zh-cn_image_0000002814362531.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE610C7A73F705449109B6B8A0E3F6A219C5602368071C48094BCDC4C6A80A54)

- 在列表中可以查看灰度采集任务执行进度。
- 点击“刷新”按钮，可以刷新任务进度，查看采集故障日志的份数。
- 点击操作栏的“终止”按钮可以提前终止当前灰度采集任务。
- 如已采集到故障日志，点击操作栏的“智能分析”按钮可以查看故障日志分析结果。

#### 分析灰度采集任务故障日志

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/8b1LaGuaRliooEdnyWD4kg/zh-cn_image_0000002785125822.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFF0F0CF181E9808AE09B235979B84CF21850C496A87C8CA84DF90527B351D45)

点击操作栏的“智能分析”按钮可以查看详细故障日志分析结果。

详细的故障分析请参见“[故障分析](https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-resourceleak-fault-analysis-0000002577660984)”介绍。

#### 创建灰度采集调试任务

调试任务仅在灰度采集特性的调试阶段使用，无法在商用环境中使用。

1. 点击右上角的“创建调试任务”按钮，创建灰度采集调试任务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/TBtGdndLTne8QWZLAZ_dog/zh-cn_image_0000002786348892.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BD1D76D406B21D49423E76892A609321070F39E45847EE5AD0C565E6E1B7134)
2. 选择需要分析的“故障类型”。
  - 如需精准的圈选调试设备，可以补充“应用版本”、“系统版本”、“设备型号”信息。
  - 调试任务故障日志默认仅采集1份日志。
  - 通过“采集时间”设置灰度采集调试任务的生效时间，最长时间7天。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/eIRVfIdqTqeg8CXjVf4Uxg/zh-cn_image_0000002815377517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F70378C7DD0F8449B30A126BC0972D541916906956763881BCFD0230091E9EE)
3. 提交创建调试任务后，可以查看参与调试设备总数，以及符合当前调试任务被圈选的设备数量。以此判断是否有调试设备被选中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/TB7X3jbvTAGhdAyODVAaBQ/zh-cn_image_0000002786507346.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB6350A86D16C770B41EBD928D31F2EFEDFC679B168253682481223A04C031CF)
4. 预览确认后，可以查看调试任务的执行状态，并能够提前终止调试任务，或查看已完成调试任务的故障日志。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/3lTqMfbYQDKik2KbD1dKmA/zh-cn_image_0000002815386893.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=657F2E6328A043EF581DC436EF45261F4AD27DF7DFF593BCCA449250DC25AEC5)

- 应用侧集成灰度采集特性，针对HiRetrievalConfig的参数userType，只有设置为“DEBUG”时应用调试设备才会被选中，作为被下发应用灰度调试任务的设备。
- 按照调试设备参与执行先后顺序，应用灰度调试任务只会圈选符合条件的最近5台调试设备。
- 如果3个月内HiRetrievalConfig的参数userType设置成“DEBUG”的调试设备绝对数量大于100台，则任务会创建失败。通过修改userType值或是退出应用灰度，可以减少注册的调试设备数量。
