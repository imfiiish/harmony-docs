---
title: "Intra-Module Page Routing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-intra-module-page-routing
fileName: atomic-intra-module-page-routing
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Developing the Atomic Service Framework > Routing > Navigation"
updated: "2026-11-19 02:50:23"
---
# Intra-Module Page Routing

**Navigation**-based intra-module page routing is implemented using APIs provided by [NavPathStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10). You need to create a **NavPathStack** object for each **Navigation** component, and pass the object for page routing operations, including page navigation, page return, page replacement, page deletion, parameter acquisition, and route interception.

```
@Entry
@Component
struct Index {
  // Create a NavPathStack object.
  pathStack: NavPathStack = new NavPathStack()

  build() {
    // Pass the page stack object to **Navigation**.
    Navigation(this.pathStack) {
    }
    .title('Main')
  }
}
```

#### Page Navigation

Page navigation is the most commonly used routing capability. To implement **Navigation**-based page navigation, create a custom route table or system route table and use the navigation APIs of **NavPathStack**.

#### System Route Table

When using a system route table, you do not need to import ETS files of child pages, loosening the interdependencies among them. In addition, the navigation of routes is facilitated by a configuration file, simplifying the codebase. As such, you are advised to use the system route table for page navigation.

The following uses routing to **NavDestination** in **ShoppingCar.ets** as an example to describe the procedure:

1. Create a **NavPathStack** object in the **ShoppingCar** component of **/ets/pages/ShoppingCar.ets**, obtain **NavPathStack** to which **NavDestination** belongs in the **onReady** event of **NavDestination**, and initialize **NavPathStack**.
  ```
  @Component
  struct ShoppingCar {
    pathStack: NavPathStack = new NavPathStack()
  
    build() {
      NavDestination() {
        Text('Shopping cart')
      }
      .title('Shopping Cart')
      .onReady((context: NavDestinationContext) => {
        this.pathStack = context.pathStack
      })
    }
  }
  ```
2. Create the entry builder function **ShoppingCarBuilder** in **/ets/pages/ShoppingCar.ets** and return the **ShoppingCar** component in **ShoppingCarBuilder**.
  ```
  @Builder
  export function ShoppingCarBuilder() {
    ShoppingCar()
  }
  @Component
  struct ShoppingCar {
    pathStack: NavPathStack = new NavPathStack()
  
    build() {
      NavDestination() {
        Text('Shopping cart')
      }
      .title('Shopping Cart')
      .onReady((context: NavDestinationContext) => {
        this.pathStack = context.pathStack
      })
    }
  }
  ```
3. Create the **route_map.json** file in **resources/base/profile**, and add the following information to the file:
  ```
  {
    "routerMap": [
      {
        "name": "ShoppingCar",
        "pageSourceFile": "src/main/ets/pages/ShoppingCar.ets",
        "buildFunction": "ShoppingCarBuilder",
        "data": {
          "description" : "this is ShoppingCar"
        }
      }
    ]
  }
  ```
4. Define the [routerMap](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#routermap) field under the **module** tag in the **module.json5** configuration file to point to the defined route table configuration file **route_map.json**.
  ```
  "routerMap": "$profile:route_map"
  ```
5. Call the page navigation API of **NavPathStack** to navigate to the sub-page in **ShoppingCar.ets**.
  ```
  this.pathStack.pushPathByName('ShoppingCar', null, false)
  ```

#### Custom Route Table

When using a custom route table, you must import the ETS file of each child page, which results in strong coupling. You are also required to add the routing return code to the route table builder method, leading to poor scalability. Therefore, this mode is not recommended.

The following uses routing to **NavDestination** in **Mine.ets** as an example:

1. Create a **NavPathStack** object in the **Mine** component of **/ets/pages/Mine.ets**, obtain **NavPathStack** to which **NavDestination** belongs in the **onReady** event of **NavDestination**, and initialize **NavPathStack**.
  ```
  @Component
  export struct Mine {
    pathStack: NavPathStack = new NavPathStack()
  
    build() {
      NavDestination() {
        Column(){
          Text('My page')
        }
        .justifyContent(FlexAlign.Center)
        .width('100%')
      }
      .title('Me')
      .onReady((context: NavDestinationContext) => {
        this.pathStack = context.pathStack
      })
    }
  }
  ```
2. Construct the route table method **pageMap** in **/ets/pages/Index.ets**. This method must be decorated using @Builder and then passed to the **Navigation** component using the **navDestination** property method. Based on the value of **pageName**, the **pageMap** method returns the value of **NavDestination** in **Mine.ets**.
  ```
  import { Mine } from './Mine'
  
  @Entry
  @Component
  struct Index {
    // Create a NavPathStack object.
    pageStack: NavPathStack = new NavPathStack()
  
    @Builder
    pageMap(pageName: string) {
      if (pageName === 'Mine') {
        Mine()
      }
    }
  
    build() {
      // Pass the page stack object to **Navigation**.
      Navigation(this.pageStack) {
      }
      .title('Main')
      .navDestination(this.pageMap)
    }
  }
  ```
3. Call the page navigation API of **NavPathStack** to navigate to the sub-page in **Mine.ets**.
  ```
  this.pathStack.pushPathByName('Mine', null, false)
  ```

#### Other Page Operations

Use the corresponding **NavPathStack** methods directly to handle page routing operations, including page return, replace, delete, parameter fetching, and routing interception. For details, see [APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation).
