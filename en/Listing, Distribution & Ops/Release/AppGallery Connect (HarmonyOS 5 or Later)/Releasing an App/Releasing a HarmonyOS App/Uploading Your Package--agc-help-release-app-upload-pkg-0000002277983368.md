---
title: "Uploading Your Package"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-upload-pkg-0000002277983368
fileName: agc-help-release-app-upload-pkg-0000002277983368
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Releasing an App > Releasing a HarmonyOS App"
updated: "2026-04-02 12:18:10"
---
# Uploading Your Package

You need to upload a package in advance so that you can select it for release. AppGallery Connect will verify the validity of your package when it is uploaded.

#### Submitting Your Package

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Select the app to be released.
3. In the navigation pane on the left, choose Release app > Package management, and click Upload in the upper right corner.
4. In the Upload package window, select a usage scenario, determine whether your package will be available in the Chinese mainland, and click the plus sign (+) to upload the package.
  If the package needs to be released only for testing, you can select **Only testing**. If the package needs to be released officially on the entire network, select **Testing and official release**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/ZBn9UgZmQrW6MIfTfYqhPA/en-us_image_0000002478182421.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=317ECB0D7E19A11BB1F47183D7C2DFFF4F2AB6E8280F1DE27C1FDEDFCDF51906)

After the upload is complete, a record is generated on the package management page, displaying the basic information about the package.

- File name: file name of the package.
- Package name: name of the app package, which corresponds to the bundleName field in the package.
- Version(Version code): version name and version number, which correspond to the versionNumber and versionCode fields in the package, respectively.
- Build version: build version number, which is used to distinguish different test-stage minor versions under the same major version. It corresponds to the buildVersion field in the package. If the package does not contain the buildVersion field, -- is displayed.
- Device type: supported device types, which corresponds to the deviceTypes field in the package.
- Usage scenario: usage scenario selected during package upload.
- Uploaded: time when the package was uploaded.
- Status: validity check result. For details, please refer to Verifying the Validity.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/PNncCbQxRpmyotYxD7fZxw/en-us_image_0000002523537206.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEE2EB0FEF0EAC2D84C54E44DB8632B070EE41CD55651D1B0A0775A7D6A961FD)

#### Verifying the Validity

AppGallery Connect will verify the validity of each uploaded package. If a package fails the verification, it cannot be released. You can view the validity check result in the package record.

1. Sign in to AppGallery Connect and click Apps and atomic services.
2. Select the app to be released.
3. In the navigation pane on the left, choose Package management under Release app and check the package status in the Status column.
  - Passed: The package fully complies with HarmonyOS ecosystem specifications and can be submitted for release.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/dF50KeNhS-CEqAoVKqSOww/en-us_image_0000002523553046.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=863D1F252709F7A6747FFCAB30230F93F39DDD7D3800B4D0875A614A980C1589)
    Click **View report** to view the detailed check result. As shown in the following figure, check items that meet the requirements are displayed as **Passed**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/MDPN-iLZRBKqmbTaf0VWBw/en-us_image_0000002450806228.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDE248DA5CE452BD6A59561BB3463173466233239F9BCCD95D859D93649FB617)
  - To be optimized: The package can be submitted for release, but there are some issues that may lead to rejection during review or negatively impact user experience. You are advised to optimize the package.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/aPw7tMOjRTCXhntustXKSQ/en-us_image_0000002523637308.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=553A026120D8229943174E943E7F2A0595827D1AC1B941FA6A6E2E743AB60BDB)
    Click **View report** to view the detailed check result. As shown in the following figure, check items that are displayed as **Warning** in the **Result** column require optimization. The **Comment** column provides the solution.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/TB3cVXcTTR6I07DJCqGn-Q/en-us_image_0000002479711821.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C554EA84B03296AC62A95FE75730B2BFFBC0CCEC385452ED3A469357FD80992)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/aJFM84QTR3mnzLoikMTLaA/en-us_image_0000002446232164.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=36CFD525DDB19632CB54CC2D2DEF0BA2AB2220E7E4A8AC39F4AE3F533FB73A47)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/EhD0AX7WTuOIiytQO_eqTA/en-us_image_0000002484146813.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=C68A0871A45AA4D93BBEF9955C99507B840E4C264E763F866633D1C300C19571)
    Using the HarmonyOS ecosystem rule check items in the preceding figure as an example, follow the suggestions in the **Comment** column, click the **View details** link to access the error report page, and make modifications accordingly.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/qByv3oqBQs6Zf_CiaLVC_w/en-us_image_0000002484147481.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=32F021EBD1BF1C2930ABF73C65FD6773E1B71FAC88925F4318C344B910140D67)
  - Failed: The package does not meet the basic release requirements and cannot be released.
    - If a result code is displayed next to Failed, for example, 993, as shown in the following figure, you can click the result code link to view the FAQs and make modifications based on the causes and suggestions provided in the FAQs.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/_o3oh6-wShuOWcm-5gofeA/en-us_image_0000002523801066.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D83125933D013C0368B18FDC57578D70096164F8AE9998B9178A218BFAA453F)
    - If View report is displayed next to Failed, click View report to access the check result details page.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/hP-gTZBXTXS2M88VVmxqng/en-us_image_0000002554719773.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=884A7078940F72F3575B30725EDD6AFBAFBADBDD7164C05DC01C42F3432B3C72)
      As shown in the following figure, check items displayed as **Failed** in the **Result** column must be modified. Make modifications based on the suggestions in the **Comment** column.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/61F8yQbCQQOXCxgGWHtUZg/en-us_image_0000002484139221.png?HW-CC-KV=V1&HW-CC-Date=20261205T130657Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FE6AE7593E81144258F18BA015355DF5228A033F960A7886018378C8A678640)
