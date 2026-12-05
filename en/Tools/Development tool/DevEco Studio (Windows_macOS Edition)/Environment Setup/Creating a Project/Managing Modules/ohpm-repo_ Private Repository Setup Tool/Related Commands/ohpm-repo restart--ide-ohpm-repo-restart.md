---
title: "ohpm-repo restart"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-restart
fileName: ide-ohpm-repo-restart
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands"
updated: "2026-12-03 06:51:52"
---
# ohpm-repo restart

Restarts the ohpm-repo service.

#### Prerequisites

The [install command](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-install) has been successfully executed, and environment variables have been updated as required.

#### Command Format

```
ohpm-repo restart
```

#### Description

Stops the current ohpm-repo service and restarts a new ohpm-repo service.

During startup, **pid** of the ohpm-repo service is stored in the **<*deploy_root*>/runtime/.pid** file, where **<*deploy_root*>** indicates the [ohpm-repo deployment directory](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section77641227123).

#### Example

Run the following command:

```
ohpm-repo restart
```

The following is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/I-wwdN0gR5qb1yBbr1AhSg/en-us_image_0000002821743583.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E1E768A93939F4C555A26AAD7958CD711EE3B32334C004D57CDBB2E7927E4C5)
