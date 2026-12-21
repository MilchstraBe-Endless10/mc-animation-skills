# 在已有同版本本地素材上重建

查询和回放不用重建。重建需要本地媒体、相同版本的 2 Hz JPEG 代理图、Python 与 PyAV、NumPy、ONNX Runtime、tokenizers、OpenCV C++ 开发库。缓存单独保存，预留数 GB。仓库中没有原视频、图像、权重或用户目录。

在本技能根目录操作。MEDIA、FRAMES、CACHE、NEW 分别替换成媒体目录、已有采样目录、独立新缓存和全新结果目录。文件按 `BV…_p1.mp4` 与 `BV…_p1/frames_2fps/0000001.jpg` 配对。只适用于本版登记的源时轴，换剪辑版本先重做各份时间对照。新缓存需有 clip 子目录，内含同一套图像与文本编码器的 vision_model_quantized.onnx、text_model_quantized.onnx 和 tokenizer.json。使用 224 方形输入、512 维输出与对应词表，自备有权使用的权重。

```bash
python3 scripts/measure.py MEDIA CACHE --jobs 3
g++ -O3 -std=c++17 -I/usr/include/opencv5 scripts/flow.cpp -lopencv_video -lopencv_imgproc -lopencv_core -o CACHE/flow
python3 scripts/track.py CACHE
python3 scripts/prompts.py CACHE/clip
python3 scripts/embed.py CACHE FRAMES
python3 scripts/fill.py CACHE MEDIA 21
python3 scripts/build.py CACHE NEW
```

编译时按本机 OpenCV 头文件位置调整包含目录。数字 21 是预期就绪的媒体数，分批时用实际文件数。先检查生成的 index.csv、各表长度和 W19 人工样点时间是否仍在相应镜内。改变分段规则会使旧镜号失效，必须先重做样点关联。发布版本使用每片单独分片的 CSV，根目录运行 `python3 scripts/check_atlas.py` 检查已发布表。校验通过只代表结构、时间和调用关系达标。
