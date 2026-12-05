---
title: "上架预检"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/publish-testing
fileName: publish-testing
lang: cn
section: "开发与测试 > 测试 > 应用测试 > 专项测试 > DevEco Testing"
updated: "2026-08-28 06:54:24"
---
# 上架预检

#### 应用上架预检（本地）

**应用上架预检（本地）：**基于鸿蒙应用上架质量标准构建的一键式自动化测试服务，提供兼容性、性能、稳定性、UX、功耗专项基础质量的专业检测报告，帮助用户识别应用的基础质量问题。

**创建任务**

步骤1：打开DevEco Testing客户端，左边菜单栏选择“测试服务”找到“上架预检”，点击“应用上架预检（本地）”卡片，进入任务创建界面。

步骤2**：**进入任务创建界面后，配置任务参数。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/j6tx_onKTt-5c8DLAAagSA/zh-cn_image_0000002663932313.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=88564BBD9F8FBCDABE12A420F92B00203A5DA369393985260341F88F6EC36DC4)

- 任务名称：用于标识任务，系统会根据时间生成默认任务名，支持自定义修改。
- 备注信息：填写任务备注信息，便于快速筛选报告。
- 测试设备：选择待测设备，最多可选择3台相同类型的设备并发执行，提高测试效率；支持 HarmonyOS 5.0及以上版本。

任务模式分为“自定义预检”与“综合预检”。“自定义预检”可自定义选择执行的专项及参数；“综合预检”执行全部专项。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/ynEtFvnARfyL8ACe73alDg/zh-cn_image_0000002663932311.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF82492D47787598EE31DC44D12F01AB960B3B89BD5FD88CC2870501D88DDD89)

**自定义预检：**

自定义策略：选择本次测试的专项和对应的参数。

- 兼容性：选择是否测试安装卸载场景。
- 功耗：无特殊参数。
- 性能：选择启动测试次数（对应用进行启动测试）、遍历时长。
- UX：选择遍历时长。
- 稳定性：选择测试时长。
- 应用包名：选择设备中已安装的应用包名。
- 应用类别：选择应用所属的分类。
- 选择应用包：选择与待测应用相同的应用包文件用于测试静态检查项，仅支持.hap或.zip文件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/o-Z7d_3FQGeiuDl4kMdb8Q/zh-cn_image_0000002664012369.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D99A47DB4B1EEE6FB30E66E70F1C1D57DA59F6E718DF5064C5A3651A41FF1C67)

**综合预检**

- 应用包名：选择设备中已安装的应用包名。
- 应用类型：选择应用所属的分类。
- 选择应用包：选择与待测应用相同的应用包文件用于测试静态检查项，可选.hap、.zip文件。

步骤3**：**配置完成后，点击创建任务按钮开始测试。

**测试执行**

创建任务后，将会跳转到执行页，执行测试环境初始化操作。初始化完成后，开始检测应用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/i237dz7VTv2IS2NM8eqS5Q/zh-cn_image_0000002633533234.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACA97C8BE5FBA95586945A4A7887CB068156E563BA73AC464BD0AEB3D004F190)

测试页面支持查看各测试项以及测试状态。每个测试完成后，点击查看按钮可以查看各测试项详情。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/VCZqvY4ZQ7y4ab-R8oYgsA/zh-cn_image_0000002633533236.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9CE1C855BAC1A4263D574A498E49563E49541A12EAD65B582E7385B7A4A82FC)

**测试报告**

测试报告：任务信息包含：任务名称、任务类型、测试时间等。点击打开目录按钮可导出报告。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/3kzbVSVRRU6LYURja8AlIA/zh-cn_image_0000002664012361.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D8AC1145C8DCAA88E929ECE3EFC702F9C92E73C7B715B32F8D634C56514F817)

应用信息：包含应用名称、版本等信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/UbsAlMMOT7WzCALLdKWc6g/zh-cn_image_0000002633693146.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=22A1EE2702C8AD53C672D75B064DECF77A3174EB3AD0FEEE0FAC425F0D687203)

测试总览：专项测试的基础质量满足度与总体测试结论。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/vjYTsqH5RJG6frd-wT4ZfQ/zh-cn_image_0000002633693152.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0507DC10FF36EF5D44732DD3DF93B908E01B567A60113F28077902781BF240B)

测试详情：专项测试结果详情。

**兼容性测试：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/8HI2dLFxScOjSyJsyaTRHw/zh-cn_image_0000002664012365.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCAA9EC7756681917F7F95CB7AFEAD51EDCE7793AEF875FB51B410F46182376F)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/PyVqQoO_S9GKwLrwOtHR2A/zh-cn_image_0000002633693144.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6A7CDD131ED0B2309042BEC8BAA39AB5D1FB1C87F8D81B9C5C0C1128AB67072)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/KDHRc6o5RG-Yejj6uTw8FQ/zh-cn_image_0000002663932309.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DD80D26DDB001E49380FCFF7E60AC874B27DAD2654A06D82E64042090BF428D)

**功耗测试：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/G4ZKO1jrT0uuUhrNuii-Ig/zh-cn_image_0000002664012367.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC7ADA6C726650FDF34A156B7841404B3874D008DE66CC66713028F10AA5D0E7)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/vtizDevfRA6pay0vxI3HXA/zh-cn_image_0000002633533228.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=554C47756F5AC4F150641256B87BF130684B4C0B9B3ADB59CEA81E423E63F981)

**性能测试：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/WfqFW2BSRNWzsIL7touslA/zh-cn_image_0000002633533232.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=11C8F35A2FE6D5A0BD19554694CC675A31405D2D16734C39CD64ACB6535D222A)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/Al9agZnrTxmuW2wiyOHjrw/zh-cn_image_0000002633693142.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C036B9286FCAAE6A916A8E804B1DFE0CA250DF729E1E11E4EB9FE29E6DA049C)

**UX测试：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/5llPPsErQeyfasgSFCVg_A/zh-cn_image_0000002664012363.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D53B294E0DD2570953618EBEF83EE04E9ABC31A0051FC298086249987C7A795)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/ORygYx_dRAq5t7TRqWHN5w/zh-cn_image_0000002663932307.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=38C138B5A90244B429583E215B46A676B5EF2D1BBAD6F671F6E51514CD422C6B)

**稳定性测试：**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/FJ9YFfWDT7ukIBp53KvTsQ/zh-cn_image_0000002633693148.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=094D5A014943132717ADFF9B6DD3E4030A37C9FF8A5F62ADB5B17EB7D3F06D07)

更多测试服务详情，请前往DevEco Testing客户端->测试服务->上架预检->应用上架预检（本地）->任务创建页->测试指南中查询。
