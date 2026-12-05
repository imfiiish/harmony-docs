---
title: "Personal Data Processing Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-personal-data-processing
fileName: gameservice-personal-data-processing
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit"
updated: "2026-12-02 11:48:19"
---
# Personal Data Processing Information

In personal data processing, Huawei serves as the end user data processor, and you serve as the end user data controller. For appropriate and legal processing of personal data, the following are provided:

- List of personal data processed by Game Service Kit
- Guidance for you to help the end user control personal data

#### List of Personal Data Processed by Game Service Kit

Last modified: August 26, 2025

| Personal Data | Processing Purpose | Retention Period |
| --- | --- | --- |
| Social information | For users to properly launch and sign in to your game. | The data will be retained for up to two years (in accordance with the local laws and regulations) after its creation, provided the account remains available. Once the retention period expires, the data will be automatically deleted. |
| Location information | For your game to comply with the real-name registration requirements under applicable laws and regulations. | The data is deleted immediately after being used. No retention period is involved. |
| Identity information | For your game to comply with the real-name registration requirements under applicable laws and regulations. | If a user deletes their account, the data will be automatically deleted within 30 days. |
| Device information | For your game to comply with the real-name registration requirements under applicable laws and regulations and protect minors from addiction. | The data is deleted immediately after being used. No retention period is involved. |
| App information | For users to properly launch and sign in to your game and for your game to protect minors from addiction. | The data will be retained for up to seven years (in accordance with the local laws and regulations) after its creation, provided the account remains available. Once the retention period expires, the data will be automatically deleted. If a user deletes their account, the data will be automatically deleted within 30 days. |
| Account information | For users to properly launch and sign in to your game, for your game to comply with the real-name registration requirements under applicable laws and regulations, and for your game to protect minors from addiction. | If a user deletes their account, the data will be automatically deleted within 30 days. |
| App information (app settings and basic app information) | For the game scene perception service to report game information. | The data will be retained for up to 180 days (in accordance with the local laws and regulations) after its creation, provided the account remains available. Once the retention period expires, the data will be automatically deleted. |
| Basic app information (app package name and version number) | For the nearby transfer service to report game information. | Not involved since the data is not uploaded to the cloud. |

#### Guidance for You to Help the End User Control Personal Data

**How to Clear the End User's Personal Data**

After the end user deletes their HUAWEI ID and the operation succeeds, Game Service Kit will remove any data in the sign-in records that can be used to identify the end user.

Game Service Kit stores sign-in records of the latest five years (determined by local laws and regulations) at most. Expired sign-in records will be automatically deleted.
