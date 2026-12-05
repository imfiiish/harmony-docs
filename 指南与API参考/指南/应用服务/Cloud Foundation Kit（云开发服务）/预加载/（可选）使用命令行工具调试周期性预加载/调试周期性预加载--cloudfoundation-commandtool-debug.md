---
title: "调试周期性预加载"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-commandtool-debug
fileName: cloudfoundation-commandtool-debug
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > 预加载 > （可选）使用命令行工具调试周期性预加载"
updated: "2026-11-30 07:08:56"
---
# 调试周期性预加载

prefetch_test_tool是为周期性预加载功能提供的一种命令行工具，开发者集成预加载服务后，使用该工具可以更方便、更高效地进行周期性预加载功能测试和调试，提高开发效率，同时确保预加载服务的平稳运行。

当前命令行工具支持的命令集如下：

| 命令名 | 描述 |
| --- | --- |
| [getcache](#调试命令) | 提供获取周期性预加载数据的能力。 |

#### 调试准备

使用命令行工具调试周期性预加载之前，需要完成以下准备工作：

- 您已在开发者联盟官网注册账号并通过实名认证，详情请参见[注册认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-registration-verification-0000002722787594)。
- 您已在本地安装DevEco Studio 5.0.3 Release及以上版本。
- 手机/平板终端设备的ROM版本已升级至HarmonyOS 6.0.0 Beta5及以上版本。
- 设置HAP包的“Build Mode”为“debug”，且已[申请调试证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-debug-cert-0000002283256797)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/lQRQzaJRQqeA4g9scUuyCQ/zh-cn_image_0000002826512613.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECCE2F88F9CA0D82FB040139BFCACB9E3BD4E5471D132F9291C68326D061EFCF)

#### 切换shell环境

prefetch_test_tool命令行工具基于hdc shell调试，需要切换到hdc shell命令环境。

1. PC连接调试设备。连接方式请根据实际情况选择，详情请参见[设备连接管理](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc#设备连接管理)。
2. 打开DevEco Studio，菜单栏选择“View > Tool Windows > Terminal”进入Terminal窗口。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/_8MKZTHpQHOVf8gOpP_yMw/zh-cn_image_0000002798152618.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1262C674E0DF11C90F135BAE96491BE5B2DF0DD6018025834AFC0D1940E006B)
3. 输入hdc shell，切换到hdc shell命令环境。切换过程中如果出现报错，请参见[常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc#常见问题)排查解决。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/_YjipERWSeOAQXqjR8tpkQ/zh-cn_image_0000002797992688.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=B03125A20E730FC8D2FFD38EBAFE74FD5136D57095925B94F20D2A23D71E16B6)

#### 调试命令

命令名“getcache”，提供获取周期性预加载数据的能力。

#### 命令格式

```
cf_prefetch getcache -m <bundlename>
```

#### 命令选项

| 命令选项 | 必填(M)/选填(O) | 描述 | 示例 |
| --- | --- | --- | --- |
| -m | M | 应用包名。此处的包名需要与您在HarmonyOS 开发者中心创建应用时配置的包名保持一致。 | cf_prefetch getcache -m com.huawei.hms.xs.test |

#### 调用示例

#### 正常场景

- 输入cf_prefetch help，获取命令行工具的使用说明。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/GWSEmLJiRrec6VvbjcBGEQ/zh-cn_image_0000002826632555.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=60696330F099E23118FDBE3B57BF46845138A9D7BDF284EA3D415DEE76507A29)
- 输入cf_prefetch getcache -h，获取getcache命令支持的参数信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/dADhHVPNQtO6-TFOx-EjzA/zh-cn_image_0000002826512615.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=5647FE06C03445DA53E959C314594094FFACD7F8A5D8BD13230D6BAE7F79DD6A)
- 输入cf_prefetch getcache -m <bundlename>，立即向云侧请求获取一次周期性预加载数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/HQetXtX7QWyx6lZL-DxrOw/zh-cn_image_0000002798152620.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=D52982574B909BC4D8317A0F377A720406258F44E02E8A999A08143F12E01175)
  如果返回结果中的“fetch data timestamp”不是当前时间，则表示仍为上一次成功拉取数据的时间戳，此次数据拉取失败，请参见[异常场景](#异常场景)排查。

#### 异常场景

- 链路不通，例如无网络情况；或周期性预加载配置不正确。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/yS2UCy21RvWny03dIO3bxg/zh-cn_image_0000002797992692.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=A814B943A3B092C40A7828C2238C852DB8FDF74552A2CFED9A479D1B870A78C8)
- 命令行工具内部错误。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/snXtmqWIRZa2U1ErhTH-2Q/zh-cn_image_0000002826632557.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=20D2FEEE0BEB1141123CD4456D18A52E4AD06D68699330CD6F111F14D38EBEB3)
- HAP包非debug调试模式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/3ferYdn2TVye76QjFWAXMA/zh-cn_image_0000002826512617.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=93F07146C376DB203099DC54C95490371C181A3C2EFC581E940096704FF9C4A6)
- 应用包名输入错误。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/XUnlQoe9QlOsJCO-C40tDA/zh-cn_image_0000002798152622.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CB9B560CF545D2CD9C98642A2C204CB7F82D8DB62837F8543FC14998F072AE7)
