---
title: "ohpm-repo start"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-start
fileName: ide-ohpm-repo-start
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Related Commands"
updated: "2026-12-03 06:51:52"
---
# ohpm-repo start

Starts the ohpm-repo service.

#### Prerequisites

The [install command](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-install) has been successfully executed, and environment variables have been updated as required.

#### Command Format

```
ohpm-repo start
```

#### Description

Starts the ohpm-repo service and creates an ohpm-repo instance.

During startup, **pid** of the ohpm-repo service is stored in the **<*deploy_root*>/runtime/.pid** file, where **<*deploy_root*>** indicates the [ohpm-repo deployment directory](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section77641227123).

#### Example

Run the following command:

```
ohpm-repo start
```

The following is an output example:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/8xN9b1VdSN2baLrn80wO_w/en-us_image_0000002821823641.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=0551BD16967A767CE3DC3CEBCB9660F2EE1DFEB488E555D78BC01642B3C78AEE)
