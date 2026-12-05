---
title: "编辑变量"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/create-new-variable-0000002763006539
fileName: create-new-variable-0000002763006539
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 资源库 > 卡片 > 自定义卡片编辑"
updated: "2026-11-02 09:09:34"
---
# 编辑变量

卡片可能需要根据场景动态调整参数，所以需要新建变量用于在卡片中绑定动态变化的内容，真实的值通过调用时传入。

画布中组件可以绑定创建的变量用于预览，真实的值是在卡片模板配置中由插件或工作流输出参数的值决定。

变量的类型有String、Number、Array、Object、Object（聚合链接）和Boolean，Object（聚合链接）的配置方式参见[跳转](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/multi-jump-0000002762846653)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/2H7aM4eBQUWoKFVUiK3YDQ/zh-cn_image_0000002763006649.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=B424117D087786405E6E99F43B8301958C5B71B3B0EE52A9C94B9848563DFD84)

新建变量后，可以在内容区绑定对应的变量

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/nU7L3TFVTEaQeMsQaJP2Bw/zh-cn_image_0000002733447126.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=798C3F9FEC9C70F972C576FF1174F8627987363E9CE8271C817A0741FCA0364F)

点击文本内容右边（x）按钮，选择变量绑定。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/36KQr7qdRZe0fSRioG8YZg/zh-cn_image_0000002733287250.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FD792E80E179D11A208B5F5A7FA632405C606524ADF172432865091F9044140)

右侧的属性配置栏主要包含内容区、样式配置和事件配置。内容区的文本内容中蓝色字体表示引用的变量的名称。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/cxvhsqqeSdGjInjWjBwU_w/zh-cn_image_0000002762846767.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E8552DC8DAED138EE66A8D4F3E0D2841B7BA6ECEC37AFA93CB1E4A20349136D)

在绑定变量时，会对不支持的变量进行过滤，无法绑定。例如，为文本组件绑定变量时，无法绑定array变量和object变量。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/AQV1q9fYSLe11RRhOvGEHg/zh-cn_image_0000002763006655.png?HW-CC-KV=V1&HW-CC-Date=20261205T121326Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC943D3E155FFE9BB0C634F81B94A20FF6813FE46969B8441192C6995CC083DD)
