---
title: "Secure Access Requirements"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-safety
fileName: push-safety
lang: en
section: "Guides and API references > API references > Application Services > Push Kit > REST APIs"
updated: "2026-12-02 11:54:54"
---
# Secure Access Requirements

To ensure network security, Push Kit disabled the TLS 1.0 and TLS 1.1 protocols and unapproved cipher suites for related domains on November 30, 2022. Currently, apps using TLS versions earlier than 1.2 or unapproved cipher suites cannot send push messages properly. Ensure that TLS 1.2 or later is used.
