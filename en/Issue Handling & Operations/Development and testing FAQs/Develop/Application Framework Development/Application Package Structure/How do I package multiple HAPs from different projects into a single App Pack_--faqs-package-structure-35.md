---
title: "How do I package multiple HAPs from different projects into a single App Pack?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-35
fileName: faqs-package-structure-35
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:34"
---
# How do I package multiple HAPs from different projects into a single App Pack?

1. Build each HAP module from the respective projects using the Build Hap menu in DevEco Studio. Obtain the unsigned HAP and pack.info file from the outputs folder.
2. Merge the pack.info files of all modules to create an application-level pack.info file with content in the following format:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/KxkDc0jfRvCRC4qd1xoIhA/en-us_image_0000002344840905.png?HW-CC-KV=V1&HW-CC-Date=20261205T130703Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB2AB3F36C252C556B64497BC58A478E838A9836D1CBE5F50A56E92243AC3B6A)
  In **summary.app**, include the unique configuration for the entire package. In **summary.modules** and **packages**, enter the first values from the corresponding module-level **pack.info** files.
3. Go to the lib folder of the SDK toolchain and run the following command for packing: java -jar app_packing_tool.jar --mode app --force true --pack-info-path [path_to_pack.inf] --hap-path [comma_separated_list_of_hap_files] --out-path [output_path_with_.app_extension]
4. Go to the lib folder of the SDK toolchain and run the following command to sign the App Pack: java -jar hap-sign-tool.jar sign-app -mode localSign --keystoreFile [p12_signature_file] --keystorePwd [keystore_password] --keyAlias [key_alias] --keyPwd [key_password] --signAlg [signing_algorithm] --profileFile [p7b_signature_file] --appCertFile [CER_signature_file] --inFile [path_to_unsigned_App_package] --outFile [path_to_signed_app_pack]
