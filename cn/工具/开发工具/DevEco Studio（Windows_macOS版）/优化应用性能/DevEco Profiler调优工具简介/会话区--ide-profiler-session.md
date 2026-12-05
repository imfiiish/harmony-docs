---
title: "会话区"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-session
fileName: ide-profiler-session
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能 > DevEco Profiler调优工具简介"
updated: "2026-11-28 01:33:04"
---
# 会话区

DevEco Profiler左侧为会话区，可以分为三个部分。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/fEtKyEn2TOyB1a5n7IPiTg/zh-cn_image_0000002821823619.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=03DBE03048BA3B0CEA55EC629F03855C6F1B27113C357EE8A3B5ABFC165F0892)

① 调优目标选择区域。用于选择设备及要分析的应用和进程。

② 会话列表区域。

- 记录当前已创建的调优分析会话，默认显示实时监控（Realtime Monitor）任务，每个会话包含：会话名称（图例中的"Launch"）、当前状态（图例中的"Recorded"）、录制时长（图例中的"7s 605ms"）；单击列表中会话后，右侧数据区将显示具体的数据内容；会话支持拖拽方式调整顺序。
- 录制/删除会话：将鼠标悬停在图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/lpSB0z8sRcC_-mgpRzR0tw/zh-cn_image_0000002793023686.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=38AD116B9C41DCA13E13EFC8D9F943D9AEC9750C41BE78D47F88313B9680C3FA)上，会话要观测的调优对象的基本信息会以Tooltip形式展示。点击右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/F8x7Gs_MQPuWC12yzq_bKw/zh-cn_image_0000002821823625.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=67403D5662F879733C119B37D193B648234C3ED4ADF8BD5C76397B6AC3C101F9)/![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/ZYFWs4MbT8ifpMU96Elr4A/zh-cn_image_0000002793023676.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4A3F198743AE1334E0BB985768816F1BF6F2DCE45CA8F478DFC8D7BD01D7B2C)按钮，开启/停止会话录制，开发者可以操作应用复现性能劣化场景；录制完成出现![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/xuxL6r6GTFGDs_CvtQUylw/zh-cn_image_0000002793023684.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D6C36823652E5056654D34BECE881E86AA9725958B430F7ADFCAEB0BFAF45AC)图标，表示数据处于解析状态，请等待解析完成。点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/s9KnqkUGTRWf68Z9jkMMCg/zh-cn_image_0000002793023692.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=09435C44F1965F6B8CD032D8C32D652A6BD371143ADD5CA42597BC9C06FD9121)将删除该会话。

- 仅成功录制或导入的session可长期存留在任务列表中；录制失败或未启动录制的session，在设备/应用切换时自动从任务列表中清除。

- 数据导出：待数据解析完成后，会话便会进入数据展示状态，将数据可视化展示到右侧的数据区中。此时可以点击会话面板中出现的数据导出按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/tpI633sWSqeybvP8TivT0w/zh-cn_image_0000002792863718.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=B545E1BDB8D2FE5937E5FD266FD19CE799819E889AB5409F6D54684FFDB59302)，将录制到的数据导出到本地进行保存，借助这个能力，开发者可以方便地在团队内共享录制到的性能数据，也可以防止采集到的性能数据丢失。
- 智慧调优：提供智慧调优功能![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/xHvmRnlPR9KdrRdNDhIVtQ/zh-cn_image_0000002821823633.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3969B3801EFBDA65E338D2588916AD8074C5E608DDD770D1DDF33FE5B939E2C)，支持通过自然语言交互，分析并解释当前实例或项目中存在的性能问题，帮助开发者快速定位影响性能的具体原因，目前支持对Launch、Frame、Allocation、Snapshot模板进行智慧调优分析。
- 查看会话：会话区存在活跃会话和历史会话两种，活跃会话可直接看到，历史会话需要点击View Successful Sessions查看，两种会话总数量不超过15个。开发者主动选择新的调优目标后，相关会话进入历史会话。历史会话中支持删除会话和数据导出。

③ 场景化模板选择区域。

- 创建会话：DevEco Profiler提供Frame、Launch、Snapshot、Allocation、ArkUI、ComMemory、Energy、ArkWeb、Network、Concurrency、GPU、Time、CPU、FileSystem等场景化分析模板，提供对不同性能问题场景的数据分析方案，选中任意模板图标，点击下方Create Session按钮，即可创建出一个全新的会话。
- 数据导入：在③场景化模板选择区域，点击Open File按钮，即可选择数据进行导入。当前支持导入.insight，.htrace， .ftrace，.heapsnapshot，.rawheap, .sys，.perfdata，.data，.nas（包含Native Allocation数据的文件），.txt（包含Native Allocation数据的文件），.acm文件，.zip（包含.htrace、.rawheap和.binpb文件，或只包含.htrace文件）。从26.0.1版本开始支持导入.zip文件。

- 配置Profiler缓存路径：在③场景化模板选择区域，点击左上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/hv4M9JEnR-uRk639Xqow1w/zh-cn_image_0000002792863726.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C8B4E4CD5D87EE619B3F5AB3F9A69950D2D0106153858D7AA496D1F08C1705E)设置按钮，设置Profiler缓存文件的保存路径。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/h-He89xdSIiLGxzk4sJmVg/zh-cn_image_0000002821743621.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=17962AFEBAC5013BA29810C6412FDCF7281CA99F6E1436AB36A526235DE462A8)
