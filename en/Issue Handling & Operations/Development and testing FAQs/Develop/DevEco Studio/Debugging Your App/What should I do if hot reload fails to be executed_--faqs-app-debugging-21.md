---
title: "What should I do if hot reload fails to be executed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-21
fileName: faqs-app-debugging-21
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:32"
---
# What should I do if hot reload fails to be executed?

**Symptom**

Hot reload fails, and the console displays "Reloaded 1 files failed. Please reinstall and restart."

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/mAAlaU6jQoSyaw26q1vKyQ/en-us_image_0000002194318548.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=15F43DD150271BC32012E80BD66255F71E68B0317F78CD8F750477FD59B3CABE)

**Solution**

The patch package is installed on the device in the last step of hot reload. Hot reload fails if the **quickfix** command fails to be executed.

If the patch package fails to be installed, do the following checks:

- Check whether the project is using a debug signature (not release signature). An incorrect signature would lead to a hot reload failure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/Nw9G3mY1SpuDKONbQbZnrg/en-us_image_0000002229604317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=57C16FB4C0A51F0EB3CD2F865E72D3C15CA359FBE64551E7196F385F631553F7)
- Check Build Mode of the project. Hot reload supports debug and <None> instead of release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/i2qzl-JwSqmwpBH5TrT1bA/en-us_image_0000002487886068.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA62EAE3D2904C88043C00201F3DC11E7C2AC7A7D87F458EA40612BE05CFC5FF)
