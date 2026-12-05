---
title: "NFC Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nfc-overview
fileName: nfc-overview
lang: en
section: "Guides and API references > Guides > System > Network > Connectivity Kit > NFC"
updated: "2026-12-02 11:52:57"
---
# NFC Development

#### Overview

NFC, short for Near Field Communication, is a short-range high-frequency radio technology operating at 13.56 MHz, with a communication distance typically within 10 centimeters. NFC services provide functions such as NFC switch control, NFC tag read/write, and NFC card emulation.

#### Module Introduction

#### NFC Switch Module

Provides APIs for enabling and disabling NFC. Applications that enable or disable NFC must declare the ohos.permission.MANAGE_SECURE_SETTINGS permission. Since only system applications can declare this permission, only system applications can enable or disable NFC. For details, see [@ohos.nfc.controller (Standard NFC)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfccontroller).

#### NFC Tag Read/Write Module

Provides capabilities for discovering NFC tags, dispatching them to applications, and allowing applications to access NFC tags through tag read/write APIs. Applications must declare NFC tag read/write capabilities in the required format before they can receive dispatched NFC tags. For details, see [@ohos.nfc.tag (Standard NFC Tags)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctag).

#### NFC Card Emulation Module

Provides card emulation capabilities, allowing electronic devices to complete card transactions by tapping an NFC reader. Applications must declare NFC card emulation capabilities in the required format before they can perform card emulation. For details, see [@ohos.nfc.cardEmulation (Standard NFC Card Emulation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cardemulation).

#### Emulator Support

The NFC module is not supported on the Emulator.
