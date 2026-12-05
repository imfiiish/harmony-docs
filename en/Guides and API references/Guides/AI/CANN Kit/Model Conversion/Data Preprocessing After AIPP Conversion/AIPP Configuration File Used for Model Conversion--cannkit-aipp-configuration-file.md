---
title: "AIPP Configuration File Used for Model Conversion"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-aipp-configuration-file
fileName: cannkit-aipp-configuration-file
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Conversion > Data Preprocessing After AIPP Conversion"
updated: "2026-12-02 11:46:43"
---
# AIPP Configuration File Used for Model Conversion

#### AIPP Configuration File Used for Model Conversion

The following is an example of an AIPP configuration file with complete functions:

```
# An AIPP configuration starts with the **aipp_op** flag, which indicates that it is the configuration of an AIPP operator. Multiple **aipp_op** flags can be configured.
aipp_op {
    # **input_name** is optional. It specifies the input of the model to be pre-processed.
    # Value type: string
    input_name: "data"

    # **related_input_rank** is optional and corresponds to **input_name**. **input_name** is preferred if the model's input name is available. If the model's input name is unavailable, **related_input_rank** can be used to identify the sequence number of the model input for AIPP processing.
    # Type: uint32
    related_input_rank: 0

    # **node_after_aipp** is optional. It is used when an input has multiple branches and different AIPP processing needs to be performed on the branches. You can choose whether to configure all the branches. Configuring a part of them is not supported.
    # Value type: string
    node_after_aipp: "op_name"

    # **input_edge_idx** is optional and corresponds to **node_after_aipp**. If the operators after the Data operator have the same name, **input_edge_idx** can be used to identify the branch to be AIPP processed.
    # Type: uint32
    input_edge_idx: 0

    input_para {
        # Type of the input image
        # Type: enum
        # Value range: [YUV420SP_U8, XRGB8888_U8, ARGB8888_U8, YUYV_U8, YUV422SP_U8, AYUV444_U8, YUV400_U8, RGB888_U8]
        format: AYUV444_U8

        shape {
            # Width and height of the input image
            # Type: uint32
            # Value range and constraints: [0, 4096]. For YUV images except YUV400, the value must be an even number.
            src_image_size_w: 800
            src_image_size_h: 600
        }

        # **max_src_image_size** is used in the dynamic AIPP mode. When the image length, width, or input type is uncertain, set it to the maximum input image size.
        # Type: uint32
        max_src_image_size: 102400
    }

    # == Cropping settings == #
    crop_func {
        switch: true
        dynamic: true
        load_start_pos_w: 50
        load_start_pos_h: 50
        crop_size_w: 400
        crop_size_h: 400
    }

    # == Channel swapping settings == #
    swap_func {
        dynamic: true
        rbuv_swap_switch: true
        ax_swap_switch: true
    }

    # == Resizing settings == #
    resize_func {
        switch: true
        dynamic: true
        resize_output_w: 200
        resize_output_h: 200
    }

    # == Color space conversion settings == #
    csc_func {
        switch: true
        dynamic: true
        matrix_r0c0: 256
        matrix_r0c1: 0
        matrix_r0c2: 259
        matrix_r1c0: 256
        matrix_r1c1: -88
        matrix_r1c2: -183
        matrix_r2c0: 256
        matrix_r2c1: 454
        matrix_r2c2: 0
        output_bias_0: 0
        output_bias_1: 0
        output_bias_2: 0
        input_bias_0: 16
        input_bias_1: 128
        input_bias_2: 128
    }

    # == Data type conversion settings == #
    dtc_func {
        switch: true
        dynamic: true
        mean_chn_0: 0
        mean_chn_1: 0
        mean_chn_2: 0
        mean_chn_3: 0
        min_chn_0: 0
        min_chn_1: 0
        min_chn_2: 0
        min_chn_3: 0
        var_reci_chn_0: 1.0
        var_reci_chn_1: 1.0
        var_reci_chn_2: 1.0
        var_reci_chn_3: 1.0
    }

    # == Rotation settings == #
    rotation_func {
        switch: true
        dynamic: true
        rotation_angle: 0.0
    }

    # == Padding settings == #
    padding_func {
        switch: true
        dynamic: true
        left_padding_size: 12
        right_padding_size: 12
        top_padding_size: 12
        bottom_padding_size: 12
        padding_value_chn_0: 20.0
        padding_value_chn_1: 20.0
        padding_value_chn_2: 20.0
        padding_value_chn_3: 20.0
    }
}
```

#### AIPP Multi-Input Support

Separate AIPP settings for multiple inputs of a multi-input model or for different output branches of an input Data operator are supported.

AIPP multi-input support is controlled by two pairs of parameters: **input_name** and **related_input_rank** specify the input to be processed with AIPP, while **node_after_aipp** and **input_edge_idx** specify an output of the Data operator to be processed with AIPP.

Between **input_name** and **related_input_rank**, parameter **input_name** is preferred. Parameter **related_input_rank** applies to the scenario where the model input name is uncertain. If both parameters are configured, mutual-check is performed between them. If neither is configured, AIPP is performed on the first input of the model by default.

Between **node_after_aipp** and **input_edge_idx**, parameter **node_after_aipp** is preferred. Parameter **input_edge_idx** applies to the scenario where the downstream operators of the Data operator have duplicated or uncertain names. If both parameters are configured, mutual-check is performed between them. If neither is configured, the same AIPP is performed on all output branches of the Data operator.

#### Dynamic AIPP and Static AIPP

If **dynamic** is set to **true** for any AIPP subfunction, or no subfunction is enabled, the generated DaVinci model will be a dynamic AIPP model. In this case, you need to pass AIPP configuration parameters during model inference. Otherwise, if **dynamic** is set to **false** for all AIPP subfunctions, and at least one subfunction is enabled, the generated DaVinci model will be a static AIPP model. In this case, use the AIPP configuration parameters defined in the configuration file for model inference.

In dynamic AIPP mode, the input image length, width, and image type can be uncertain. That is, the **src_image_size_w**, **src_image_size_h**, and **input_format** parameters can be left empty. In this case, you need to set **max_src_image_size** to specify the maximum image size for dynamic AIPP.

#### Image Cropping

The image cropping function allows you to crop an image of a certain size from a specified start point out of the original image.

If **dynamic** is left empty or is set to **false**, it indicates static configuration. If **dynamic** is set to **true**, it indicates dynamic configuration.

- In static configuration, the shape is output according to the values of **crop_size_w** and **crop_size_h**.
- In dynamic configuration, **crop_size_w** and **crop_size_h** are preset to the maximum shape values. In actual running, the values will not exceed the preset maximum values.

#### Static Configuration

```
crop_func {
    switch: true
    load_start_pos_w: 50
    load_start_pos_h: 50
    crop_size_w: 150
    crop_size_h: 150
}
```

#### Dynamic Configuration

```
crop_func {
    switch: true
    dynamic: true
    load_start_pos_w: 0
    load_start_pos_h: 0
    crop_size_w: 150
    crop_size_h: 150
}
```

#### Channel Swapping (axSwap/uvSwap/rbSwap)

Images can be swapped through channels axSwap, uvSwap, and rbSwap.

- axSwap: Only the ARGB8888, XRGB8888, and AYUV444 formats are supported.
- uvSwap: Only the YUV420SP, YUV422SP_U8, YUYV, and AYUV444 formats are supported.
- rbSwap: Only the ARGB8888, XRGB8888, and RGB888_U8 formats are supported.

If **dynamic** is left empty or is set to **false**, it indicates static configuration. If **dynamic** is set to **true**, it indicates dynamic configuration.

#### Static Configuration

```
swap_func {
    ax_swap_switch: true
    rbuv_swap_switch: false
}
```

#### Dynamic Configuration

The parameters are optional, and can be specified when the input tensor is created dynamically.

```
swap_func {
    dynamic: true
    ax_swap_switch: true
    rbuv_swap_switch: false
}
```

#### Color Space Conversion (CSC)

If **dynamic** is left empty or is set to **false**, it indicates static configuration. If **dynamic** is set to **true**, it indicates dynamic configuration.

Supported conversion:

- From YUV420SP, YUYV, YUV422SP, and AYUV444 to RGB888 and BGR888
- From XRGB8888, ARGB8888, and RGB888 to YVU444SP, YUV444SP, and YUV400

#### Static Configuration

The following is an example of configuring the CSC matrix in static AIPP mode.

```
csc_func {
    switch: true
    matrix_r0c0: 256
    matrix_r0c1: 454
    matrix_r0c2: 0
    matrix_r1c0: 256
    matrix_r1c1: -88
    matrix_r1c2: -183
    matrix_r2c0: 256
    matrix_r2c1: 0
    matrix_r2c2: 359
    output_bias_0: 0
    output_bias_1: 0
    output_bias_2: 0
    input_bias_0: 0
    input_bias_1: 128
    input_bias_2: 128
}
```

#### Dynamic Configuration

In dynamic scenarios where **inputFormat** is variable, set the output color space (**output_format**) to a fixed value. Otherwise, an error will be reported.

```
csc_func {
    switch: true
    dynamic: true
    output_format: RGB888_U8
    color_space: JPEG
}
```

#### Image Resizing

The image resizing function supports image zoom-in and zoom-out in bilinear interpolation mode. The minimum size of the output image is 16 x 16, and the maximum size of the output image is 448 x 4096.

If **dynamic** is left empty or is set to **false**, it indicates static configuration. If **dynamic** is set to **true**, it indicates dynamic configuration.

#### Static Configuration

```
resize_func {
    switch: true
    resize_output_w: 182
    resize_output_h: 182
}
```

#### Dynamic Configuration

**resize_output_w** and **resize_output_h** are preset to the maximum values.

```
resize_func {
    switch: true
    dynamic: true
    resize_output_w: 250
    resize_output_h: 200
}
```

#### Data Type Conversion (DTC)

DTC is used to convert input images to the FP16 format using a conversion formula, and send the converted images to subsequent modules for further computation. During the conversion, mean subtraction, minimum value subtraction, and multiplying the variance are performed in sequence.

If **dynamic** is left empty or is set to **false**, it indicates static configuration. If **dynamic** is set to **true**, it indicates dynamic configuration.

#### Static Configuration

```
dtc_func {
    switch: true
    mean_chn_0: 4
    mean_chn_1: 4
    mean_chn_2: 4
    min_chn_0: 2.0
    min_chn_1: 2.0
    min_chn_2: 2.0
    var_reci_chn_0: 2.0
    var_reci_chn_1: 2.0
    var_reci_chn_2: 2.0
}
```

#### Dynamic Configuration

The parameters are optional, and can be specified when the input tensor is created dynamically.

```
dtc_func {
    switch: true
    dynamic: true
}
```

#### Image Rotation

Images can be rotated by 90°, 180°, or 270° to adapt to image data when the phone is rotated. Currently, the rotation function is supported only in the static single-operator scenario, and is not supported in dynamic or convolutional fusion scenarios. The static configuration is as follows:

```
rotate_para {
    switch: true
    rotation_angle: 0.0
}
```

#### Image Padding

This function allows you to apply certain size of padding to the left, right, top, or bottom sides of an image. You can apply up to four channels, and set different padding values for each channel. If a channel is not set, **0** will be applied by default. You can apply up to 32 columns or rows respectively to the left, right, top, and bottom sides of an image.

- When a crop or resize operator is used as the last AIPP operator, the output shape remains unchanged, that is, the output shape cannot be dynamically adjusted. When the operator is followed by a convolution operator, the output shape of the crop or resize operator will be the input shape of the convolution operator.
- When a crop or resize operator is followed by a padding operator:
  - If the padding operator is static, the crop or resize operator before the padding operator will also be static, and the output shape remains unchanged. The output shape of the crop or resize operator plus the padding value is the shape of the convolution operator.
  - If the padding operator is dynamic, the four padding values of the padding operator are set to 0. In this case, the output of the crop or resize operator before the padding operator is the shape of the subsequent convolution operator. You can adjust the parameter values, but make sure that the final output must be equal to the convolution operator's input.

If **dynamic** is left empty or is set to **false**, it indicates static configuration. If **dynamic** is set to **true**, it indicates dynamic configuration.

#### Static Configuration

```
padding_func {
    switch: true
    left_padding_size: 21
    right_padding_size: 21
    top_padding_size: 21
    bottom_padding_size: 21
    padding_value_chn_0: 20.0
    padding_value_chn_1: 20.0
    padding_value_chn_2: 20.0
    padding_value_chn_3: 20.0
}
```

#### Dynamic Configuration

The padding operator is dynamic. Therefore, the four padding values of the padding operator are set to **0** at first, and then specified when the input tensor is created dynamically.

```
padding_func {
    switch: true
    dynamic: true
    left_padding_size: 0
    right_padding_size: 0
    top_padding_size: 0
    bottom_padding_size: 0
}
```

#### Complete AIPP Configuration Example in Dynamic Mode

```
aipp_op {
    input_para {
        shape {
            src_image_size_w: 480
            src_image_size_h: 384
        }
    }
    crop_func {
        switch: true
        dynamic: true
        load_start_pos_w: 50
        load_start_pos_h: 50
        crop_size_w: 150
        crop_size_h: 150
    }
    resize_func {
        switch: true
        dynamic: true
        resize_output_w: 250
        resize_output_h: 200
    }
    padding_func {
        switch: true
        dynamic: true
        left_padding_size: 0
        right_padding_size: 0
        top_padding_size: 0
        bottom_padding_size: 0
    }
    swap_func {
        dynamic: true
        ax_swap_switch: true
    }
    csc_func {
        switch: true
        dynamic: true
        output_format: RGB888_U8
        color_space: JPEG
    }
    dtc_func {
        switch: true
        dynamic: true
    }
}
```

#### Complete AIPP Configuration Example in Static Mode

```
aipp_op {
    input_para {
        shape {
            src_image_size_w: 480
            src_image_size_h: 384
        }
        format: AYUV444_U8
    }
    crop_func {
        switch: true
        load_start_pos_w: 50
        load_start_pos_h: 50
        crop_size_w: 150
        crop_size_h: 150
    }
    resize_func {
        switch: true
        resize_output_w: 182
        resize_output_h: 182
    }
    padding_func {
        switch: true
        left_padding_size: 21
        right_padding_size: 21
        top_padding_size: 21
        bottom_padding_size: 21
    }
    swap_func {
        ax_swap_switch: true
    }
    csc_func {
        switch: true
        matrix_r0c0: 256
        matrix_r0c1: 454
        matrix_r0c2: 0
        matrix_r1c0: 256
        matrix_r1c1: -88
        matrix_r1c2: -183
        matrix_r2c0: 256
        matrix_r2c1: 0
        matrix_r2c2: 359
        output_bias_0: 0
        output_bias_1: 0
        output_bias_2: 0
        input_bias_0: 0
        input_bias_1: 128
        input_bias_2: 128
    }
    dtc_func {
        switch: true
        mean_chn_0: 4
        mean_chn_1: 4
        mean_chn_2: 4
        min_chn_0: 2.0
        min_chn_1: 2.0
        min_chn_2: 2.0
        var_reci_chn_0: 2.0
        var_reci_chn_1: 2.0
        var_reci_chn_2: 2.0
}
    rotate_func {
        switch: true
        rotate_angle: 180.0
    }
}
```

#### AIPP Configuration Example in Hybrid Mode

You cannot set the **rotate** parameter in hybrid mode, as the model is dynamic in this case and the **rotate** parameter is not supported in dynamic mode.

```
aipp_op {
    input_para {
        shape {
            src_image_size_w: 200
            src_image_size_h: 200
        }
        format: ARGB8888_U8
    }
    crop_func {
        switch: true
        dynamic: true
        crop_size_w: 100
        crop_size_h: 100
    }
    resize_func {
        switch: true
        resize_output_w: 200
        resize_output_h: 200
    }
    padding_func {
        switch: true
        right_padding_size: 24
        bottom_padding_size: 24
    }
    swap_func {
        rbuv_swap_switch: true
        ax_swap_switch: true
    }
    dtc_func {
        switch: true
        mean_chn_0: 4
        mean_chn_1: 4
        mean_chn_2: 4
        min_chn_0: 2.0
        min_chn_1: 2.0
        min_chn_2: 2.0
        var_reci_chn_0: 2.0
        var_reci_chn_1: 2.0
        var_reci_chn_2: 2.0
    }
}
```
