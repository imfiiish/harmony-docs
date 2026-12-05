---
title: "Configuring Content Rating"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-rating-0000002293651526
fileName: agc-help-release-atomic-rating-0000002293651526
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing an Atomic Service"
updated: "2026-06-01 04:04:36"
---
# Configuring Content Rating

Content rating specifies the age group that your atomic service is suitable for. Age rating is a key attribute of your atomic service, shown on the atomic service details page of AppGallery. It helps users identify age-appropriate atomic services and promotes a pure environment for minors.

AppGallery Connect provides a questionnaire that you need to complete. Based on the questionnaire, an age rating result will be generated. Fill out the questionnaire based on the actual situation.

1. Sign in to AppGallery Connect and click the One-stop platform for atomic services card below Getting started.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/N6X3vL3FTpqidF2kapjyvA/en-us_image_0000002532346259.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=E85B4921F5F75699B8F3EFBCBAE9740C2A4B1B58F1AAC4CBC83997DE06B443A0)
2. Select the atomic service to be released from the drop-down list in the upper left corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/T-SIHSaoQCmMjyFHriP1uw/en-us_image_0000002567485884.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=25F243DD389D0A185265B1859722799969A62AEB5417A333D55E7AA4920A3C17)
3. In the navigation pane on the left, choose **Atomic service release** > **Version information** and select the version to be released.
4. In the Content rating area, click Set.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/FFUiCpEiQfqFS9Q8BNfZPA/en-us_image_0000002389872345.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=57AAD02C9D2F4B163CB253C7AFBC26665DA22DD804F1CBADC254624F170A99BB)
5. Click Start questionnaire in the displayed window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/LSgf8VrVQuyvUFkEdriu8g/en-us_image_0000002356432166.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=789E3172571EE412AC589593024ED1904A301C3E024BC142D853EF309CEC9F21)
6. Answer the questions in the questionnaire. You can click Save to save the content that you have completed. After the questionnaire is completed, click Verify to obtain the age rating result.
  - Ensure that all information you provide is truthful. If you submit any false information, your atomic service may be removed or frozen.
  - If the result is Rating rejected, view the detailed rejection reason on the page, make modifications, and upload your atomic service again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/cMJYwNG2TeuEJsguX6Ywzw/en-us_image_0000002389955377.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=627A7EE31F73502D7C0667F4AB4CE26192B905B9881534DFBB013CC11A9903B6)
7. Based on the calculated age rating threshold and the nature of your atomic service, select an appropriate age rating and then click Submit.
  For example, if the calculated age rating result is 12+ or lower, but you believe that the content is more suitable for users aged 18+, then you can select your intended age rating. After the atomic service is released, AppGallery will display the age rating of 18+.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/l9Lz_DanTJipoFAOq5X8gg/en-us_image_0000002415328385.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8329FB6B1C17D3C841F944A19FE7B61507E487BA93646C9D45745BB7ABBF1E6)
8. If you have selected rating 3+, 7+, or 12+, you will be prompted to confirm whether this atomic service is intended only for kids again after submitting your configuration.
  - Selecting Yes: If your atomic service is under the Kids category, click OK to submit the age rating. Otherwise, you need to go the App information page and set the category of your atomic service to Kids.
  - Selecting No: Click OK to submit the age rating.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/PbQx0LQUQ1C3av3nPVLg7A/en-us_image_0000002356435082.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE1CEDDF17DCAE2DB61B0EDFB3D9BCBBDC126AA4BAD7C7C0E165DBA180A1D400)
9. After the age rating is submitted, you can view the detailed result.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/OXlhTNZxT1yofPVqBNzUXA/en-us_image_0000002389955129.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9DDF5B00A464C3D2DC861351C741C510BC79B2F543CC8FF24ACB4B7B1CE6E7F)
  - The age rating questionnaire is subject to changes. When that happens, you will be instructed to fill out the questionnaire again before submitting your atomic service for release.
  - If updating your atomic service version impacts the answers in the questionnaire, you must fill out the questionnaire again and resubmit it. If the update does not have any impact on the answers, your previous age rating will remain valid and be carried over to the new version.
