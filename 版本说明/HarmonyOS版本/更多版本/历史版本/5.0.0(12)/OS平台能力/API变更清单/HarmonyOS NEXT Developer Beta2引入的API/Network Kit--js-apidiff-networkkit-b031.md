---
title: "Network Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-networkkit-b031
fileName: js-apidiff-networkkit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:39"
---
# Network Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：HttpRequestOptions； API声明：certificatePinning?: CertificatePinning \| CertificatePinning[]; 差异内容：certificatePinning?: CertificatePinning \| CertificatePinning[]; | api/@ohos.net.http.d.ts |
| 新增API | NA | 类名：http； API声明： interface CertificatePinning 差异内容： interface CertificatePinning | api/@ohos.net.http.d.ts |
| 新增API | NA | 类名：CertificatePinning； API声明：publicKeyHash: string; 差异内容：publicKeyHash: string; | api/@ohos.net.http.d.ts |
| 新增API | NA | 类名：CertificatePinning； API声明：hashAlgorithm: 'SHA-256'; 差异内容：hashAlgorithm: 'SHA-256'; | api/@ohos.net.http.d.ts |
| 新增API | NA | 类名：UDPSocket； API声明：getLocalAddress(): Promise<NetAddress>; 差异内容：getLocalAddress(): Promise<NetAddress>; | api/@ohos.net.socket.d.ts |
| 新增API | NA | 类名：LocalSocket； API声明：getLocalAddress(): Promise<string>; 差异内容：getLocalAddress(): Promise<string>; | api/@ohos.net.socket.d.ts |
| 新增API | NA | 类名：LocalSocketConnection； API声明：getLocalAddress(): Promise<string>; 差异内容：getLocalAddress(): Promise<string>; | api/@ohos.net.socket.d.ts |
| 新增API | NA | 类名：LocalSocketServer； API声明：getLocalAddress(): Promise<string>; 差异内容：getLocalAddress(): Promise<string>; | api/@ohos.net.socket.d.ts |
| 新增API | NA | 类名：TCPSocket； API声明：getLocalAddress(): Promise<NetAddress>; 差异内容：getLocalAddress(): Promise<NetAddress>; | api/@ohos.net.socket.d.ts |
| 新增API | NA | 类名：TLSSocket； API声明：getLocalAddress(): Promise<NetAddress>; 差异内容：getLocalAddress(): Promise<NetAddress>; | api/@ohos.net.socket.d.ts |
| 新增API | NA | 类名：TCPSocketConnection； API声明：getLocalAddress(): Promise<NetAddress>; 差异内容：getLocalAddress(): Promise<NetAddress>; | api/@ohos.net.socket.d.ts |
| 新增API | NA | 类名：TCPSocketServer； API声明：getLocalAddress(): Promise<NetAddress>; 差异内容：getLocalAddress(): Promise<NetAddress>; | api/@ohos.net.socket.d.ts |
| 新增API | NA | 类名：TLSSocketConnection； API声明：getLocalAddress(): Promise<NetAddress>; 差异内容：getLocalAddress(): Promise<NetAddress>; | api/@ohos.net.socket.d.ts |
| 新增API | NA | 类名：TLSSocketServer； API声明：getLocalAddress(): Promise<NetAddress>; 差异内容：getLocalAddress(): Promise<NetAddress>; | api/@ohos.net.socket.d.ts |
