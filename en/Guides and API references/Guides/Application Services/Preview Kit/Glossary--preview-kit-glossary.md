---
title: "Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/preview-kit-glossary
fileName: preview-kit-glossary
lang: en
section: "Guides and API references > Guides > Application Services > Preview Kit"
updated: "2026-12-02 11:48:22"
---
# Glossary

#### A

#### app preload

An app launch acceleration capability provided by the system. Before a user taps to launch an app, the system loads the app process in advance to accelerate the launch.

#### atomic time

Time spent on operations that cannot be interrupted by external factors during file opening.

#### C

#### cache eviction policy

A mechanism that the system automatically executes to clear the cache when the cache usage exceeds the configured upper limit. The policy determines the eviction sequence based on metrics such as the weight and access frequency of cache objects. It preferentially releases low-priority cache objects to free up space for new cache objects.

#### cache object

A data unit stored in the file cache system. It can be simple binary data or a complex object processed by a serialization function, and can be quickly queried and accessed by using a cache key.

#### F

#### file cache boost

A mechanism that optimizes file operation performance through caching. Apps use this mechanism to cache program object data to local storage, optimizing performance in file opening and browsing scenarios and reducing the time required for secondary construction of program object data.

#### file preload

A capability that enables the system to predict the files to be opened based on user behavior and notify apps in advance to load the file content to the memory. By preloading, when a user actually opens a file, the preloaded content can be directly used, significantly shortening the time required to open the file.

#### file scan boost

Acceleration preprocessing for complex files. By asynchronously scanning and pre-processing file content, it provides a basis for decision-making on file opening acceleration.

#### M

#### max atomic time

Maximum atomic time consumed in all file operations throughout the entire file opening process. In the file scan boost process, an app reports the maximum atomic time to help the system evaluate the performance overhead of the file acceleration task and determine whether to accelerate the opening of the scanned file.

#### O

#### open file boost

A mechanism for accelerating the opening of large files. It predicts the files that may be opened by users and preloads them in advance to shorten the time required for opening large files.

#### P

#### preload hit

If the file opened by a user is the one previously preloaded by the system, the app notifies the system of the preload hit through the notification API. The hit information is used to optimize the system's preloading prediction algorithm and improve the accuracy of subsequent predictions.
