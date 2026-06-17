---
source_url: "https://developer.apple.com/videos/play/tech-talks/111432/"
video_id: "tech-talks-111432"
title: "Accelerate your machine learning workloads with the M5 and A19 GPUs"
year: 2026
fetched_at: "2026-06-17T14:34:51+00:00"
---

# Accelerate your machine learning workloads with the M5 and A19 GPUs

## Title

Accelerate your machine learning workloads with the M5 and A19 GPUs

## Description

Discover how to take advantage of the M5 and A19 GPUs to accelerate machine learning. Find out how to use the Neural Accelerators inside each GPU core to perform accelerated tensor and matrix operations for AI training and inference, and learn how to optimize performance using the Metal debugger and Metal system trace.

## Video Link

https://devstreaming-cdn.apple.com/videos/tech-talks/111432/5/630efa61-e3e0-4023-bfc4-02755ff7fc0c/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [Download the Metal Performance Primitives (MPP) Programming Guide](https://developer.apple.com/download/files/Metal-Performance-Primitives-Programming-Guide.pdf)
- [HD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111432/5/630efa61-e3e0-4023-bfc4-02755ff7fc0c/downloads/tech-talks-111432_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111432/5/630efa61-e3e0-4023-bfc4-02755ff7fc0c/downloads/tech-talks-111432_sd.mp4?dl=1)

## Related Video Links

- **Tech Talks**: [Boost your graphics performance with the M5 and A19 GPUs](https://developer.apple.com/videos/play/tech-talks/111431)
- **Tech Talks**: [Explore GPU advancements in M3 and A17 Pro](https://developer.apple.com/videos/play/tech-talks/111375)
- **WWDC25**: [Combine Metal 4 machine learning and graphics](https://developer.apple.com/videos/play/wwdc2025/262)

## Summary

Not available on page

## Transcript

[00:04] Hi, I’m Zak and I manage the GPU Driver Performance team at Apple.
[00:08] And today we're going to talk about the M5 and A19 family of GPUs
[00:12] and what they mean for AI and ML on Apple silicon.
[00:15] We've added some powerful new capabilities to the GPU specifically designed
[00:19] to accelerate machine learning workloads,
[00:21] and we'll be diving into what they are
[00:23] and how you can take advantage of them in your own applications.
[00:26] Now, AI and ML are not new to Apple platforms.
[00:30] They're already deeply integrated into the tools and experiences you use every day.
[00:35] MetalFX uses ML for temporal upscaling and denoising,
[00:39] letting games hit higher frame rates at larger resolutions.
[00:43] AirPods use it for spatial audio noise removal
[00:46] and real time translation in the fusion camera system
[00:49] on iPhone powers features like Deep Fusion cinematic video
[00:53] and portrait mode, all driven by ML.
[00:57] For developers, we have a rich set of frameworks to bring ML into your apps.
[01:02] There’s Core ML for on device inference.
[01:04] Create ML for building and training models.
[01:08] And intelligent coding features built right into Xcode.
[01:12] These are just a few examples.
[01:14] ML is foundational across Apple platforms.
[01:17] And with the M5 GPU we're taking a major step forward,
[01:20] accelerating the workloads you're already running
[01:23] and making it possible to run more powerful models than ever before.
[01:27] In this talk, we're going to cover four main areas.
[01:31] First, we'll look at the ML performance gains in the M5,
[01:34] GPU and what developers are already seeing in real world applications.
[01:39] Next, we'll introduce neural accelerators what they are, how they work,
[01:44] and why they matter for ML performance.
[01:47] Then we'll walk through the tensor APIs introduced in metal four,
[01:50] including recent updates that make it easier
[01:52] to get your ML workloads running efficiently on Apple silicon.
[01:57] And finally, we'll show you how to use the developer tools to profile
[02:00] and optimize your ML applications.
[02:04] So let's jump into ML on the M5 GPU.
[02:07] This is a significant step forward for machine learning on Apple silicon.
[02:11] The M5 introduces neural accelerators inside the GPU, along with faster math rates,
[02:16] more bandwidth, and larger caches,
[02:19] all of which combine to deliver a major performance boost to your ML workloads.
[02:24] And customers are seeing these performance gains
[02:26] on their existing applications today.
[02:28] For example, on the new iPad Pro with M5, AI image generation,
[02:33] apps like Draw Things can produce images up
[02:35] to four times faster over M4 using the latest diffusion models
[02:38] like Qwen-image and Flux.
[02:40] And on the new 14 inch MacBook Pro with M5,
[02:44] AI video enhancement and Topaz video is up to 7.7 times faster than on M1.
[02:49] And for large language models, the gains are even more dramatic.
[02:53] Time to first token is up to four times faster
[02:56] and token generation is up to 25% faster.
[02:59] We'll dive deeper into how the M5 GPU achieves this later.
[03:03] But the key point is that these speed ups come from the new hardware,
[03:06] not code changes. So to summarize,
[03:09] this is a major performance update for ML on Apple silicon
[03:13] with neural accelerators in every shader core.
[03:16] Your inference and training workloads run faster right out
[03:18] of the box using the same APIs and frameworks you use today.
[03:23] And as you move up the M5,
[03:24] family workloads that efficiently use neural accelerators will scale well
[03:28] with the increased core counts.
[03:30] We've also made substantial improvements to math rates and memory bandwidth,
[03:34] which combined with neural accelerators to deliver even greater speedups.
[03:38] And finally, we have new tooling support to help you profile your workloads,
[03:41] identify bottlenecks, and squeeze out maximum performance.
[03:45] While this talk focuses on ML,
[03:47] we're also releasing a companion talk on M5 for graphics and gaming,
[03:51] which covers the rendering features and capabilities of the new architecture
[03:54] in detail. Both talks build on foundational concepts from our M3 architecture,
[03:59] tech talk like dynamic caching and occupancy management.
[04:02] So I'd recommend checking those out as well.
[04:05] Before we dive into neural accelerators,
[04:07] let's take a quick look at what's new in the M5 GPU.
[04:10] Overall, this will help you see where the ML features fit in. At the top,
[04:15] all new neural accelerators for AI and ML.
[04:18] That's our main focus today.
[04:20] And we'll be spending most of our time here.
[04:22] But there's a lot more.
[04:24] There are major improvements for graphics and gaming,
[04:27] which are covered in detail in the companion talk.
[04:30] Second generation dynamic caching,
[04:32] which automatically improves performance by adjusting
[04:34] your occupancy based on cache usage.
[04:38] Universal image compression reduces memory bandwidth by compressing texture resources
[04:42] in more use case, improving power performance and thermals.
[04:47] Ray tracing gets faster, too,
[04:49] with third generation hardware acceleration for metal RT instanced workloads.
[04:54] And we have a new suite of developer tools tailored specifically to M5,
[04:57] which we'll see in action later.
[05:00] So that's the big picture.
[05:01] Let's look at the key rates that make this such a big leap for ML.
[05:05] Beyond the new features,
[05:07] M5 also delivers significant rate improvements that directly benefit ML workloads.
[05:12] Matrix multiplication operations, often called gems, are up to 4 to 8 times faster,
[05:17] depending on precision.
[05:19] We also have larger GPU caches and more memory bandwidth.
[05:23] Combined, these improvements make M5 our most powerful GPU ever for AI and ML.
[05:29] That was a quick overview of the new M5 GPU.
[05:33] Now let's dive deeper into neural accelerators.
[05:36] The key takeaway is simple neural accelerators dramatically speed
[05:40] up matrix multiplication.
[05:42] Combined with the rate and bandwidth improvements we've discussed,
[05:45] this is what makes ML workloads run so fast.
[05:48] On M5. Before we go further,
[05:51] let's briefly cover matrix multiplication and why it matters
[05:54] so much for ML matrix multiplication and really matrix multiply accumulate.
[06:00] It's a straightforward operation.
[06:02] Multiply two matrices A and B and add the result to a third matrix C. Simple concept,
[06:09] but matrix multiplication is the fundamental building block that modern AI
[06:13] and ML are built on. The large language models that power intelligent assistants.
[06:19] Vision models, which enable computational photography and diffusion models
[06:23] which generate AI images, are all powered by matrix multiplication.
[06:27] Under the hood,
[06:29] and in modern ML models, we're not just multiplying a few small matrices.
[06:34] A single LLM inference pass can involve hundreds of matrix multiplications,
[06:39] each with millions of elements.
[06:42] An important thing to note here is that the size
[06:44] and shape of these matrices significantly impacts their dynamic
[06:47] performance characteristics.
[06:49] Let's explain what we mean here.
[06:52] Depending on the size and shape of the matrices,
[06:55] the performance bottlenecks shift between different GPU resources.
[06:59] For large matrices where both inputs have lots of elements,
[07:03] we have high arithmetic intensity,
[07:05] meaning that the math we need to do greatly exceeds the amount of memory we need
[07:09] to load. We call this being compute bound,
[07:12] and the performance of this scales with math rates.
[07:14] GPU frequency and core count.
[07:17] On the other end, there are cases where one of the matrices may be skinny,
[07:21] sometimes just a single row where we have low arithmetic intensity,
[07:25] meaning we only do a little math before needing to load more data from memory
[07:28] for the next operation, which becomes our bottleneck.
[07:31] We call this being bandwidth bound,
[07:34] and the performance of this scales with how fast we can move data in
[07:37] and out of memory.
[07:39] Keeping these scenarios in mind is key to understanding how neural accelerators,
[07:42] along with the other rate bandwidth and cache improvements in the M5 GPU,
[07:47] work together to accelerate your ML workloads.
[07:50] Let’s see these concepts in action with a real example - LLM inference.
[07:55] We’re not going to cover modern LLM architectures in detail here,
[07:58] but introduce a few key concepts
[08:00] to help showcase where the M5 GPU architecture improves the performance
[08:03] of these types of workloads.
[08:06] LLM inference happens in two distinct phases.
[08:10] First is the prefill phase.
[08:13] This is where the model processes your entire input prompt using
[08:16] large matrix multiplication operations to compute the first output token.
[08:20] It's compute bound, meaning the GPU is doing heavy math.
[08:23] The prefill phase ends when we generate the first output token.
[08:29] The time from submitting your prompt to receiving the first token is called time
[08:33] to first token. You can intuitively think of this
[08:35] as how long it takes your AI assistant to come back to you with a response
[08:39] after you've asked a question or assigned it a task to do.
[08:43] The faster the time to first token, the more responsive the LLM feels.
[08:47] After Prefill, we enter the decode phase.
[08:51] This is where the stream of output tokens is generated one at a time,
[08:54] until the complete response is produced by the model.
[08:58] The performance characteristics of this phase are at the other end of the spectrum.
[09:02] Now, tokens are processed one at a time
[09:05] and represented by the tall skinny matrices introduced earlier.
[09:08] While the full weights still need to be loaded from memory
[09:10] to perform the multiplication in this phase,
[09:13] the time spent generating each token is dominated by reading data from memory
[09:17] to feed the compute units, and is thus memory bound.
[09:21] The decode speed is typically represented as a rate in tokens per second,
[09:25] and you can intuitively think about this as how fast it takes the model
[09:28] to complete a response.
[09:32] Combining these together on M5,
[09:34] the time to first token performance in the prefill phase is up to four times faster,
[09:39] thanks to the neural accelerators,
[09:41] and in the decode phase,
[09:43] the increased memory bandwidth
[09:44] and larger GPU caches in M5 speed up token generation by up to 25%,
[09:51] And we can see these gains on M5 in real LLMs such as Qwen3 and gpt-oss,
[09:56] where both time to first token
[09:58] and token generation performance are dramatically improved.
[10:01] These performance gains are not limited to LLMs,
[10:04] but really any workloads that make heavy use of matmul operations,
[10:07] such as convolutions and running diffusion models.
[10:11] And as we go up the M5 family tree,
[10:14] we see great scaling as the neural accelerator capacities and GPU bandwidth increase.
[10:19] Now that we understand why matrix multiplication matters,
[10:23] let's look at what neural accelerators actually are and why they're
[10:26] so efficient for compute heavy workloads.
[10:29] A few key points. Neural accelerators are dedicated hardware
[10:33] and M5 purpose built for matrix multiplication.
[10:37] They're built into each shader core right alongside the other GPU pipelines such
[10:41] as ALU, raytracing, and so on.
[10:44] This makes them inherently scalable
[10:46] and efficient for algorithms that mix matrix multiplication
[10:49] with traditional ALU operations.
[10:53] Here is a simplified diagram of the M5 GPU.
[10:56] It contains the shader cores arranged behind the last level cache,
[10:59] alongside the command stream processors that load vertex, fragment,
[11:03] and compute programs onto the cores.
[11:05] If we zoom in to a single shader core,
[11:08] we can see that it is composed of a few key units.
[11:11] First, the scheduler blocks which schedule and dispatch SIMD groups onto the core.
[11:17] Next, the ALU pipelines, which execute the math operations in your shaders.
[11:22] Memory pipelines for reading and writing to textures and buffers.
[11:26] And the dynamic cache memory, which keeps all shader storage on chip.
[11:30] The neural accelerators sit right here alongside the ALU pipelines.
[11:35] This physical locality enables fast,
[11:37] seamless interoperation with code running on other GPU pipelines.
[11:41] It also means neural accelerator capacity scales directly with core count.
[11:45] So workloads that use them efficiently will scale well as you move up the M5 family.
[11:51] Zooming back out to our M5 diagram.
[11:53] Note that each shader core has its own neural accelerator,
[11:57] and as we move up to the M5 max,
[11:59] the same pattern continues the neural accelerators
[12:02] and the performance boost that they provide scale directly
[12:05] with the shader core count.
[12:08] So to recap, neural accelerators are a new hardware block in M5
[12:13] which dramatically accelerates matrix multiplication.
[12:16] They're inherently scalable, accelerate operations at the heart of ML,
[12:21] and interoperate seamlessly with other GPU, CPU, and A&E work.
[12:27] So how do you actually use neural accelerators?
[12:30] The good news is, if you're already running on Apple silicon with Apple frameworks,
[12:34] it just works. The APIs you're using today are automatically accelerated on M5,
[12:39] and if you're new to the platform,
[12:41] you'll find a rich set of frameworks and APIs to help get you started.
[12:45] Here's how the stack looks At the top,
[12:48] you have domain specific frameworks like MetalFX that use ML internally.
[12:52] You get the benefit of neural accelerators automatically in the middle.
[12:57] We have host side frameworks like Metal Performance Shaders, MPSGraph and Core ML.
[13:02] These are great for deploying ML models with minimal code,
[13:06] and you can expect great performance out of the box for ML training and research.
[13:11] Open source tools like MLX, llama.cpp,
[13:15] and PyTorch already leverage neural accelerators under the hood,
[13:19] and at the bottom we have metal performance primitives and TensorOps.
[13:23] This is the lowest level
[13:24] and give you direct access to neural accelerators from your metal shaders.
[13:28] Most developers won't need to go this deep, but if you're building custom ML kernels,
[13:34] optimizing a specific operation,
[13:36] or doing research that requires fine grained control,
[13:39] this is what you should be using.
[13:41] And if you're already writing your own custom kernels
[13:43] in metal using SIMD Group matrix API,
[13:46] you should move your workloads over to adopt TensorOps instead.
[13:51] So when would you actually use tensor Ops instead of a higher level framework?
[13:56] First, when you're building custom ML kernels
[13:58] and need specific optimizations that the frameworks don't expose.
[14:03] Second, when you need to mix matrix operations with other shader code,
[14:07] TensorOps integrates directly into your metal kernels
[14:10] so you can combine Matmul with custom pre or post-processing in a single pass.
[14:16] And third, when you need fine grained control over how the work is tiled,
[14:20] how memory is managed, and how threads are scheduled.
[14:23] If any of these apply to you,
[14:25] TensorOps gives you direct access to neural accelerators with full control.
[14:31] So that's neural accelerators dedicated matrix multiplication hardware
[14:35] in every shader core designed to dramatically accelerate ML workloads.
[14:40] The frameworks you're already using leverage them automatically.
[14:43] But if you need to go deeper,
[14:45] building custom kernels or optimizing specific operations.
[14:48] That's where TensorOps comes in. We'll cover TensorOps in three parts.
[14:53] First, a quick overview of the API and recent updates.
[14:57] Then we'll build up a tiled matrix multiplication kernel step by step.
[15:02] You'll see exactly how to structure TensorOps code.
[15:05] And finally we'll cover optimization techniques to get the most out
[15:08] of neural accelerators.
[15:11] Let's start with the overview.
[15:13] TensorOps are matrix multiplication
[15:15] and convolution primitives purpose built to leverage neural accelerators
[15:19] on M5. The API is portable.
[15:23] The same code runs across Apple's entire GPU family from M1 to M5.
[15:28] On older GPUs without neural accelerators,
[15:30] TensorOps falls back to optimized shader implementations.
[15:34] And because TensorOps lives inside your metal shaders,
[15:37] you can seamlessly mix it with other metal shader code.
[15:40] Custom activations, data transformations, or whatever else you need.
[15:45] We introduced TensorOps at Dock 25 in the combined metal
[15:49] for machine learning and graphics session.
[15:51] If you haven't seen it, I'd recommend checking it out.
[15:54] It covers the fundamentals we'll be building on here.
[15:58] Since we introduced TensorOps,
[15:59] we've continued expanding the API in iOS and Mac OS 26. In 26.1,
[16:05] we added bfloat tensor support,
[16:07] critical for modern ML models that use Bfloat16 in 26.3. We added support
[16:14] for cooperative tensors as inputs to matmul.
[16:16] This lets you build custom dequantization routines inside your kernel,
[16:20] essential for running quantized models efficiently.
[16:24] And in 26.4, we added four bit and eight bit integer tensors,
[16:28] so quantized map models can fully leverage neural accelerators.
[16:33] So let's put this into practice.
[16:35] We'll build up a tiled matrix multiplication kernel step by step using TensorOps.
[16:40] When performing large matrix multiplications.
[16:43] Calling a single tensor op on the full matrices would not be efficient.
[16:47] The key to getting great performance is tiling.
[16:50] We slice the input matrices into smaller tiles
[16:52] and then perform tile wise matrix multiplications using TensorOps.
[16:56] This approach allows the neural accelerators to work on data that fits well
[17:00] in the cache, maximizing throughput and data reuse.
[17:04] Let's look at some code.
[17:05] If you're using metal four,
[17:07] you can declare your tensors on the host side using metal tensor
[17:10] and simply pass them directly into your metal kernel.
[17:13] Here we're creating three tensors with fp16 precision.
[17:17] The dynamic extent or d extents value
[17:20] of two indicates that these tensors have a 2D coordinate layout,
[17:24] which is exactly what you'd expect for standard matrix operations.
[17:28] There is also support for creating a tensor directly from a pointer
[17:31] inside your compute kernel.
[17:32] Using tensor inline to create a tensor.
[17:35] This way, you specify the data,
[17:37] type the coordinate extents and mark it as tensor inline.
[17:42] You then pass in the buffer, holding your data along with the extents and strides.
[17:47] This is particularly useful
[17:48] when you need to work with data that's already in a buffer format,
[17:52] or when you want more dynamic control over your tensor creation.
[17:56] For now, let's stick with the host bound tensor approach to keep things clear.
[18:01] To extract the slice of data that each threadgroup will work on, we need two things.
[18:05] The tile size we've chosen and the threadgroup IDs.
[18:09] Remember, we've partitioned our matrix multiplication across a 2D grid
[18:12] of thread groups, so each one is responsible
[18:15] for computing a specific tile of the output.
[18:18] We use the slice function on our input tensors
[18:20] to extract exactly the portion each thread group needs.
[18:24] As you can see here, we slice matrix A,
[18:27] matrix B and matrix C to get the relevant tiles based
[18:30] on our thread group's position in the grid.
[18:34] Now that we have our slices,
[18:35] let's set up the actual Matmul operation that each thread group will execute.
[18:40] First, we create a descriptor that defines the shape of our tile computation.
[18:44] Notice here that we're using a dynamic shape for the k dimension.
[18:48] This tells TensorOps to loop over the full extent of the tensor for you,
[18:51] rather than a static k dimension.
[18:53] We can also configure whether we want to transpose the left or right input matrix.
[18:58] This is useful for many ML algorithms that require transposed weight matrices.
[19:03] Next, we specify how many SIMD groups will participate
[19:06] in this operation using execution SIMD group.
[19:09] In this example, we're using four SIMD groups working together.
[19:14] And finally we simply call the run function on our extracted tensor slices.
[19:18] That's really all there is to the basic setup.
[19:21] But of course, in real world ML applications,
[19:24] you often want to do something more sophisticated with your results.
[19:27] Let's look at that next.
[19:29] A very common pattern in AI
[19:31] and ML is to apply an activation function to the output of a matrix multiplication.
[19:36] These activation functions are crucial building blocks in neural networks
[19:40] With the basic approach we just covered,
[19:43] you would need to write the output tensor to device memory
[19:45] after the Matmul completes.
[19:47] Then read it back in to apply the activation function and finally write it out again.
[19:51] This double trip to memory is costly and can significantly impact your performance.
[19:57] This is exactly the problem.
[19:58] Cooperative tensors solve with cooperative tensors.
[20:01] The output of your matrix multiplication stays in fast
[20:04] on chip memory distributed across the threads
[20:07] which are participating in your operation.
[20:09] You can then modify these elements in place,
[20:12] applying your activation or any other operation while they're still in thread memory.
[20:17] Only after you've finished your modifications do you write the final result
[20:20] to device memory. This eliminates the inefficient round trip entirely
[20:25] and can make a substantial difference to your kernel's performance.
[20:29] So what exactly is a cooperative tensor?
[20:31] It behaves just like a regular tensor, but with one key difference.
[20:34] The data is distributed across multiple threads in the threadgroup.
[20:38] Each thread owns a subset of the tensor elements.
[20:42] This minimizes how much thread memory each individual thread uses,
[20:46] while still allowing every thread to manipulate its portion of the data in place.
[20:50] This essentially keeps data local
[20:51] while spreading the storage burden across your thread group.
[20:55] Looking at this diagram, you can see how the elements are laid out.
[20:58] Thread zero holds the first two elements shown
[21:00] in blue thread one holds the next two elements in green, and so on.
[21:05] The data is interleaved across threads in a way that maximizes parallelism
[21:09] while keeping memory usage efficient.
[21:11] Let's see how we can use cooperative tensors
[21:13] to build a kernel that applies an activation function to our matmul output.
[21:18] First, we need to create the destination cooperative tensor for our operation.
[21:23] In the template arguments, you provide the types corresponding to your input tensors.
[21:27] The Decltype keyword helps you infer these automatically.
[21:31] The last argument specifies the data type for your destination tensor.
[21:34] Here we're creating a half precision tensor.
[21:37] Next we run the matrix multiplication just as before,
[21:41] but instead of passing the regular tensor tk, we pass in our cooperative tensor t.
[21:47] The matmul result now lives
[21:49] in thread memory distributed across the threads participating in this operation.
[21:54] From here, we iterate over all the elements in the cooperative tensor we use.
[21:58] Get capacity to find out how many elements this thread owns,
[22:02] then extract each element and apply our activation function,
[22:05] in this case a rectified linear unit or ReLU operation directly.
[22:11] Once we've modified all our elements,
[22:13] we write the results back to device memory by calling the store function on co op t
[22:17] with our output slice as the parameter.
[22:20] Notice how we've gone from device memory to thread memory,
[22:23] applied our activation and written back all in a single efficient pass.
[22:28] These are the fundamentals of using TensorOps
[22:30] to implement tiled matrix multiplication with custom operations.
[22:34] But if you really want to squeeze every last bit of performance out
[22:37] of the neural accelerators.
[22:38] There are some important optimizations to consider.
[22:41] Let's walk through the main ones.
[22:43] The first optimization involves tile sizes.
[22:46] A fixed tile size won't be optimal for all input shapes.
[22:50] The performance characteristics shift depending on your matrix dimensions.
[22:54] Increasing the tile size in the M
[22:56] and N directions allow better data reuse among SIMD groups within the Threadgroup.
[23:01] This means less redundant loading from memory.
[23:04] On the other hand, increasing the SIMD group tile size can reduce
[23:08] traffic between cache levels, but be careful if you go too large,
[23:12] you may start spilling registers, which hurts performance.
[23:16] Templating your kernel so you can easily adjust tile sizes
[23:18] for different workloads is a good idea.
[23:21] Refer to the Programing Guide for detailed examples of how
[23:24] to find the optimal tile sizes for your specific use case.
[23:29] The second optimization is about keeping your SIMD groups in sync
[23:33] when processing the k dimension,
[23:35] TensorOps will tile and loop over it for you automatically,
[23:39] but there's a subtlety here that's worth understanding.
[23:41] As execution proceeds, SIMD groups within a thread group can start to diverge
[23:46] in their progress through those K tiles.
[23:49] If we look at the matrix data actively being used by SIMD groups in a thread group,
[23:53] each SIMD group represented by a dark square.
[23:55] In this diagram, we see that they start out synchronized,
[23:59] but over time they drift apart.
[24:01] When SIMD groups drift apart, you end up with larger,
[24:04] more scattered cache usage patterns.
[24:06] This hurts your cache hit rates and overall performance.
[24:11] The fix is to manually synchronize your SIMD groups using thread group barrier.
[24:15] To do this, you will want to tile the k dimension explicitly in your code
[24:19] so that you can insert barriers every few iterations.
[24:22] This keeps your SIMD groups moving together through the k dimension,
[24:25] maintaining good cache locality.
[24:28] Refer to the programing guide for examples of how
[24:30] to tune the barrier frequency for your workloads.
[24:34] The final optimization I want
[24:35] to highlight is about how your thread groups traverse memory.
[24:39] The default approach is a linear raster order traversal thread
[24:43] groups march through row by row.
[24:45] Simple and intuitive. But from the perspective of your last level cache,
[24:49] this doesn't give you great data reuse in the Y dimension.
[24:53] A better approach is to use a space filling curve like Morton Order or Hilbert order.
[24:58] These traversal patterns keep thread groups that are close in time also close
[25:01] in space, which significantly improves cache locality
[25:05] and hit rates in the last level cache.
[25:07] In. The performance difference can be substantial, especially for large matrices.
[25:12] Again, refer to the programing guide for examples of how
[25:15] to implement these traversal optimizations in your kernels.
[25:19] So we've covered TensorOps and how to build efficient matrix multiplication kernels.
[25:24] Now let's talk about optimization,
[25:26] specifically how to use the developer tools to profile your workloads
[25:30] and make sure you're getting the most out of neural accelerators.
[25:34] We're going to profile a real workload and see exactly what's happening on the GPU.
[25:39] I have a simple app that performs a 4K by 4K matrix multiplication,
[25:43] which is a large compute bound workload three different ways.
[25:47] First, using SIMD group matrix, which is how you might do it today.
[25:50] This will serve as our baseline.
[25:53] Then we'll look at an implementation using TensorOps in order to run
[25:57] on the neural accelerators.
[25:59] And finally we'll add in Morton ordered Threadgroup dispatch the optimization
[26:04] technique we just discussed.
[26:06] We'll use two tools. First metal system trace,
[26:09] which is our live timeline viewer that shows you exactly what's happening
[26:12] on the GPU in real time.
[26:15] Then we'll dive into the Xcode Metal debugger to profile the workload
[26:19] for deeper analysis. We'll look at the overall latencies of the different variants,
[26:23] as well as performance counter metrics
[26:25] to help us understand how well the workloads are utilizing the hardware.
[26:30] Let's take a look at the demo.
[26:32] Here's the Xcode project containing our three 4K by 4K gem variants.
[26:37] When run, the app will execute each variant sequentially.
[26:41] Here we see our metal shaders, which implement our variants V1,
[26:45] which is the classic SIMD Group matrix Implementation V2,
[26:49] which moves to TensorOps in order to use neural accelerators,
[26:52] and v3 which optimizes v2 with a Morton ordered Threadgroup dispatch.
[26:57] Let's first build the project with command B,
[27:01] then we launch instruments with command I. When instruments comes up.
[27:07] We'll choose the metal system trace template from the list,
[27:10] and then we can optionally select any parameters that we'd like to.
[27:13] For the capture. For this example, I'll select the performance limiters counter set.
[27:18] This gives us GPU performance counter data to understand what the workload is doing
[27:22] and how well it's utilizing the hardware.
[27:26] Next, we hit record, which will launch the program
[27:29] and capture a trace of the execution.
[27:31] I have an example trace already captured here, which we'll look at now.
[27:37] Here's what a metal system trace timeline looks like.
[27:40] It captures everything happening on the system, including CPU, GPU, memory,
[27:44] and display, and shows what is happening and when.
[27:48] This is where you start
[27:49] when you want to quickly understand the execution dynamics of your workload.
[27:53] Each track in the main window represents a different set of events in the system,
[27:57] with time increasing in the X dimension for our workload.
[28:01] We will focus on the M5 metal device events, which I'll expand now.
[28:07] Inside the M5 Metal Events track.
[28:09] There are many different useful metrics to help us understand the workload.
[28:13] There are memory tracks which tell us the wired footprint and allocation
[28:16] and deallocation activities.
[28:18] There are CPU side driver processing,
[28:21] which shows us where the metal driver stack is processing
[28:23] and submitting work to the GPU itself.
[28:26] And below this we have our vertex fragment and compute tracks,
[28:29] which show us exactly when command
[28:31] buffers are actually being executed on the hardware.
[28:34] Using this flow, you can track work from your API calls down to the GPU hardware.
[28:40] In this example, we have run our application
[28:42] and captured it on the Mac that we're using for development.
[28:45] Notice that we have vertex, fragment and compute work all happening at the same time.
[28:50] This is what is really happening on your system when you run workloads.
[28:53] UI is still updating. Other apps which may be using the GPU are still running,
[28:58] and this is all captured in the trace.
[29:01] Despite this, we can still clearly see that we have our three
[29:04] GPU compute command buffers from our example app running
[29:06] on the hardware right here in green.
[29:09] We have gem v1, which takes over two seconds to execute, followed by v2,
[29:14] which takes over just a half second to run.
[29:16] Followed by v3, which takes around a third of a second to complete.
[29:20] This matches what we expect given that v1 is not using TensorOps,
[29:25] v2 is and v3 is using the Morton Walk order optimization
[29:28] techniques we discussed earlier.
[29:31] Let's pin this track so we can look at it in line with performance counters.
[29:36] You can see that there are many counters captured in line
[29:38] to help us understand our GPU activity.
[29:41] And you can search for specific counters using the track filter.
[29:45] I'll use this to find and pin the neural accelerator utilization counter.
[29:53] Notice that during v1, our neural accelerator utilization is 0%.
[29:58] All of this compute work is happening on the ALU,
[30:01] which means the dedicated matrix hardware is sitting completely idle as we move
[30:05] to V2, which uses TensorOps.
[30:08] We're doing the same math,
[30:09] but now we are well above 50% utilization and also over four times faster than V1.
[30:15] But the utilization percentage tells us that the neural accelerators
[30:18] could be doing more. They're waiting for data.
[30:22] And here's v3 which uses Morton ordered Threadgroup dispatch.
[30:26] Same TensorOps but with a different traversal order utilization jumps to close
[30:31] to 100% and the workload gets substantially faster.
[30:36] So Metal System Trace gives you that quick system level view.
[30:40] You can see your workload in the context of everything else running on the system.
[30:44] It's great for rapid iteration and understanding the big picture.
[30:47] But sometimes you need to go deeper.
[30:49] You want to isolate just your GPU work.
[30:52] Minimize external influences and get more detailed metrics.
[30:56] That's when you use the Xcode metal debugger.
[31:01] With the metal debugger.
[31:02] You capture a GPU trace of your workload and then replay it through Xcode.
[31:06] This isolates just your GPU work and removes outside system activity.
[31:11] I've captured a GPU trace of a single K loop iteration for each variant.
[31:15] This keeps the capture small
[31:17] while preserving the performance characteristics we care about.
[31:20] Here are the same three variants, but now in isolation.
[31:25] The metal debugger gives you a much more detailed breakdown
[31:27] of what's happening inside each compute pass.
[31:31] We can again see that each variant is getting faster,
[31:34] and also that V2 and v3 are using neural accelerators
[31:37] and also seeing much higher cache bandwidth.
[31:41] Additionally, the cost graph view lets us see where you're spending time
[31:45] in your shaders directly in line with your metal source.
[31:49] You can pull up the runtime statistics to get a breakdown of the register, usage,
[31:53] divergence, and types of instructions executed.
[31:57] Note that in this v1 example, which uses SIMD group matrix,
[32:01] the majority of our instruction types are math.
[32:04] In this v3 example, almost all
[32:06] of the instructions are being executed by neural accelerators.
[32:10] This is where you go when you need
[32:12] to really understand exactly what your code is doing
[32:15] and how it is executing on the hardware.
[32:17] I won't go deep into the metal debugger today, but I encourage you to explore it,
[32:21] especially the per shader performance counters in the cough graph.
[32:24] Views between metal system trace for the big picture
[32:28] and the metal debugger for deep dives.
[32:29] You have everything you need to understand and optimize your GPU workloads.
[32:34] So that's the workflow.
[32:36] Start with metal System trace for the quick system level view.
[32:39] When you need deeper analysis,
[32:41] capture a GPU trace and use the Xcode Metal debugger
[32:44] and the results demonstrate the performance potential here across all three variants.
[32:48] It's the same 4K by 4K matrix multiplication running on the exact same hardware.
[32:53] The difference is almost seven times faster execution just by understanding how
[32:57] to use and feed neural accelerators efficiently.
[33:01] All right, let's recap what was covered about the M5
[33:04] and A19 GPUs for machine learning.
[33:07] First, the performance improvements in the M5 GPU family.
[33:11] You're getting up to four times faster.
[33:13] Time to first token for LLMs and 25% faster token generation performance gains.
[33:19] You’ll see without changing a single line of code.
[33:22] Then neural accelerators the new dedicated matrix multiplication
[33:26] hardware in each shader core.
[33:28] Understanding compute bound versus memory bound workloads
[33:30] and arithmetic intensity is key to getting the most out of this hardware.
[33:35] Next, the metal tensor APIs,
[33:37] which give you first class tensor support directly in your shaders.
[33:40] Cooperative tensors keep intermediate results in thread memory
[33:44] and tiled matrix multiplication with activation.
[33:46] Fusion lets you build highly efficient ML kernels.
[33:50] And finally, optimizing your workload profile first to identify bottlenecks
[33:55] and use metal system trace in the Xcode Metal debugger
[33:58] to understand how your workloads are utilizing the hardware.
[34:02] And be sure to check out the Metal Performance Primitives Programing Guide
[34:05] for more in-depth details on how to best use TensorOps,
[34:08] as well as the companion graphics talk for more details on the graphics
[34:11] and rendering capabilities of the GPU.
[34:14] Thanks for watching.

## Code

Not available on page
