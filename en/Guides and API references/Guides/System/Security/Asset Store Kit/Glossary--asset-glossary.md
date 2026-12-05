---
title: "Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-glossary
fileName: asset-glossary
lang: en
section: "Guides and API references > Guides > System > Security > Asset Store Kit"
updated: "2026-12-02 11:52:48"
---
# Glossary

#### A

#### Asset

Short sensitive user data, such as passwords, tokens, and bank card numbers. Assets are written by services into the asset storage service and stored in ciphertext form in the Asset Store Kit database. Each asset consists of a plaintext, an alias, and multiple customizable additional attributes.

#### AuthToken

A proof of user identity authentication issued by the unified user authentication framework. It is passed together with the [challenge](#challenge) when querying assets that require user authentication, to complete identity verification and authorize access to the asset.

#### C

#### Challenge

A random value returned by the [preQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetprequery) API for user authentication.

#### I

#### Integrity Protection

A tamper-proof protection mechanism provided for certain attributes of assets (attributes whose names start with **DATA_LABEL_CRITICAL**). Attributes under integrity protection cannot be updated after being written, ensuring that they are not subject to unauthorized tampering.
