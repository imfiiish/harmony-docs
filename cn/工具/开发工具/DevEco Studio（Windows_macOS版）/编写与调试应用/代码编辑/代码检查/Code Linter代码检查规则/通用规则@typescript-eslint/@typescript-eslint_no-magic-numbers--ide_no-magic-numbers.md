---
title: "@typescript-eslint/no-magic-numbers"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide_no-magic-numbers
fileName: ide_no-magic-numbers
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Linter代码检查规则 > 通用规则@typescript-eslint"
updated: "2026-11-28 01:34:49"
---
# @typescript-eslint/no-magic-numbers

禁止使用魔法数字。

“魔法数字”是在代码中多次出现但没有明确含义的数字，最好将它们替换为常量。

#### 规则配置

```
// code-linter.json5
{
  "rules": {
    "@typescript-eslint/no-magic-numbers": "warn"
  }
}
```

#### 选项

详情请参考[@typescript-eslint/no-magic-numbers选项](https://typescript-eslint.nodejs.cn/rules/no-magic-numbers#选项)。

#### 正例

```
const TAX = 0.25;
const dutyFreePrice = 100;
export const finalPrice = dutyFreePrice + dutyFreePrice * TAX;
```

#### 反例

```
export const finalPrice = 100 + 100 * 0.25;

const data = ['foo', 'bar', 'baz'];
export const dataLast = data[2];
```

#### 规则集

```
plugin:@typescript-eslint/all
```

Code Linter代码检查规则的配置指导请参考[Code Linter代码检查（ArkTS/TS）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-linter)。
