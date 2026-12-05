---
title: "Restrictions on the Number of Live Views"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-faq-5
fileName: liveview-faq-5
lang: en
section: "Guides and API references > Guides > Application Services > Live View Kit > FAQs"
updated: "2026-12-02 11:49:12"
---
# Restrictions on the Number of Live Views

1. Restrictions on IDs during live view creation:
  - Uniqueness: An app can create multiple live views at a time. Ensure that each live view ID is unique. Only one live view can be created using the same ID at a time.
  - Restrictions on reusing live view IDs: After a live view ends, Live View Kit can immediately use the same ID to create another live view. However, Push Kit does not allow the same ID to be used to create a live view within 12 hours.
2. Interaction restrictions for live view display: Up to 24 live views can be displayed by sliding in the notification panel. The live view list displayed by tapping a capsule cannot be slid and can display only five live views.
