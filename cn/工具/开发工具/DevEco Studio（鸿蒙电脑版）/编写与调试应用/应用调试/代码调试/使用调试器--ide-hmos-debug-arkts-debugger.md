---
title: "使用调试器"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-arkts-debugger
fileName: ide-hmos-debug-arkts-debugger
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试 > 代码调试"
updated: "2026-11-28 01:36:08"
---
# 使用调试器

调试界面有两个窗格，分别是“调试器”和“调试器控制台”。第一个窗格“调试器”，用于调试功能；第二个窗格“调试器控制台”用于展示已加载的ets/js。

#### 调试器窗格

调试器面板显示三个独立的窗格：

- 左侧区域是堆栈：当应用暂停时，堆栈区会显示当前代码所引用的代码位置。
- 右侧区域是变量：显示当前运行位置上下文变量，开发者可以在此窗口添加需要监控的变量或表达式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/EiSKvuY5RoG6zOzwRAjl6A/zh-cn_image_0000002820681207.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=10BAC79D58C15B66BCAFD022D040AEE93DDFC5BB56E6A08D657965377DC78E18)

调试器窗格有多个按钮：

| 按钮 | 名称 | 快捷键 | 功能 |
| --- | --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/GsBhHKqeRNymr4tPmqL0ng/zh-cn_image_0000002791841268.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=D35541E9FE673E80108C23D41169D9F366A5B807427E0D9CBBC75DD5772CC222) | 继续 | **F9** | 当程序执行到断点时停止执行，单击此按钮程序继续执行。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/gdtFI4RvRCqQf2-PS7gpiQ/zh-cn_image_0000002792001242.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E3AD5BBA5128B9F35A64C5F9AE6EDCA719C532D1E509D3DE589E33D75B6D330) | 单步跳过 | **F8** | 在单步调试时，直接前进到下一行（如果函数中存在子函数，不会进入子函数内单步执行，而是将整个子函数当作一步执行）。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/jg9rvOv4SQ-sY5OAqbOm8w/zh-cn_image_0000002820681213.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CF4912CE1726981BA1D0CAB6B60CBAA15A498AAA13755F1ACFCB29E5F3BAFE3) | 单步执行 | **F7** | 在单步调试时，遇到子函数后，进入子函数并继续单步执行。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/OMlnxJORRZuyhGYScBrt2Q/zh-cn_image_0000002820721209.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=15566D1E817A9950CBC78944E879EEAC357CCF914BDCC6DBE5C6FA9BABCEF2BF) | 单步停止 | **Shift+F8** | 在单步调试执行到子函数内时，单击单步停止会执行完子函数剩余部分，并跳出返回到上一层函数。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/u0HN8hDiTfK6RhcKB81K8w/zh-cn_image_0000002820681203.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=571EA8EF1DF834FC723B60BEFB3AE07215D24474728CC7A0B694DC591E3F8556) | 停止 | **Ctrl+F2** | 停止调试任务。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/ISO-eYPaQKCO7tSD7WRzCw/zh-cn_image_0000002792001248.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C709D7DE54974F5AAB335D9738504B60AF9AC7F5A9456F77CA6B24D5EF0E255) | 运行到光标处 | **Alt+F6** | 断点执行到鼠标停留处。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/exTLSqoKQwGnqWzc5R0Z8w/zh-cn_image_0000002792001246.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A5CD80DB1309DB398F5FB2587E2CCC7ECA3DD8D3960CF69D31A99E4AFAC4F0D) | 重启调试 | **Ctrl+F5** | 重新启动调试。 |

#### 继续

点击继续图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/rHM78MbBRm6RyCTJjJdGjg/zh-cn_image_0000002820681219.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=03958F38C60FDD84100994D65ACBE4DCBE1E76595454E140C686434CB3DF77DB)，如果命中下一个断点，展示对应的堆栈和变量信息；如果未命中断点，设备上的应用正常运行，变量信息会消失。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/QSl7RxMDTlS0hpBxXk-gfA/zh-cn_image_0000002791841274.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD5BC991482587CD7499D2C99899D6AEF6BC338C961499A7205F2B57F9CBC68E)

#### 单步跳过

点击单步跳过![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/rkwfBS8hQZOcqq9wdNCxug/zh-cn_image_0000002792001258.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2976256557B6EDA7645DA09B9B0277F0429D8EE166F095AB061DF4EB799AD5B)，当前代码执行到下一行代码。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/Wk_pz8uNRxujz7UqdeGs5g/zh-cn_image_0000002820721213.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=92627DCCF46C01131B27CBB2D70D707E7F1337BCA94D1FB1C2287AC413EDC826)

#### 单步执行

点击单步执行![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/ECD18qZ-RE68qB9u9F588g/zh-cn_image_0000002791841266.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=876D06DDCE5B7FCB626F59CB6BA9F572BA7D6A8CEB7586006BD3BEB483375DE2)，当前调试断点进入到方法内部。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/KoBdXpNxS1uKBasfpCf-zQ/zh-cn_image_0000002820721223.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EBF10077F8D1B93C3B9AFC97DA4275B17CA6FE86A7E4E0C0BE7698D760F439C)

#### 单步停止

点击单步停止![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/ArVQo16jSjySLMOL7TsgVA/zh-cn_image_0000002791841278.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9D639121774DB6CBE3609D06EDAE6F444DD578FC10724320919523C80BF682E)，调试节点会从方法内部回到调用处。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/mMA0kwyDTlahLz-nqGSRbw/zh-cn_image_0000002792001244.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A778193B6C00018C339F5A96B3607A28923A5BE26AF2CD9B0352F3FC3B8F8639)

#### 运行到光标处

点击运行到光标处![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/kJHWg6E9TXGGIsuE6aqpdg/zh-cn_image_0000002820681205.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D30F860719D6B2E04409E2B6CF4818F22C9BE4EF9EA681F955A352C2F6E4B42)，代码停留在光标停留处。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/3fBj2XfgRVCdBqdLYl5S9Q/zh-cn_image_0000002791841272.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=316939DA7801B9EC47C819779F4F7C57BFF6F7B7F1157B38593BA276EC9D0648)

#### 重启调试

点击重启调试![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/Z9AAg8mkTEW-wahJFeiI5g/zh-cn_image_0000002792001252.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B5E67B8C4C98F5C6CEE4EACC85432933476BF504B2BE21F25EF506740FEC718)，重新启动代码调试。

#### 调试控制台窗格

用于展示已加载的ets/js。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/-tNVk0dmToKE3QK-oBTj2w/zh-cn_image_0000002791841270.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EBBEEA4CBF1145DF7C7054D6CF1E5D38BD805D5E6044492BF225D2239A48CC2)
