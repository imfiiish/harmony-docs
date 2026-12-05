---
title: "What should I do if 'Failed to request the remote SDK' is reported during pipeline build?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-88
fileName: faqs-compiling-and-building-88
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# What should I do if "Failed to request the remote SDK" is reported during pipeline build?

**Symptom**

An error occurs during SDK installation.

./sdkmgr install xxx --sdk-directory="/opt/HarmonyOS/SDK" Failed to request url https://devecostudio-dre.op.hicloud.com/sdkmanager/v7/hos/getSdkList [ ]0% Failed to request the remote SDK. This may be caused by a network error. If your environment needs a proxy to access the Internet, check whether the --proxy and --no-proxy parameters are correctly set. If they are not set, check whether the http_proxy/HTTP_PROXY and no_proxy/NO_PROXY environment variables are correctly set. root@luckyclientbuild01-test3-ucscompute16-cloudvsp:~/command-line-tools/sdkmanager/bin#

**Solution**

During compilation, you are advised to perform the clean operation first, preventing the previous build product from affecting the new compilation.
