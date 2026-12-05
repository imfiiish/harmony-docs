---
title: "扫描表格，未生成EXCEL格式文档"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-vision-14
fileName: faqs-vision-14
lang: cn
section: "问题处理与运维 > 开发与测试问题 > AI功能开发 > 机器学习 > 场景化视觉（Vision）"
updated: "2026-10-27 03:14:34"
---
# 扫描表格，未生成EXCEL格式文档

#### 问题现象

参考官方文档Vision Kit（场景化视觉服务）的[开发实例](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/vision-documentscanner#开发实例)，支持识别的文件类型配置了表格类型，生成的文件格式设置为JPEG格式，手机扫描表格后未生成EXCEL格式文档，如何解决？

#### 背景知识

文档扫描[DocumentScanner](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/vision-document-scanner#documentscanner)控件提供拍摄文档并转换为高清扫描件的服务，支持将文档表格扫描后生成图片。

#### 解决方案

用手机对准表格扫描，预览界面左下角会出现“表格提取”按钮，需要点击“表格提取”按钮后才能进入表格提取页面，生成EXCEL格式文档。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/nHxywYaKS36TmqWw-PZyFw/zh-cn_image_0000002658914043.png?HW-CC-KV=V1&HW-CC-Date=20261205T121450Z&HW-CC-Expire=31536000000&HW-CC-Sign=21C68B3EB7C8D200C683FD2CC9E7714243CAB807F97719FBD237100349C6B1D0)

#### 常见FAQ

Q：HarmonyOS应用中调用文档扫描控件DocumentScanner不能弹出按钮转换，将表格照片转换为EXCEL表格，如何解决？

A：设置[DocumentScannerConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/vision-document-scanner#documentscannerconfig)的[DocType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/vision-document-scanner#doctype)属性仅为[DocType.SHEET]，然后识别时会作为表格去识别，回调返回的uri会是xlsx类型。设为[DocType.DOC,DocType.SHEET]，默认识别DOC，如果检测到有SHEET会在左下角显示表格提取，点击会跳转成表格提取预览流界面。

Q：调用textRecognition.recognizeText进行文本识别，这个接口的服务配额是多少？

A：配额是10000次/月。
