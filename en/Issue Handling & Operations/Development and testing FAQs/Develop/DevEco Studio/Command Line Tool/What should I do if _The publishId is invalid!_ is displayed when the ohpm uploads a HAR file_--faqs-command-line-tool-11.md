---
title: "What should I do if 'The publishId is invalid!' is displayed when the ohpm uploads a HAR file?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-command-line-tool-11
fileName: faqs-command-line-tool-11
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Command Line Tool"
updated: "2026-05-15 01:46:28"
---
# What should I do if "The publishId is invalid!" is displayed when the ohpm uploads a HAR file?

1. Log in to the ohpm-repo management page and copy the latest release code. For details about how to obtain the release code, see Publishing with the CLI Tool.
2. Run the ohpm config set publish_id *release code* command again. After the command is executed, check whether publish_id in the .ohpmrc file is updated accordingly.
3. Upload the HAR file again.
