---
title: "Viewing Asynchronous Function Call Stacks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-async-stack-traces
fileName: ide-debug-async-stack-traces
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Debugging ArkTS Code"
updated: "2026-12-03 06:51:50"
---
# Viewing Asynchronous Function Call Stacks

Since DevEco Studio 5.1.1 Beta1, you can enable the asynchronous stack tracing feature and set the asynchronous call chain depth to trace the sequence of asynchronous function calls.

- The Async Stack Traces feature is a global setting. Once enabled, it takes effect for all projects.
- After modifying Async Stack Traces or Async call chain depth, you need to restart debugging or start a new debugging session for the changes to take effect.
- The asynchronous stack of the setTimeout function does not take effect.
- The asynchronous stack does not display the variable list.

1. Choose File > Settings (DevEco Studio > Preferences/Settings on macOS) > Build, Execution, Deployment > Debugger > Async Stack Traces(ArkTS).
  - Check Enable async stack traces.
  - Set Async call chain depth to a value greater than 0 to display the corresponding call chain layers during stack debugging.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/hMwCkHhZSdCiYDMnO6CZWA/en-us_image_0000002821743833.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5CAA382CB4F605BFDE73B308FCB7B5393CE007D3CE94D8359FFE1F1C95198F1)
2. Set breakpoints in the asynchronous call chain and start debugging. After a breakpoint is hit, the stack list will display the corresponding call layers. If the actual number of call layers is less than the configured Async call chain depth, only the actual layers will be shown. Each asynchronous call in the chain is delimited by Async call from, followed by the calling function.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/tlOAFY9hSNi1H_UAXnjz1g/en-us_image_0000002821823839.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF849BA722FD4D51CD940634F718CD664C59AE6FF170ADC3C73062DD11E2CC40)
