---
title: "跨语言代码编辑"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-cross-language-code-editing
fileName: ide-cross-language-code-editing
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑"
updated: "2026-11-28 01:33:28"
---
# 跨语言代码编辑

#### 生成胶水代码函数框架

DevEco Studio提供跨语言代码编辑功能。当开发者需要使用NAPI封装暴露给ArkTS/JS的接口时，在C++头文件内，通过右键Generate > NAPI，快速生成当前函数或类的胶水代码函数框架。

1. 检查当前C++的entry > src > main > cpp路径下，是否已包含napi_init.cpp文件。如不存在该文件，请在头文件（头文件支持类型：.hpp，.hxx，.hh，.h）中，将光标放置在任意函数名/类名处（当前支持bool，int，string，void，float，double，std::array，std::vector等参数类型），单击右键选择Generate > NAPI，生成胶水代码框架文件napi_init.cpp。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/8-XnJduEQ_KQgJqSx1-cnQ/zh-cn_image_0000002792862914.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=E03E82A11F67B82D3E91C042E52941AA1E10A25488748703316D352726FCEAF3)
2. 若工程中已存在或创建完成napi_init.cpp文件，请在头文件中需要被调用的函数/类名处，单击右键选择Generate > NAPI，将在napi_init.cpp文件napi_property_descriptor字段中分别注册对应的函数/类的信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/3qE2yw_ITb6kbwz6rz0v5g/zh-cn_image_0000002821742821.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=71D06E0C2E2052659DB9129FE4A7B3F7AB289937FD6D624E0655E89093B444EC)
3. 在napi_init.cpp文件中TODO位置，补充相应的功能实现代码。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/yRJ6ko79Tf2XCVikEwJNeA/zh-cn_image_0000002821822827.png?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CECB141AC135977A774ABDE62FE3EDACA3C3BD72155B42C99CAC36E6FA4A8B9)

#### 跨语言快速生成函数定义

当前支持在跨语言的d.ts文件中，通过Generate native implementation功能，一键生成C++文件中对应函数定义。

将光标悬浮在未定义的函数名处，在悬浮窗中点击**Generate native implementation**，或点击页面上出现的红色灯泡图标，选择**Generate native implementation**，生成函数定义。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/Fm-ENc-CSteHP3d8a9cYXQ/zh-cn_image_0000002792862912.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121126Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DE8AC6164CE549447CC8CAD3E41696ADD0DBF923A346434104B94A1FDFCBDA0)
