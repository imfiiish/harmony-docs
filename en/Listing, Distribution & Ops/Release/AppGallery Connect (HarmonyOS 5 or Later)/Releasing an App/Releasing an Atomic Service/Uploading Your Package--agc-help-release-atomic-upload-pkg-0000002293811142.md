---
title: "Uploading Your Package"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-upload-pkg-0000002293811142
fileName: agc-help-release-atomic-upload-pkg-0000002293811142
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing an Atomic Service"
updated: "2026-06-01 04:04:33"
---
# Uploading Your Package

You need to upload a package in advance so that you can select it for release. AppGallery Connect will verify the validity of your package when it is uploaded.

#### Submitting Your Package

1. Sign in to AppGallery Connect and click the One-stop platform for atomic services card below Getting started.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/jF4Qd8MrSmG_GrS9gMdI3w/en-us_image_0000002532346259.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D57AABFA7A381A557247871F9FB0AA92A49BAD06B7E9C63E627327D875BE95D)
2. Select the atomic service to be released from the drop-down list in the upper left corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/IDN0KrRUROyd8PacrVbnwg/en-us_image_0000002567485884.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBADC6B61BAFC67BAF4917553F9C21D5C02A289E19C14C40B9CBF00161EC445D)
3. In the navigation pane on the left, choose **Atomic service release** > **Package management**, and click **Upload** in the upper right corner.
4. In the Upload package window, select a usage scenario, determine whether your package will be available in the Chinese mainland, and click the plus sign (+) to upload the package.
  If the package needs to be released only for testing, you can select **Only testing**. If the package needs to be released officially on the entire network, select **Testing and official release**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/-jD23tpGTpyqYA1oJut4GA/en-us_image_0000002484029577.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=064068A9AE453E8357ADC32FEFE2428A6D0A9DD881DC7A89B9A9E9E6B7022E4E)

After the upload is complete, a record is generated on the package management page, displaying the basic information about the package.

- File name: file name of the package.
- Package name: name of the atomic service package, which corresponds to the bundleName field in the package.
- Version(Version code): version name and version number, which correspond to the versionNumber and versionCode fields in the package, respectively.
- Build version: build version number, which is used to distinguish different test-stage minor versions under the same major version. It corresponds to the buildVersion field in the package. If the package does not contain the buildVersion field, -- is displayed.
- Device type: supported device types, which corresponds to the deviceTypes field in the package.
- Usage scenario: usage scenario selected during package upload.
- Uploaded: time when the package was uploaded.
- Status: validity check result. For details, please refer to Verifying the Validity.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/bqBR-Y-pQ_Wyx4HcbJA7Og/en-us_image_0000002554631207.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B7D85F20F80FDF59EFC2450562F5207579781CD9B5125BF1EF67B1903598425)

#### Verifying the Validity

AppGallery Connect will verify the validity of each uploaded package. If a package fails the verification, it cannot be released. You can view the validity check result in the package record.

1. Sign in to AppGallery Connect and click the One-stop platform for atomic services card below Getting started.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/-RJMNdxyQmKEhRQcbfyH9w/en-us_image_0000002532346259.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=C59E691BFD40F1BF49552C48F3F3CDD8840AD1E122D9F1B901C40F14D3A525B0)
2. Select the atomic service to be released from the drop-down list in the upper left corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/Qp6FYMtwTjenucBoDq2mjw/en-us_image_0000002567485884.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DE145E283457A482CBC7BD3C186C6E72EF4B10EDF9B1D45D8A97CE72450047C)
3. In the navigation pane on the left, choose Package management under Atomic service release and check the package status in the Status column.
  - Passed: The package fully complies with HarmonyOS ecosystem specifications and can be submitted for release.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/4AXF5XwuT5W6i67vl63aiQ/en-us_image_0000002554722573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF93A976E915FB35B40185336D4D416537D8100F695740535F3C3AD9C6EB69B2)
    Click **View report** to view the detailed check result. As shown in the following figure, check items that meet the requirements are displayed as **Passed**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/s2Q1X363RnKq_-UyxXUlxQ/en-us_image_0000002484029581.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A24CC2248641A4AF8C9F93A8ADB47E7389E867CE663360EB9EB0BABD5FB3926)
  - To be optimized: The package can be submitted for release, but there are some issues that may lead to rejection during review or negatively impact user experience. You are advised to optimize the package.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/q2QRzHoGQ1yerousLT-eIQ/en-us_image_0000002523642686.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=9280DCF253E8B2319FC31E4F0103CC7687CD88A86904312A27FEF5385D2AB26B)
    Click **View report** to view the detailed check result. As shown in the following figure, check items that are displayed as **Warning** in the **Result** column require optimization. The **Comment** column provides the solution.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/vbu1UxTIQwCFmpMm2AiVCg/en-us_image_0000002451149726.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=37336AB02D7EE4E1AD98C82C28F6C506BAC3B0F7A89BAA165B21550CCD623B36)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/FFPGBvJxTIuVPBrVwE-tEQ/en-us_image_0000002484029585.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=725BC9F7A25DF550123DD7EC8AECC28CD60F5A9098C988334E2675B7F3D156A1)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/Bm2eAoEbSz6Y7O52-ZnuOA/en-us_image_0000002484149565.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=31A9A7C4453C213BBB2B533F167FECF09CA07B53CEDF4F7D6636318F77080379)
    Using the HarmonyOS ecosystem rule check items in the preceding figure as an example, follow the suggestions in the **Comment** column, click the **View details** link to access the error report page, and make modifications accordingly.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/6FFdH78LSCWC3wl8r8rkAA/en-us_image_0000002484029589.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8674F4E3E90882D11598FF7C59B6074A6C3640AB6F519771ABA7AC53FEB21C6)
  - Failed: The package does not meet the basic release requirements and cannot be released.
    - If a result code is displayed next to Failed, for example, 993, as shown in the following figure, you can click the result code link to view the FAQs and make modifications based on the causes and suggestions provided in the FAQs.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/7KWem91cT0-hh7eNIZAvtQ/en-us_image_0000002554842599.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=63662E605B3289BB98EFC3778E0D98F3B91592B757AC19F7B5CEC47944B1D24F)
    - If View report is displayed next to Failed, click View report to access the check result details page.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/gZ4qreJRTj6SO3iZgj2z4w/en-us_image_0000002523802674.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B8E2046854C805B4EE02FDBBB10C76235C29B050D6B9F45E6429581DD5DC2A1)
      As shown in the following figure, check items displayed as **Failed** in the **Result** column must be modified. Make modifications based on the suggestions in the **Comment** column.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/vk1RRrOaTcGBgL_AFmtLUg/en-us_image_0000002484149573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130658Z&HW-CC-Expire=31536000000&HW-CC-Sign=37BCBD4E04F6AF4D9E66A71DB00822B18ECB6F585294976716925E5FA287C64F)
