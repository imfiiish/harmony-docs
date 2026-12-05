---
title: "@correctness/reasons-for-user-grant-check"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-reasons-for-user-grant-check
fileName: ide-reasons-for-user-grant-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 正确性规则@correctness"
updated: "2026-11-28 01:34:48"
---
# @correctness/reasons-for-user-grant-check

应用申请权限时，建议配置明确、合理的使用场景和申请理由，避免申请失败。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@correctness/reasons-for-user-grant-check": "suggestion"
  }
}
```

#### 选项

该规则无需配置选项。

#### 正例

```
// module.json5
{
  "module": {
    "requestPermissions": [
      {
        "name": "ohos.permission.CAMERA",
        "reason": "$string:perm_camera_reason",   
      }
    ]
  }
}
```

```
// string.json
{
  "string": [   
    {
      "name": "perm_camera_reason",
      "value": "需要使用相机进行拍照"
    }
  ]
}
```

#### 反例

```
// module.json5
{
  "module": {
    "requestPermissions": [
      {
        "name": "ohos.permission.READ_CALENDAR",
        "reason": "$string:perm_unresolvable_key",
      }
    ]
  }
}
```

```
// string.json
{
  "string": [
    {
      "name": "perm_unresolvable_key",
      "value": "desc"
    }
  ]
}
```

#### 规则集

```
plugin:@correctness/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
