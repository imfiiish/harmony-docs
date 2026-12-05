---
title: "Google File Conversion Tool"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-conversion-tool-0000001164315135
fileName: agc-help-conversion-tool-0000001164315135
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Appendixes"
updated: "2025-11-11 01:28:05"
---
# Google File Conversion Tool

AppGallery Connect provides an auxiliary tool to help you quickly reuse in-app product information from Google Play to AppGallery Connect, improving the efficiency of file format and price conversion.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092804.80401209341150996584057831862544:50001231000000:2800:E450CFBF50A4DCC4057858DEAFA683B10BA742645BAE6D61EE13612579D60EEA.png)

- Currently, this tool does not support macOS.
- This tool helps convert only Google files but does not ensure the accuracy of currencies in the Google file and price conversion. So you need to confirm all the converted prices.

#### Preparations

- You have downloaded Conversion Tool.
- You have downloaded a product information file from Google Play.

#### Procedure

1. On the Main sheet, click Upload to upload the downloaded file.
2. Select a country or region from the Base price countries drop-down list box.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092804.33633250494280290528073446713272:50001231000000:2800:FEAF7D666A9DE42E41AA320E6062581DAE70EF0352CE39C24D6A2126037BFFBF.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092804.48205250284129302650799611379571:50001231000000:2800:DD3380F8813A837965C3C677AC1EA97B2605EB2D01F0602BB36BEE3EE90F908B.png)
  After product information is imported to AppGallery Connect, AppGallery Connect will automatically convert and fill in the prices for countries/regions with the price left empty based on the value of **Country/Region with base price** and the exchange rates provided by Huawei.
3. Check whether the values in the Google Currency column are consistent with those in the original file.
  - If so, skip this step.
  - If not, click Change Google Country Currency, correct the currencies in the Currency column on the Google Country Currency sheet, and click Save.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092804.45124914381481298674282828207478:50001231000000:2800:3D6E7FCB84C0B2BC75C40D9C16F24F0CE75279841AC53210D0EEDECABAC93CB7.png)
    Do not press shortcut keys to save the modification.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092804.70110225929508626338362432043323:50001231000000:2800:8BEF751AA8673293DE4798097361A88A2723301AC79A652FC0F17D6624323DA5.png)
4. In the Exchange Rate column, enter the exchange rate from the currency specified by Google Currency to that specified by Huawei Currency.
  - If the currencies in the Google Currency column are the same as those in the Huawei Currency column, skip this step.
  - If they are different for a country or region, you need to manually set the rate in the Exchange Rate column. The tool divides the value of Price in the Google file by 10^6 and then converts the price. For example, in a Google file, Price of a product is set to KH; 2000000, Google Currency is set to USD, and Huawei Currency is set to KHR. When you set the exchange rate to 4058.44, the tool divides the price by 10^6 to get US$2 and converts the currency from USD to KHR based on the exchange rate. The tool then automatically fills the amount 8116.88 KHR in the Huawei product template.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092804.02510440965267299820279339492464:50001231000000:2800:5BFF695F253A64B41BA8C20B6B2262C60808D4A62F54389423137458B8C2590A.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092805.63212176162061648138221865024552:50001231000000:2800:AF22B57931B98109486C4B135A451BDC74F274170D9DF1C1A4E25E653E91A1B0.png)
  The converted price will be rounded up to two decimal places or the nearest integer.
  - If the value contains more than two decimal places, the value is rounded up to two decimal places. For example, if the converted price is 1.2345, the final price will be 1.24.
  - For countries/regions with special currency requirements, a price will be rounded up to the nearest integer. For example, if the converted price is 1.23, the final price will be 2.00.
5. Click Export to export and save the converted file.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092805.72517425288233621093186744023527:50001231000000:2800:2D14734513418CCE89B4F9A9FE3DDAD7F73AB97F6917990E0DA47AF0A3832047.png)
6. In the exported file, manually enter the product information in the ProductType column. You do not need to enter values for SubPeriod and Subgroup ID, and other fields will be automatically set.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092805.93456176511432365665050883540645:50001231000000:2800:7298541B2C66FD6E0221FD130BD906041D12EFE50DA4F794BFEAA26535A17F94.png)
7. Sign in to AppGallery Connect and import the file to import products in batches.

#### Countries/Regions with Special Currency Requirements

Since some countries and regions do not support payment amounts with decimal places, the tool will round up a converted price to the nearest integer. Such countries and regions are listed below.

| Country/Region | Currency |
| --- | --- |
| Hungary | HUF |
| Vietnam | VND |
| Indonesia | IDR |
| Japan | JPY |
| French Polynesia | XPF |
| Cameroon | XAF |
| Senegal | XOF |
| Republic of the Congo | XAF |
| Guinea | XAF |
| Gabon | XAF |
| Mauritania | MRO |
| Niger | XOF |
| Chad | XAF |
| Equatorial Guinea | XAF |
| Paraguay | PYG |

#### FAQ

#### How does the tool process vertical bars (|) in the product information in Google files?

The tool automatically replaces all vertical bars (|) with hyphens (-).

#### If there are two prices for a country or region in a Google file, which one will be used for conversion?

The tool will convert the second one.

#### If the currency of a country or region in a Google file is different from that in Huawei Product Management System (PMS), how will it be converted?

- If the currency of a country or region is recorded in the Google file but not in Huawei PMS, the tool only divides the price by 10^6 to obtain the price but does not record the currency information in Huawei PMS.
- If the currency of a country or region is recorded in Huawei PMS but not in the Google file, the tool converts the currency based on the value of Country/Region with base price and the exchange rate provided by Huawei. In addition, the currency information will be recorded in Huawei PMS when imported.
- If the currency of a country or region is recorded in both Huawei PMS and the Google file:
  - When the currency information in the **Google Currency** column is the same as that in the **Huawei Currency** column, the tool divides the price by 10^6. The calculation result will be the price.
  - When they are different, you need to enter the exchange rate from the currency specified by **Google Currency** to that specified by **Huawei Currency**. Then the tool divides the price by 10^6 and converts the currency based on the exchange rate you entered.

#### Why are some cells highlighted in blue on the Main sheet after a product information file downloaded from Google Play is imported? What shall I do?

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251111092805.73094222686970213691753200768798:50001231000000:2800:FF6AC1CB60E5A1751C2430A47FB40B6505FC80DD70D291B23A2302B0A1FD769C.png)

The product information file downloaded from Google Play does not provide the currencies used in these countries and regions. You need to check the actual currencies used by Google.

To solve this problem, click **Change Google Country Currency**, complete all currency information in the **Currency** column on the **Google Country Currency** sheet, and click **Save** to save the modification instead of using the shortcut keys.
