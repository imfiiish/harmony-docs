---
title: "System Account Introduction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/os-account-introduction
fileName: os-account-introduction
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Basic Services Kit > Account Management"
updated: "2026-12-02 11:52:58"
---
# System Account Introduction

#### System Account ID System

In HarmonyOS, each system account is assigned a unique integer identifier upon creation, called the **system account ID**, which corresponds to the localId field in [OsAccountInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#osaccountinfo). System account IDs are classified into the following categories by purpose:

| Range | Category | Purpose |
| --- | --- | --- |
| ID=0 | System-level public service account | System-level services and apps are installed and run under this account. |
| ID=1 | Enterprise-level public service account | Enterprise-level services and apps are installed and run under this account. |
| ID=2~99 | Reserved system accounts | Reserved by the system and not yet defined. |
| ID=100+ | Natural person user accounts | Accounts used by natural persons, with IDs starting from 100. |

For the installation specifications of apps under each type of system account, see [App Installation Instructions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bm-tool#userid).

#### Related Documents

- OsAccountInfo
