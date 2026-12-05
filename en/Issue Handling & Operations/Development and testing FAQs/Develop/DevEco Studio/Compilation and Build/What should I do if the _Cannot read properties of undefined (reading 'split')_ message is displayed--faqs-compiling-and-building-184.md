---
title: "What should I do if the 'Cannot read properties of undefined (reading 'split')' message is displayed during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-184
fileName: faqs-compiling-and-building-184
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:45"
---
# What should I do if the "Cannot read properties of undefined (reading 'split')" message is displayed during compilation?

- Scenario 1:
  **Symptom**
  DevEco Studio displays the "TypeError: Cannot read properties of undefined (reading 'split')" message due to a mismatch between DevEco Studio and SDK versions.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/63ZUJIFPTeygM7T-wkTGhw/en-us_image_0000002264138776.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=A09C921CF50ED35A8DAB2C997A95A3D75E527A97B36E02644988E5F5F03560CC)
  **Solution**
  1. Visit the HUAWEI Developers website to download and install the latest DevEco Studio.
  2. Open the project with the latest DevEco Studio.
  3. Follow the onscreen instructions for project migration.
    - Click Migrate Assistant.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/iQoNtAqEQxaL80PZgTU_fw/en-us_image_0000002264083104.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C1D41E3634245920D4AD8F920A1207A238AF47517D160C26B3AC6BB8446ED03)
    - Select the target version from the version list.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/Z0fLm_L9Sl6LSauqWx2Bkg/en-us_image_0000002264081160.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=30F12321D89965A03C6CFFD756FE2EFA1DFAF6E0091CB7D117744F3D111C99F3)
    - Complete the project migration process.
- Scenario 2:
  **Symptom**
  The "Error: Cannot read properties of undefined (reading 'split')" message appears when external module dependencies are referenced in the code but are not declared in the project-level **build-profile.json5** file. Although these dependencies may be correctly declared in the module-level **oh-package.json5** file, the project-level build configuration does not recognize them, resulting in the error.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/uvHnNqYHR92q5rVUr96dzg/en-us_image_0000002264140556.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=83569595A36EF48EADFB5447B9661E6655E254491F36E28B9460630306C3FFB8)
  **Solution**
  1. Check the dependencies referenced in the involved module and make sure they are correctly declared in the modules field of the build-profile.json5 file.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/qJ0Tn5Y6SfKDqEejHoAqFQ/en-us_image_0000002264140648.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE41DB26A19B821E0959C7C13F8AE0B592907CA0C6E378561ED63448103BBE8C)
  2. Open the oh-package.json5 of the involved module and make sure the dependencies are listed under dependencies.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/BbkiyshTT5qX5HvlXrENcg/en-us_image_0000002298773813.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BDBA87FD1F9D3C50BCDFF209A7F1CAF26ECCA02079B071A289E176ED1A38BBA)
  3. After making sure the dependencies are correctly declared, delete the oh_modules cache directory from the project and recompile the project.
- Scenario 3:
  **Symptom**
  The "Error: Cannot read properties of undefined (reading 'split')" message appears when a HAP depends on a bytecode HAR for compilation, but the module alias used in the import statement does not match the alias declared in **dependencies**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/kSvt7pV5SOSlnHY0w79Ahw/en-us_image_0000002264083960.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=E073D3718CAAE8C78F79C32F4B58B3157327DA925D35B00DB383DDC3CC875304)
  **Solution**
  Make sure the module alias used in the import statement matches the alias declared in **dependencies**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/IAB2ukELSfGiIWvo2NdVAA/en-us_image_0000002298661041.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=558E70BCF6671E80C9CF5940F1E16DCABAE358102FBAD2774AEBE891C27F7D6C)
- Scenario 4:
  **Symptom**
  A dependency referenced by a bytecode HAR is declared under **devDependencies**. However, the Hvigor build system does not collect the dependencies declared under **devDependencies** during compilation, causing a failure due to missing dependencies.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/KWB7drCjQxSpK5vzZK57qg/en-us_image_0000002264141304.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=998830C449FD2321BE7F8E263EAEF23C9DF6DC7DA58F3DFFB923F4C16C666D06)
  **Solution**
  Move the referenced dependency from **devDependencies** to **dependencies**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/kkJp_HWuQC-Kcth5GPx4Xw/en-us_image_0000002264084432.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=854AC1D116C14D606375F298501A032A3EA5DE100A96DB2C152E14CD8AAADD9E)
