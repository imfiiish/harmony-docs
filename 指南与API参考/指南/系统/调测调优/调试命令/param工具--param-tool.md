---
title: "param工具"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/param-tool
fileName: param-tool
lang: cn
section: "指南与API参考 > 指南 > 系统 > 调测调优 > 调试命令"
updated: "2026-11-30 07:14:15"
---
# param工具

param是为开发人员提供用于操作系统参数的工具，该工具只支持标准系统。

#### 环境要求

- 获取hdc工具，执行hdc shell。
- 正常连接设备。

#### param工具命令列表

| 选项 | 说明 |
| --- | --- |
| -h | 获取param支持的命令。 |
| ls [-r] [name] | 显示匹配name的系统参数信息。带"-r"则根据参数权限获取信息，不带"-r"则直接获取参数信息。 |
| get [name] | 获取指定name系统参数的值；若不指定任何name，则返回所有系统参数。 |
| set name value | 设置指定name系统参数的值为value。 |
| wait name [value] [timeout] | 同步等待指定name系统参数与指定值value匹配。value支持模糊匹配，如"*"表示任何值，"val*"表示只匹配前三个val字符。timeout为等待时间（单位：s），不设置则默认为30s。 |
| save | 保存persist参数到工作空间。 |

#### 获取param支持的命令

- 获取param支持的命令，命令格式如下：
  ```
  param -h
  ```

#### 获取系统参数信息

- 显示匹配name的系统参数信息，命令格式如下：
  ```
  param ls [-r] [name]
  ```
  **示例**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/0J5T0wkKRviBOyyVe0BzPg/zh-cn_image_0000002826512175.png?HW-CC-KV=V1&HW-CC-Date=20261205T121158Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D5155FC13BC1B9414DFAACC9FDA5702E691FD49E7074978A914481B4A0E5CEA)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/2BMAXXGLSWuHw1SC6xY3wQ/zh-cn_image_0000002798152176.png?HW-CC-KV=V1&HW-CC-Date=20261205T121158Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB5AE32A4CD8A562DA56E486F90F4E0945261B2223E88DEDB365D0DDFD54FDEE)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/1IL3Q84qQSOqbqtsNKJ3Tg/zh-cn_image_0000002797992250.png?HW-CC-KV=V1&HW-CC-Date=20261205T121158Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D62512986D9721A0B57F2C2CC959E5EA8A338C25DF78BB9485E0331489B36F8)

#### 获取系统参数的值

- 获取指定name系统参数的值，命令格式如下：
  ```
  param get [name]
  ```
  **示例**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/LtpXRMe4ROKo-ranGHCkJQ/zh-cn_image_0000002826632117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121158Z&HW-CC-Expire=31536000000&HW-CC-Sign=2490ED6EC4BD8893D035C4FD0988A1FE5A946BC634FBEF77633353D684E7DFBC)

#### 设置系统参数的值

- 设置指定name系统参数的值为value，命令格式如下：
  ```
  param set name value
  ```
  **示例**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/ePA31OIZRMeltExDvaaXDQ/zh-cn_image_0000002826512177.png?HW-CC-KV=V1&HW-CC-Date=20261205T121158Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC490532AAD864F8E356D0CB15354DD71CA923E0BAA8D7B72EB994F4B4BA8B12)

#### 等待系统参数值匹配

- 同步等待指定name系统参数与指定值value匹配，命令格式如下：
  ```
  param wait name [value] [timeout]
  ```
  **示例**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/dycU3W9qRpW4vjyoVaQWfQ/zh-cn_image_0000002798152178.png?HW-CC-KV=V1&HW-CC-Date=20261205T121158Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF97B5112A52A99ED398ACD19F91CDFDDFBAA8313B9789BAF883A0CAD0FD7174)

#### 保存persist(可持久化)参数

- 保存persist(可持久化)参数到工作空间，命令格式如下：
  ```
  param save
  ```
  **示例**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/sNRrapgYRkypqz52OwJiTw/zh-cn_image_0000002797992252.png?HW-CC-KV=V1&HW-CC-Date=20261205T121158Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB4CE7645FDEB6BD001697F8CD82E779AF9464951CAC74001428BABA8705FA96)

#### 系统参数错误码说明

**错误码说明**

错误码详情参考[系统参数](https://gitcode.com/openharmony/docs/blob/master/zh-cn/device-dev/subsystems/subsys-boot-init-sysparam.md#系统参数错误码说明)文档描述
