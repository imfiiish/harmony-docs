---
title: "How do I use the zip module to decompress files in the project's rawfile directory to the sandbox directory of an application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-1
fileName: faqs-local-file-manager-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-11-13 02:32:09"
---
# How do I use the zip module to decompress files in the project's rawfile directory to the sandbox directory of an application?

1. Use getRawFileContent() to obtain the file content in rawfile in a byte array.
2. Obtain the application sandbox directory through the context object.
3. Use file.write to write the byte array of the rawfile file to the sandbox directory.
4. Use the zlib.decompressfile API to decompress the files in the sandbox directory.

Note: Since the rawfile directory is protected by the system, using **fileio.copyFile** directly may result in permission errors. Use the byte stream method described in this section.

**Reference**

[getRawFileContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#getrawfilecontent9), [obtaining the app sandbox directory](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#how-to-use), [fs.write](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiowrite), [zlib.decompressFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-zlib#zlibdecompressfile9)
