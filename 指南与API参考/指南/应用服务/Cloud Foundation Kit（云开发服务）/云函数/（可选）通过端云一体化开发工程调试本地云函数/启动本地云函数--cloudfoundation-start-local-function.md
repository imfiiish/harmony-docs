---
title: "启动本地云函数"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-start-local-function
fileName: cloudfoundation-start-local-function
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > 云函数 > （可选）通过端云一体化开发工程调试本地云函数"
updated: "2026-11-30 07:08:56"
---
# 启动本地云函数

请按照如下步骤启动本地云函数：

1. [创建端云一体化开发工程](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-create-appproject)：选择合适的云开发模板，根据工程向导创建端云一体化开发工程。
2. [开发云函数](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-functionprocess)：使用DevEco Studio在端云一体化云侧工程下创建函数、开发函数、调试函数（通过本地调用方式调试函数）。
  调试函数过程中，如果下方通知栏的“cloudfunctions”窗口显示“Cloud Functions loaded successfully”，则表示本地云函数启动成功，将生成本地函数的Function URI。**请记录下该Function URI的域名和端口信息，例如下图中的http://localhost:18090，后续[调用本地云函数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-call-local-function)时需要使用这些信息。**
  由于本地云函数和部署至云端的函数获取请求体的方式不同，开发本地云函数时必须按照如下示例获取请求体，否则将无法成功获取请求体：
  let body = event.body ? JSON.parse(event.body) : event;
  完整示例代码请参见[函数示例](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-develop-function-nodejs#函数示例)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/yfHI5tk5R-a6CQlZfA_q0g/zh-cn_image_0000002798152606.png?HW-CC-KV=V1&HW-CC-Date=20261205T121207Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A7DBF709D94035E57EBE7CCFF9F4FEDAA96CF48E831EAA2187B48DBC971F9DE)
