---
title: "Payment Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-paymentkit-6101
fileName: js-apidiff-paymentkit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:13"
---
# Payment Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace promotionService Difference: declare namespace promotionService | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: promotionService; API declaration: class PromotionComponentController Difference: class PromotionComponentController | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: PromotionComponentController; API declaration: private context: UIContext; Difference: private context: UIContext; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: PromotionComponentController; API declaration: public startPromotionEntryDialog(mercNo: string, offset?: number): Promise<UserAction>; Difference: public startPromotionEntryDialog(mercNo: string, offset?: number): Promise<UserAction>; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: promotionService; API declaration: function startPromotionDetailPopup(context: common.Context, mercNo: string): Promise<UserAction>; Difference: function startPromotionDetailPopup(context: common.Context, mercNo: string): Promise<UserAction>; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: promotionService; API declaration: function startUserChooseCouponsPopup(context: common.Context, orderContext: OrderContext): Promise<CouponDetail[]>; Difference: function startUserChooseCouponsPopup(context: common.Context, orderContext: OrderContext): Promise<CouponDetail[]>; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: promotionService; API declaration: interface UserAction Difference: interface UserAction | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: UserAction; API declaration: doNothing: boolean; Difference: doNothing: boolean; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: UserAction; API declaration: useButtonClicked: boolean; Difference: useButtonClicked: boolean; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: UserAction; API declaration: receiveButtonClicked: boolean; Difference: receiveButtonClicked: boolean; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: promotionService; API declaration: interface OrderContext Difference: interface OrderContext | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: OrderContext; API declaration: mercNo: string; Difference: mercNo: string; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: OrderContext; API declaration: tradeOrderAmount: number; Difference: tradeOrderAmount: number; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: OrderContext; API declaration: goodsCodes?: string[]; Difference: goodsCodes?: string[]; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: OrderContext; API declaration: authId: string; Difference: authId: string; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: OrderContext; API declaration: sign: string; Difference: sign: string; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: promotionService; API declaration: enum CouponCategory Difference: enum CouponCategory | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: CouponCategory; API declaration: PLATFORM_COUPON = 0 Difference: PLATFORM_COUPON = 0 | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: promotionService; API declaration: enum CouponType Difference: enum CouponType | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: CouponType; API declaration: VOUCHER = 0 Difference: VOUCHER = 0 | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: promotionService; API declaration: interface CouponDetail Difference: interface CouponDetail | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: CouponDetail; API declaration: couponCategory: CouponCategory; Difference: couponCategory: CouponCategory; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: CouponDetail; API declaration: couponCode: string; Difference: couponCode: string; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: CouponDetail; API declaration: batchNo: string; Difference: batchNo: string; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: CouponDetail; API declaration: couponType: CouponType; Difference: couponType: CouponType; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: CouponDetail; API declaration: effectiveTime: number; Difference: effectiveTime: number; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: CouponDetail; API declaration: expireTime: number; Difference: expireTime: number; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: CouponDetail; API declaration: amount?: number; Difference: amount?: number; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: CouponDetail; API declaration: logoUrl: string; Difference: logoUrl: string; | api/@hms.core.payment.promotionService.d.ets |
| API added | NA | Class Name: CouponDetail; API declaration: couponDesc: string; Difference: couponDesc: string; | api/@hms.core.payment.promotionService.d.ets |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.core.payment.promotionService.d.ets Difference: PaymentKit | api/@hms.core.payment.promotionService.d.ets |
