---
title: "Scan Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-scankit-b123sp18
fileName: js-apidiff-scankit-b123sp18
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.2(14) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:20"
---
# Scan Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：customScan； API声明：function init(options?: scanBarcode.ScanOptions): void; 差异内容：1000500001,401 | 类名：customScan； API声明：function init(options?: scanBarcode.ScanOptions): void; 差异内容：1000500001,201,401 | api/@hms.core.scan.customScan.d.ts |
| 错误码变更 | 类名：customScan； API声明：function start(viewControl: ViewControl, callback: AsyncCallback<Array<scanBarcode.ScanResult>>, frameCallback?: AsyncCallback<ScanFrame>): void; 差异内容：1000500001,401 | 类名：customScan； API声明：function start(viewControl: ViewControl, callback: AsyncCallback<Array<scanBarcode.ScanResult>>, frameCallback?: AsyncCallback<ScanFrame>): void; 差异内容：1000500001,201,401 | api/@hms.core.scan.customScan.d.ts |
| 错误码变更 | 类名：customScan； API声明：function start(viewControl: ViewControl): Promise<Array<scanBarcode.ScanResult>>; 差异内容：1000500001,401 | 类名：customScan； API声明：function start(viewControl: ViewControl): Promise<Array<scanBarcode.ScanResult>>; 差异内容：1000500001,201,401 | api/@hms.core.scan.customScan.d.ts |
