---
title: "Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-glossary
fileName: enterprisethreatprotection-glossary
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Threat Protection Kit"
updated: "2026-12-02 11:52:48"
---
# Glossary

#### A

#### access restriction

A rule set by Enterprise Threat Protection Kit to restrict the file access scope, which specifies the directories whose files can be scanned by an app. By default, the following directories are supported: public directory, cloud disk directory, external storage directory, network shared directory, app EL2-encrypted data directory, and app installation package directory. In addition, only debug apps and enterprise apps can access and dispose files in these directories.

#### App sandbox

An isolation mechanism used to prevent malicious data access through path traversal. With this mechanism, only the app sandbox directory is visible to an app.

#### D

#### disposal restriction

A rule set by Enterprise Threat Protection Kit to restrict file disposal operations (isolation, restoration, and deletion), which specifies the directories whose files can be disposed of. The disposal capabilities vary depending on the directory. For example, the app installation package directory does not support file disposal. It is recommended that files be disposed of by app instead of directly operating on files.

#### I

#### isolation ID

Unique identifier of an isolated file. The value is in UUID format and contains 36 characters. It is generated and returned by the system when a file is isolated, and is used for subsequent operations such as querying, restoring, and deleting the isolated file.

#### Q

#### quarantine query

Obtains the list of files that have been isolated by a specified app under the current user. When the isolation information in the local database is lost due to the update or uninstallation of a security protection app, this capability can be used to obtain the information about the files that have been isolated by the app, ensuring the isolated files can be restored and deleted.

#### quarantine zone

A storage area on a device for temporarily storing files identified as threats. This area occupies disk space. Isolated files are moved to this area and stored separately from the normal file system.
