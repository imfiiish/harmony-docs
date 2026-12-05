---
title: "Debugging an API"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-debugg-api-0000001346861040
fileName: agc-help-debugg-api-0000001346861040
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Developing an App"
updated: "2025-11-07 07:14:07"
---
# Debugging an API

#### Service Introduction

API Explorer is the portal that provides service APIs of AppGallery Connect to developers. This portal allows you to query and debug APIs online, and can generate SDK sample code in multiple languages, for you to quickly get familiar with diverse service APIs and use relevant SDKs to develop code.

#### Procedure

1. Sign in to AppGallery Connect and click Users and permissions.
2. Go to Develop Tools > API Explorer.
3. Expand All Products, enable Hide unavailable products, and select a service to access the API page of the service.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251107151407.84234042303576403392892123023154:50001231000000:2800:5AE1DCAF5AACF0CF60116AA98ABE529CDF4E4F240CE4DEF01A005D1F94316186.png)
  Products in API Explorer are AppGallery Connect services.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251107151407.97702961696975069912376121421973:50001231000000:2800:C38A924E2C5905CF8ECA0A79EBA0CD201231ED70663E177DA22A8FACC4983076.png)
4. Enter the API name in the search box (area 2) or directly locate the API in the API tree on the left. Then the debugging area (area 3) of the API is displayed.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251107151407.59983351250168660499336930982001:50001231000000:2800:08E941086A126CDFA428644842452DDBC47B97506ECB95D415CD55C38ABB32AC.png)
  The **API Explorer** page consists of four areas from left to right. To help you identify them, this document will mark them as areas 1 to 4.
  For example, the API debugging area is area 3, and the debugging result area is area 4, as shown in the following figure.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251107151407.77716458551284172670956885570725:50001231000000:2800:7CBB38B601498236AF9465E5FEFA23C897A05E4E8A009BCDE6E0729A539650B8.png)
5. In area 3, set Region to the actual data processing location and set the following parameters. The fields of an API may vary depending on the data processing location.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251107151407.50093674939678595225763451877026:50001231000000:2800:3911A95D11B4F8D741F45C8D8FC515DFB57DF1D3CE4513981273440CE37348FF.png)
  - If an API has too many parameters and you only want to check mandatory ones, enable Required parameters only.
  - You can check the description of API parameters on the Documentation tab page in area 4. Alternatively, you can click Support Center to check the API reference.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251107151407.94321012599848973366972932295119:50001231000000:2800:CB2600D74785936928406F06C41A2484475391F66C7F48E17E8F57AF096B6731.png)
6. Click Debug. Then the debugging result is displayed on the Debugging Result tab page in area 4.
  In the result, you can view and obtain the real request URL, response header, and response body.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251107151407.18961883536218437374238252785529:50001231000000:2800:A93B1904EF5E4936CA8977F1C1308DF56D05137C0B9F16322DF8D97212B5B5C2.png)
