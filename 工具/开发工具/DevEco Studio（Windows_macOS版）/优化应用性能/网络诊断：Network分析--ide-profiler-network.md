---
title: "网络诊断：Network分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-network
fileName: ide-profiler-network
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能"
updated: "2026-11-28 01:32:35"
---
# 网络诊断：Network分析

#### 功能介绍

DevEco Profiler提供Network模板，帮助用户在应用运行过程中查看HTTP协议栈网络信息和网络流量信息，HTTP协议栈包括请求分段耗时和请求具体内容，方便对网络问题进行调优。请求耗时按照以下五种阶段进行划分：DNS 解析、TCP连接、TLS连接、请求等待、接收响应，分别展示在各阶段的耗时，可以针对性的优化时延问题。同时，详情信息将展示每个请求中携带的信息，包含Request、Response侧及其携带的Header、Body、Cookie信息，方便网络问题定位。

Network模板支持的泳道包括：Network Traffic、Network Request、User Trace、ArkTS Callstack、Callstack。本文介绍Network Traffic、Network Request泳道，其他泳道的详细信息请参考对应模板内容。

- User Trace、ArkTS Callstack、Callstack泳道的介绍请参考基础耗时：Time分析。

- 任务分析前，需创建Network分析任务并录制相关数据，操作方法可参考性能问题定位：深度录制，或在会话区选择Open File，导入历史数据。
- 当前Network模板任务仅支持对Network Kit接口中Request 类型接口进行录制和调优。
- 由于隐私安全政策，已上架应用市场的应用不支持录制Network分析模板。

#### 查看网络流量消耗信息

点击**Network Traffic**泳道，可在下方数据区查看录制过程中发生的网络流量消耗情况。

- Summary区域可以查看按照网络接口（Network Interfaces）维度统计每个类型的流量消耗，展示信息包含平均下行流量、下行总流量、下行数据包数、网络接口、平均上行流量、上行总流量、上行数据包数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/z9PnAN3mQ-aw9xgdShabSQ/zh-cn_image_0000002792862662.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=0168B4A97145FFE189C4B6531D4717DCD95FD25D72B026CB4A9F997245CC4467)
- Details区域将展示按时间戳排序的周期上报的网络数据，每个网络数据包含上报时间戳、持续时间、下行流量、下行流量包数、网络接口、上行流量、上行流量包数。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/5cwvYvS6Tuu_vCGJHjHggg/zh-cn_image_0000002793022626.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=F444ECA3621338EDC30E9371B4B08D4CCA2A610E4B3203B15F3317EFBA5C4057)

#### 查看网络请求各阶段耗时

点击**Network Request**泳道，可在下方数据区查看录制过程中发生的网络请求数量变化。

- Summary区域可查看按照域名（Domain）维度统计展示网络请求耗时，展示信息包含域名、线程名称、数量、平均耗时、最大耗时、DNS解析/TCP连接/TLS连接/等待响应/接收数据平均耗时、DNS解析/TCP连接/TLS连接/等待响应/接收数据最大耗时。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/I0oPv1akSF6ipS4wENmKDQ/zh-cn_image_0000002821822565.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=5303CA98B76BB3F231D94E5216D5FF0B6EA8202AB5ED0EB7609544A2C9DF889B)
- 选择任意Domain，Details区域将展示请求该Domain的所有网络请求耗时，展示信息包含请求ID、线程名称、请求url、重定向url、IP地址、总耗时、DNS 解析耗时、TCP连接耗时、TLS连接耗时、等待响应耗时、接收响应耗时、请求类型、状态码、使用的版本。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/Eo3fg6a1S9a08rI8Lc5bBg/zh-cn_image_0000002821822563.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6684BC8C025000B988BE91E3A0314013076A69ADAE1172175CDD789707CD873)
  选择Details中某条数据，泳道区域将以虚线框展示其耗时方块，右侧**More**区域展示该请求的Request Headers、Response Headers、Response Body。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/9cmnUAqGS5yZlXXpqWV1nA/zh-cn_image_0000002821822567.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C11383463959A928C302001BC7DB597762087C92CE53A4EABE081795B44FF2D)
  定位到可能造成网络卡顿的网络请求，点选其耗时方块，可以看见该请求各阶段耗时。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/BnkqDVUZTo-9AScY_7kM1Q/zh-cn_image_0000002793022634.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=63BD5FE9E8948654763429AA369687D7DC71D552C5858A600E234F4571EA4DBE)

#### 分析启动过程网络问题

DevEco Profiler的Network分析任务，提供了启动过程网络问题分析能力，协助开发者解决启动过程的网络问题。

针对调测应用的当前运行情况，DevEco Profiler对其做如下处理：

- 如选择的是已安装但未启动的应用，在启动该分析任务时，会自动拉起应用，进行数据录制，结束录制后可正常进入解析阶段。
- 如选择的是正在运行的应用，在启动该分析任务时，会先将应用关停，再自动拉起应用，进行数据录制，结束录制后可正常进入解析阶段。

具体操作方法为：在任务列表中单击Network任务后的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/yIwgJhy1QMevttgi60akxg/zh-cn_image_0000002821822573.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=2043CF2D771E9E109AB9A131F8F99D9DEAB0A294643D2B7B2B7E289BC4F6F32B)按钮。

在分析结束后，呈现出的数据类型以及相应的处理方法，与非启动过程的分析相同。
