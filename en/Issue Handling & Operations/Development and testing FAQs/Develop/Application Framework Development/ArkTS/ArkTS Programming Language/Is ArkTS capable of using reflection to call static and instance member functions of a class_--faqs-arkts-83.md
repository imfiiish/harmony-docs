---
title: "Is ArkTS capable of using reflection to call static and instance member functions of a class?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-83
fileName: faqs-arkts-83
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:59"
---
# Is ArkTS capable of using reflection to call static and instance member functions of a class?

ArkTS supports the implementation of reflection in dynamic import mode. You can use the class name and method name to call static and instance member functions in a class. Refer to the code snippet below.

Define a class, member function, and global function in **harlibrary** and export them simultaneously.

```
// harlibrary's src/main/ets/utils/Calc.ets
export class Calc {
  public static staticAdd(a:number, b:number):number {
    let c = a + b;
    console.log('DynamicImport I am harlibrary in staticAdd, %d + %d = %d', a, b, c);
    return c;
  }
  public instanceAdd(a:number, b:number):number {
    let c = a + b;
    console.log('DynamicImport I am harlibrary in instanceAdd, %d + %d = %d', a, b, c);
    return c;
  }
}
export function addHarlibrary(a:number, b:number):number {
  let c = a + b;
  console.log('DynamicImport I am harlibrary in addHarlibrary, %d + %d = %d', a, b, c);
  return c;
}
```

```
// harlibrary's Index.ets
export { Calc, addHarlibrary } from './src/main/ets/utils/Calc'
```

Add dependencies to the harlibrary module in the HAP, dynamically import harlibrary, and call the static member function **staticAdd()**, instance member function **instanceAdd()**, and global method **addHarlibrary()**.

```
// HAP's oh-package.json5
"dependencies": {
  "harlibrary": "file:../harlibrary"
},
```

```
// HAP's Index.ets
import('harlibrary').then((ns:ESObject) => {
  ns.Calc.staticAdd(8, 9);  // Call static member functions staticAdd()
  let calc:ESObject = new ns.Calc();  // Instantiate class Calc
  calc.instanceAdd(10, 11);  // Call member functions instanceAdd()
  ns.addHarlibrary(6, 7);  // Call global methods addHarlibrary()

  // Use string names of classes, member functions, and methods for reflection calls
  let className = 'Calc';
  let methodName = 'instanceAdd';
  let staticMethod = 'staticAdd';
  let functionName = 'addHarlibrary';
  ns[className][staticMethod](12, 13);  // Call static member functions staticAdd()
  let calc1:ESObject = new ns[className]();  // Instantiate class Calc
  calc1[methodName](14, 15);  // Call member functions instanceAdd()
  ns[functionName](16, 17);  // Call global methods addHarlibrary()
});
```

For details, see [Service Expansion Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-dynamic-import#service-expansion-scenarios).
