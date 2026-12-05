---
title: "ComponentContentNotRelease"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-componentcontentnotrelease
fileName: ide-componentcontentnotrelease
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Scanner代码检查规则 > ArkTS代码检查规则"
updated: "2026-11-28 01:34:42"
---
# ComponentContentNotRelease

通过构造函数创建的ComponentContent对象，其底层使用了BuilderNode。使用完毕后，需及时调用dispose()释放对实体节点的引用，避免导致内存泄漏。

#### 规则配置

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "ComponentContentNotRelease",
          "severity": "error",
          "skip": false
        }
      ]
    }
  }
}
```

#### 正例

```
import { ComponentContent } from '@kit.ArkUI';
@Builder
function buildText() {
  Text('buildText')
}

/**
 * 正例：正确释放资源
 */
@Component
export struct TestRelease {
  private content: ComponentContent<Object> | null = null;
  aboutToAppear() {
    this.content = new ComponentContent<Object>(this.getUIContext(), wrapBuilder(buildText));
  }
  build() {
    Text('Hello TestRelease')
  }
  aboutToDisappear() {
    this.content?.dispose();
  }
}
```

#### 反例

```
import { ComponentContent } from '@kit.ArkUI';
@Builder
function buildText() {
  Text('buildText')
}

/**
 * 反例：未释放资源
 */
@Component
export struct TestNotRelease {
  private content: ComponentContent<Object> | null = null;
  aboutToAppear() {
    this.content = new ComponentContent<Object>(this.getUIContext(), wrapBuilder(buildText)); // leak
  }
  build() {
    Text('Hello TestNotRelease')
  }
  aboutToDisappear() {
    console.log('Do nothing');
  }
}
```

Code Scanner代码检查规则的配置指导请参考[1.6.3 代码检查工具（codescanner）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codescanner)
