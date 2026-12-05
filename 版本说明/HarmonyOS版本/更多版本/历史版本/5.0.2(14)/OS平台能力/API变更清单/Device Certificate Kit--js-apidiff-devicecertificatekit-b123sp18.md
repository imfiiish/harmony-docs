---
title: "Device Certificate Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-devicecertificatekit-b123sp18
fileName: js-apidiff-devicecertificatekit-b123sp18
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.2(14) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:19"
---
# Device Certificate Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：CertificateDialogErrorCode； API声明：ERROR_OPERATION_CANCELED = 29700002 差异内容：ERROR_OPERATION_CANCELED = 29700002 | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：CertificateDialogErrorCode； API声明：ERROR_OPERATION_FAILED = 29700003 差异内容：ERROR_OPERATION_FAILED = 29700003 | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：CertificateDialogErrorCode； API声明：ERROR_DEVICE_NOT_SUPPORTED = 29700004 差异内容：ERROR_DEVICE_NOT_SUPPORTED = 29700004 | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：certificateManagerDialog； API声明： export enum CertificateType 差异内容： export enum CertificateType | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：CertificateType； API声明：CA_CERT = 1 差异内容：CA_CERT = 1 | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：certificateManagerDialog； API声明： export enum CertificateScope 差异内容： export enum CertificateScope | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：CertificateScope； API声明：CURRENT_USER = 1 差异内容：CURRENT_USER = 1 | api/@ohos.security.certManagerDialog.d.ts |
| 新增API | NA | 类名：certificateManagerDialog； API声明：function openInstallCertificateDialog(context: common.Context, certType: CertificateType, certScope: CertificateScope, cert: Uint8Array): Promise<string>; 差异内容：function openInstallCertificateDialog(context: common.Context, certType: CertificateType, certScope: CertificateScope, cert: Uint8Array): Promise<string>; | api/@ohos.security.certManagerDialog.d.ts |
