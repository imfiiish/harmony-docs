---
title: "准备工作"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-preparations-realtime-server-0000002395190633
fileName: gameobe-preparations-realtime-server-0000002395190633
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > 实时服务器开发指导"
updated: "2026-10-26 08:59:10"
---
# 准备工作

联机对战服务提供了实时服务器SDK，可用于服务端代码的开发。

由于实时服务器SDK已升级，如果您是基于原开发框架进行代码开发的，建议您将原开发框架内index.ts或index.js文件中的游戏逻辑代码迁移到新的实时服务器SDK对应文件中，以便进行本地调试工作。后续SDK版本升级，如需使用新版本，请参考此方法进行升级替换。

#### 开启实时服务器

1. 登录HarmonyOS 开发者中心，选择“应用管理”。
2. 点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/HeF_uZwbSIC41z8zvBDGqQ/zh-cn_image_0000002765398706.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E084BDB94DCDA7210C427306A2F3996B2882F384700BB9D6F4CCEAD973E597E)，在列表中选择您的游戏应用。
3. 在左侧导航栏中选择“开放能力配置 > 联机对战服务”或点击顶部搜索按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/885jpsBjTya5vpFZIch5og/zh-cn_image_0000002794597287.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=94E37557A4454085B63F258E88949728C3640C2EE69CEC01F68BD3E5021905C4)搜索“联机对战服务”，进入联机对战服务页面。
4. 选择“实时服务器 > 托管实时服务器”，点击“开启服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/vW-CUDtmToabMAL4wuy21A/zh-cn_image_0000002510959662.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=03FB2BB59CBDE139EEED3F8E9A474231A0B0448287E826C0158BE178BCF3DE98)

#### 添加测试账号

测试账号主要用于后续本地代码调试过程中，创建本地实时服务器测试房间。

1. 在联机对战服务页面，选择“实时服务器 > 托管实时服务器”。
2. 点击“生产环境”对应“操作”列的“测试账号管理”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/4vgL8txcTzSElI_Nqq3aww/zh-cn_image_0000002511119664.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFC92A33209F687CBC2C9E14A1ED92590BE104D91A51CC68CD31BCCB8B6D05D3)
3. 在“测试账号管理”弹窗中，添加测试账号（即联机对战初始化接口返回的playerId，仅支持纯数字），并点击“确定”。如需新增测试账号，点击“+”，最多可同时管理20个测试账号。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/DaJGoLaNTWy3Egwx7-ik-g/zh-cn_image_0000002361670876.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=E958CD8B14E0CC6A98168486011C52A2461DFD9ACBB90EDF3FED9F8D13AAD5D3)

#### 下载SDK

1. 下载与解压实时服务器SDK，并保存到本地单独目录中。
2. 解压实时服务器SDK，目录结构如下。
  实时服务器SDK中提供了index.ts和index.js文件，一般建议您使用index.ts文件进行开发（本文以修改index.ts文件为例），开发完成后执行打包命令将index.ts编译为index.js用于后续的上传。
  | 文件 | 说明 |
  | --- | --- |
  | GOBERTS.d.ts | 类型声明文件。 |
  | GOBERTS.js | 实时服务器SDK代码。 |
  | index.js | 需要上传到实时服务器的文件。 |
  | index.ts | 业务代码文件。 |
  | package.json | 项目管理文件。 |
  | README.md | 使用指导文件。 |
  | rollup.config.js | 项目打包配置文件。 注意： 请勿随意改动该文件。 |
  | tsconfig.build.json | ts编译配置文件。 |
  | tsconfig.json | ts编译配置文件。 |

#### 安装依赖

使用IDE工具打开实时服务器SDK，进入工程目录下，执行如下命令安装相关依赖。

```
npm install
```
