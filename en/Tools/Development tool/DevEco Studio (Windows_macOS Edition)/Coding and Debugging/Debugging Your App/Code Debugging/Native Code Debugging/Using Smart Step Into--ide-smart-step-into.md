---
title: "Using Smart Step Into"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-smart-step-into
fileName: ide-smart-step-into
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Native Code Debugging"
updated: "2026-12-03 06:51:50"
---
# Using Smart Step Into

During C++ debugging, if there are multiple function calls on the current line of code, you can use the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/bfI4CL0oSpSKPEClWJKoqw/en-us_image_0000002821822455.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D58AB2132E342E1C23E85C8B4D5DAA9D1BBD41AA192D347A4EF5F09A224BE40) **Smart Step Into** feature to directly step into the implementation of a specific function.

#### Procedure

In the **Debugger** pane under the **entry-Native** debugger in the debug window, click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/rt55siEvTUihP5qkFUDhug/en-us_image_0000002793022516.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E0C13B996FA4EDF846F0A268BC8CBF2E734375107EE8073E76A694C7B679569) button (or press **Shift+F7**) to initiate **Smart Step Into**. DevEco Studio will highlight the functions in the current code that are available for stepping into.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/9yvsRsscR9y1oJ0hY50wgQ/en-us_image_0000002793022520.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=672354E9A57C00B20EDFA80D1D77D0CD5FA8FC940FEC00FD7548D56670DD48D9)

Click the function you want to step into, and the program will execute inside the implementation of the target function.

Functions that have already been executed are not highlighted.
