---
title: "查看异步函数堆栈"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-async-stack-traces
fileName: ide-debug-async-stack-traces
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > ArkTS代码调试"
updated: "2026-11-28 01:34:26"
---
# 查看异步函数堆栈

从DevEco Studio 5.1.1 Beta1版本开始，开发者可通过打开异步堆栈跟踪开关、设置异步调用链深度来跟踪异步函数调用的顺序。

- 异步堆栈跟踪开关为全局设置，开启后所有工程都生效。
- 修改异步堆栈跟踪开关或异步调用链深度后，需要重新启动调试或启动新的调试会话才会生效。
- setTimeout函数异步堆栈不生效。
- 异步堆栈不展示变量列表。

1. 点击File > Settings（macOS为DevEco Studio > Preferences/Settings） > Build, Execution, Deployment > Debugger > Async Stack Traces(ArkTS)。
  - 勾选Enable async stack traces打开异步堆栈跟踪开关。
  - 设置异步调用链深度Async call chain depth大于0，才能在调试堆栈时展示调用链对应层数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/WFYDyK9ZQb2_dPBnqRLSPg/zh-cn_image_0000002821743833.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BD714DC49D8B75D4B6E42AE7314BB61EDB25D734F1C590E2E03D4DC673AFC4E)
2. 在异步调用链中设置断点，启动调试，命中断点后，堆栈列表将展示对应调用链层数。如果实际的调用链层数比设置的异步调用链深度小，则只展示实际调用链层数。每个异步调用链以Async call from分隔，后面是调用函数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/cHgZcoPaTeiJQldRcWOp1w/zh-cn_image_0000002821823839.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF56A4EAFBAC299F6DA1A2B7B8AA2D429D9B9754DC67AE9CA4A1CB58B5A38586)
