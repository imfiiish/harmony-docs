---
title: "Unified Data Definition Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unified-data-definition-overview
fileName: unified-data-definition-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkData > Unified Data Definition"
updated: "2026-12-02 11:49:47"
---
# Unified Data Definition Overview

Efficient data interaction is critical for interaction between devices and applications. The Unified Data Management Framework (UDMF) provides unified data definitions for different applications and devices to reduce the costs in application and service data interaction.

The unified data definitions include [uniform type descriptors (UTDs)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uniform-data-type-descriptors) and [uniform data structs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uniform-data-structure).

#### Basic Concepts

#### UTD

A UTD defines data of the same type to eliminate data type ambiguity. It contains the data type ID and types to which the current data type belongs. UTDs are generally used to filter or identify the data type in file preview and file sharing.

#### Uniform Data Struct

A uniform data struct defines the data of a certain type (UTD). Uniform data structs allow unified parsing standards to be used in data interaction, which minimizes the adaptation workload. Uniform data structs are used for data interaction across applications and devices, such as, the drag-and-drop operations.

#### Multi-Entry Struct

During interactions between devices and applications, a single interaction may contain multiple records, and each record may have different representations (entries). To address this scenario, the concept of multi-entry struct is introduced. During an interaction, the data provider supplies different data entries for a record. After obtaining the data, the data consumer can retrieve the required entry from the record based on service requirements.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/I7UShgcEQBC7Z5R1LOfonw/en-us_image_0000002800108662.png?HW-CC-KV=V1&HW-CC-Date=20261205T130413Z&HW-CC-Expire=31536000000&HW-CC-Sign=29325052BD1DE5D4CEFC96307F3F45FA6628EAF5F3B15DD6B36DEEF2A67BD0E5)

As shown in the preceding figure, **UnifiedRecord** identifies different records, which contain different data. In each **UnifiedRecord**, the same data is stored in different formats.
