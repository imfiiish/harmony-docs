---
title: "常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-userguide-faq
fileName: ide-userguide-faq
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建"
updated: "2026-11-28 01:32:30"
---
# 常见问题

#### 批量导入和批量移除so库后，工程同步时提示"Unable to load external compile_commands.json”

**问题现象**

导入外部工程源码后，工程同步过程弹出“无效的JSON”报错。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/jfk0eox7Q0Wk1vroCiTIJA/zh-cn_image_0000002793022712.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8BB7B0FE7FDB9E409BC75F2C99AC9213BF58BC3B1A432982F4B7D46BE14520E)

**可能原因**

compile_commands.json文件内容格式不正确，不是有效的json文件。

**解决措施**

检查build_ohos下的compile_commands.json，确保其内容符合JSON数组格式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/m15UbvAqTSKRoIs5kzngQQ/zh-cn_image_0000002821822655.png?HW-CC-KV=V1&HW-CC-Date=20261205T121123Z&HW-CC-Expire=31536000000&HW-CC-Sign=36D6E168710A65EF35EEF1F5DEFE9CD2C7A420C5473EA608BF8F4293E9F47C2D)
