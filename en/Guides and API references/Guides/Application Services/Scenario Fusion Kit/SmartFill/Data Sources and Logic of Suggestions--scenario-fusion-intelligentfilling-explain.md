---
title: "Data Sources and Logic of Suggestions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-intelligentfilling-explain
fileName: scenario-fusion-intelligentfilling-explain
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > SmartFill"
updated: "2026-12-02 11:49:16"
---
# Data Sources and Logic of Suggestions

SmartFill obtains information from Account Kit, the clipboard, calendar events, contacts, recent forms, and Celia Memory to provide filling suggestions.

| Name | Description |
| --- | --- |
| Data source suggestion priority | Data source suggestion priority in the multi-box suggestion scenario: Clipboard > Recent forms > Account Kit > Contacts > Celia Memory. Data source suggestion priority in the single-box suggestion scenario: Clipboard > Calendar events > Account Kit |

The priority definition in the preceding table is recommended by default. SmartFill prioritizes suggestion data sources based on how well they match the data, with the highest priority given to data from the clipboard.

#### Suggestion Modes of Data Sources

| Data Source | Active Suggestion | Matched Suggestion |
| --- | --- | --- |
| HUAWEI ID | Yes | Yes |
| Contacts: | No | Yes |
| Calendar events | Yes | No |
| Clipboard | Yes | Yes |
| Recent forms | No (Active suggestion is available for license plate number/passport input scenarios.) | Yes |
| Celia Memory | Yes | Yes |

- Currently, only Chinese names and addresses are supported for suggestions based on clipboard content.
- Starting from HarmonyOS 7.0.0.109, the Celia Memory data source is supported. On phones, data from Celia Memory can be used for filling. Celia Memory data can only be used when SmartFill is launched from the navigation bar. For details, see the [scenario for displaying filling suggestions by launching SmartFill from the navigation bar in intelligent recognition mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-introduction-to-smart-fill#displaying-filling-suggestions-by-launching-smartfill-from-the-navigation-bar-in-intelligent-recognition-mode).
- When data recommendations are provided by launching SmartFill from the navigation bar, data from previous form inputs can also be proactively recommended.

#### Differences Between Proactive and Matched Suggestions

| Name | Description |
| --- | --- |
| Proactive suggestion | 1. When a user taps an input component, SmartFill provides suggestions actively. 2. A maximum of two suggestions can be displayed. |
| Matched suggestion | 1. When a user inputs text in an input component, SmartFill matches data based on the existing input from data sources for suggestions. 2. A maximum of three suggestions can be displayed. |

When data recommendations are provided by launching SmartFill from the navigation bar, a maximum of 20 suggestions can be displayed.

#### Suggestion Data Sources in Some Scenarios

| Name | Description |
| --- | --- |
| Single-box address input | Only location information from the clipboard and calendar events is used for suggestion. |
| Single-box nickname input | Only the nickname associated with a HUAWEI ID is suggested. |
| Single-box input for a license plate number with multiple input boxes (one for each character) | Only the historical form information and the license plate number of the HUAWEI ID are recommended. Only proactive recommendation is supported. |
| ID card number suggestion logic | If no screen lock password is set on the device, identity card information from Account Kit, recent forms, and Celia Memory will not be recommended. If a user actively copies ID card information, the ID card information from the clipboard can also be used for suggestion. |
| Passport information suggestion logic | Information from recent forms and Celia Memory is recommended. Currently, only Chinese names and pinyin names (family name + given name) can be suggested. If the device does not have a lock screen password or the HUAWEI ID is not signed in or not verified, no information is recommended. If data previously entered in forms is recommended by tapping the input component, active suggestion is available only for the device owner (with the owner information the same as the real-name information of the signed-in HUAWEI ID). To determine the real name information, the HUAWEI ID data source needs to be enabled. Matched suggestion supports pinyin names (family name + given name). |
| Sign-in of different HUAWEI ID types | When a device is signed in with a HUAWEI ID that belongs to an adult in the Chinese mainland, information from the clipboard, calendar events, contacts, Account Kit, recent forms, and Celia Memory can be used for suggestion. For other types of HUAWEI IDs, the data sources that are supported include only the clipboard, calendar events, and contacts. |
