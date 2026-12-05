---
title: "系统变量"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-basic-system-var
fileName: cannkit-basic-system-var
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 自定义算子开发 > AscendC算子开发 > AscendC昇腾到麒麟兼容性迁移指南 > Ascend910B/Ascend910C到KirinX90/Kirin9030迁移指导 > 基础API迁移指导"
updated: "2026-11-30 07:04:34"
---
# 系统变量

KirinX90/Kirin9030处理器不支持如下系统变量访问接口。

**表1** 系统变量兼容说明

| 基础API | 兼容说明 |
| --- | --- |
| CheckLocalMemoryIA | 不支持。 CheckLocalMemoryIA监视设定范围内的UB读写行为，如果监视到有设定范围的读写行为则会出现EXCEPTION报错，未监视到设定范围的读写行为则不会报错。 该接口为调测接口，对功能无影响。 |
