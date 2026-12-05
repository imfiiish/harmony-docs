---
title: "Price Conversion Rules"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-connect-pi-appendix-pricechange-0000002236201366
fileName: agc-help-connect-pi-appendix-pricechange-0000002236201366
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Open Capabilities of AppGallery Connect > AppGallery Connect API > Appendixes"
updated: "2025-09-24 05:44:12"
---
# Price Conversion Rules

When you pass an app or product price through the AppGallery Connect API, AppGallery Connect will convert the price based on certain rules as only two decimal places can be retained and the currency requirements vary depending on countries/regions.

#### Countries/Regions with Special Currency Requirements

Some countries or regions have special currency requirements, including not supporting decimal points and using one fifth as the unit.

| Area | No. | Country/Region | Currency | Remarks |
| --- | --- | --- | --- | --- |
| Europe | 1 | Hungary | HUF | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |
| Asia Pacific | 2 | Vietnam | VND | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |
| 3 | Indonesia | IDR | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |  |
| 4 | Japan | JPY | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |  |
| 5 | French Polynesia | XPF | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |  |
| Middle East and North Africa | 6 | Cameroon | XAF | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |
| 7 | Senegal | XOF | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |  |
| 8 | Republic of the Congo | XAF | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |  |
| 9 | Guinea | XAF | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |  |
| 10 | Gabon | XAF | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |  |
| 11 | Mauritania | MRO | The minimum unit is one fifth, for example, 1.20. The value is rounded up during conversion. For example, the value 1.23 is rounded up to 1.40. |  |
| 12 | Niger | XOF | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |  |
| 13 | Chad | XAF | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |  |
| 14 | Equatorial Guinea | XAF | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |  |
| Latin America | 15 | Paraguay | PYG | Decimals are not supported. The value is rounded up during conversion. For example, the value 5.02 is rounded up to 6.00. |

#### Other Countries/Regions

- If there is no non-zero digit after the second decimal place of a value, only the first two decimal places are retained. For example, if the value is 1.23, it is directly used. If the value is 1.23000, 1.23 is used.
- If there is a non-zero digit after the second decimal place of the price, the price will be converted based on the second decimal place.
  - If the second decimal place of a price is greater than or equal to 0 and less than or equal to 6, the system automatically changes the second decimal place to 6. For example, if the price is 1.2000001, it is converted to 1.26. Similarly, if the price is 0.0405, it is converted to 0.06.
  - If the second decimal place of a price is greater than or equal to 7 and less than or equal to 9, the system automatically changes the second decimal place to 9. For example, if the price is 1.2999, it is converted to 1.29.
