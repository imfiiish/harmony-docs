---
title: "应用崩溃问题检测方法"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-runtime-crash-detection
fileName: bpta-stability-runtime-crash-detection
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性检测 > 运行态稳定性检测 > 应用异常退出类问题检测方法"
updated: "2026-11-30 08:03:37"
---
# 应用崩溃问题检测方法

应用崩溃是指应用进程在运行过程中发生不可恢复的异常，最终导致进程非预期的退出。目前有以下两类场景应用会发生崩溃：

1. Native代码未处理崩溃异常信号会生成CPP Crash日志。检测方法详见Cpp Crash（进程崩溃）检测，崩溃异常信号详见系统处理的崩溃信号。
2. ArkTS/JS代码未处理异常会生成JS Crash日志，检测方法详见JS Crash（进程崩溃）检测。
