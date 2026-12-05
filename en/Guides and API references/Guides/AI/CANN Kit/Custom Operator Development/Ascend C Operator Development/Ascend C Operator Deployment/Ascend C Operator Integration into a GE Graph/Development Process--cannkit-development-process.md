---
title: "Development Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-development-process
fileName: cannkit-development-process
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C Operator Deployment > Ascend C Operator Integration into a GE Graph"
updated: "2026-12-02 11:46:50"
---
# Development Process

Follow the development process based on [Project-based Operator Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overview-of-engineering-operator). In addition to the operator implementation file described in [Operator Implementation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-operator-prototype-definition), the code file for integrating operators into the graph also needs to be delivered. This section provides only the guide to developing the code file for integrating operators into a graph.

Assume that the following figure shows the network model to be used. You may want to call operators one by one and obtain the output tensor based on the input tensor to complete the network running. However, during the actual network model generation in graph mode, the tensor shape and data type are inferred first. In this way, the data type and shape of each tensor can be known before the graph is run, and the correctness of each tensor can be verified in advance. In addition, the output tensor description of the operator is inferred in advance, including the tensor shape, data type, and data format. In the preparation phase of operator graph construction, memory can be statically allocated to all tensors to avoid overhead caused by dynamic memory allocation.

After shape and type inference is performed on the following network model, the inference information in the gray shading box can be obtained.

**Figure 1** Schematic diagram of shape and type inference

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/Vz7lrq8sQTyxPFufhuSyMg/en-us_image_0000002800110722.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E9C44CF6250439D877447072F8A96C5AF27D2C319965773E69CFA5C09726D94)

In addition to the tiling implementation, the following additional implementation code needs to be provided when integrating operators into a graph:

- Data type inference: infers the output type of an operator based on the input type, logic, and attributes of the operator.
- Shape inference: infers the output shape of an operator based on the input shape, logic, and attributes of the operator.
- Dependency declaration: Some operators need to depend on a specific value of an input during **InferShape**. These operators are called data-dependent operators, and the corresponding input is referred as a data-dependent input. When registering an operator of this type, you need to declare that the data of the operator depends on the input.

The following table lists the requirements of different types of operators on the preceding implementation code.

**Table 1** Requirements of different types of operators to be integrated into a graph

| Category | Code Requirement |
| --- | --- |
| The output shape can be inferred based on the input shape. | - Shape inference - Data type inference |
| The output shape can be inferred only based on the input value, that is, the data-dependent operator. For example, for the Reshape operator, the output shape can be inferred only based on the input value of the shape. | - Shape inference - Data type inference - Data dependency declaration |

In actual development, the inference function is implemented based on the fixed data type and shape inference prototype, and then the [SetInferShape](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) and [SetInferDataType](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) APIs are used to associate the corresponding shape inference function. The following is an example:

```
namespace ge {
static graphStatus InferShape(gert::InferShapeContext *context)
{
    // ...
    return GRAPH_SUCCESS;
}
 
static graphStatus InferDataType(gert::InferDataTypeContext *context)
{
    // ...
    return ge::GRAPH_SUCCESS;
}
} // namespace ge
 
 
namespace ops {
class AddCustom : public OpDef {
public:
    AddCustom(const char* name) : OpDef(name)
    {
        this->Input("x")
            .ParamType(REQUIRED)
            .DataType({ge::DT_FLOAT16, ge::DT_FLOAT, ge::DT_INT32})
            .Format({ge::FORMAT_ND, ge::FORMAT_ND, ge::FORMAT_ND});
        this->Input("y")
            .ParamType(REQUIRED)
            .DataType({ge::DT_FLOAT16, ge::DT_FLOAT, ge::DT_INT32})
            .Format({ge::FORMAT_ND, ge::FORMAT_ND, ge::FORMAT_ND});
        this->Output("z")
            .ParamType(REQUIRED)
            .DataType({ge::DT_FLOAT16, ge::DT_FLOAT, ge::DT_INT32})
            .Format({ge::FORMAT_ND, ge::FORMAT_ND, ge::FORMAT_ND});
        // Determine whether registration is required based on the operator calling mode. Registration is required in graph mode.
        this->SetInferShape(ge::InferShape);
        this->SetInferDataType(ge::InferDataType);
        this->AICore()
            .SetTiling(optiling::TilingFunc);
        // Replace it with the actual Kirin AI processor model.
        this->AICore().AddConfig("ascendxxx");
    }
};
OP_ADD(AddCustom);
} // namespace ops
```

#### Type Inference

The following uses the AddCustom operator as an example to describe the implementation of InferDataType. In this example, the data type of the output tensor is the same as that of the input tensor. Therefore, you can directly assign the data type of any input tensor to the output tensor.

```
namespace ge {
static graphStatus InferDataType(gert::InferDataTypeContext* context)
{
    const auto inputDataType = context->GetInputDataType(0);
    context->SetOutputDataType(0, inputDataType);
    return ge::GRAPH_SUCCESS;
}
} // namespace ge
```

The following example provides a more flexible type inference example. When the input type is **DT_INT4**, the output type is **DT_INT32**.

```
ge::graphStatus InferDataTypeForFoo(gert::InferDataTypeContext* context) {
 
    if (context->GetInputDataType(0) == DT_INT4) {
        context->SetOutputDataType(0, DT_INT32);
    }
    return ge::GRAPH_SUCCESS;
}
```

#### Shape Inference

Simple shape inference logic can be expressed using the [Follow](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) API, for example, when the output shape is the same as the input shape. An example is as follows:

If the output is **y1** and the input is **x1**, set the **Follow** mode to **SHAPE**. In this case, the shape of **y1** is the same as that of **x1**.

```
this->Input("x1")
    .ParamType(REQUIRED)
    .DataType({ge::DT_FLOAT, ge::DT_FLOAT})
    .Format({ge::FORMAT_ND, ge::FORMAT_ND});
this->Input("x2")
    .ParamType(REQUIRED)
    .DataType({ge::DT_FLOAT, ge::DT_FLOAT})
    .Format({ge::FORMAT_ND, ge::FORMAT_ND});
this->Output("y1")
    .ParamType(REQUIRED)
    .DataType({ge::DT_FLOAT, ge::DT_FLOAT})
    .Format({ge::FORMAT_ND, ge::FORMAT_ND})
    .Follow("x1", FollowType::SHAPE);
```

If the prototype definition cannot be expressed through Follow, you need to write the **InferShape** function. The prototype is fixed and accepts one [InferShapeContext](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) as the input. The input and output shape pointers can be obtained from the context. The input shape is of the const type. Therefore, when **InferShape** is used, the input shape is read-only and cannot be modified. If **InferShape** is successful, **ge::GRAPH_SUCCESS** is returned. If the derivation fails, other values are returned. If the derivation fails, the execution process ends and exits.

The following uses the Reshape operator as an example to describe the implementation of **InferShape**. Based on the value of the first input (shape input), the Reshape operator transforms the shape of the 0th input (x input) and outputs the transformed shape to the 0th output (y output). The **InferShape** implementation of Reshape is as follows:

```
ge::graphStatus InferShapeForReshape(InferShapeContext *context) {
const gert::Shape *x_shape = context->GetInputShape(0); // Obtain the shape of input 0.
const gert::Tensor *shape_tensor = context->GetInputTensor(1); // Obtain the tensor of the first input.
gert::Shape *output_shape = context->GetOutputShape(0);
if (x_shape == nullptr || shape_tensor == nullptr || output_shape == nullptr) {
    // Defensive programming. In an undesirable scenario, an error is printed and a failure message is returned.
    return ge::GRAPH_FAILED;
}
 
auto reshape_size = static_cast<int32_t>(shape_tensor->GetShapeSize());
if (reshape_size < 1) {
    // Defensive programming. In an undesirable scenario, an error is printed and a failure message is returned.
    return ge::GRAPH_FAILED;
}
 
// According to the prototype information, the shape input of Reshape supports INT32 and INT64. Enter the corresponding template function to perform reshaping based on the type.
if (shape_tensor->GetDataType() == ge::DT_INT32) {
    int32_t *reshape_data = shape_tensor->GetData<int32_t>();
    return ReshapeInferShapeImpl<int32_t>(reshape_data, *x_shape, *output_shape, reshape_size);
} else {
    int64_t *reshape_data = shape_tensor->GetData<int64_t>();
    return ReshapeInferShapeImpl<int64_t>(reshape_data, *x_shape, *output_shape, reshape_size);
}
}
```

[InferShapeContext](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) public is inherited from [ExtendedKernelContext](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md). Therefore, the APIs provided in **ExtendedKernelContext**, such as the APIs for obtaining the operator type, name, and attributes, can be called in the [InferShapeContext](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) instance.

- The **InferShape** function and the **Follow** API cannot be used together. Specifically, mixing them is not supported—where some outputs perform shape inference via **InferShape** while others rely on Follow inference. Otherwise, the **InferShape** function should be preferred. Ensure that all output shapes can be inferred from the **InferShape** function.
- To ensure efficiency, the framework does not initialize the output shape when the **InferShape** function is called. Therefore, in the **InferShape** function, the output can be considered as **uninitialized**. If you want to operate the output shape in Append mode during **InferShape**, you need to clear **DimNum** of the output shape to prevent undefined behavior.

#### Obtaining Attributes and Inputs During InferShape

During **InferShape** and **Tiling**, the **IR** attribute value of the operator can be obtained through the context instance. The **IR** attribute refers to the attribute defined during IR registration. The following uses the TransData operator as an example:

```
namespace ops {
class TransData : public OpDef {
public:
    explicit TransData(const char *name) : OpDef(name)
    {
        this->Input("src")
             // ...
        this->Output("dst")
             // ...
        this->Attr("src_format")
            .AttrType(REQUIRED)
            .String();
        this->Attr("dst_format")
            .AttrType(REQUIRED)
            .String();
        this->Attr("group")
            .AttrType(OPTIONAL)
           .Int(1);
        // ...
    }
};
OP_ADD(TransData);
} // namespace ops
```

The **src_format**, **dst_format**, and **group** attributes are declared in the prototype definition. You can obtain the operator attributes as follows:

```
ge::graphStatus ExampleGetTransDataAttr(TilingContext *context) {
  // Obtain all attributes.
  const RuntimeAttrs *attrs = context->GetAttrs();
  ASSERT_NOT_NULL(attrs);
   
  // Use the index to obtain attributes based on the sequence in the prototype definition. The index starts from 0.
  const char *src_format = attrs->GetAttrPointer<char>(0); // Obtain src_format, which is the first attribute. Therefore, the index is 0.
  const char *dst_format = attrs->GetAttrPointer<char>(1); // Obtain dst_format, which is the second attribute. Therefore, the index is 1.
  const int64_t group = attrs->GetAttrPointer<int64_t>(2);  // Obtain group, which is the third attribute. Therefore, the index is 2.
   
  return ge::GRAPH_SUCCESS;
}
```

#### Data Dependency

Generally, after the input shape is available, the operator can derive the output shape by using **InferShape**. However, some operators need to depend on a specific value of an input during **InferShape**. These operators are called data-dependent operators, and the corresponding input is referred as a data-dependent input. The Reshape operator is used as an example. It adjusts the input shape based on the shape input description. Therefore, the Reshape operator depends on the shape input value. This type of operator needs to declare the corresponding input as the data-dependent input through the [ValueDepend](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) API during prototype definition.

```
namespace ops {
class Reshape : public OpDef {
public:
    explicit Reshape(const char *name) : OpDef(name)
    {
        // ...
        this->Input("shape")
             .ParamType(REQUIRED)
             // ...
             .ValueDepend(REQUIRED) // Declare the shape input of the ReShape operator as the data-dependent input.
        // ...
    }
};
OP_ADD(Reshape);
} // namespace ops
```

Based on the value of the first input (shape input), the Reshape operator transforms the shape of the 0th input (x input) and outputs the transformed shape to the 0th output (y output). The **InferShape** implementation of Reshape is as follows:

For details, see the **InferShapeForReshape** example in [Shape Inference](#shape-inference).

- The **GetInputTensor** API can be called to obtain the corresponding tensor data during **InferShape** only after the data-dependent input is declared. If the **GetInputTensor** API is called without data-dependent input declared, the correct shape, format, and data type can be obtained from the tensor, but the actual tensor data address cannot be obtained (the obtained address is nullptr).
- When obtaining tensor_data from a tensor (**GetData[/topic/body/section/note/ul/li/p/b/int32_t {""}) (int32_t]** or **GetData[/topic/body/section/note/ul/li/p/b/int64_t {""}) (int64_t]**), ensure that the type of the obtained data is correct. Otherwise, the behavior is undefined.
