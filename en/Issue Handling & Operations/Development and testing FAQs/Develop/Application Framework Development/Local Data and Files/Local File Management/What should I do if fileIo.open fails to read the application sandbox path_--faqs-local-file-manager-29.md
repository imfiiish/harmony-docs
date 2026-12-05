---
title: "What should I do if fileIo.open fails to read the application sandbox path?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-29
fileName: faqs-local-file-manager-29
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:56"
---
# What should I do if fileIo.open fails to read the application sandbox path?

**Symptom**

After the path of an audio clip in the demo is obtained, it is converted into a URI and passed to another application for use. When the sandbox path of the application file obtained through the context is passed to **fileIo.open**, an error is reported.

**Solution**

During file sharing, obtain the UID and GID of the current application, and use **fileIo.chown** to modify the file owner, that is, change the UID and GID to those of the application.
