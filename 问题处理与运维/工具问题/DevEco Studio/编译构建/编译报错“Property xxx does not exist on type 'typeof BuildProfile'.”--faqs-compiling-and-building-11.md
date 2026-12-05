---
title: "编译报错“Property xxx does not exist on type 'typeof BuildProfile'.”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-11
fileName: faqs-compiling-and-building-11
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:14:44"
---
# 编译报错“Property xxx does not exist on type 'typeof BuildProfile'.”

**问题现象****1**

使用自定义参数BuildProfile时，编译过程中未出现异常，但编译构建失败，提示“Property xxx does not exist on type 'typeof BuildProfile'”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/w5OFAGYrSxq0XYXedO054A/zh-cn_image_0000002624638386.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2AAEE7F1AFEDA6452028FD5E5A4C7E54E24C0C55D00351D75498ECB3A8B3412)

**解决措施**

检查当前模块下build-profile.json5文件中targets>buildProfileFields配置的自定义参数的key值是否一致。如果不一致，请将targets内所有buildProfileFields的key值统一。

以下为导致编译报错的配置示例：

```
"targets": [
  {
    "name": "default",
    "config": {
      "buildOption": {
        "arkOptions": {
          "buildProfileFields": {
            "targetName": "default"
          }
        }
      }
    }
  },
  {
    "name": "default1",
    "config": {
      "buildOption": {
        "arkOptions": {
          "buildProfileFields": {
            "targetName1": "default1"
          }
        }
      }
    }
  }
]
```

将targets内所有buildProfileFields的key值修改为一致，例如都修改为targetName。

**问题现象2**

使用了自定义参数BuildProfile并且编译器标红且构建失败，提示“Property xxx does not exist on type 'typeof BuildProfile'.”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/yZV2orZLSFSAnNM-8PHpmw/zh-cn_image_0000002654837791.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=847796DD7CE2700004A36A38A59BE756EDA6BE8E12EBA3EE53EC7B7899E3164A)

**解决措施**

检查当前模块下的 build-profile.json5文件，确保buildProfileFields中已添加所使用的自定义参数。
