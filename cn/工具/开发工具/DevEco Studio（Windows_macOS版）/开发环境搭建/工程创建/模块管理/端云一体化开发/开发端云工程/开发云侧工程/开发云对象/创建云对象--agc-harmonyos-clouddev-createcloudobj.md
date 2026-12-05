---
title: "创建云对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-createcloudobj
fileName: agc-harmonyos-clouddev-createcloudobj
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > 端云一体化开发 > 开发端云工程 > 开发云侧工程 > 开发云对象"
updated: "2026-11-28 01:35:00"
---
# 创建云对象

首先您需要在云侧工程下创建云对象。

1. 右击“cloudfunctions”目录，选择“New > Cloud Function”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/wiuH6bvpTD-WJy3BjM8Ljg/zh-cn_image_0000002383015456.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=15FEC425AB704A79860EB19E09E06A0DF9118585E80880F3D6F43EEFEB8918E1)
2. 在“Select the Cloud Function Type”栏选择“Cloud Object”，输入云对象名称（如“my-cloud-object”），点击“OK”。
  与云函数名一样，云对象名称长度2-63个字符，仅支持小写英文字母、数字、中划线（-），首字符必须为小写字母，结尾不能为中划线（-）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/Stc1sPqOSL2DWdfb2lmtSg/zh-cn_image_0000002179498304.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=F23C51047A63C1AF9FA975F2601572D76552CD51F580E93931CCB4B086625C57)
  “cloudfunctions”目录下生成新建的云对象目录，目录下主要包含如下文件：
  - 云对象配置文件“function-config.json”：包含handler、触发器等信息。
    - handler: 云对象的入口模块及云对象导出的类，通过“.”连接。
    - functionType：表示函数类型，“0”表示云函数，“1”表示云对象。
    - triggers：定义了云对象使用的触发器类型，当前云对象仅支持HTTP触发器。
    云对象的配置文件“function-config.json”不建议手动修改，否则将导致云对象部署失败或其它错误。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/gwwYY-_UQNyoVQhWeu5DXA/zh-cn_image_0000002214858949.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=3648050DC8C5335079C4888E95A4A2DE1B95B6E37211210B15BA2E1A3F1F74D0)
  - 云对象入口文件“xxx.ts”（如“myCloudObject.ts”）：在此文件中编写云对象代码。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/8EsQKWnRS8WKwNEwUnllYw/zh-cn_image_0000002214704565.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEA94626F43735871E7A55792AE4E0B5E73778D7528034A060886607503797C0)
  - 云对象依赖配置文件“package.json”：在此文件中添加依赖。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/Y_xGHux4Tq2G27yUDjbprw/zh-cn_image_0000002179338620.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6AA5D899204E309CF15EA826D6AE5D00267367D8679B1432CC84C37BB36ABB1)
