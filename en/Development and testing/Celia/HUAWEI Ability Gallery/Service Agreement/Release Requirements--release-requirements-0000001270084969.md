---
title: "Release Requirements"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/release-requirements-0000001270084969
fileName: release-requirements-0000001270084969
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Service Agreement"
updated: "2023-10-13 00:35:57"
---
# Release Requirements

#### **1. Policy Requirement**

For details, see the Ability Gallery Cooperation Agreement.

#### **2. Security Requirements**

The interaction between the APK/RPK and servers, and the interaction between servers must meet the security requirements in API specifications.

#### **3. Privacy Requirements**

Privacy notice is required and will be displayed when a user uses the service. Other privacy requirements are included in the cooperation agreement.

#### **4. Availability requirements**

Test release and self-test must be completed before the release of the ability.

#### **5. HUAWEI Ability SLA**

**5.1 Purpose**

To prevent, respond to, and remove various faults and risks efficiently when they occur and minimize their impact on the availability of HUAWEI abilities and end user experience, we hereby define the SLA for HUAWEI abilities.

**5.2 Service Commitments**

1. Fault Prevention

1.1 Unpredictable faults: Refer to faults that occur due to server errors or any other unexpected events. Developers should back up servers properly as a means of prevention.

1.1.2 Predictable faults: This type of fault often occurs due to version upgrade, capacity expansion, data cutover, and data backup. Developers should take the following preventive measures:

- Notify the Huawei contact in writing five working days before the upgrade or change, stating at least the following: changes to be made through the upgrade, upgrade time, and emergency contact methods.
- Perform the upgrade, capacity expansion, data cutover, or data backup during non-peak hours, for example, at midnight.
- In the case of version upgrade, develop the version rollback policy and provide the policy in the written notification.
- After the change is complete, organize verification to ensure service availability and consistent experience.

1.2 Fault Discovery and Notification

1.2.1 Fault Discovery & ReportingAfter discovering a fault or receiving feedback from users, the developer should immediately contact the Huawei contact through the emergency phone number and describe the fault in an email to the Huawei contact. The email should include but is not limited to who found/reported the fault, when the fault was found/reported, detailed fault description, preliminary scope of impact, and preliminary cause analysis.

1.2.2 Fault NotificationWithin 10 minutes after receiving the fault, the Huawei contact circulates the fault information via email/telephone or other applicable means to the ability development team and operations team on the developer (CP) side as well as the Huawei ability operations team, product team, and development team.

1.3 Fault Handling

1.3.1 Fault classification: Organized by the Huawei ability operations team, the relevant developer and Huawei R&D representative classify the fault based on its scope of impact.

- Critical: Entire network failure. As a result, services become unavailable to all users on the network.
- Major: Partial service failure. This means, services become unavailable to certain regions or some users.
- Minor: Deterioration of service performance.

1.3.2 Fault handling: The HUAWEI ability operations team ensures that the relevant developer and Huawei R&D representative immediately analyze and demarcate the fault, urges the responsible party to develop a fault removal solution in compliance with the SLA requirements, confirms the implementation result, and release the corrected ability after the fault is removed.

1.3.3 Fault Response and Removal SLA

**7x24h**

| Fault Level | Critical | Major | Minor | Description |
| --- | --- | --- | --- | --- |
| Response | < 15 mins | < 30 mins | < 40 mins | Timing starts from the moment the fault notification is sent. |
| Fault/Problem removal | < 60 mins | < 24 hours | < 48 hours | Timing starts from the moment the fault is responded to. |
| Fault reporting | < 2 working days | < 3 working days | < 5 working days | / |

1.4 Fault backtracking: After the fault is removed, the developer needs to develop a fault backtracking report, which should include at least the fault description, duration, scope of impact, root causes, and preventive actions.

**5.3 Developer's Indemnities**

Developer shall indemnify and hold harmless at its own expense Huawei from all loss, costs, and negative impacts on the market arising from its failure to comply with requirements in this SLA on fault prevention, handling, and backtracking. Should Huawei is subject to claims from users or third parties because abilities developed by the developer infringe their legitimate rights, the developer shall defend Huawei or participate in the defense of Huawei upon Huawei’s request, and indemnify Huawei for any penalties or user compensation that Huawei is prescribed to and any other economic loss incurred to Huawei, including but not limited to expenses of litigation and legal counseling. In addition, Huawei reserves the right to terminate the promotion and operations of aforesaid abilities on the HUAWEI Ability Gallery.
