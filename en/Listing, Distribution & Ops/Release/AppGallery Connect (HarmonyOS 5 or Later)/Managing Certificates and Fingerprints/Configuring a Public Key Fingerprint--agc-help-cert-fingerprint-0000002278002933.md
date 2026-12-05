---
title: "Configuring a Public Key Fingerprint"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933
fileName: agc-help-cert-fingerprint-0000002278002933
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Certificates and Fingerprints"
updated: "2025-11-05 09:46:21"
---
# Configuring a Public Key Fingerprint

A public key fingerprint is a digest of the app signing certificate (.cer file) and is used to verify app authenticity. If Huawei services (such as Account Kit) integrated into your app depend on the public key fingerprint, you need to configure the public key fingerprint in AppGallery Connect before debugging or releasing the app.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174620.55662354339849409227863948350922:50001231000000:2800:30C0E337609AA43145B9D850F23EB518DA058D6BE01E4A66FF3A983D55ABC0C7.png)

The signing certificates for debugging and release are different. Therefore, you need to configure the public key fingerprint based on the certificates to be used before debugging and release.

#### Adding a Public Key Fingerprint

AppGallery Connect can automatically generate the public key digest and calculate the SHA-256 fingerprint for the signing certificate. You can directly obtain and configure this information in AppGallery Connect.

You can add a maximum of 50 public key fingerprints for each HarmonyOS app or atomic service.

1. Sign in to AppGallery Connect and click Development and services.
2. Find your project in the project list and click the desired HarmonyOS app or atomic service.
3. Go to Project settings > General information. In the App information area, click Add public key fingerprint next to SHA-256 certificate fingerprint/public key fingerprint.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174620.03626918001021593728439043824976:50001231000000:2800:42F0793C9FD05827245969E5B958A93AC686DA02DC37DA73BA701AF27677FD96.png)
4. In the Add SHA-256 public key fingerprint dialog box, set How to add to Select fingerprint, select the fingerprint of the certificate used by the app or atomic service, and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174620.93036358671569221108751565707334:50001231000000:2800:ABAFDCE30F17ECDC64DC5927FDC44E7641CFEFBEB5AA58136F1A96BDFC76A402.png)
  - In the debugging phase, select the debug certificate fingerprint used by the app or atomic service. In the release phase, select the release certificate fingerprint used by the app or atomic service.
  - Expired or discarded certificates are not displayed here.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174620.72748433858667527465663822478267:50001231000000:2800:16E0CE0DF6E79242AE58F5257956257AFA954E82236E9CE66AA4EB40F7E92DA8.png)
5. After the fingerprint is added, you can find it next to SHA-256 certificate fingerprint/public key fingerprint.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174620.37261420813659604026091889527931:50001231000000:2800:E7502C18DD9DD2FDCCE3DADB02C477373AB839D4AD86F1A946F6EC0A4FB0E8D7.png)
  The fingerprint will take effect within 25 hours after being added. If you need the fingerprint to take effect more quickly, go to the next step.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174620.34247383825191026898360255351668:50001231000000:2800:916958DDC3213F440E5D7BB069C95E8214ADC3AA97A8DF1BCF9E42AA7428BD83.png)
6. (Optional) If you want the public key fingerprint to take effect more quickly, change the value of versionCode in the app.json5 file of the app or atomic service project 10 minutes after the fingerprint is added. For example, change the original value 1000000 to 1000001.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174620.67538376829836915160184008828318:50001231000000:2800:AD159B6D97F6480F2E016544FD3124916EB8585A2C6B630336D2D429DB8DE124.png)

#### (Optional) Deleting a Public Key Fingerprint

You can delete unnecessary fingerprints.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174620.80713546353035520065895457750296:50001231000000:2800:5E7DAFA1CAD6DC5D86CFEB5E3F844B46E22D8EF6FE0FEFF28946BA279F7FD114.png)

Deleting fingerprints will cause all API calls that need to verify app authenticity to fail. Exercise caution when performing this operation.

1. Sign in to AppGallery Connect and click Development and services.
2. Find your project in the project list and click the desired HarmonyOS app or atomic service.
3. Go to Project settings > General information, find the public key fingerprint to be deleted next to SHA-256 certificate fingerprint/public key fingerprint in the App information area, and click ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174620.69477910025090583383519768113126:50001231000000:2800:A5B1E6105B0DB68C1626121126CDA42379E962675431FD30423C976649941165.png).
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174620.03156184858505470539097536566487:50001231000000:2800:0C1646FDD8FCEA74B881EC4B79DD00CBD5119605A8CF4F7FFF926EA6C3F41289.png)
4. In the displayed dialog box, confirm the fingerprint information and click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251105174621.82631845137745319862623040588444:50001231000000:2800:0146AF3661310F006F0AEDCEB0B3169CD9551881C9048021E8F922C8A628DF36.png)
