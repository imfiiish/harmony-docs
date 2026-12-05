---
title: "What should I do if 'keystore password was incorrect' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-19
fileName: faqs-compiling-and-building-19
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:30"
---
# What should I do if "keystore password was incorrect" is reported during compilation?

**Symptom**

"ERROR - hap-sign-tool: error: ACCESS_ERROR, code: 109. Details: Init keystore failed: keystore password was incorrect" is reported during compilation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/CB-7bG58T1uj-TK0d4AK9A/en-us_image_0000002229603737.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=7277377B83C1E2C41CD2A0CF678ABFCE0A5BA211BE2AE6F3E8D8ADA6EC79A11B)

**Possible Causes**

The keystore (.p12) password is incorrect. The signature password in the signature file is incorrect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/8jlEPPyxThqnmN-5CqiYpQ/en-us_image_0000002436501498.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=4ED68D4CF58038EE8F3F13D366ED7FF7B28368F1E2FEFE544FBF24F124F9BEB1)

**storePassword** and **keyPassword** are customized when the .p12 file is created. It is important to remember these passwords. The **build-profile.json5** file records the passwords in ciphertexts, but the signing tool requires plaintext passwords. This means the ciphertext values in the **build-profile.json5** file cannot be used directly in signing.

**Common Scenarios**

1. The entered password is incorrect.
2. The ciphertext is entered on the command line.
3. The keyAlias password is obfuscated with the keystore (.p12) password.

**Solution**

Resolve this issue by performing the following operations:

1. Choose **File** > **Project Structure** > **Project** > **Signing Configs**.

2. Select **Automatically generate signature** (for a HarmonyOS project, select **Support HarmonyOS** as well), wait for the re-signing, and click **OK**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/5snsQqFVSXeEVaV0avZ9Sw/en-us_image_0000002229758209.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BC4C64DE13BDC03000FF1C799C6CAA50B0BF3C3517569B11267DEDC0155AF03)
