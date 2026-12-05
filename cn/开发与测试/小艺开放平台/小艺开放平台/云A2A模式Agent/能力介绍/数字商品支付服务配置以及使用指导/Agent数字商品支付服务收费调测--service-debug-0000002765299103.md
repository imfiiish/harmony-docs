---
title: "Agent数字商品支付服务收费调测"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/service-debug-0000002765299103
fileName: service-debug-0000002765299103
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 云A2A模式Agent > 能力介绍 > 数字商品支付服务配置以及使用指导"
updated: "2026-11-02 09:09:35"
---
# Agent数字商品支付服务收费调测

**1.****配置测试接口，可参考[订单通知&权益查询](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/service-configuration-0000002735779656#section86943511115)。**

开发者服务器需要对来自于正式/测试接口的请求做状态区分（基于url或者入参purchaseTest判断），基于不同状态做相应的适配。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/ra9H_yB7Q9mn1i0CAAhFoQ/zh-cn_image_0000002735779822.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=6532A582776A939E579FD84724B63029CC45A26BC3964E8DDF0673382B3E4D3F)·

**2. 测试时商品说明**

测试使用已保存的最新商品数据，不需要上架。

测试商品按照默认的顺序展示，不支持基于【端侧商品展示】配置排序。

**3. [配置测试白名单](https://developer.huawei.com/consumer/cn/doc/service/list-of-user-groups-for-real-machine-testing-0000002471264273)，配置收费调测的白名单测试组，打开【模拟付费验证功能】开关。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/oOtkeA4oRqCd7xPnCSWIDg/zh-cn_image_0000002765299269.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=A679A59B41384275EC0EA32AE3B7F23E2D22D176D7ED969BF91B707305BF7FDE)

**4. 发布真机测试****，在Agent编排页的【调试与预览】界面下，点击右上角的手机图标发布真机测试****。**

仅针对已打开【模拟付费验证功能】开关的测试组生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/skAtdA0hTa22R-sJ11tmNw/zh-cn_image_0000002765459151.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=0923051A9BF3C946DABCE6946C5B0C45E4260FEB00997D7BFDBCB0D84172BCB3)

**5. 开启真机测试****，进入小艺对话页，找到测试Agent即可进行测试验证，具体流程可参考下图。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/v76Ki2KWRje7fWLILcrv8g/zh-cn_image_0000002749129696.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D4CD1B50EBA41C067FF75E13100F1FE3906BE18761198B0B2CB2296E9935B18)

**6.****支持在【配置】-【商品管理】-【测试交易明细】查看测试交易明细和触发【补发】、【退款】操作来进行调试。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/HOvwFXZSRJebx6Z4yVdWyw/zh-cn_image_0000002735779824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF79CBB033279A3D419E66A8E50C7C4A87243CC87C3F8EF23776659E482383A9)
