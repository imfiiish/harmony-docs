---
title: "fileUri"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-fileuri
fileName: capi-fileuri
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Modules"
updated: "2026-12-02 11:57:10"
---
# fileUri

#### Overview

File Uniform Resource Identifier (fileUri).

Supports conversion between fileUri and paths, as well as format validation of fileUri. This module is mainly used for URI format validation and URI conversion. URIs are used in file sharing scenarios between applications. An application sandbox path can be converted into a URI according to system rules, avoiding direct transfer of the sandbox path. Callers must ensure the validity of all API input parameters. The APIs convert and output results according to fixed rules and do not check whether the corresponding file or directory exists.

**System capability**: SystemCapability.FileManagement.AppFileService

**Since**: 12

#### Files

| Name | Description |
| --- | --- |
| [oh_file_uri.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-file-uri-h) | Provides methods for mutual conversion between URIs and paths, directory URI retrieval, and URI format validation, applicable to URI conversion and validation in file sharing scenarios. |
