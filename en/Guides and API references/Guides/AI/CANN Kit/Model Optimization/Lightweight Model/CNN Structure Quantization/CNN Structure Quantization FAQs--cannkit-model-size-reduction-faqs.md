---
title: "CNN Structure Quantization FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-size-reduction-faqs
fileName: cannkit-model-size-reduction-faqs
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Optimization > Lightweight Model > CNN Structure Quantization"
updated: "2026-12-02 11:46:47"
---
# CNN Structure Quantization FAQs

#### How Do I Prepare Data and Modify the Configuration File if a Model Has Multiple Inputs?

If the model defines multiple inputs, you need to prepare a calibration set in image or binary format for each input node. If the inputs are specific to nodes, the binary format is recommended to prevent unexpected behavior caused by different image reading sequences. When modifying the quantization configuration file, the number of preprocessing parameters to be defined must be the same as that of input nodes, and the sequence of preprocessing parameters must be the same as the **input_shape** sequence specified when running the tool.

#### What Should I Do if the Message "Unsupported image format! Unsupported image: xxx" Is Displayed?

This is because the image calibration set contains an image file of an unsupported format. You only need to delete the file. Pay attention to the hidden files in the folder.
