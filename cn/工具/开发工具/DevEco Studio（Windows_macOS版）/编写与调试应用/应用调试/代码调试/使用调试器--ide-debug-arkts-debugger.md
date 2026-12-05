---
title: "使用调试器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-debugger
fileName: ide-debug-arkts-debugger
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试"
updated: "2026-11-28 01:33:47"
---
# 使用调试器

Debug界面有三个tab页，分别是“entry”、“entry(PandaDebugger)”和“entry(Native)”。

通常第一个tab页“entry”用于展示推包安装过程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/ER34KzVfToijhDcTTByKYw/zh-cn_image_0000002821743897.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C0AD476811566C0850435FBE6057CAED74E03D3027D01BFEE24E5ED336D1CCE)

第二个tab页“entry(PandaDebugger)”和第三个tab页“entry(Native)”是调试器，用于调试Debugger功能，其中“entry(Native)”仅在涉及Native调试时才会拉起。调试器包含两个窗格，**[Debugger](#section1437520119316)**和**[Console](#section327153017314)**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/jnjTerQKTdWgDxFmzBKx3g/zh-cn_image_0000002821823905.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E32CDEC75E0C21DB46992D88DD5AE8BC34D001445E45C33CFE5B6685BF467C4F)

#### Debugger窗格

Debugger显示两个独立的窗格：

- 左侧区域是Frames，当应用调试到某个断点时，Frames区会显示当前代码所引用的代码位置。
- 右侧区域是Variables，用于展示当前变量。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/EEZT_zKkQTGJkENHRXEbig/zh-cn_image_0000002821823889.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDA2FF4A50A1260563F835ECFE574F7BB51769A49D8956AECC2FA3DF8AB014C9)

Debugger窗格有多个按钮：

| 按钮 | 名称 | 快捷键 | 功能 |
| --- | --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/5M9Z0ezMS22MtVJmKyPAgw/zh-cn_image_0000002821743903.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E79E35C5AA99A110B0FFF00C0581E1C0B53CE1B4EF592B4972E5F3C84473189A) | Resume Program | **F9**（macOS为**Option+Command+R**） | 当程序执行到断点时停止执行，单击此按钮程序继续执行。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/qjFeXuAmTFekg3Kq8-01FQ/zh-cn_image_0000002821823899.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBCDFA1178F6041B9172A3D75140FA7F553FD6398118B677BDB63485C635307A) | Step Over | **F8**（macOS为**F8**） | 在单步调试时，直接前进到下一行（如果在函数中存在子函数时，不会进入子函数内单步执行，而是将整个子函数当作一步执行）。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/_SP4bcCCRzSKX9KG_A2LVQ/zh-cn_image_0000002792863988.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2A8B4FB01CF454052E32D197E93C5BDCC8C5B36E647DB30D2F6C64324C75F33) | Step Into | **F7**（macOS为**F7**） | 在单步调试时，遇到子函数后，进入子函数并继续单步执行。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/YXMHfvPtQvKOVyhjlq-7bQ/zh-cn_image_0000002793023944.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D687E84C80A010D0D43FC24EE4E3D9EBCB96EC70E77F3511E4B56BF1C17C45E) | Smart Step Into | **Shift+F7**（macOS为**Shift+F7**） | 代码行存在多个函数嵌套或调用时，可以智能步入选择想进入的方法。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/RqMNcveOQnW6HWlDWklJFw/zh-cn_image_0000002821823893.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABFDD27A085173D8970556208749A3777AF1A4C73ABDB4D6F115D49FEC52E02E) | Step Out | **Shift+F8**（macOS为**Shift+F8**） | 在单步调试执行到子函数内时，单击Step Out会执行完子函数剩余部分，并跳出返回到上一层函数。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/gz6WpvzjSN2x9aaexwzC1Q/zh-cn_image_0000002792863984.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=780D770B0C92084D0E14E1623172B05A988CDBD1E686767815A1943CD658CC1C) | Stop | **Ctrl+F2**（macOS为**Command+F2**） | 停止调试任务。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/hdzGAugKSL2fES14MLuzbg/zh-cn_image_0000002821743885.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=89B3E6B9B4C9387C59D0D916D32F3C61EE9DA00D888412A91429A8B836415975) | Run To Cursor | **Alt+F9**（macOS为**Option+F9**） | 断点执行到鼠标停留处。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/kBRYPc4vTB6avMcI5YqurQ/zh-cn_image_0000002792863996.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5358A626B56FC23617312690869E9B8BE87BDF21EC42C7680C97B5B89E32EB3) | JSVM Debug Port | 无 | 转发JSVM调试的端口，转发后可以在浏览器的DevTools工具上进行[JSVM-API调试](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/jsvm-debugger-cpuprofiler-heapsnapshot)。 说明： 仅Native调试器中支持该按钮。 |

#### Resume Program

点击Resume Program图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/RmfE2qgFS4yglvAD8wTsDA/zh-cn_image_0000002821823901.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DCC2A909B1C89493989E8AF0C893B24B6515B2C8A07F85E179733C8A34465EA)，如果存在断点，命中下一个断点，并展示对应的Frames和Variables信息；如果不存在断点，设备上的应用正常运行，Frames和Variables信息会消失。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/um-8p_BTRciMXTe3ud4eDQ/zh-cn_image_0000002792863982.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D035C9A486B07D0A219EA9CBF2927E61B8A80C4B895BA37AC3255DAB78EC3BD)

#### Pause Program

点击Pause Program图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/mnbumkJWRpOZtH489zzgnQ/zh-cn_image_0000002792863990.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F51696699F3207A09B4D198A5C695CA250C55C15176DC2FA631F897C2F0F71C8)，存在对应源代码时，应用会暂停。

#### Step Over

点击Step Over![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/DpJTW0BpQgC4VUYh1iRo-Q/zh-cn_image_0000002793023952.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AB12E156CA072850CB3B82F9004E92E2A51A6E1DF521F20250E28C6377218F1)，当前代码执行到下一行代码。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/P9oyipP-Qb2VEkQYNiT1Ng/zh-cn_image_0000002793023954.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3587C8D690A300A588C5FE25D3B55565EE8AA126FE5057B82D8E7F47E349731)

#### Step Into

点击Step Into![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/tTj5_2CyT2q27MvrgMM_8A/zh-cn_image_0000002821823907.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=95B3C50AB61D2DC27B31894CB7C408359D24D6173F570FE553899FB54F050036)，当前代码进入到方法内部。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/WBkRap3hSw-UOr_FIuhSMA/zh-cn_image_0000002821743887.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=70712FA6D09E0CF9F0119E682156FD21F57FE642173B94EC0EE358F786C93E0D)

例如代码进入add方法的定义处。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/ftQXZsCbRHuRilOrgBLBPQ/zh-cn_image_0000002821823895.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A3E512BCB5572C1E0A6C12588D1CF1F80C0699383CBB42F785031ED7E882EF6)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/2YwNBrEZRI6uMBkxJwtb8g/zh-cn_image_0000002821823891.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEE7480D87F4A16A4E9511247D4D5683E4C21AD8F728356FC7C3D90C22A086F4)

#### Step Out

点击Step Out![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/gOLNeeX0Sheh4yZ2iFQDkw/zh-cn_image_0000002793023946.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=D03D033D470B9C11D92EA634426030232389F0C149F9758CD6A54F8E45D22574)，代码会从方法内部回到调用处。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/uqSAW2j4RxabWjlQU35vWQ/zh-cn_image_0000002821743891.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=4601B8827B719664229278E127CCE2AA2B313901051DD35A0CE2A691BAD82D99)

#### Run to Cursor

点击Run to Cursor![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/yXTl-opiTmK8mtzza1ToFA/zh-cn_image_0000002793023948.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=10E2B680DAB034C0D72330537F379723BF243FD12F658172397112BE3E09F54C)，代码停留在鼠标停留处。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/LUtyrbLOQBCUWwL6OYtkmw/zh-cn_image_0000002792863986.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD080DC97DCA3FA02A1156639A53C35B5C7BB5AAEE904368D1F48C3E951C460D)

#### JSVM Debug Port

点击JSVM Debug Port![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/gBmEryMiQ7CmjmdrgxN4iQ/zh-cn_image_0000002793023960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C4F2BE3E6266C6EABA73C1031E287DDEE41429D4F69DF03FAE49C94702E0E7B)，弹出输入转发端口的面板，输入端口并点击**OK**后会开始转发，转发成功后会有弹窗提示，根据提示对JS代码进行调试。具体的调试方法请参考[JSVM-API调试&定位](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/jsvm-debugger-cpuprofiler-heapsnapshot)。

该功能从DevEco Studio 5.1.0 Release版本开始支持。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/m32EZQ8aSYeTatHRLQSnkg/zh-cn_image_0000002792863998.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EFA77F8EC8B0D8AB8BBC31FACBB950B4AE1AEFB3FF1CEA6119E418B4153E4A4) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/Wikm42xNTue0Pd1XS18gfA/zh-cn_image_0000002821743893.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B8DB7F2AEF61290986477071D74D47A62CC36A456DA3BECD312890D73CBADA3)

#### Console窗格

Console窗格用于展示已加载的ets、js或so。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/ThKdCanuT1if3VrlfIxogQ/zh-cn_image_0000002821743889.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=341DCD3E1AC12F7E7450246858E496AFC0CFFF944D32505EE9EEC5B70FD9632E)
