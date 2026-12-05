---
title: "Debugging Assembly Code"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-native-disassembly
fileName: ide-debug-native-disassembly
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Native Code Debugging"
updated: "2026-12-03 06:51:46"
---
# Debugging Assembly Code

You can view disassembly code and debug your app with DevEco Studio. In addition, when the program breaks at a location without source code (for example, stepping into a function without debugging information), DevEco Studio opens the disassembly view to display the address where the program is currently stopped and the corresponding disassembly code.

#### Disassembly View

To view the assembly code corresponding to a stack frame, right-click the stack and choose **Disassemble Frame** from the shortcut menu.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/vh19MNdCTRKjYTnVb-yTzQ/en-us_image_0000002792863772.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=121DFAD40CAA03DFC4ABA675949A22B6CFBC17B7CCAC5EDCF273B1E3C1701D4A)

On the **Disassembly** page, you can view the source code, function names, and switch to the corresponding source code.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/i5TNS11PSV2lAIR5vbHe_g/en-us_image_0000002821743677.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1EA707A0E43E960362A89F224834AE8CF2530F9FD0A0938772E97BEC31AB95A)

#### Setting Breakpoints in Assembly Code

On the **Disassembly** page, you can set breakpoints for debugging. Then, the app/atomic service will pause at the specified address.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/GG8mTp15R8uDWJ4SsQzTFA/en-us_image_0000002792863774.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A082A7FD6305A957EC3C95ADBA076EF2E49DCF99B1AD783C6EFCF9FBF5594E2)

#### Single Stepping

On the **Disassembly** page, you can click the following buttons to perform single stepping of assembly instructions.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/Bc-Wn7kRT4W14pjGY7IBpA/en-us_image_0000002793023732.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=83131B40AEE1C7D46D5A19E6D3F57C683F3A74FE96DE719805D931CE481F4EC2)
