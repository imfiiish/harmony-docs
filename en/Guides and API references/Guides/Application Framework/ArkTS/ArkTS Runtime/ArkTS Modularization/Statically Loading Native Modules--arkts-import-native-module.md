---
title: "Statically Loading Native Modules"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-import-native-module
fileName: arkts-import-native-module
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Runtime > ArkTS Modularization"
updated: "2026-12-02 11:50:55"
---
# Statically Loading Native Modules

In the ES6 (ECMAScript 6.0) module design, using the import syntax to load content exported by other files is a syntax rule defined by the ECMA specification. To support developers in using this feature to import content exported by Native modules (so), ArkTS has made relevant adaptations and provides the following three supported writing styles: direct import, indirect import, and dynamic import.

#### Direct Import

Export it in the Index.d.ts file of the Native module and import it directly within the file.

#### Named Import

```
// Index.d.ts corresponding to libentry.so
export const add: (a: number, b: number) => number;
```

```
// NameImport.ets
import { add } from 'libentry.so';
add(2, 3);
```

#### Default Import

```
// Index.d.ts corresponding to libentry.so
export const add: (a: number, b: number) => number;
```

```
// DefaultImport.ets
import entry from 'libentry.so';
entry.add(2, 3);
```

#### Namespace Import

```
// Index.d.ts corresponding to libentry.so
export const add: (a: number, b: number) => number;
```

```
// NamespaceImport.ets
import * as entry from 'libentry.so';
entry.add(2, 3);
```

#### Indirect Import

#### Export as Named Variables and Import

```
// Index.d.ts corresponding to libentry.so
export const add: (a: number, b: number) => number;
```

```
// NameExport.ets
// Encapsulate the API of libentry.so and export it.
import { add } from 'libentry.so';
export { add };
```

```
// NameImportFromExport.ets
// Import APIs from the intermediate module.
import { add } from './NameExport';
const result = add(2, 3);
```

#### Export as Namespaces and Import

```
// Index.d.ts corresponding to libentry.so
export const add: (a: number, b: number) => number;
```

```
// NamespaceExport.ets
export * from 'libentry.so';
```

```
// NamespaceImportFromExport.ets
import { add } from './NamespaceExport';
add(2, 3);
```

**Note:**

Using namespace export (export *) on the export side together with namespace import (import * as) on the import side is not supported.

**Anti-example:**

```
// test1.ets
export * from 'libentry.so';
```

```
// test2.ets
import * as lib from './test1'
// Unable to obtain the lib object.
```

#### Dynamic Import

#### Direct Import

```
// Index.d.ts corresponding to libentry.so
export const add: (a: number, b: number) => number;
```

```
// DynamicImport.ets
import('libentry.so').then((entry:ESObject) => {
  entry.default.add(2, 3);
})
```

#### Indirect Import

```
// DynamicExport.ets
import entry from 'libentry.so';
export { entry }
```

```
// DynamicImportFromExport.ets
import('./DynamicExport').then((ns:ESObject) => {
  ns.entry.add(2, 3);
})
```

Dynamic imports do not support exporting files using namespace exports.

**Anti-example:**

```
// test1.ets
export * from 'libentry.so';
```

```
// test2.ets
import('./test1').then((ns:ESObject) => {
    // The ns object cannot be obtained.
})
```
