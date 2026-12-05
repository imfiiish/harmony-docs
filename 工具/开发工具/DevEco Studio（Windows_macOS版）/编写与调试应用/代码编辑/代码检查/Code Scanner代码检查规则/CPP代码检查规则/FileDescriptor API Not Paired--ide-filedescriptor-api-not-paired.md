---
title: "FileDescriptor API Not Paired"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-filedescriptor-api-not-paired
fileName: ide-filedescriptor-api-not-paired
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Scanner代码检查规则 > CPP代码检查规则"
updated: "2026-11-28 01:34:44"
---
# FileDescriptor API Not Paired

使用open()打开的文件描述符，使用完毕后，需及时调用close()关闭，避免文件描述符无法回收，造成内存泄漏。

#### 规则配置

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "FileDescriptor API Not Paired",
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
// 正例代码

#include <fcntl.h>
#include <unistd.h>
void OpenFileWithClose() 
{
    int fd = open("/path/to/file", O_RDONLY);
    
    if (fd == -1) {
        return;
    }
    
    // 读取文件...
    
    // 正确关闭文件描述符
    close(fd);
}
```

#### 反例

```
// 反例代码

#include <fcntl.h>
void OpenFileWithoutClose() 
{
    // 打开文件
    int fd = open("/path/to/file", O_RDONLY);
    
    if (fd == -1) {
        return;
    }
    
    // 读取文件...
    
    // 未关闭 - 文件描述符泄漏！
}
```

Code Scanner代码检查规则的配置指导请参考[1.6.3 代码检查工具（codescanner）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codescanner)
