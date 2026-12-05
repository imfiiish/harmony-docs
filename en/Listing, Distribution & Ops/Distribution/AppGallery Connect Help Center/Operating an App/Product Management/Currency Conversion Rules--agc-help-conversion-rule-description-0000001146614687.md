---
title: "Currency Conversion Rules"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-conversion-rule-description-0000001146614687
fileName: agc-help-conversion-rule-description-0000001146614687
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Operating an App > Product Management"
updated: "2025-09-08 01:58:09"
---
# Currency Conversion Rules

After you set the base price of a product or an app and click **Convert prices**, the system calculates and optimizes the local tax-inclusive prices for the selected countries and regions based on the exchange rates and [tax rates](https://developer.huawei.com/consumer/en/doc/start/merchant-service-0000001053025967#section154132916309). This section describes the calculation and optimization rules.

#### Conversion Rules

- If the base price is tax-inclusive:
  - Tax-inclusive final price = Base price x Exchange rate
  - Tax amount = [Tax-inclusive final price/(1 + Tax rate)] x Tax rate
  Example: Assume that the base price is CNY7.08, CNY-USD exchange rate is 1/7, and tax rate is 10%. The tax-inclusive final price is USD7.08 x 1/7, that is, USD1.0114 and then optimized to USD1.06. The tax amount is [USD1.06/(1 + 10%)] x 10%, that is, USD0.096363 and rounded off to USD0.10.

- If the base price is tax-exclusive:
  - Tax-inclusive final price = Base price x Exchange rate x (1 + Tax rate)
  - Tax amount = Base price x Exchange rate x Tax rate
  Example: Assume that the base price is CNY7, CNY-USD exchange rate 1/7, and tax rate is 10%. The tax-inclusive final price is USD7 x 1/7 x (1 + 10%), that is, USD1.10. The tax amount is USD7 x 1/7 x 10%, that is USD0.10.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250908095809.05228602910253543159142738296359:50001231000000:2800:B56724624220414253992D15E41A25211E5C87AC972E25B04C940DD488AE92FF.png)

- If the tax amount contains decimal places, it will be rounded off to two decimal places.
- If the tax-inclusive final price contains decimal places, it will be optimized.

#### Optimization Rules

For countries and regions where the currency is not USD, the base price is converted to USD first and then to the local currency based on the exchange rates and tax rate if involved. During conversion, prices are optimized based on the following rules:

- For countries and regions with general currency requirements
  - If a converted price is an integer, add two zeros to the decimal part and use the price as the final price. If a converted price contains only two decimal places, it will be used as the final price directly. For example, if the converted price is 1.23, the final price is 1.23.
  - If a converted price contains three or more decimal places, only two decimal places are retained based on the conversion logic of the second decimal place X.
    - If 0 ≤ X ≤ 5, the system adjusts X to 6. For example, if the converted price is 1.213, the final price is 1.26.
    - If 6 ≤ X ≤ 8, the system adjusts X to 9. For example, if the converted price is 1.264, the final price is 1.29.
    - If X is 9, the system rounds the price to the nearest multiple of 0.10. For example, if the converted price is 1.2967, the final price is 1.30.

- For countries and regions with special currency requirements
  - For countries or regions that support only integers, the converted price will be rounded to the nearest integer with two decimal places being zeros. For example, if the converted price is 5.02, the final price is 6.00.
  - For countries or regions that support only multiples of 0.20, if the converted price is not an integer, it will be rounded up to the nearest multiple of 0.20, with two decimal places. For example, if the converted price is 1.23, the final price is 1.40.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250908095809.86367074088216311059630622507450:50001231000000:2800:A67E0A2A7FF16BAF9A7046B551F3DA83DF9827C936D237A85E4343C680E14DA0.png)
  You can view countries or regions with special currency requirements in [this table](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-create-product-0000001099854866#EN-US_TOPIC_0000001099854866__en-us_topic_0000001239502323_en-us_topic_0000001064472502_p4835122835815).
