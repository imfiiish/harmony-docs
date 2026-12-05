---
title: "Remote Communication Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-remotecommunicationkit-7002
fileName: js-apidiff-remotecommunicationkit-7002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta2引入的API"
updated: "2026-11-30 09:44:22"
---
# Remote Communication Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：TracingConfiguration； API声明：plaintextInException?: boolean; 差异内容：plaintextInException?: boolean; | api/@hms.collaboration.rcp.d.ts |
| 新增API | NA | 类名：rcp； API声明：export type CertificateDecompress = 'zlib' \| 'brotli'; 差异内容：export type CertificateDecompress = 'zlib' \| 'brotli'; | api/@hms.collaboration.rcp.d.ts |
| 新增API | NA | 类名：rcp； API声明：export type SecurityLayerType = 'ssl-tls' \| 'tlcp'; 差异内容：export type SecurityLayerType = 'ssl-tls' \| 'tlcp'; | api/@hms.collaboration.rcp.d.ts |
| 新增API | NA | 类名：SecurityConfiguration； API声明：certificateEnc?: ClientCertificate; 差异内容：certificateEnc?: ClientCertificate; | api/@hms.collaboration.rcp.d.ts |
| 新增API | NA | 类名：SecurityConfiguration； API声明：securityLayerType?: SecurityLayerType; 差异内容：securityLayerType?: SecurityLayerType; | api/@hms.collaboration.rcp.d.ts |
| 新增API | NA | 类名：SecurityConfiguration； API声明：certificateDecompress?: CertificateDecompress \| CertificateDecompress[]; 差异内容：certificateDecompress?: CertificateDecompress \| CertificateDecompress[]; | api/@hms.collaboration.rcp.d.ts |
| 新增API | NA | 类名：rcp； API声明：export type SessionPathPreference = 'auto' \| 'cellular-if-could' \| 'mptcp'; 差异内容：export type SessionPathPreference = 'auto' \| 'cellular-if-could' \| 'mptcp'; | api/@hms.collaboration.rcp.d.ts |
| 新增API | NA | 类名：SessionConfiguration； API声明：sessionPathPreference?: SessionPathPreference; 差异内容：sessionPathPreference?: SessionPathPreference; | api/@hms.collaboration.rcp.d.ts |
