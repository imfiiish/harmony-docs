---
title: "测试函数"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-test-function
fileName: cloudfoundation-test-function
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > 云函数 > 开发云函数"
updated: "2026-11-30 07:09:16"
---
# 测试函数

下文以函数latest版本为例介绍测试方法。如果需要测试函数的已发布版本，可在已发布版本详情页面选择“函数代码”页签，参考方式二进行测试。

函数创建后可以在HarmonyOS 开发者中心测试函数的代码运行是否正常。进入测试界面有两种方式：

- 方式一：函数列表中点击函数名称右侧“操作”列的“测试”，在右侧弹出的“测试函数”界面进行测试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/KiIbKLqmRm6JNURFitop5w/zh-cn_image_0000002797992668.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=B267F543B2808482052122DE82C6296CEE6C994ED49BDC6C2B6956C50B6CFFBB)
- 方式二：
  1. 在函数列表中点击已创建的函数名称，进入函数详情页面。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/SPl_FNVRTc-tPH0aMazi6A/zh-cn_image_0000002826632535.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=69AD47F763202CCFBA58314F1DC6A2D0487DBC3726C27B5967CA9351FCE6CDD3)
  2. 选择“函数代码”页签，点击“测试函数”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/6MHVIXyERQOoLb8CQkug1g/zh-cn_image_0000002826512595.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=90DF5802C375E20338F8E92B1B2ECFA367604825623C99DF067C7CAC0445D4BD)
  3. 在右侧弹出的“测试函数”界面，使用默认测试事件、创建新测试事件或者使用已保存测试事件进行测试。
    - 使用默认测试事件：直接点击“测试”对函数进行测试。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/XYedH1rpS12o5pStT_CYJg/zh-cn_image_0000002798152600.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2BE9FC5C978C9B75140ADA982AEF9E791778D276E53DAF20A1E2D70976AF882)
    - 创建新测试事件：如果需要设置调用函数的请求消息体，可按照如下步骤配置测试参数，并可保存为测试事件方便后续继续使用。
      1. 在“事件”文本框中输入JSON格式的事件参数，点击“保存”。然后在“提示”弹出框中输入事件名称，配置完成后点击弹出框右下角的“确认”。
        “事件”文本框内输入的JSON对象，对应的是触发器的event事件格式，会透传给函数。
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/fTvMf80aTf6HOKEPw5Wofg/zh-cn_image_0000002797992670.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7E96CF99CDFFBCC221177FF8CA51640F3E18598AB11A76C88109B2F9AB8F67D)
      2. 点击“测试”，函数处理事件并返回测试结果。
    - 使用已保存测试事件
      1. 在“测试函数”界面，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/mSxf-M3dQzSuOolO7x__fQ/zh-cn_image_0000002826632537.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5836E073F6E75C40A34126C049C3A282ECE8A1EDA822820C4987E2F6E41FAB1)展开已保存的测试事件列表，选择已配置的事件名称右侧的“加载”，然后点击“测试”，函数处理事件并返回测试结果。
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/_-rOJ8otR_-H-aqm-2_-AA/zh-cn_image_0000002826512597.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=E017E46D4322A3BA254764440753EEC0BD7BB3195A40D25BDD18F769F45E6BE9)
      2. （可选）如果需要删除已添加的测试事件，可在测试事件列表中点击事件名称右侧的“删除”即可删除测试事件。
        ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/wksNdNIOR3SBO-JEgZUwag/zh-cn_image_0000002798152602.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=9946DAF8D9A3C0A298E88EAC0FD2E9DC52DBBD56F549BEBDDF7F9BA67F5156A0)
  4. 查看测试结果。
    - 执行结果：展示测试后获得的响应结果。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/vAdUmSADSZ2BNvDtU7u5gA/zh-cn_image_0000002797992672.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4445D27522215BF4D3A9CBA5BAD4CE69B36FE09C13CEFF70ED8FA88DA6BBB10)
    - 运行日志：展示函数运行过程中，通过logger API打印的日志，支持输出debug级别及以上日志（以下仅为日志输出示例）。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/K2A2MPy6SHmkNid6eB_tSw/zh-cn_image_0000002826632539.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=16D49E16F73B9B5DF09F9198D96409A9ADD91A0FA6FDBEDE211CCE374D010286)
    - 执行摘要：展示该次测试请求相关信息。
      - 请求ID：该条测试请求的RequestID，在后台日志中体现为X-Trace-ID。
      - 持续时间：函数执行的端到端时间。
      - 执行版本：该次调用测试的具体函数版本。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/tL_ewz1oQu6uIhoKvp0oHA/zh-cn_image_0000002826512599.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5E5286DDE39D1C92FDC2AD9048B9CE4C92D0E26C37908EA9E55319F66602AEC)
  5. “代码输入类型”为“在线编辑”的函数，测试过程中，如果需要修改函数入口文件代码，可直接在“函数代码”页签的代码编辑器中修改，然后点击页面底部的“提交”。当界面提示更新函数成功时，则可以点击“测试函数”对更改后的代码进行测试。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/s2qD-d7ZR8imMdnHQy2afA/zh-cn_image_0000002798152604.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=188C2B7A714044D655D3C562F39C8A23EF60BB521BDB2ED2FFA010CD4ACCC3C6)
    “代码输入类型”为“.zip文件”的函数，测试过程中，如果需要修改函数代码文件，可在本地修改且打包完成后，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/cHLwGFTjTUK5gRmgLqZTMQ/zh-cn_image_0000002797992674.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A8AD81449C49A7A3625953AAB3BD012219ACD39BC58C5B8BC4AF726BF01A3C7)重新上传函数部署包，然后点击页面底部的“提交”。当界面提示更新函数成功时，则可以点击“测试函数”对更改后的代码进行测试。
    如果代码更新量比较大，需要调整函数内存配置，可点击“内存配置”下拉框进行调整，然后再上传函数部署包。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/TlHCKxA9TMiJEV8mpNmKbQ/zh-cn_image_0000002826632541.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=4251016E08314FAEA59061DCC6710EDF52665D433389F6EA8ECA04DE59749CCA)
  6. 函数测试无误后，可在“函数代码”页签点击“导出函数”导出函数部署包。导出包以“函数名称+函数版本.zip”格式命名，可查看函数结构和文件内容。
