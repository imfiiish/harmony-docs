---
title: "DeviceTypeInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-devicetypeinfo-0000002236201270
fileName: agc-help-publish-api-data-devicetypeinfo-0000002236201270
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# DeviceTypeInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| deviceType | M | Integer(32) | 设备类型。 取值范围： 4：手机5：平板8：智慧屏12：智能手表14：运动手表19：PC/2in1 |
| appAdapters | O | String(32) | 适配设备类型。 取值范围： 5：平板 说明： 当deviceType为4（手机）时，系统会默认兼容分发到平板设备，即给appAdapters赋值5。 19：PC/2in1 |
| remoteControl | O | String(16) | 遥控设备。 取值范围： 1：遥控器 说明： 当设备类型为智慧屏，即deviceType为8时，此字段才需填写。 |
