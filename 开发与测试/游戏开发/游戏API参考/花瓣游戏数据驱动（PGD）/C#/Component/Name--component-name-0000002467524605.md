---
title: "Name"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/component-name-0000002467524605
fileName: component-name-0000002467524605
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Component"
updated: "2026-10-26 08:59:38"
---
# Name

| Class/Struct Info |
| --- |
| public struct Name : IComponent 预设名字组件，继承了IComponent。 |

#### Constructor Summary

| Constructor Name And Description |
| --- |
| [Name](#section6236112513117)(string value) 设置名字构造器。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| value | string | 名字。 |
| Utf8 | byte[] | 名字值的UTF-8编码字节数组表达。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| string | [ToString](#section1031617010220)() 将名字以字符串形式返回。 |

#### Constructors

#### Name

| Constructor Name And Description |
| --- |
| void Name(string value) 设置名字。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| value | string | 名字。 |

Sample Code

```
// 创建Name组件
var name = new Name("Test-Name");
```

#### Methods

#### ToString

| Method |
| --- |
| string ToString() 将名字以字符串形式返回。 |

**Return**

| Type | Description |
| --- | --- |
| string | 名字。 |

Sample Code

```
// 创建Name组件
var name = new Name("Test-Name");
// 打印Name组件信息
name.ToString(); // "Test-Name"
```
