---
title: "采集profile数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-binary-optimization-profile-0000002377028345
fileName: games-binary-optimization-profile-0000002377028345
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 二进制优化服务"
updated: "2026-10-26 08:58:39"
---
# 采集profile数据

#### 前提条件

- 已配置hdc工具。
- 已下载工具包。

#### 清理无关profile文件

第一次采集前，在Windows的trigger工具目录，打开cmd窗口，执行如下命令清理上次采集遗留的Profile文件：

```
del *.fdata.*
```

#### 采集profile数据

1. 确保手机与Windows PC正常连接，hdc list targets能够查询到设备号。
2. 启动so经过插桩后的游戏，运行到待采集Profile的场景。
3. 在trigger_for_ohos_on_windows工具目录下打开cmd窗口，执行trigger启动Profile采集的命令（trigger-x86_64-windows-gnu.exe集成到trigger.bat脚本中执行），命令格式如下：
  ```
  trigger.bat trigger_port scenario_name
  ```
  参数说明如下：
  |  |  |  |  |
  | --- | --- | --- | --- |
  | **参数** | 必选(M)/可选(O) | **默认值** | **描述** |
  | *trigger_port* | M | - | 端口号，用于跟手机设备进行通信，与调用[提交插桩任务](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-binary-optimization-submit-pile-task-0000002374241876)接口的入参portStart保持一致，如3040，3041，3042等。 说明： 不同的so应配置不同的端口号，否则会导致冲突，影响profile采集**。** |
  | *scenario_name* | M | - | 场景名称，自定义，如：fight |
  执行命令后，触发采集，会在工具所在目录生成以场景名为后缀的profile文件，不过此时文件大小是0：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/f5CGAYMHQxi5LPUt2K9c0A/zh-cn_image_0000002374819178.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5BCA0F8EB65B6A607D5F2390B39FB6C19A2306793B5820B375668B759179733)
4. 待完成采集后，执行与触发开始采集时同样的命令，触发结束采集，并生成此次采集到的profile文件：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/qDZ2ol5oSh6JJWFgHaMPbw/zh-cn_image_0000002408498681.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=3FD9A4D718709A0B15C4F539DBBE90A8DF79D862C2359B502B6B1B02B03F93CF)
  如果需要采集多个so的profile，可以针对不同so，分别配置不同端口号，多次执行trigger工具命令，支持同时触发多个so采集。
5. 您可以采集多个游戏场景的profile数据。单个场景的profile数据完成采集后，将生成so_name.fdata.scene_name的profile文件：
  - so_name为so名称，例如libunity.so。
  - scene_name为场景名称，例如fight。

#### 打包profile文件

待所有场景都采集完成后，在Windows上trigger工具的当前路径，打开cmd窗口，执行如下命令，将多个场景的profile文件，打成tar包（文件名可自定义），作为二进制优化的输入。

```
tar -a -c -f profile.tar *.fdata.*
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/ypT-vcxQQPWGOt7PNRobVw/zh-cn_image_0000002408418569.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BEFFD29CA8BEF0984CBCECDCD75DA38E872819287555E3AE261B8D835E878DE)
