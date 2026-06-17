---
source_url: "https://developer.apple.com/videos/play/tech-talks/111431/"
video_id: "tech-talks-111431"
title: "Boost your graphics performance with the M5 and A19 GPUs"
year: 2026
fetched_at: "2026-06-17T14:34:52+00:00"
---

# Boost your graphics performance with the M5 and A19 GPUs

## Title

Boost your graphics performance with the M5 and A19 GPUs

## Description

Take a deep dive into the advanced graphics features of the M5 and A19 GPUs. Learn how to greatly accelerate graphics workloads for games and improve pro workflows for apps. Plus, find out how to get the best performance possible by using brand-new profiling tools to tune your apps for M5 GPUs.

## Video Link

https://devstreaming-cdn.apple.com/videos/tech-talks/111431/4/27118c43-4a0e-4a12-a7f0-f87e9eab405f/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111431/4/27118c43-4a0e-4a12-a7f0-f87e9eab405f/downloads/tech-talks-111431_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111431/4/27118c43-4a0e-4a12-a7f0-f87e9eab405f/downloads/tech-talks-111431_sd.mp4?dl=1)

## Related Video Links

- **Tech Talks**: [Accelerate your machine learning workloads with the M5 and A19 GPUs](https://developer.apple.com/videos/play/tech-talks/111432)
- **Tech Talks**: [Discover new Metal profiling tools for M3 and A17 Pro](https://developer.apple.com/videos/play/tech-talks/111374)
- **Tech Talks**: [Explore GPU advancements in M3 and A17 Pro](https://developer.apple.com/videos/play/tech-talks/111375)
- **WWDC25**: [Go further with Metal 4 games](https://developer.apple.com/videos/play/wwdc2025/211)

## Summary

Not available on page

## Transcript

[00:04] Hi, I’m Irfan from Apple’s Graphics, Games, and Machine Learning software group.
[00:09] This year, Apple's new product line has made a significant leap
[00:13] in graphics performance.
[00:15] At the heart of these products is the new Apple Family ten GPU architecture.
[00:20] In the A19, A19 Pro and M5 family of chips.
[00:24] Today, I'll show you how to leverage the new features.
[00:28] Whether you're shipping a Triple-A game, developing a professional app,
[00:31] or pushing the limits of real time rendering.
[00:34] I'll start with the architectural improvements
[00:36] in M5 GPUs that automatically improve the performance
[00:40] and power efficiency of your existing apps,
[00:42] giving players a better experience right out of the gate
[00:46] while setting you up for the next generation of apps.
[00:50] Next M5 GPUs are built for games and graphics.
[00:54] They bring the most complete GPU driven pipeline yet.
[00:57] Extended indirect command buffers give the GPU full control over
[01:01] the entire rendering process.
[01:03] The new graphic features unlock visuals
[01:05] and workflows that simply weren't possible before.
[01:09] And finally, getting the most out of M5 starts
[01:12] with understanding how your app is performing.
[01:15] In this section, I'll cover new profiling tools that give you deeper visibility
[01:19] into GPU occupancy, along with the best practices for maximum performance.
[01:24] Let's now look at each of these sections in more detail,
[01:28] starting with updated architecture in the M5 GPU family of chips,
[01:32] that makes it all possible.
[01:35] M5 GPUs are the result of years of innovation.
[01:39] M1 brought Apple's GPUs to the Mac for the first time,
[01:43] delivering unified memory architecture
[01:45] with a power efficiency that made A-series chips so successful on mobile.
[01:50] M2 scaled with 25% more shader cores, larger caches, and higher memory bandwidth,
[01:56] delivering the headroom for more demanding math and memory workloads.
[02:01] M3 introduce a new shader core with dynamic caching hardware,
[02:05] accelerated ray tracing, and mesh shading.
[02:08] It was a major leap in both performance and efficiency.
[02:12] M4 had faster cores, a 2X faster ray tracing engine, and a higher memory bandwidth,
[02:18] helping developers deliver high quality visuals in real time.
[02:23] M5 continues this momentum
[02:25] with some significant advancements across multiple categories.
[02:29] GPU neural accelerators bring AI and ML acceleration directly onto the GPU.
[02:36] If you're working with ML workloads,
[02:38] check out Accelerate Your Machine learning Workloads with M5
[02:41] and A19 GPUs for details.
[02:44] M5 also brings major graphics performance improvements across the board.
[02:49] Let’s take a look. M5 doubles FP16 and complex ALU execution speed.
[02:55] That means math heavy shaders run significantly faster.
[02:59] Geometry throughput is also doubled,
[03:02] which will provide immediate performance gains for scenes with complex geometry
[03:07] and with up to 30% more memory bandwidth,
[03:10] memory bound workloads will see an immediate performance boost
[03:14] without any changes to your code.
[03:17] M5 GPUs feature second generation dynamic caching,
[03:20] providing faster on chip register memory access.
[03:23] The occupancy management unit now monitors a broader set of signals
[03:27] to keep your shaders running efficiently.
[03:30] Compute shader texture writes are now compressed automatically.
[03:34] Your advanced post-processing effects get bandwidth savings
[03:38] without any changes to your code.
[03:41] Third generation hardware raytracing brings faster instance,
[03:44] transforms fully hardware, accelerated intersection function, buffer indexing,
[03:48] and reduce memory alignment requirements.
[03:51] I'll walk you through each of these, starting with second generation dynamic caching.
[03:56] Building on M3's dynamic caching for efficient memory allocation,
[04:01] M5 delivers lower register access latency and higher cache access energy efficiency.
[04:07] Alongside this, our redesigned Smarter Occupancy Management Unit
[04:12] maximizes shader core utilization while keeping data on chip.
[04:16] To understand these improvements, let me briefly recap how dynamic caching works.
[04:22] For more details, refer to the explore GPU advancements in M3 and A17 Pro.
[04:28] Without dynamic memory allocation,
[04:30] the maximum register usage in SIMD group dictates the occupancy.
[04:35] That is how many SIMD groups can run concurrently in the shader core.
[04:41] With dynamic caching on chip registers and other shader,
[04:44] private memories are allocated dynamically from L1 cache,
[04:48] backed by the entire memory hierarchy.
[04:51] This happens over the lifetime of the shader based on live register usage.
[04:57] As the register count goes down, resources are freed up for other work.
[05:02] This allows many more SIMD groups to run concurrently,
[05:06] thereby increasing occupancy and ultimately its performance.
[05:10] SIMD group may use a large amount of various on chip memories.
[05:14] With the increase in number of SIMD groups,
[05:16] there may come a point when your workload uses more memory than the available
[05:21] on chip storage. This causes spills to the next cache levels,
[05:25] increasing cache evictions and memory stalls.
[05:29] Occupancy management boosts performance by adjusting occupancy
[05:33] to keep shader resources on the on chip memory,
[05:36] thereby reducing memory stalls and increasing GPU utilization.
[05:40] The redesigned occupancy management unit in M5 incorporates a much broader set
[05:45] of real time metrics stalls, cache residency and evictions,
[05:50] allowing the hardware to maximize GPU utilization
[05:53] while minimizing resource conflicts more intelligently than ever.
[05:58] It throttles occupancy for these reasons.
[06:00] If your shares have too many live registers staying resident for too long,
[06:05] you will get cache thrashing at high SIMD Group counts.
[06:09] The GPU lowers occupancy to keep registers on chip. When your shaders.
[06:14] Private memory, whether Threadgroup style
[06:16] or stack, exceeds the available on chip storage,
[06:20] you get excessive eviction and data thrashing.
[06:23] The GPU lowers occupancy to reduce resource conflicts.
[06:28] When memory request starts backing up in the last level cache MMU or main memory,
[06:34] the GPU lowers occupancy to reduce the pressure.
[06:37] When you're sampling textures faster than the GPU can decompress them.
[06:41] A common case with scattered access pattern GPU lowers occupancy
[06:46] to keep the stalls under control.
[06:49] The new GPU profiling tools give you deeper insight
[06:52] into what's influencing occupancy that will be covered in detail
[06:57] in the tune your app section later.
[06:59] So that's dynamic caching, working smartly behind the scenes.
[07:03] Let me show you another feature that saves you memory bandwidth without any changes
[07:08] in your app. With universal texture compression on M5,
[07:12] you get automatic bandwidth savings on texture reads
[07:15] and writes in render and blit encoders.
[07:19] And for the first time,
[07:20] it works for compute so that you can have both the flexibility of compute
[07:24] and the power and performance benefits of texture compression.
[07:28] This builds on Apple silicon's existing texture compression.
[07:32] Here's how it worked before M5. For years,
[07:36] Apple GPUs have supported lossless block based texture compression.
[07:41] Completely transparent to your app.
[07:43] Compression is enabled for render targets.
[07:45] Texture sampling and blit operations reducing memory bandwidth during rendering.
[07:51] However, compression was disabled for textures with MTLTextureUsageShaderWrite.
[07:57] The hardware could not compress single pixel writes.
[08:00] This meant compute shares were limited to uncompressed textures,
[08:04] with modern engines relying heavily on compute for post-processing.
[08:09] This became a significant limitation.
[08:12] M5 changes that compression now works with MTLTextureUsageShaderWrite.
[08:18] New hardware tracks, pixel level reads, writes, and block writes across the GPU,
[08:23] ensuring memory coherence.
[08:26] Every read sees the correct data,
[08:28] even when multiple shader invocations write to the same texture.
[08:32] Modern engines using compute
[08:35] for advanced post-processing now get automatic bandwidth savings.
[08:39] And the best part is no code changes are required.
[08:43] Now let's talk about ray tracing where M5 delivers significant improvements.
[08:49] M5 represents the third generation of hardware ray tracing,
[08:53] bringing meaningful improvements across performance,
[08:56] power efficiency and developer flexibility.
[09:00] The key advancements made for ray tracing include faster hardware,
[09:04] accelerated instance transforms that delivers faster ray tracing
[09:08] while reducing power consumption.
[09:10] Fully hardware accelerated intersection function, buffer indexing,
[09:14] and reduced memory alignment requirements for acceleration structures.
[09:19] Here's a closer look at each of these.
[09:22] Instance Geometry is fundamental to modern 3D scenes.
[09:26] Think of a forest with hundreds of trees
[09:29] or a city block with repeating architectural elements.
[09:33] In previous generations,
[09:34] processing these instances required substantial data movement
[09:38] between the ray tracing unit and the shader core,
[09:41] creating bottlenecks that affected both performance
[09:44] and power consumption with M5 instance transforms are accelerated
[09:50] with dedicated hardware that delivers faster ray tracing while reducing power
[09:54] and freeing up shader resources for your rendering work.
[09:58] To take full advantage of faster instance transforms,
[10:01] be intentional with your acceleration structure flags.
[10:04] For example, only specify extended limits for your acceleration structures
[10:09] when your content actually requires the increased capacity.
[10:13] Similarly, choosing the appropriate instance type static versus Motion based
[10:19] on your actual content behavior will help you get the best results.
[10:24] Intersection function buffers already provide a flexible indexing mechanism
[10:28] for custom intersection functions, and this aligns with direct and Vulkan,
[10:33] making cross-platform development easier.
[10:36] While IFBs are supported across all the hardware ray tracing GPUs.
[10:41] M5 takes this further by making the indexing scheme fully.
[10:45] Hardware accelerated in various games.
[10:48] GPU time spent in intersection function buffer indexing dropped up to 70% compared
[10:53] to emulation. It gives you the performance you need for complex procedural geometry
[10:59] and custom intersection tests in your scenes.
[11:02] Watch “Go further with Metal 4 games” for more details.
[11:06] Next is alignment requirements for acceleration structures.
[11:11] Memory alignment requirements for acceleration structures drops from 16kB
[11:15] to just one kilobyte. That eliminates hundreds of megabytes of padding overhead
[11:20] in scenes with many small objects.
[11:23] Previously, you'd often merge small structures by transforming geometry.
[11:28] That still works for static scenes, but for dynamic scenes, M5 offers a better path.
[11:34] One kilobyte alignment plus hardware.
[11:37] Accelerated instance transforms lets you keep objects separate
[11:40] without sacrificing performance.
[11:43] To recap, M5 delivers significant performance gains faster math,
[11:48] doubled geometry throughput, increased bandwidth, second generation dynamic caching,
[11:53] third generation ray tracing, and universal texture compression.
[11:57] Together, these enable more realistic visuals, faster rendering,
[12:01] and smoother gameplay in titles like cyberpunk 2077, all without changing your code.
[12:08] The hardware does more for you automatically so you can focus on your content.
[12:13] Now let's look at how to put that performance to work.
[12:17] Everything I've covered so far works automatically,
[12:20] but M5 also brings new features you can adopt.
[12:23] Let me show you how it's designed for games and graphics.
[12:28] GPU driven pipelines represent a fundamental shift
[12:31] in how you structure your rendering.
[12:33] That is, moving work from the CPU to the GPU for better scalability and performance.
[12:39] M5 enables new advanced rendering techniques that can greatly improve your pipelines.
[12:44] Efficiency and games are not the only workloads that benefit from M5,
[12:49] as M5 accelerates many Pro app workflows.
[12:53] If you want better scalability and performance,
[12:55] GPU driven pipelines are the way to go.
[12:58] Let me show you how. Let's start with a quick recap
[13:02] on how rendering traditionally worked in a traditional CPU driven pipeline,
[13:07] the CPU does most of the heavy lifting.
[13:10] It traverses the scene graph, performs visibility analysis binary sources,
[13:15] and encodes draw commands for each visible object.
[13:18] The GPU has to wait until the command buffer is submitted.
[13:22] And if the CPU needs that rendered data, you'll have to synchronize.
[13:27] This is why moving rendering decisions from the CPU to the GPU increases performance
[13:32] and efficiency. The first step in that direction is indirect command buffers.
[13:38] MetalFX indirect command buffers can be encoded from the GPU as well as CPU.
[13:43] This allows the GPU to handle visibility analysis
[13:46] and render encoding entirely in compute.
[13:50] This reduces CPU load, improving frame rate and responsiveness in CPU bound apps,
[13:56] and less synchronization allows more efficient GPU usage.
[14:00] Metal four makes this easy with GPU driven pipelines in metal four.
[14:05] You aren't giving up any flexibility using argument buffers.
[14:10] The GPU can access all your resources and use them directly
[14:14] while encoding indirect command buffers.
[14:17] Using argument buffers, GPU kernels can encode textures, material, data,
[14:21] acceleration structures, and even set pipeline states per draw.
[14:26] Metal four makes this extremely easy to use in your shaders,
[14:30] and now M5 completes that story.
[14:33] You can now set device states depth and stencil depth, bias clip and color modes,
[14:39] winding and fill mode all through the ICB encoding API.
[14:43] In MSL. Setting these states on the GPU is a natural extension
[14:48] of your existing encoding code.
[14:50] Here we see some MSL that shows a very simple argument buffer
[14:54] definition containing textures, buffers, and even pipeline states,
[14:59] all written as simple c-style structures.
[15:02] And below it is a very short encoding function that shows how easy it is
[15:08] to encode a draw command.
[15:11] It uses the new color mode state to allow for double sided materials to be encoded.
[15:16] Let's see how these new ICB encoded states can be used
[15:19] to optimize a shadow rendering path using metal icbs and argument buffers,
[15:24] as shadow paths can be completely GPU driven.
[15:28] The CPU just encodes a single kernel dispatch and an ICB execution.
[15:33] Because we can encode render state changes.
[15:36] We can even mix and match different materials within a single
[15:39] ICD without device state support.
[15:42] You'd have to split the ICD
[15:44] and insert CPU state changes between executions using the new extended ICB API.
[15:50] Death bias and culling mode can be set per draw,
[15:53] allowing for high quality shadows without compromising on flexibility or efficiency.
[16:00] This is all possible with the new M5 GPUs.
[16:03] In summary, you dramatically reduce CPU overhead for large and dynamic scene graphs.
[16:09] The CPU isn't iterating over thousands of objects anymore,
[16:13] as the GPU handles that in parallel.
[16:15] Argument buffers enable full screen encoding in GPU space.
[16:20] With an extended ICB API, complex work can be encoded more efficiently than ever.
[16:26] You get increased frame overlap, improved performance, and greater efficiency.
[16:31] Let's move on to advanced graphics features.
[16:34] M5 enables new rendering techniques that can significantly improve
[16:38] your pipelines efficiency.
[16:40] Let's take a look. M5 enables efficient visibility buffer rendering
[16:45] for complex geometry. First pass is lightweight,
[16:49] just primitive IDs and barycentric coordinates.
[16:53] This reduces parameter buffer usage
[16:55] and saves bandwidth compared to a gbuffer approach.
[16:59] Second pass fetches vertex attributes and interpolates manually.
[17:03] M5 exposes non interpolated vertex values directly to fragment shaders.
[17:09] This lets you decouple visibility from shading
[17:11] and evaluate materials only where needed.
[17:15] M5 introduces depth bound testing for efficient fragment culling.
[17:20] You specify a min and max depth range.
[17:23] Any fragment outside that range is discarded before shading.
[17:28] This benefits many rendering techniques.
[17:30] With deferred lighting,
[17:32] you shared only pixel within a light's volume that billing
[17:37] and volumetric effects like fog.
[17:39] Also use depth bounds to limit work to relevant depth ranges.
[17:43] That's GPU driven pipelines and the new graphics features.
[17:48] But games aren't the only workloads that benefit from M5 Pro apps.
[17:52] See. Major improvements to Pro apps are about working with massive data
[17:58] while staying in the creative flow.
[18:00] M5 makes demanding tasks feel responsive.
[18:04] Neural accelerators run ML models in the same command buffer
[18:07] as your mental workloads, making ML feel responsive in your apps.
[18:12] Universal texture compression now works for compute,
[18:15] providing full bandwidth savings for your heaviest assets.
[18:19] Second generation dynamic caching optimizes occupancy on the fly for faster renders
[18:25] and better GPU utilization.
[18:28] Third generation ray tracing accelerates instance transforms thousands
[18:32] of animated instances update in real time without CPU bottlenecks.
[18:38] Beyond performance, M5 also improves rendering quality.
[18:42] M5 enables eight x Multi-sampling for even smoother edge anti-aliasing.
[18:48] By leveraging Apple GPUs,
[18:50] Tbdr architecture and memoryless textures at MSaa is resolved entirely on chip.
[18:58] Combined with universal texture compression,
[19:00] you get the spatial accuracy of eight samples per pixel with the bandwidth profile
[19:05] of a single sample renderer.
[19:08] Massive savings that would be prohibitively expensive on other platforms.
[19:14] M5 increases maximum texture dimensions to 32 K,
[19:18] supporting gigapixel textures and render targets.
[19:21] Modern productions are already pushing past 16K – LED volumes,
[19:26] projection domes, 17K cinema cameras are here today.
[19:31] It helps future proof content for tomorrow's displays and with sparse textures
[19:35] and universal texture compression,
[19:37] M5 handles these massive assets efficiently without blowing
[19:41] through your memory budget.
[19:44] To recap, M5 moves the heavy lifting from the CPU
[19:48] to GPU MetalFX extended ICB APIs let the GPU handle everything from visibility
[19:55] to state encoding, so your CPU isn't the bottleneck anymore.
[20:00] Visibility buffers and depth bound testing mean you only shade what actually matters,
[20:06] saving bandwidth and GPU cycles.
[20:09] Pro apps benefit from faster execution, second gen dynamic caching, GPU,
[20:14] accelerated ML compute, friendly texture compression, and 32 texture support,
[20:19] enabling DaVinci resolve to accelerate a wide variety
[20:22] of workloads like AI video masking.
[20:25] With the performance it demands.
[20:28] To get the full benefit You need to see what's happening on the GPU.
[20:32] That's where tuning comes in. In this final section,
[20:36] I'll show you how to tune your app using our updated profiling tools
[20:40] and best practices for universal texture compression.
[20:45] M5 has a redesigned occupancy management unit with new performance counters
[20:50] for occupancy profiling.
[20:52] I'll show you an updated workflow to identify
[20:54] and fix low occupancy issues using Xcode's new tooling.
[20:59] As we discussed earlier,
[21:01] compute shaders can now benefit from texture compression on M5,
[21:05] but there are cases where you might want to disable it.
[21:08] I'll show you how to identify those scenarios
[21:11] and make decisions based on performance data.
[21:14] For a deeper dive into occupancy profiling fundamentals,
[21:17] check out Discover New Metal Profiling tools for M3 and A17 Pro.
[21:22] Let me show you what's new for M5. Xcode 26.4 has new set of performance counters
[21:29] and tools that can help you to easily identify
[21:32] and address the cause of low occupancy in your workload
[21:35] and achieve great performance.
[21:37] Next, I'll show you an updated workflow
[21:40] to help you meet your performance targets by increasing occupancy
[21:44] using the new performance counters on M5. But before I show you the workflow,
[21:49] here's a quick overview of the key counters and what their values mean.
[21:54] The occupancy target counter shows the upper bound
[21:57] on occupancy set by the occupancy management unit at 100%.
[22:02] There is no throttling.
[22:03] The GPU isn't limiting occupancy,
[22:05] and your workload can use all available SIMD groups below 100%.
[22:10] The GPU is actively throttling capping SIMD groups to keep shader data on chip
[22:15] and reduce cache thrashing.
[22:17] Lower values indicate stronger throttling.
[22:20] If both occupancy target and ALU utilization are low, that's a clear signal.
[22:26] Increasing occupancy will boost performance.
[22:29] The next step is identifying the cause,
[22:31] and that's exactly what the new occupancy target influence counters reveal.
[22:36] You have seen the reasons why the M5 Occupancy Management Unit throttles occupancy.
[22:42] Now you can measure their influence
[22:44] on occupancy directly using the new occupancy target influence counters.
[22:49] For register pressure influence counter non-zero values indicate
[22:53] the GPU is throttling occupancy because register caches are thrashing.
[22:59] If this is high and driving your occupancy low,
[23:02] reduce register usage in your active shaders using GPU tools in Xcode.
[23:07] You can now see Live Register count at each shader line.
[23:12] Use this to focus your optimization for the L1 cache pressure.
[23:16] Influence counter non-zero values.
[23:18] Show that working set is too large to fit in L1 and is thrashing the cache.
[23:24] If this counter is driving your occupancy low,
[23:27] analyze your workloads L1 memory bandwidth,
[23:29] and residency counters to identify the cause.
[23:33] Look for which L1 backed on chip memory type is accessing L1 most frequently
[23:39] and has allocated the largest percentage of cache lines for the memory request.
[23:45] Stalls influence counter non-zero values.
[23:48] Show memory requests are stalling in the memory hierarchy,
[23:52] including the last level cache, MMU and main memory.
[23:56] If this counter is driving your occupancy, target low,
[23:59] reduce random access patterns to large buffers.
[24:02] Use texture compression and MIP mapping to reduce memory traffic.
[24:07] For the texture decompression stalls,
[24:09] influence counter non-zero values indicate texture
[24:12] sampling is outpacing decompression.
[24:15] The GPU can't keep up with the number of sample requests.
[24:19] If this count is driving your occupancy low,
[24:21] try interleaving ALU aliwork between texture samples.
[24:25] You may also want to turn off compression for expensive textures.
[24:30] I'll show you a workflow to confirm whether compression is helping or hurting.
[24:34] Later in this session. Now let's see how to use these counters in practice
[24:38] to investigate a low occupancy issue in Xcode Metal Debugger.
[24:43] Let me show you how to use these counters in practice with a pre profiled GPU trace.
[24:49] Looking at the timeline tab at the top is the encoder
[24:52] and shader track showing the fragment shader taking a long time.
[24:57] Let me investigate why in the bottom section our performance counter tracks looking
[25:03] at the occupancy track.
[25:04] I can see it's low throughout the duration of the shader.
[25:09] The occupancy measure target is also low.
[25:11] So the GPU is actively throttling SIMD groups.
[25:14] I can also see that ALU utilization is low
[25:18] so increasing occupancy should boost performance.
[25:21] To investigate. I want to see when occupancy started dropping
[25:25] and what influenced it most at that moment.
[25:29] Using the top occupancy target influences track, I can see it's L1 cache pressure.
[25:37] Let me check the L1 bandwidth and residency counters.
[25:41] High stack bandwidth with high residency indicates the shader is spilling registers
[25:46] to stack. Let me quickly check the shaders tab for highest register count
[25:51] and stack spills for this shader.
[25:55] I will now check shader cost graph with live register count enabled.
[26:00] I can see register counts in the left column.
[26:04] I can see the total count of stack instructions
[26:06] for the entire fragment shader by hovering over the small pie chart in front
[26:11] of the fragment function definition at the bottom of the pop up menu.
[26:17] If I look under instruction memory types,
[26:19] I can see that it exceeds 2300 stack instructions per thread,
[26:24] indicating a lot of spills.
[26:27] The calls to computation block ten have a high register count.
[26:31] Each call needs its own set of registers,
[26:35] and the compiler is keeping all of them alive at the same time.
[26:39] So the register count adds up.
[26:42] If the shader consistently require more live registers than the GPU's
[26:46] maximum per thread limit,
[26:48] the compiler runs out of registers and must spill to stack
[26:52] when those values are needed again.
[26:55] They must be filled back from the stack.
[26:58] The instruction pop up shows stack instructions for spills and fails,
[27:02] confirming the source of L1 cache pressure.
[27:05] The fix is straightforward reduce live registers
[27:09] so the compiler doesn't need to spill.
[27:12] I've written an optimized version that puts these calls in a loop.
[27:16] This lets the compiler release registers after each iteration
[27:20] and reuse them for the next one.
[27:22] Keeping live register count low.
[27:25] The result a huge drop in live register usage and with fewer registers.
[27:31] No stack spills, which I can now confirm by clicking on the shader tab
[27:36] and can see the register count per thread is much lower compared
[27:40] to the unoptimized version.
[27:42] And there are no stack spills.
[27:44] Checking the timeline tab,
[27:46] I can see the optimized fragment shader is running much faster compared
[27:51] to the unoptimized version.
[27:53] Occupancy Manager target and occupancy are back up,
[27:57] and ale utilization is much higher and overall results in a higher performance.
[28:03] To recap, first I spotted low occupancy and checked the Occupancy Manager target.
[28:09] It confirmed the GPU was throttling.
[28:12] The influence count has pointed me to the core's L1 cache pressure,
[28:17] One bandwidth and residency counters identified stack as an issue
[28:22] and the shader stats confirmed it.
[28:24] High register count and stack spills.
[28:27] I fixed the source by reducing live registers and the results were immediate.
[28:32] No spills, no throttling, and much higher utilization and performance.
[28:39] Now let's move to best practices for universal texture compression.
[28:43] Universal texture compression works by default on M5. That said,
[28:48] there are a few things to keep in mind to maximize performance.
[28:52] As you saw earlier, universal texture compression brings automatic bandwidth savings
[28:57] and performance improvements to compute shaders, even when writing to textures.
[29:03] If compute fits your algorithm better than render, use it with compute.
[29:07] You have access to threadgroup memory
[29:09] and finer control over your dispatch dimensions.
[29:13] When you call replace region,
[29:15] you're using a CPU side function that copies data directly into texture memory.
[29:20] It bypasses the GPU entirely so the data never gets compressed.
[29:25] It just sits in memory uncompressed.
[29:28] And you miss out on bandwidth savings.
[29:30] Instead, use blit commands to populate your textures.
[29:35] The GPU handles the transfer and compresses the data as it writes.
[29:39] From that point forward,
[29:41] every read from that texture benefits from reduced bandwidth.
[29:46] Using blit has always been good practice on Apple silicon,
[29:50] but on M5 it's especially important with universal texture compression.
[29:56] More stages of your pipeline can benefit, but only if the data starts out compressed.
[30:02] Now, there's one scenario where you might want
[30:05] to disable compression scattered access patterns.
[30:08] Remember, compression works well when access is spatially coherent.
[30:14] The opposite is scattered excess pixels spread randomly across
[30:18] the texture with scattered excess.
[30:21] You run into block over fetch.
[30:23] The GPU needs one pixel, but has to fetch and decompress the entire block.
[30:28] You end up fetching many blocks, but only using a fraction of pixels in each.
[30:33] You're paying the decompression cost without getting the benefit.
[30:37] This applies to both reads and writes.
[30:40] Scattered reads cause over fetch scattered writes are even more expensive.
[30:45] The GPU has to read the block, decompress it,
[30:48] modify your pixels recompress and write it back.
[30:53] If you have a texture with inherently scattered access, maybe a lookup table,
[30:57] a noise texture, or certain specialized compute effects,
[31:01] you can disable compression by setting.
[31:04] Allow GPU optimized contents to false on your texture descriptor.
[31:09] This tells us GPU to skip compression and optimize for random access instead.
[31:14] But don't guess. Don't disable compression
[31:17] because you think access might be scattered.
[31:20] Next, I'll show you how to identify exactly when this is happening
[31:26] so you can make a data driven decision.
[31:30] This counter measures the ratio of original uncompressed data
[31:33] to actual compressed data read from memory.
[31:36] When this counter is higher than 1.0, you're saving bandwidth.
[31:41] Compression is doing its job.
[31:43] A ratio of 2.0 means you're cutting memory traffic in half.
[31:47] This is where you want to be.
[31:49] When it's less than 1.0, the GPU is over fetching and wasting bandwidth.
[31:55] The upcoming workflow will show you how to diagnose performance issues due
[31:58] to scattered reads.
[32:02] This workload has high degree of scattered reads
[32:04] when sampling high resolution textures.
[32:07] A common pattern in volumetric fog techniques.
[32:12] Notice the occupancy target is much lower than 100%.
[32:16] That means Occupancy Manager is actively throttling occupancy.
[32:22] The new occupancy influence counters reveal the cause.
[32:25] Texture decompression stalls.
[32:29] The compression ratio of texture memory red track confirms this.
[32:33] The ratio is well below 1.0,
[32:36] meaning the GPU is fetching entire compressed blocks
[32:39] but only using a fraction of the pixels.
[32:42] That's wasted bandwidth.
[32:44] The fix is to disable compression for these textures by setting.
[32:48] Allow GPU optimized contents to false.
[32:51] Now let's look at the performance counter for diagnosing scattered writes.
[32:57] This counter measures the inefficiency of block writes to compress textures at 0%.
[33:03] Every write covers a full block.
[33:06] The GPU just compresses and writes the block back to memory at 100%.
[33:11] No block is full. Every write triggers a read, modify, write cycle.
[33:16] Typically, the value will fall somewhere on this spectrum.
[33:20] The higher it is, the lower the performance.
[33:23] If it is high, restructure writes to cover full blocks
[33:27] or disable compression for those textures.
[33:30] The upcoming workflow will show you how to diagnose performance issues due
[33:34] to scattered writes.
[33:36] This compute workloads writes are scattered pixels to a compressed texture.
[33:41] Instead of writing in contiguous blocks,
[33:44] you will see this pattern in techniques like sparse particle updates, decals,
[33:48] splatting, or incremental texture painting.
[33:53] The Compressed Texture Write Inefficiency Counter reveals the problem.
[33:56] A value near 100% shows writes are highly scattered,
[34:00] and most of the blocks written are not full.
[34:03] Here the inefficiency is high and compression is counterproductive.
[34:08] The fix is to restructure your writes to cover complete blocks
[34:12] or disable compression for these textures.
[34:15] All right, let's recap.
[34:17] M5 delivers two x faster math,
[34:20] two x geometry throughput and 30% more bandwidth out of the box.
[34:25] Add second gen dynamic caching,
[34:27] universal texture compression for compute and third gen ray tracing,
[34:31] and you are getting major gains without changing code.
[34:35] M5 is built for games and graphics, GPU driven pipelines for scalability,
[34:40] visibility buffers, and depth bound testing for efficiency, plus 8x MSAA
[34:45] and 32K textures for pro-grade quality.
[34:49] And with new occupancy profiling tools and best practices,
[34:53] you can see exactly what's limiting performance and optimize with precision.
[34:58] Thank you for watching.

## Code

Not available on page
