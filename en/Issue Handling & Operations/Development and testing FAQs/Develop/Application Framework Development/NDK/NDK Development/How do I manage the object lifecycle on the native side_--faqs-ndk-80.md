---
title: "How do I manage the object lifecycle on the native side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-80
fileName: faqs-ndk-80
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:03"
---
# How do I manage the object lifecycle on the native side?

**Answer**

As Node-API calls are made, handles to objects in the VM heap may be returned as **napi_value**s. These handles control the lifetime of the objects. In addition, the handle of an object is associated with a scope. By default, the lifecycle of a scope is associated with the lifecycle of a native method. Therefore, the object associated with the handle remains alive during the lifecycle of the native method call.

In many cases, handles must remain valid for a shorter or longer lifetime than native methods. The following describes how to manage the lifecycle of an object.

1. Shorten the lifecycle of the napi_value object so that the lifecycle of the handle is shorter than that of the native method.
  Sample code:
  Use a **for** loop to traverse large arrays. This method creates a large number of handles, consuming lots of resources.
  To solve this problem, use Node-API to create a new scope and associate it with the handles. Once these handles are no longer needed, close the scope. Then, all handles associated with the scope will be invalid. You can use **napi_open_handle_scope** to open a scope, and use **napi_close_handle_scope** to close a scope.
  The scope in Node-API is of a nested hierarchy. There is only one active scope at any time, and all new handles are associated with the scope when it is active. Scopes must be closed in the reverse order of opening. All scopes created in the native method must be closed before the method is returned.
  For more information, see [Lifecycle Management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-guidelines#lifecycle-management).
  When a scope is nested, sometimes handles from the internal scope need to exceed the life of the scope. In this case, you can use Node-API **escapable scope**, which allows a handle to be promoted so that it escapes from the current scope and changes the lifetime of the handle from the current scope to an external scope. You can use **napi_open_escapable_handle_scope** to open an escapable scope, and use **napi_close_escapable_handle_scope** close an escapable scope.
  The request for elevating a handle is sent through **napi_escape_handle**, which can be called only once.
2. To extend the lifecycle of a napi_value object, you can create and reference the napi_value object outside the native method.
  Node-API provides methods for creating persistent object references, which are applicable to multi-thread development scenarios. The lifecycle of a common handle is managed by the scope, which is closed before the native function ends. Each reference has a count greater than or equal to 0. When the count is 0, the reference will be garbage-collected, which is usually called weak references. If the count is greater than 0, the reference will not be garbage-collected.
  For example, if you want to use a constructor to create instances when required, you can create a reference to the constructor.
  **napi_ref**: reference to **napi_value**, which allows you to manage the lifecycle of JS values.
  You can use **napi_create_reference(napi_env env, napi_value value, uint32_t initial_refcount, napi_ref* result);** to create a reference to the **napi_value** object to extend its lifecycle. The caller needs to manage the reference lifespan.
  You can use **napi_delete_reference(napi_env env, napi_ref ref);** to delete a reference.
  Use **napi_reference_ref(napi_env env, napi_ref ref, uint32_t *result);** to increment the reference count of a reference and obtain a new count.
  Use **napi_reference_unref(napi_env env, napi_ref ref, uint32_t *result);** to decrement the reference count of a reference and obtain a new count.
  Use **napi_get_reference_value(napi_env env, napi_ref ref, napi_value *result);** to obtain the **napi_value** object associated with the reference.
  For details, see [Example (Callback)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-asynchronous-task#example-callback).
