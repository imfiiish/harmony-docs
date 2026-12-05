---
title: "What formats are supported for image encoding and decoding?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-image-5
fileName: faqs-image-5
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Photos and Images > Image"
updated: "2026-05-15 01:46:49"
---
# What formats are supported for image encoding and decoding?

- Image decoding

The operation of decoding an image file in a supported format into a PixelMap for image display or processing. Currently, the following image formats are supported: JPEG, PNG, GIF, RAW, WebP, BMP, and HEIC (since API version 12).

- Image encoding

The operation of encoding a PixelMap into an image in different formats for subsequent processing, such as storage and transmission. Currently, images in the following formats can be encoded: JPEG, WebP, PNG, HEIC (available since API version 12), and GIF (available since API version 18, which requires **PackToDataFromPixelmapSequence** or **PackToFileFromPixelmapSequence** for encoding).

**Reference**

[Using ImageSource to Decode Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-decoding)

[Using ImagePacker to Encode Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-encoding)

[Image Encoding (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-encoding-native)
