---
title: "NAS Training"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-network-structure-search-training
fileName: cannkit-network-structure-search-training
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Optimization > Lightweight Model > CNN Structure Quantization"
updated: "2026-12-02 11:46:47"
---
# NAS Training

To conduct NAS training, perform the following steps:

1. Prepare the environment ([Environment Setup](#environment-setup)).
2. Prepare the dataset ([Dataset Preparation](#preparing-the-dataset)).
3. Configure search parameters ([Configuring Search Parameters](#search-parameter-configuration)).
4. Configure developer APIs. For details about the API description, see [Custom TensorFlow API](#custom-tensorflow-api) and [Custom PyTorch API](#custom-pytorch-api).
5. NAS Training ([Search and Training](#search-and-training)).

#### Environment Setup

#### Linux Environment

1. Configure the dependencies for the NASEA strategy's running environment:
  ```
  tensorflow-gpu==2.8
  ruamel.yaml==0.17.28
  PyYAML==5.4.1
  Cython==0.29.35
  pymoo==0.3.2
  pathlib
  mpi4py==3.1.4
  scikit-learn
  opencv-python
  matplotlib
  numpy==1.23.5
  tqdm==4.43.0
  protobuf==3.20.3
  requests==2.31.0
  Pillow==7.1.2
  ```
  Use pip or Conda to install the preceding dependencies.
  If you only need to run the tool on a single server with a single graphics card, skip the following steps. To run the tool on a single server with multiple graphics cards, continue the following steps.
2. Install and configure [Horovod](https://github.com/horovod/horovod#instal) and Open MPI.
3. Install mpi4py.
  ```
  pip3 install mpi4py
  ```
4. Verify the installation.
  Download the [Demo](https://github.com/horovod/horovod/blob/master/examples/tensorflow/tensorflow_mnist.py) file from the [Horovod](https://github.com/horovod/horovod/blob/master/examples/tensorflow/tensorflow_mnist.py) official website to the current directory. Run the following command on a server using four accelerator cards:
  ```
  horovodrun -np 4 -H localhost:4 python3 tensorflow_mnist.py
  ```
  If the training can be performed properly, the Horovod environment is successfully deployed.

#### Preparing the Dataset

Prepare a dataset or proxy dataset as required.

1. Define the dataset function in **user_module.py** and use the function to receive the dataset path passed from **scen.yaml**.
  The function name is **build_dataset_search** in TensorFlow and **dataset_define** in PyTorch.
2. Parse the dataset to read images and tags. Determine the training or evaluation mode based on **is_training**.
  - In training mode, the train_dir directory set in scen.yaml is passed to dataset_dir.
  - In evaluation mode, the val_dir directory set in scen.yaml is passed to dataset_dir.
3. Parse the corresponding data and return the processed data. For details about the API description, see [Custom TensorFlow API](#custom-tensorflow-api) and [Custom PyTorch API](#custom-pytorch-api).

#### Search Parameter Configuration

Set proper search parameters to achieve optimal search results. Complete the configuration file (by referring to **tools_dopt/dopt_tf_py3/demo/nas_ea/ea_cls_imagenet/scen.yaml**). The following is an example:

```
## Network architecture search scenario
scenario:
  strategy:
    name:                NASEA
    framework:           TensorFlow
    batch_size:          128
    epochs:              60
    constraint:
      application_type:  "image_classification"
      constraint_type:   "size"
      constraint_value:  11000000
    supernet:
      input_shape:       (224, 224, 3)
      data_format:       "channels_last"
      filters:           [64, 64, 128, 128, 256, 256]
      strides:           [1, 1, 2, 1, 2, 1]
      feature_choose:    [4, 5]
    optimizer:
      weights_optimizer:
        type:            "Adam"
        betas:           [0.9, 0.999]
        learning_rate:   0.0001
        momentum:        0.9
    dataset:
      pre_train_dir:   "/tmp/tfrecords"
      train_dir:        "/tmp/ImageNet_tf/"
      val_dir:          "/tmp/ImageNet_tf/"
    searcher:
      generation_num:    100
      pop_size:          40
    resource:
      name:              Tensorflow_standalone
      gpu_id:            0,1,2,3,4,5,6,7
```

The following table describes the parameters.

| Parameter | Type | Value Range | Mandatory | Description |
| --- | --- | --- | --- | --- |
| **scenario.strategy** | N/A | N/A | N/A | N/A |
| name | string | NASEA | Yes | Strategy name. |
| framework | string | TensorFlow and PyTorch | Yes | Training framework. |
| batch_size | int | N/A | Yes | **batch_size** of the dataset. |
| epochs | int | N/A | Yes | Dataset epochs. |
| **scenario.strategy.supernet** | N/A | N/A | N/A | N/A |
| input_shape | tuple | N/A | No | Shape (C,H,W) or (H,W,C) of the model input, which is set to **(224, 224, 3)** by default. |
| data_format | string | channels_first/channels_last | No | Data format. The values of **input_shape** and **data_format** must match. Example: **channels_last**. In the PyTorch version, this parameter supports only the **channels_first** option. |
| filters | list | N/A | No | Cout of each layer of the search framework. It is a list corresponding to strides in format [cout, ..., cout]. Example: [64, 64, 128, 128, 256, 256] |
| strides | list | N/A | No | Stride used by each layer of the search framework. Example: [1, 1, 2, 1, 2, 1] |
| feature_choose | list | N/A | No | Layers to be merged, which are separated by commas (,). The value starts from **0**. For example, to merge the layer 4 and layer 6, input **[3, 5]**. Currently, this parameter applies only to the detection scenario of the TensorFlow version and the segmentation scenario of the PyTorch version. |
| **scenario.strategy.constraint** | N/A | N/A | N/A | N/A |
| application_type | string | image_classification/object_detection/ semantic_segmentation | Yes | App type: classification, detection, or segmentation. |
| constraint_type | string | size/flops/latency | Yes | Model constraint type. Currently, **latency** applies only to the classification scenario of the TensorFlow version. |
| constraint_value | int, float | N/A | Yes | Model constraint value, that is, the size of the entire network. |
| processor_version | string | npu_v1 | No | Currently, this parameter is supported only when the model constraint type is **latency**. |
| **scenario.strategy.optimizer** | N/A | N/A | N/A | N/A |
| **scenario.strategy.optimizer.weights_optimizer** | N/A | N/A | N/A | N/A |
| type | string | SGD/Momentum/Adam | No | Optimizer[1]. The value defaults to **Adam** for classification and detection, and defaults to **Momentum** for segmentation. In the PyTorch version, only the SGD and Adam optimizers are supported. Adam is by default used for classification and segmentation. |
| betas | list | (0, 1) | No | Attenuation factor, a parameter of optimizer Adam. The default value is **[0.9, 0.999]**. |
| learning_rate | float | (0, 1) | No | Learning rate. If multiple GPUs are used, the value will automatically increase by times based on the GPU count. The value defaults to **0.0001** for classification and detection, and defaults to **0.00001** for segmentation. |
| momentum | float | (0, 1) | No | Momentum, a parameter of optimizer Momentum. The value defaults to **0.9**. This parameter applies to the TensorFlow version only. |
| **scenario.strategy.dataset** | N/A | N/A | N/A | N/A |
| pre_train_dir | string | N/A | Yes | Path of the dataset for pre-training or path of CKPT generated by pre-training (see Note [2]). This parameter is **mandatory** for detection and segmentation and is not required for classification. |
| train_dir | string | N/A | Yes | Path of the training dataset. |
| val_dir | string | N/A | Yes | Path of the validation dataset |
| **scenario.strategy.searcher** | N/A | N/A | N/A | N/A |
| generation_num | int | N/A | No | Number of generations in the evolutionary algorithm. The value defaults to **100**. |
| pop_size | int | N/A | No | Number of populations in the evolutionary algorithm. The value defaults to **40**. |
| **scenario.resource** | N/A | N/A | N/A | N/A |
| name | string | Tensorflow_standalone/ pytorch_standalone | Yes | Resource name. |
| gpu_id | string | N/A | Yes | GPU ID. - If only one GPU ID (such as 0) is entered, training will be performed on a single server with a single graphics card. - If multiple GPU IDs (such as 0, 1, 2, and 3) are entered, training will be performed on a single server with multiple graphics cards. |

[1] Optimizers SGD, Momentum, and Adam are supported.

- Optimizer SGD supports the **learning_rate** parameter.
- Optimizer Momentum supports the **momentum** and **learning_rate** parameters. The PyTorch version does not support the optimizer.
- Optimizer Adam supports the **betas** and **learning_rate** parameters. **betas** is a list. Elements in this list are numbered from 0. For example, the element with index 0 is **beta1**, and the element with index 1 is **beta2**.

[2] If there is no CKPT file, the value indicates the path of the dataset for pre-training. If there is a CKPT file, the value indicates the path of the CKPT file.

#### Custom TensorFlow API

NAS performs training based on the TensorFlow framework. You need to configure the model training file based on the following API definitions.

Only **tf.keras** is supported.

#### UserModule Class

| **Class Description** | **Function Description** | **API Definition** |
| --- | --- | --- |
| class **UserModule**: Defines the developer-side APIs. | Constructor | def **init**(self, epoch, batch_size) |

This class defines the following functions in the search process:

- Dataset reading.
  | **Function Description** | **API Definition** | **Description** | **Return Value** |
  | --- | --- | --- | --- |
  | Dataset reading function. | In the classification scenario: def **build_dataset_search**(self, dataset_dir, is_training) In detection and segmentation scenarios: def **build_dataset_search**(self, dataset_dir, is_training, is_shuffle) | **dataset_dir**: Dataset path. If **is_training** is set to **True**, **train_dir** configured in **scen.yaml** is passed. Otherwise, **val_dir** configured in **scen.yaml** is passed. **is_training**: The value **True** indicates training, and the value **False** indicates inference. **is_shuffle**: Whether the dataset needs to be shuffled. Note: When bn is updated in the evaluation phase, the dataset does not need to be shuffled. | - Training process Classification and segmentation scenarios: **dataset**: TensorFlow dataset. **data_num**: Number of images in the dataset. Detection scenario: **train_generator**: training set generator. **train_dataset_size**: number of training sets. - Inference process Classification and segmentation scenarios: **dataset**: TensorFlow dataset. **data_num**: Number of images in the dataset. Detection scenario: **val_generator**: validation set generator. **val_dataset**: Dataset after JSON file parsing. **val_dataset_size**: Number of validation sets. |
- Learning rate update strategy
  | **Function Description** | **API Definition** | **Description** | **Return Value** |
  | --- | --- | --- | --- |
  | Learning rate update strategy function | def **lr_scheduler**(self, lr_init, global_step) | **lr_init**: Initial value of the learning rate. **global_step**: TensorFlow global step. | Updated learning rate. |
  You are advised to set the initial learning rate to a constant.
- Evaluation function
  | **Function Description** | **API Definition** | **Description** | **Return Value** |
  | --- | --- | --- | --- |
  | Evaluation function | def **metrics_op**(self, inputs, outputs) | - Classification and segmentation scenarios: **inputs**: ground truth label. **outputs**: forward inference result. - Detection scenarios: inputs: [valid_dir, model] **valid_dir**: path of the validation dataset. **model**: network model. **outputs**: [data_generator, proxy_val_image_ids, data_size] **data_generator**: dataset generator. **proxy_val_image_ids**: Image index of the proxy validation set, which is used to select a subset from the validation set to accelerate the evaluation process. **data_size**: dataset size. | Evaluation result. |
- Loss calculation function
  | **Function Description** | **API Definition** | **Description** | **Return Value** |
  | --- | --- | --- | --- |
  | Loss calculation function | def **loss_op**(self, labels, logits) | **labels**: ground truth label. **logits**: result of forward inference. | Loss value, which is a tensor. |

#### PreNet Class

The input layer of the model does not require searching. Therefore, it is defined through a fixed network architecture.

| **Class Description** | **Function Description** | **API Definition** | **Description** | **Return Value** |
| --- | --- | --- | --- | --- |
| Class **PreNet **- model input layer. | PreNet constructor. | def **init**(self) | N/A | N/A |
| - | Builds the model's input architecture. | def **call**(self, inputs, training=True) | **inputs**: Input data. **training**: The value **True** indicates training, and the value **False** indicates inference. | Input of the search framework, which is a tensor. |

#### PostNet Class

The output layer of the model does not require searching. Therefore, it is defined through a fixed network architecture.

| **Class Description** | **Function Description** | **API Definition** | **Description** | **Return Value** |
| --- | --- | --- | --- | --- |
| Class **PostNet**: model output layer. | PostNet constructor. | def **init**(self) | N/A | N/A |
| - | Builds the model's input architecture. | def **call**(self, inputs, training=True) | **inputs**: Output of the search framework. **training**: The value **True** indicates training, and the value **False** indicates inference. | Model output, which is a tensor. |

#### Custom PyTorch API

NAS performs training based on the PyTorch framework. You need to configure the model training file based on the following API definitions.

#### UserModule Class

**Table 1** UserModule class

| **Class Description** | **Function Description** | **API Definition** |
| --- | --- | --- |
| class **UserModule**: Defines the developer-side APIs. | Constructor | def **init**(self, epoch, batch_size) |

This class defines the following functions in the search process:

**Table 2** Dataset reading

| **Function Description** | **API Definition** | **Description** | **Return Value** |
| --- | --- | --- | --- |
| Dataset reading function. | def **dataset_define**(self, dataset_dir, is_training) | **dataset_dir**: Dataset directory. If **is_training** is **True**, pass **train_dir** configured in **scen.yaml**. Otherwise, pass **val_dir** configured in **scen.yaml**. **is_training**: The value **True** indicates training, and the value **False** indicates inference. | **torch.utils.data.Dataset** object instance of PyTorch. |

**Table 3** Learning rate update policies

| **Function Description** | **API Definition** | **Description** | **Return Value** |
| --- | --- | --- | --- |
| Learning rate update strategy function | def **scheduler_define**(self, optimizer, steps_per_epoch) | **optimizer**: Optimizer instance. **steps_per_epoch**: Number of steps per epoch during training. | **lr_scheduler** object instance of PyTorch. |

**Table 4** Evaluation functions

| **Function Description** | **API Definition** | **Description** | **Return Value** |
| --- | --- | --- | --- |
| Evaluation function | def **metrics_func**(self, eval_dataloader, eval_function) | - **eval_dataloader**: **Dataloader** object of PyTorch, which is used to load the validation dataset. - **eval_function**: Forward inference function. The corresponding inference result can be obtained by inputting the data loaded in **eval_dataloader** to this function. | Evaluation result. |

**Table 5** Loss calculation function

| **Function Description** | **API Definition** | **Description** | **Return Value** |
| --- | --- | --- | --- |
| Loss calculation function | def **loss_func**(self, labels, logits) | **labels**: Real label of data. **logits**: result of forward inference. | Loss value. |

#### PreNet Class

The input layer of the model does not require searching. Therefore, it is defined through a fixed network architecture.

| **Class Description** | **Function Description** | **API Definition** | **Description** | **Return Value** |
| --- | --- | --- | --- | --- |
| Class **PreNet **- model input layer. | PreNet constructor. | def **init**(self) | N/A | N/A |
| - | Builds the model's input architecture. | def **forward**(self, inputs) | **inputs**: Input data. | Input of the search framework, which is a tensor. |

#### PostNet Class

The output layer of the model does not require searching. Therefore, it is defined through a fixed network architecture.

| **Class Description** | **Function Description** | **API Definition** | **Description** | **Return Value** |
| --- | --- | --- | --- | --- |
| Class **PostNet**: model output layer. | PostNet constructor. | def **init**(self) | N/A | N/A |
| - | Builds the model's input architecture. | def** forward**(self, inputs) | **inputs**: Output of the search framework. If **feature_choose** is not configured in **scen.yaml**, **inputs** is a tensor. If **feature_choose** is configured in **scen.yaml**, **inputs** is a list, and the value of **inputs** is the output of the corresponding layer configured in **feature_choose** and the output of the last layer of the search framework. | Model output, which is a tensor. |

#### Search and Training

This tool is introduced in three aspects: training entry, maintenance and debugging mode, and search result display.

#### Training Entry

For TensorFlow, run **python3 tools_dopt/dopt_tf_py3/dopt_so.py -c scen.yaml** to enable search training. For PyTorch, run **python3 tools_dopt/dopt_pytorch_py3/dopt_so.py -c scen.yaml**. The corresponding demo directory is provided for each scenario. For details, see [TensorFlow NASEA NAS Demo](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-examples#tensorflow-nasea-nas-demo).

When you run the preceding command, the tool searches for the **user_module.py** file in the current directory.

#### Maintenance and Debugging Mode

During the search and training process, you can use [TensorBoard](https://www.tensorflow.org/tensorboard) to observe intermediate information. The generated information files are saved in the **log_** directory.

- Model precision loss curve (loss)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/EUjQmc95SsSri4enfSDGEA/en-us_image_0000002800110682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=F91E6AC014E709BE39B80240D8B56BB4F897ADC84971D3906818642F550877E9)
- Learning rate curve (lr)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/YmbpWW5nTMq6sV_UDtHL2A/en-us_image_0000002828550575.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7918BA8B07DC86562DB28B71CBD55553B7C9EBDECEC8394CA78E20B29009BDA)
- Pareto front image
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/mzf9NMOoQPC4DUUU4sDPeQ/en-us_image_0000002828670507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=3089C1F490A9A08131D34E5D6BC41211207B98DBF8DB12EB984CCD75747FE992)

In the Pareto diagram, the horizontal coordinate indicates the model size or computation workload (a constraint type), and the vertical coordinate indicates the precision after architecture search. The precision in the image is an estimated value in the search process. You are advised to train the search architecture for a higher precision.

Search architectures are different in terms of precision and parameter/computation workload/latency. You can select a proper model as needed.

#### Search Result Display

After the search is complete, the tool automatically saves the model architecture in the Pareto diagram to the **results** directory and generates multiple **model_arch_result_*$NUM*.py** files. The file index **$NUM** is consistent with that in the Pareto diagram. You can select a proper network architecture based on the **model_param_size** and **accuracy** parameters or the Pareto diagram in TensorBoard. The following figure shows the TensorFlow search results (for PyTorch, only the implementation framework is different):

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/eoo5k1O-Q0qd5HgHgtFLfw/en-us_image_0000002800270620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B9068256BA28AFE069A1101D34B6BFF9B3A58B8843F42A53481525ED85B57BD)

Copy the selected model architecture file to the upper-level directory of **results**, and run the following command to execute the file.

```
python3 model_arch_result_$NUM.py
```

After the execution, a .pb file and a TensorBoard log file of the model are generated in the current directory. You can view the graph of the model using TensorBoard as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/QUQz44ldQUKG_GZCr6gFqw/en-us_image_0000002800110684.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAAC3D45D3302E1262D3A6CCFED2D8FEF9BF849BC7E889B5623F2AABDFBBF06C)
