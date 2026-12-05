---
title: "托管代码到实时服务器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-codehosting-realtime-server-0000002361510732
fileName: gameobe-codehosting-realtime-server-0000002361510732
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > 实时服务器开发指导"
updated: "2026-10-26 08:59:21"
---
# 托管代码到实时服务器

代码开发及本地调试完成后，需将代码托管到联机对战的实时服务器上。同时，在实时服务器的运行过程中，您还可以随时在HarmonyOS 开发者中心查看服务器的运行日志。

#### 上传代码到实时服务器

1. 在联机对战服务页面，选择“实时服务器 > 托管实时服务器”。
2. 点击“生产环境”对应“操作”列的“上传代码”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/xnbgiNuDS22sSfoPuXvoHg/zh-cn_image_0000002542719627.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=472519D5B448870EBDA80355D1E77F18EAAD349D384BD81C0ADD127BD342A17E)
3. 自定义一个服务名称（长度64的字符串），选择开发语言，点击“选择文件”上传您的index.js文件（最大支持3MB）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/B2Ayj2TCRgOaDBrr-PgiBw/zh-cn_image_0000002395350841.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D26E8D31A5F5166D2BAE04491B6134F8369908F93E3E72368B1DBAA2494DD20)
4. 点击“部署”，即可查看到部署结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/Sjqh6upfR6q6UVlqxK313A/zh-cn_image_0000002361511036.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0944FE6383D1E51341AA70A5096FED4819F886EB9EBA89F02C97A2F65E7A9D3)

#### 查看运行日志

当前，日志功能需人工开通，可通过联系企业QQ：2851508860 / 2851508868进行申请，您需要向华为运营人员提供项目ID信息。

1. 在联机对战服务页面，选择“实时服务器 > 托管实时服务器”。
2. 点击“生产环境”对应“操作”列的“查看日志”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/UGvcJ35ZSt2sMU8xxvS7gQ/zh-cn_image_0000002542599613.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=52AF56C97CA4A79C0A1B88B43BF10B53DDA740844F8A5ECF3D8945E1B7D55792)
3. 跳转到相同项目下的“云监控 > 日志服务”页面，在下拉选项中选择“云函数”，即可查看日志详情。您还可以通过右上角的时间筛选，查看不同时间段的数据，具体操作请参考日志服务。
  实时服务器日志中的message（消息内容）格式为“productId|message”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/XXjixJ1VTIOsgqcdJtfB2w/zh-cn_image_0000002510959664.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=2631000FA410D6E198FF2B5C9F83EEE0B6E4EE281697BF25B9964BCA32B15912)
