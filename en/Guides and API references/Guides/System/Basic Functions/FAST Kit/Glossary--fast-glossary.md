---
title: "Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fast-glossary
fileName: fast-glossary
lang: en
section: "Guides and API references > Guides > System > Basic Functions > FAST Kit"
updated: "2026-12-02 11:52:50"
---
# Glossary

#### C

#### Concurrent HashMap

A key-value data structure designed for high-concurrency scenarios. It supports secure storage, fast access, and efficient updates in multithreaded environments, and is suitable for scenarios that require high concurrent throughput and data consistency for create, read, update, and delete (CRUD) operations.

#### D

#### Direct Form II Transposed Structure

An implementation structure for second-order IIR filters. It features minimum delay units and good numerical stability. The IIR filters in FAST Kit support multi-channel and cascaded section configurations.

#### N

#### Natural Sort

An intelligent string sorting method that treats numeric sequences in strings as numbers during comparison (instead of comparing characters one by one), producing results that are more intuitive to users. For example, it sorts "file1, file2, file10" instead of "file1, file10, file2".

#### O

#### Opaque Configuration

An ABI-stable configuration abstraction mechanism. The library declares configuration objects using incomplete type forward declarations, and external code can only pass and operate on them through pointer handles. The implementation details are completely defined inside the library, allowing the storage format and semantics to be changed in later versions without breaking binary compatibility.

#### P

#### Partial Sort

A sorting method that only guarantees elements in a specified range are in the same positions as they would be after a complete sort. After partial sorting, the elements in the specified range have exactly the same values and order as those in the same range after full sorting. Elements outside the range only satisfy the ordering relationship with elements inside the range and are not guaranteed to be fully sorted. It is suitable for scenarios such as Top-K selection and median finding where full sorting is unnecessary.

#### R

#### Rectangular Partition Problem

An optimization problem that, given N non-overlapping rectangles, finds M non-overlapping rectangles whose union is exactly the same as the input rectangles, while minimizing M.

#### S

#### Segment Map

A data structure used to efficiently process interval information in data sequences. It supports point updates, range updates, and range queries, and can reduce the time complexity of interval operations from O(N) to O(logN). A typical implementation is the segment tree.

#### Split Complex Format

A complex array storage format in which the real and imaginary parts are stored in separate arrays instead of being interleaved (real0, imag0, real1, imag1, ...). FAST Kit provides APIs for conversion between interleaved and split formats.

#### Strict Weak Ordering

A property of ordering relations that comparison functions must satisfy. It requires the comparison relationship to be transitive, irreflexive, and asymmetric, and requires incomparability to be transitive. For any two elements, the comparison result must be deterministic. Strict weak ordering is a core requirement for sorting functions and comparison functions in associative containers.

#### Sweep Line Algorithm

A two-dimensional linear scanning algorithm used to efficiently solve the rectangular partition problem. It scans along the coordinate axis direction and dynamically maintains the set of currently active rectangles, enabling fast merging of adjacent rectangles and generating a non-overlapping rectangle set with the minimum possible number of rectangles.
