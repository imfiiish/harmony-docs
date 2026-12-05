---
title: "How can I resolve unexpected behavior caused by duplicate marker IDs in the map component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-runtime-map-duplicate-marker-id
fileName: faqs-runtime-map-duplicate-marker-id
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Runtime"
updated: "2026-11-19 02:50:15"
---
# How can I resolve unexpected behavior caused by duplicate marker IDs in the map component?

**Symptom**

Markers of the map component are uniquely identified by their IDs. When multiple markers are assigned the same ID, all markers are still rendered on the map, but some operations trigger unexpected behavior:

- Operations such as deletion and movement (e.g., **MapContext.removeMarkers** and **MapContext.moveAlong**) only take effect on the last marker with the duplicate ID.
- Callouts are displayed only on the last marker.

**Solution**

During development, ensure that each marker is assigned a unique ID to maintain operation accuracy. It is recommended that auto-incrementing integers be used as IDs.
