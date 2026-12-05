---
title: "What should I do if the error message 'error: Failed to install the HAP or HSP because the dependent module does not exist.' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-toolkit-install-hsp-faild
fileName: faqs-toolkit-install-hsp-faild
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Toolkit"
updated: "2026-11-19 02:50:17"
---
# What should I do if the error message "error: Failed to install the HAP or HSP because the dependent module does not exist." is displayed?

**Symptom**

An error occurs when an atomic service is run in DevEco Studio or VS Code, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/Hy2vb3x5SkK1eo_JTQHyLQ/en-us_image_0000002818195127.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=14A2EB33E9E35D0223266972B71463FC92261F984C037AF48B291E45437B7640)

**Solution**

This error may be caused by multiple reasons. The recommended solutions are as follows:

1. Check the ASCF Toolkit version.
  Run the following command in the DevEco Studio terminal:
  ```
  hvigorw ascf args="-V"
  ```
  The output, as shown in the figure below, displays the current ASCF Toolkit version. If it is not the latest version, you are advised to update it to the latest version.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/eL-ugMb5SD2V4D7f8t-8FQ/en-us_image_0000002789035726.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=0127E76B18CDDEE80818410223017DD442FD1FA318FD6D426C13116257732D44)
  Update the version, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/YhSEGA5CS4qrU9xt8MHfhg/en-us_image_0000002818315063.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AB8DA5F317F2D56E618B95535E1163D162DC3ACC22937ECDAD083D080D73995)
  - Change the version number.
  - Click the sync button. ASCF Toolkit will then be automatically updated to the specified version.
2. Clear the AppGallery cache.
  Generally, the issue is resolved after ASCF Toolkit version is updated. However, another scenario may occur: After you manually run a command to delete the ASCF runtime from your phone, starting the atomic service may still trigger an error.
  Root cause:
  ASCF Toolkit launches an atomic service demo to guide you to download the ASCF runtime. During this launch process, the cache mechanism of AppGallery may be triggered (that is, after you manually run a command to clear the ASCF runtime, cached records for the ASCF runtime remain in AppGallery). In this case, the ASCF runtime will not be downloaded when the atomic service demo is launched, leaving no valid ASCF runtime on your phone and causing an error.
  When the atomic service demo is launched on your phone, an error message is displayed, indicating that the loading failed and you can tap to retry.
  You can run the following commands to clear the AppGallery cache:
  ```
  hdc shell bm clean -n com.huawei.hmsapp.appgallery -c
  hdc shell bm clean -n com.huawei.hmsapp.appgallery -d
  hdc shell aa force-stop com.huawei.hmsapp.appgallery
  ```
3. Manually open the atomic service ASCF demo.
  If the issue persists, manually search for the atomic service ASCF demo in AppGallery and open it. Then, debug and run the atomic service.
