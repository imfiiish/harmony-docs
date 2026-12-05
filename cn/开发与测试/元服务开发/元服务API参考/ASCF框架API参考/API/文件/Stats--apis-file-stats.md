---
title: "Stats"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/apis-file-stats
fileName: apis-file-stats
lang: cn
section: "开发与测试 > 元服务开发 > 元服务API参考 > ASCF框架API参考 > API > 文件"
updated: "2026-11-27 06:56:05"
---
# Stats

描述文件状态的对象。

**属性：**

**起始版本：** 1.0.4

| 参数 | 类型 | 描述 |
| --- | --- | --- |
| mode | number | 文件的类型和存取的权限。 |
| size | number | 文件大小，单位：Byte。 |
| lastAccessedTime | number | 文件最近一次被存取或被执行的时间，unix时间戳。 |
| lastModifiedTime | number | 文件最后一次被修改的时间，unix时间戳。 |

#### Stats.isDirectory

Stats.isDirectory(): boolean

判断当前文件是否一个目录。

**起始版本：** 1.0.4

**示例：**

```
const fileSystemManager = has.getFileSystemManager();
const fd = fileSystemManager.openSync({
  filePath: 'internal://cache/test.txt'
});
const stats = fileSystemManager.fstatSync({
  fd: fd
});
console.info(stats.isDirectory());
```

#### Stats.isFile

Stats.isFile(): boolean

判断当前文件是否一个普通文件。

**起始版本：** 1.0.4

**示例：**

```
const fileSystemManager = has.getFileSystemManager();
const fd = fileSystemManager.openSync({
  filePath: 'internal://cache/test.txt'
});
const stats = fileSystemManager.fstatSync({
  fd: fd
});
console.info(stats.isFile());
```
