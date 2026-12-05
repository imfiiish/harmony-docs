---
title: "Viewing ArkUI State Variables"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkui-state
fileName: ide-arkui-state
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging"
updated: "2026-12-03 06:51:33"
---
# Viewing ArkUI State Variables

DevEco Studio 6.0.2 Beta1 and later versions allow you to view real-time changes of ArkUI state variables during debugging.

In the debugging window, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/ifIKDmcYR4276JN9REXDrA/en-us_image_0000002793022614.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=44E2DCFE71EF2FB84EDC63A9ADB64C2DD97550A452A4A0937493677B8074367D) **Layout Settings** and check **ArkUI State** to open the ArkUI state variable panel.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/r5xttMTeQZSuw-Q-dm3POw/en-us_image_0000002793022616.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8CCA60348AFC2CB79D086645E4AB7A7C8A1325786625F28B2F90037C22EBA3B)

The state variable panel is divided into two sub-panels: **Summary** and **Current Value**.

- The Summary panel provides an overview of state variable updates during app runtime, including the variable name, update count, decorator type, owning component, owning class, and current value.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/AnowOLprQkeuVd3dHBAYKg/en-us_image_0000002821742559.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA11A0A4BDC9AD529D20678A0107A1FC7E3EFD3FD0B66CF225D93067EA13CFC5)
- The Current Value panel records real-time changes of state variables, displaying the update timestamp, variable name, owning component, owning class, decorator type, current value, and the number of affected components.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/zpLM5wJOSWWC9biTl00kug/en-us_image_0000002821822551.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=358329D4C99E9025677121B766186CFC8EF4F57CFBA73CDE54CDE2BD3A6F849A) When you click the arrow on the right, a new panel pops up and displays the list of components affected by the selected state variable, including component names, component IDs, and component types (custom component or not).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/v22akTUJS8OSe_ffQZi3hg/en-us_image_0000002793022610.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B804B50FA4F10B9951DADECD7A3FFA36BB65C2750FF41C3B9D5B8C463C62EE97)

- Listening for state variable updates only starts after the state variable panel is opened. Therefore, updates that occurred before the panel is opened cannot be viewed.
- During a debugging session, closing the state variable panel does not clear previously collected data. The Current Value panel displays up to 1,000 entries; if this limit is exceeded, only the latest 1,000 entries are shown.
