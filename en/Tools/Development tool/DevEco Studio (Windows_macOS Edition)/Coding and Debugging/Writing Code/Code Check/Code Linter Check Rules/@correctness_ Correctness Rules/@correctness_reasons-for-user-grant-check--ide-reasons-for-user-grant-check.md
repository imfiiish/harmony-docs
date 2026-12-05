---
title: "@correctness/reasons-for-user-grant-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-reasons-for-user-grant-check
fileName: ide-reasons-for-user-grant-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @correctness: Correctness Rules"
updated: "2026-12-03 06:51:58"
---
# @correctness/reasons-for-user-grant-check

Request permissions with clear and reasonable use cases and reasons to avoid request failures.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@correctness/reasons-for-user-grant-check": "suggestion"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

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
      "value": "Used to take photos with the camera."
    }
  ]
}
```

#### Example of Incorrect Code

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

#### Rule Set

```
plugin:@correctness/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
