---
title: "Managing Product Marketing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/managing-product-marketing-0000001100014696
fileName: managing-product-marketing-0000001100014696
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Operating an App > Product Management"
updated: "2025-09-23 03:14:10"
---
# Managing Product Marketing

You can package a specified product for promotion and display its publicity image, name, and description on your game details page on AppGallery (10.2.0 and later versions). Users can directly purchase the product on the game details page. This process is referred to as product marketing.

Currently, product marketing supports the following modes:

- Deep link: When a user taps to purchase a product on AppGallery, the user will be redirected to your game and instructed to complete the purchase.
- Direct purchase: When a user taps to purchase a product on AppGallery, HMS Core (APK) initiates a payment request. After the payment is complete, Huawei server instructs your server to complete the product delivery.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111409.08965392795097619901619929793048:50001231000000:2800:A1182397CF4EB32F29C3E8BAE1E71429C92CF7B0CD710CF840A6D29685F8E26E.png)

Currently, the product marketing management function supports only games that are developed by company developers and released in the Chinese mainland.

#### Before You Start

- Create a product.
- Add the Chinese mainland to the release countries/regions of your game.
- Prepare a JPG or PNG image of the resolution 1024 x 1024 px as the product marketing image to be displayed on the game's details page on AppGallery.
- (Recommended) Use Google Chrome 62.0.3202.62 or later to access the service.

#### Procedure

1. Sign in to AppGallery Connect and choose Apps/Atomic services.
2. Click the game for which you want to manage product marketing.
3. Go to Operate > Products > Product Management > Product marketing and click Select product.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111410.07445780780105167887478659564333:50001231000000:2800:8EBD6DB2433267A9732896EA98614F4D452AF2C547F52DC6A826F7FEBD606644.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111410.10553618958013747210862724674052:50001231000000:2800:B869F5A40A748BF4A5E81830E41302AAC6F4BC48262AEE311A19224213A53F2B.png)

The **Product marketing** tab page is displayed only for games that are distributed to the Chinese mainland.

1. Select a product for marketing and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111410.27534417774066945179633322640080:50001231000000:2800:A08FA02FAA6294905CE57B7D1B379826B2CDD98386886BF1B3365D3BE3175A38.png)

1. Click Upload next to the product.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111410.37543940628871602083433608854299:50001231000000:2800:A63A1B03E44543903E8FE3E307C7B9F1EFF64A53649BA438F688FC921FDC5E2E.png)

1. Configure your materials as prompted and click Submit.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250923111410.86468140563637770974158932136417:50001231000000:2800:07EC94FA9E5E9A5897F71D54FB9C9221E8993850D78FD4524F5EC8213084FA89.png)
  The following table provides the related parameters.
  | Parameter | Description |
  | --- | --- |
  | Product marketing image | Product icon to be displayed on the game details page on AppGallery. The product icon must be a PNG or JPG image of the resolution 1024 x 1024 px and must be different from the app icon. |
  | Deep link | A link that redirects users to the game's specific page for purchasing the product. You are advised to set this link to one that can automatically start Huawei Pay. NOTE: This parameter is optional for non-subscriptions.For auto-renewable subscriptions, this parameter is mandatory, and only the deep link mode is supported.If both **Deep link** and **Delivery notification URL** are set, the deep link mode is preferred.A deep link and digital product redemption code cannot be configured at the same time. If you have configured a redemption code, this parameter is unavailable. |
  | Remarks for review | Remarks of product marketing, which can be used as a review reference. |
  | Delivery notification URL | If the direct purchase mode is required for product marketing, set this parameter to the delivery notification URL that Huawei server uses to send a delivery notification to your server after a user successfully purchases a product on the game details page. You need to provide the URL. NOTE: This parameter is optional for non-subscriptions.This parameter is not displayed for auto-renewable subscriptions.A delivery notification URL and digital product redemption code cannot be configured at the same time. If you have configured a redemption code, this parameter is unavailable. |
  | Address for canceling the subscription relationship | You need to provide this URL so that Huawei server can use it to send a subscription cancellation notification to your server. The notification will be sent after a refund is complete through an API or by operations personnel. NOTE: This parameter is optional for non-subscriptions.This parameter is not displayed for auto-renewable subscriptions.An address for canceling the subscription relationship and the digital product redemption code cannot be configured at the same time. If you have configured a redemption code, this parameter is unavailable. |
