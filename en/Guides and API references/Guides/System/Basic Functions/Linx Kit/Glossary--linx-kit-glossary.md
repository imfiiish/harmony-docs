---
title: "Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/linx-kit-glossary
fileName: linx-kit-glossary
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Linx Kit"
updated: "2026-12-02 11:52:46"
---
# Glossary

#### B

#### Branch Jump

A conditional branch jump during program execution is one of the key events recorded and replayed by the Hotspot Accelerate module. This information is leveraged to predict the execution path in the next frame, thereby improving efficiency.

#### C

#### Context Index

A uint32_t index is used to identify an acceleration session in the Hotspot Accelerate APIs. The value must be consistent between the **HMS_LINX_HotspotAccelerateBegin** and **HMS_LINX_HotspotAccelerateEnd** calls to ensure that the acceleration and resource release operations correspond to the same session.

#### I

#### Inter-frame Information Reuse

Based on the similarity of execution behavior between adjacent frames, the key information (such as branch jumps) recorded in the previous frame is replayed in the next frame to reduce the overhead of redundant computations. This is the core optimization principle of Hotspot Accelerate.
