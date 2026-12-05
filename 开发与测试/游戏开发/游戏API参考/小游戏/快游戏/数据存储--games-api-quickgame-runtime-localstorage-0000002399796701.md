---
title: "数据存储"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-localstorage-0000002399796701
fileName: games-api-quickgame-runtime-localstorage-0000002399796701
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏"
updated: "2026-10-26 08:59:35"
---
# 数据存储

#### 属性

| 属性 | 说明 | 示例代码 |
| --- | --- | --- |
| length | length是一个变量属性，不是函数，用于获取存储在 localStorage 对象中的数据项数量（只读）。 | console.log(localStorage.length) |

#### 接口定义

| 接口 | 描述 |
| --- | --- |
| [localStorage.clear()](#section877451974) | 清空localStorage中的数据。 |
| [localStorage.removeItem(string key)](#section1292932920814) | 根据key删除单条存在localStorage中的数据。 |
| [localStorage.setItem(string key,string value)](#section214323414912) | 保存数据到localStorage。 |
| [localStorage.getItem(string key)](#section731992621014) | 根据key查询单条存在localStorage中的数据。 |
| [localStorage.key(number index)](#ZH-CN_TOPIC_0000002399796701__zh-cn_topic_0000001130711973_section711155914611) | 根据index下标查询对应的key数据。 |

#### localStorage.clear()

- 描述
  清空localStorage中的数据。

- 示例代码
  ```
  localStorage.clear()
  ```

#### localStorage.removeItem(string key)

- 描述
  根据key删除单条存在localStorage中的数据。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | key | string | M | 要删除的数据的Key值。 |

- 示例代码
  ```
  localStorage.removeItem("myKey");
  ```

#### localStorage.setItem(string key,string value)

- 描述
  保存数据到localStorage。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | key | string | M | 要存到localStorage中的数据的key。key允许存储的最大数据长度为1MB，所有数据存储的上限为10MB。 |
  | value | string | M | 要存到localStorage中的数据的值。 |

- 示例代码
  ```
  console.log(localStorage.setItem("myKey", JSON.stringify({'a': 'a'})))
  ```

#### localStorage.getItem(string key)

- 描述
  根据key查询单条存在localStorage中的数据。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | key | string | M | 存在localStorage中数据的key值。 |

- 示例代码
  ```
  console.log(localStorage.getItem("myKey"))
  ```
