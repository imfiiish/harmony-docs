---
title: "部署函数"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-deployfunc
fileName: agc-harmonyos-clouddev-deployfunc
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 端云一体化开发 > 开发端云工程 > 开发云侧工程 > 开发云函数"
updated: "2026-11-28 01:35:10"
---
# 部署函数

完成函数代码开发后，您可将函数部署到HarmonyOS 开发者中心，支持单个部署和批量部署。

单个部署仅部署选中的函数，批量部署则会将整个“cloudfunctions”目录下的所有函数同时部署到HarmonyOS 开发者中心。

下文以部署单个函数“my-cloud-function”为例，介绍如何部署函数。

1. 右击“my-cloud-function”函数目录，选择“Deploy 'my-cloud-function'”。
  如需批量部署多个函数，右击“cloudfunctions”目录，选择“Deploy Cloud Functions”即可部署该目录下所有函数。如“cloudfunctions”目录下同时存在云函数和云对象，云函数和云对象将会被一起部署到HarmonyOS 开发者中心。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/B0bwn2ZSQi2wZeskPDcd5A/zh-cn_image_0000002179498368.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=105A50CF4D5A6412FCB15FE70BC5B020CA29596CAE4D7ED257182839F3995FAF)
2. 您可在底部状态栏右侧查看函数打包与部署进度。
  请您耐心等待，直至出现“Deploy successfully”消息，表示当前函数已成功部署。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/ygqAVWvSQ5C-BzrUCvuuFg/zh-cn_image_0000002179498360.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=269982B01CF422E28DC5CFE9017C4C7562B0990DA7B705F2FF9171EF7CB15198)
3. 在菜单栏选择“Tools > CloudDev”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/zQofPwLYQVyDMAa43aw7Uw/zh-cn_image_0000002214858997.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D2C3C2CE919A6B6B41D6C30E1AADC780469119BA07572217C2FE8BBEE968C6A)
4. 在打开的CloudDev面板中，点击“Serverless > Cloud Functions”下的“Go to console”，进入当前项目的云函数服务页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/CDQL-TIWSGylikiJ35Nztg/zh-cn_image_0000002214704617.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=F84563DA19C47ABBEB5A9E5A9714530FF1D58797DE79501D8B2F59281496FCFD)
5. 查看到“my-cloud-function”函数已成功部署至HarmonyOS 开发者中心，函数名称与本地工程的函数目录名相同。
  部署成功后，您便可以从端侧调用云函数了，具体请参见[在端侧调用云函数](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-invokecloudfunc)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/UkLYFcbrTeeVnZ0e3E_iFQ/zh-cn_image_0000002179338680.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7ABB23CA601235EE618C559B65D488F1A7658F3B5481491650A21EE1C12DB55)
