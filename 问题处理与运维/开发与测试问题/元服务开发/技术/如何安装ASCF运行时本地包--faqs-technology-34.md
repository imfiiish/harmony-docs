---
title: "如何安装ASCF运行时本地包"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-34
fileName: faqs-technology-34
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:26"
---
# 如何安装ASCF运行时本地包

#### 问题现象

ASCF运行时创建了调试版本ASCF.hsp，如何将其安装到手机端？

#### 解决方案

首先手机连接到电脑设备，然后使用[bm工具](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/bm-tool)的命令编写安装脚本ascf-install.bat，与ASCF.hsp文件存放在同一目录，执行ascf-install.bat脚本进行安装。

ascf-install.bat脚本如下所示：

```
hdc shell bm dump-shared -a
hdc shell "bm dump -a | grep com.atomicservice | while IFS= read -r line; do grep_result=$(bm dump -n $line | grep com.huawei.hms.ascfruntime); if [ ! -z \"$grep_result\" ]; then bm uninstall -n $line; fi; done"
hdc shell bm uninstall -s -n com.huawei.hms.ascfruntime
hdc file send .\ASCF.hsp /data/local/tmp
hdc shell bm install -s data/local/tmp/ASCF.hsp
hdc shell bm dump-shared -n com.huawei.hms.ascfruntime
pause
```
