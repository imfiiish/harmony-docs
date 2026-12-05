---
title: "napi关联的c层对象无法触发GC"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-jsvm-12
fileName: faqs-jsvm-12
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > JSVM"
updated: "2026-10-27 03:20:27"
---
# napi关联的c层对象无法触发GC

#### 问题现象

在ArkTS创建一个对象，通过napi_wrap将ArkTS对象与Native的C++对象绑定，第一次创建ArkTS对象后触发napi_wrap的垃圾回收回调，等回收完成后再次创建对象，垃圾回收回调不会触发。

ArkTS侧创建对象：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/q-xm9LTUTky7TvH7JBaQ1w/zh-cn_image_0000002658907827.png?HW-CC-KV=V1&HW-CC-Date=20261205T121414Z&HW-CC-Expire=31536000000&HW-CC-Sign=08F8B4D5E7E7E6BA9A423F06588FA91485B414DAAA6B9603A1E32BE90D6D1817)

C++侧构造函数和析构函数：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/oF8BJEvYRBWXGszzPoNXqw/zh-cn_image_0000002658787891.png?HW-CC-KV=V1&HW-CC-Date=20261205T121414Z&HW-CC-Expire=31536000000&HW-CC-Sign=1310570999E59D1358BA84C180C86A743F2C351A6B0FA968C0CD6E30EF7DC021)

napi_wrap绑定ArkTS对象与C++对象：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/qCONgY9sTQiJJ9k5jkAWrw/zh-cn_image_0000002628388616.png?HW-CC-KV=V1&HW-CC-Date=20261205T121414Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA6875756597EC5574B64495217FE18D2BDC5348B6627AF3B37F2F5496CD5A7F)

#### 背景知识

- GC（全称Garbage Collection），即垃圾回收。在计算机领域，GC是指识别并释放内存中的不再使用的对象，以回收内存空间。
- napi_wrap可以将ArkTS对象与Native的C++对象绑定，后续操作时再通过napi_unwrap将ArkTS对象绑定的C++对象取出，并对其进行操作，详见：Native与ArkTS对象绑定。
- napi_wrap_enhance用于在ArkTS对象上绑定一个NAPI模块对象实例并指定实例大小，开发者可以指定绑定的回调函数是否异步执行，如果异步执行，则回调函数必须是线程安全的。

#### 问题定位

多次创建对象，析构执行后，再次创建对象不会再执行析构。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/ZpEClTNARCaCBgboaXTD5w/zh-cn_image_0000002628548516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121414Z&HW-CC-Expire=31536000000&HW-CC-Sign=666A54FD02FA8A90F1AB4DA6C76FCC69E8821E74F0C23D0D7FC4F4586B37BEE7)

#### 分析结论

ArkTS侧的变量大小如果没有达到GC触发水位线，此时C++侧内存大小不在触发水位线计算范围内，不会触发GC行为，napi_wrap绑定的析构处理回调也不会调用。

#### 修改建议

将napi_wrap替换为[napi_wrap_enhance](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/napi#napi_wrap_enhance)，napi_wrap_enhance会在绑定的时候把Native对象大小传给虚拟机，实现及时回收，示例代码如下：

```
// 通过napi_wrap将ArkTS对象jsThis与C++对象obj绑定
napi_status status = napi_wrap_enhance(env, jsThis, reinterpret_cast<void *>(obj), MyObject::Destructor, false,
                                       nullptr, // finalizeHint
                                       100 * 1024 * 1024, &obj->wrapper_);
```

#### 常见FAQ

Q：析构Object时调用了napi_remove_wrap，那么对应的FinalizeCallback是否应该被移除？

A：调用[napi_remove_wrap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/napi#napi_remove_wrap)的时候，如果封装中关联有finalize回调，HarmonyOS中该导出接口将在移除封装前调用它。
