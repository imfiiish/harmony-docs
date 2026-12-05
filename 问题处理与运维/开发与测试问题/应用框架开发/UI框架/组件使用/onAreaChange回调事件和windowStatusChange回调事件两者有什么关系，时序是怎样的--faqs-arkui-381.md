---
title: "onAreaChange回调事件和windowStatusChange回调事件两者有什么关系，时序是怎样的"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-381
fileName: faqs-arkui-381
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:42"
---
# onAreaChange回调事件和windowStatusChange回调事件两者有什么关系，时序是怎样的

onAreaChange是组件的回调事件，在组件布局的位置或者宽高发生变化时回调，即布局变化可能由父容器调整等非窗口状态因素触发。而windowStatusChange是窗口的回调事件，在窗口状态变化时回调，即窗口状态变化可能由系统事件等非组件布局因素触发。二者描述的对象不同，触发顺序没有必然关系，如调整窗口大小时可能同时触发windowStatusChange和组件的onAreaChange，但两者由不同机制驱动，当用户调整窗口大小时，通常先触发windowStatusChange事件，随后由于布局变化触发组件的onAreaChange事件。
