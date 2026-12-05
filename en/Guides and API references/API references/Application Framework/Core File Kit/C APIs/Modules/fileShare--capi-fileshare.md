---
title: "fileShare"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-fileshare
fileName: capi-fileshare
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Modules"
updated: "2026-12-02 11:56:55"
---
# fileShare

#### Overview

This module provides file sharing capabilities, allowing the Uniform Resource Identifier (URI) of a file in a public directory to be authorized to other applications, so that other applications can access the corresponding file or directory according to the authorization. It is suitable for cross-application file sharing scenarios, managing file access permissions through the URI authorization mechanism.

**Since**: 12

#### Files

| Name | Description |
| --- | --- |
| [oh_file_share.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-file-share-h) | Provides URI-based methods for persistent authorization of files and directories, cancellation of persistent authorization, permission activation, and permission query, applicable to cross-application file sharing scenarios. Persistent authorization is used to save access policies, and permission activation is used to make the persisted permissions take effect. |
