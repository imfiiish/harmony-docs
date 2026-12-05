---
title: "@correctness/v1-nested-object-property-change-format-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-v1-nested-object-property-change-format-check
fileName: ide-v1-nested-object-property-change-format-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @correctness: Correctness Rules"
updated: "2026-12-03 06:51:58"
---
# @correctness/v1-nested-object-property-change-format-check

Disallow direct modification of properties in nested objects of regular V1 state variables. Use @Observed and @ObjectLink to observe changes to nested object properties.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@correctness/v1-nested-object-property-change-format-check": "warn"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
class Parent {
  parentId: number;
  constructor(parentId: number) {
    this.parentId = parentId;
  }
  getParentId(): number {
    return this.parentId;
  }
  setParentId(parentId: number): void {
    this.parentId = parentId;
  }
}
@Observed
class Child {
  childId: number;
  constructor(childId: number) {
    this.childId = childId;
  }
  getChildId(): number {
    return this.childId;
  }
  setChildId(childId: number): void {
    this.childId = childId;
  }
}
class Cousin extends Parent {
  cousinId: number = 47;
  child: Child;
  constructor(parentId: number, cousinId: number, childId: number) {
    super(parentId);
    this.cousinId = cousinId;
    this.child = new Child(childId);
  }
  getCousinId(): number {
    return this.cousinId;
  }
  setCousinId(cousinId: number): void {
    this.cousinId = cousinId;
  }
  getChild(): number {
    return this.child.getChildId();
  }
  setChild(childId: number): void {
    return this.child.setChildId(childId);
  }
}
@Component
struct ViewChild {
  @ObjectLink child: Child;
  build() {
    Column({ space: 10 }) {
      Text(`childId: ${this.child.getChildId()}`)
      Button('Change childId')
        .onClick(() => {
          this.child.setChildId(this.child.getChildId() + 1);
        })
    }
  }
}
@Entry
@Component
struct MyView {
  @State cousin: Cousin = new Cousin(10, 20, 30);
  build() {
    Column({ space: 10 }) {
      Text(`parentId: ${this.cousin.parentId}`)
      Button('Change Parent.parentId')
        .onClick(() => {
          this.cousin.parentId += 1;
        })
      Text(`cousinId: ${this.cousin.cousinId}`)
      Button('Change Cousin.cousinId')
        .onClick(() => {
          this.cousin.cousinId += 1;
        })
      ViewChild({ child: this.cousin.child }) // Alternative format of Text(`childId: ${this.cousin.child.childId}`)
      Button('Change Cousin.Child.childId')
        .onClick(() => {
          this.cousin.child.childId += 1;
        })
    }
  }
}
```

#### Example of Incorrect Code

```
class Parent {
  parentId: number;
  constructor(parentId: number) {
    this.parentId = parentId;
  }
  getParentId(): number {
    return this.parentId;
  }
  setParentId(parentId: number): void {
    this.parentId = parentId;
  }
}
class Child {
  childId: number;
  constructor(childId: number) {
    this.childId = childId;
  }
  getChildId(): number {
    return this.childId;
  }
  setChildId(childId: number): void {
    this.childId = childId;
  }
}
class Cousin extends Parent {
  cousinId: number = 47;
  child: Child;
  constructor(parentId: number, cousinId: number, childId: number) {
    super(parentId);
    this.cousinId = cousinId;
    this.child = new Child(childId);
  }
  getCousinId(): number {
    return this.cousinId;
  }
  setCousinId(cousinId: number): void {
    this.cousinId = cousinId;
  }
  getChild(): number {
    return this.child.getChildId();
  }
  setChild(childId: number): void {
    return this.child.setChildId(childId);
  }
}
@Entry
@Component
struct MyView {
  @State cousin: Cousin = new Cousin(10, 20, 30);
  build() {
    Column({ space: 10 }) {
      Text(`parentId: ${this.cousin.parentId}`)
      Button('Change Parent.parent')
        .onClick(() => {
          this.cousin.parentId += 1;
        })
      Text(`cousinId: ${this.cousin.cousinId}`)
      Button('Change Cousin.cousinId')
        .onClick(() => {
          this.cousin.cousinId += 1;
        })
      Text(`childId: ${this.cousin.child.childId}`)
      Button('Change Cousin.Child.childId')
        .onClick(() => {
          // The Text component above is not refreshed when it is tapped or clicked.
          this.cousin.child.childId += 1;
        })
    }
  }
}
```

#### Rule Set

```
plugin:@correctness/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
