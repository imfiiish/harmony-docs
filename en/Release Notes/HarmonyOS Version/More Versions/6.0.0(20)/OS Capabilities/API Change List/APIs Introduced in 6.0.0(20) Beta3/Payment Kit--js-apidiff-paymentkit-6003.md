---
title: "Payment Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-paymentkit-6003
fileName: js-apidiff-paymentkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:13"
---
# Payment Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace thirdPaymentService Difference: declare namespace thirdPaymentService | api/@hms.core.payment.thirdPaymentService.d.ts |
| API added | NA | Class Name: thirdPaymentService; API declaration: class ThirdPayClient Difference: class ThirdPayClient | api/@hms.core.payment.thirdPaymentService.d.ts |
| API added | NA | Class Name: ThirdPayClient; API declaration: handlePayCallback(want: Want): boolean; Difference: handlePayCallback(want: Want): boolean; | api/@hms.core.payment.thirdPaymentService.d.ts |
| API added | NA | Class Name: ThirdPayClient; API declaration: pay(payInfo: string): Promise<void>; Difference: pay(payInfo: string): Promise<void>; | api/@hms.core.payment.thirdPaymentService.d.ts |
| API added | NA | Class Name: thirdPaymentService; API declaration: enum PayMethod Difference: enum PayMethod | api/@hms.core.payment.thirdPaymentService.d.ts |
| API added | NA | Class Name: PayMethod; API declaration: WECHAT_PAY = 'wechat_pay' Difference: WECHAT_PAY = 'wechat_pay' | api/@hms.core.payment.thirdPaymentService.d.ts |
| API added | NA | Class Name: PayMethod; API declaration: ALI_PAY = 'ali_pay' Difference: ALI_PAY = 'ali_pay' | api/@hms.core.payment.thirdPaymentService.d.ts |
| API added | NA | Class Name: PayMethod; API declaration: WECHAT_MINI_PROGRAM = 'wechat_mini_program' Difference: WECHAT_MINI_PROGRAM = 'wechat_mini_program' | api/@hms.core.payment.thirdPaymentService.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.core.payment.thirdPaymentService.d.ts Difference: PaymentKit | api/@hms.core.payment.thirdPaymentService.d.ts |
