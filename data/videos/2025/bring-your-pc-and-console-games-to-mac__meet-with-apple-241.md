---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/241/"
video_id: "meet-with-apple-241"
title: "Bring your PC and console games to Mac"
year: 2025
fetched_at: "2026-06-17T14:40:58+00:00"
---

# Bring your PC and console games to Mac

## Title

Bring your PC and console games to Mac

## Description

Learn how to port your existing Windows and console games to Apple silicon devices using tools like Metal and the Game Porting Toolkit. Explore the techniques that can help you accelerate and streamline your porting workflows, and get your game running across the entire Mac lineup. This session was originally presented as part of the Meet with Apple activity “Press Start: Game development on Apple platforms.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/241/2/5357eb92-faad-4544-b3fa-4b3b2ee8e39a/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [Metal Developer Resources](https://developer.apple.com/metal/)
- [Metal](https://developer.apple.com/documentation/Metal)
- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/241/2/5357eb92-faad-4544-b3fa-4b3b2ee8e39a/downloads/meet-with-apple-241_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/241/2/5357eb92-faad-4544-b3fa-4b3b2ee8e39a/downloads/meet-with-apple-241_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [Discover Metal 4](https://developer.apple.com/videos/play/wwdc2025/205)
- **WWDC25**: [Explore Metal 4 games](https://developer.apple.com/videos/play/wwdc2025/254)
- **WWDC25**: [Go further with Metal 4 games](https://developer.apple.com/videos/play/wwdc2025/211)

## Summary

Not available on page

## Transcript

[00:07] Hi there. My name is Rich Forster
[00:09] and I'm here to talk to you about bringing your game and its renderer to Metal.
[00:13] I'm assuming you have a PC or console game,
[00:16] and you want to make it part of the growing catalog of titles on Mac.
[00:20] Bringing your game to Mac means that you can target a range of devices
[00:23] with the common foundation of Apple Silicon.
[00:26] This is inZOI, by the way.
[00:28] Apple Silicon means that you have a strong baseline of advanced rendering features,
[00:32] and knowing the capability of each device,
[00:34] you can give your players tune settings for their Mac.
[00:39] Porting your windows game to a whole new platform typically involves many steps
[00:43] before you even see your first scene running,
[00:45] including recompiling all your source code,
[00:49] converting thousands of shaders from HLSL, reimplementing your graphics subsystem,
[00:55] and converting your use of audio input HDR
[00:58] and display All before you see your first scene running natively on the device.
[01:04] And then finally debugging and optimizing for performance before you release.
[01:09] With the help of the Game Porting Toolkit,
[01:11] you can now see your game's first scene running on the platform much earlier.
[01:15] And I'll also show how the Game Porting Toolkit help simplify some
[01:18] of the other porting steps too.
[01:21] But first, you have a windows game, so let's work out how we run it on Mac.
[01:27] Earlier today, Alan talked about how the Game Porting Toolkit
[01:30] includes an emulation environment so that you can experience how
[01:33] well your game runs on Mac.
[01:35] The evaluation environment means remedy could use the Game Porting Toolkit
[01:39] early in the porting process
[01:40] to evaluate how well their game Control would run on Apple Silicon.
[01:46] With this, they were able to then experiment
[01:47] and find out how technologies like MetalFX would help them improve
[01:51] the performance of Control.
[01:54] The best way to test your game on Mac is to use the Game Porting Toolkit
[01:56] through Crossover. Running your game is as easy as copying it into Crossover
[02:00] and running it. For example, for remedy to run control,
[02:04] the first step is to copy the game into a bottle.
[02:06] In Crossover, a bottle is what Crossover uses to store windows applications.
[02:12] In this video, control is copied into a Windows 11 bottle,
[02:16] and once the app is in a bottle,
[02:18] you can create a shortcut to the executable and then run it from Crossover.
[02:25] When the game starts running,
[02:27] it's using Game Porting Toolkit to provide the windows emulation
[02:31] and the game is able to run on Mac.
[02:35] Just like that, the emulation environment
[02:37] of the Game Porting Toolkit translates your windows binary and its use
[02:40] of windows APIs for input audio networking, file system use, and of course, graphics.
[02:46] All the graphics features such as GPU-driven pipelines, SIMD operations,
[02:50] and even older features such as Tessellation and geometry shaders are all
[02:53] supported and translated.
[02:56] Once you know, your game can run really well
[02:58] on Apple Silicon without any code changes.
[03:00] Let's talk about how Game Porting Toolkit simplifies your porting journey.
[03:04] Then a core part of porting the rendering will be learning about Metal.
[03:08] So I'll introduce you to what Metal is, what it can do,
[03:11] and I'll make sure you have all the information you need to get
[03:13] started with your port.
[03:15] So let's go back to the porting Timeline to see where to start.
[03:19] The first step is putting your source to build for Mac to get graphics
[03:23] on screen starts with porting your renderer source code.
[03:26] Metal is an Objective-C API.
[03:29] If you've not used Objective-C before,
[03:31] it can seem like there's a lot of extra work here, right? Like
[03:34] including a whole new language.
[03:36] This is where Metal-cpp comes in. Metal-cpp is a lightweight C++ wrapper.
[03:42] I say it's lightweight because it's implemented as a header only library
[03:45] with inline function calls.
[03:48] It provides 100% coverage of the Metal API,
[03:50] implementing a 1 to 1 mapping of C++ calls to Objective-C APIs,
[03:55] and Apple is committed to maintaining
[03:57] and updating this library along with the latest Metal APIs.
[04:01] It's open source under the Apache two license,
[04:04] so you can modify the library and include it into your game easily.
[04:08] So you're probably wondering how does Metal-cpp even work?
[04:12] Metal-cpp uses C to call directly into the Objective-C runtime.
[04:16] This is the exact same mechanism that Objective-C compiler would use
[04:20] to execute Objective-C methods, and within Lightning,
[04:23] this results in no overhead relative to the same Objective-C code.
[04:28] Since Metal-cpp implements a 1 to 1 mapping of C++ to Objective-C calls,
[04:32] it gives you memory management control. Like direct,
[04:35] Xcode includes lots of tooling to help you validate your object lifetimes
[04:39] and find any leaks.
[04:41] And this 1 to 1 mapping also allows all of the Metal developer tools
[04:44] to work seamlessly with your Metal-cpp code.
[04:48] And now that you know that you don't need to learn a whole new
[04:51] language to port your renderer,
[04:53] let's talk about all of those HLSL shaders that you use to render your game
[04:58] To write shaders for Metal, you use the C++ based Metal Shading Language at runtime,
[05:04] you use functions from metal libraries to create the shader
[05:07] pipelines you use for rendering and dispatching compute work.
[05:10] The metal compiler takes your source
[05:13] and converts it to a metal library to use at runtime.
[05:17] Starting with HLSL shaders
[05:18] and getting to a metal library used to be a complex chain of libraries and tools,
[05:23] and a limited feature support.
[05:25] Metal Shader Converter massively simplifies this process
[05:28] and exposes many more features for HLSL files.
[05:32] Use the DXC compiler to compile your HLSL shader to create a DXIL file.
[05:39] Then the Metal Shader Converter uses that DXIL file to create your metal library.
[05:46] Metal Shader Converter consumes DXIL to produce metal.
[05:50] Use it alongside. Alongside the open source DXC compiler tool to build an end
[05:54] to end shader pipeline,
[05:57] converting from DXIL to Metal is very fast
[05:59] because Metal Shader Converter performs the conversion at the binary level.
[06:04] It also enables you to leverage advanced features of Apple GPUs such as Mesh Shaders
[06:08] and Raytracing pipelines, as well as all of the tools that support Metal development.
[06:18] Converting your shader using the command line tool is very easy.
[06:22] After you set up DXC and shader converter,
[06:24] start by compiling your HLSL shader to DXIL.
[06:29] DXC requires you to specify the entry point to compile the type of shader
[06:32] and the output file. Next,
[06:35] cool shader converter on the DXIL file just created
[06:38] and specify the Metal library to create.
[06:41] By default, shader converter generates a Metal library with the latest version
[06:45] of Mac OS, as well as a JSON file with useful reflection data at runtime.
[06:49] You pass this Metal library to the Metal device to load it and build
[06:53] pipeline state objects while using the command line is great for individual shaders.
[06:58] Metal Shader Converter provides a dynamic library with a C
[07:01] interface on Mac OS and windows.
[07:03] This will help you get started quickly by letting you convert shaders at runtime
[07:07] during development, and then you'll be able to move all
[07:10] of the conversion offline and do it ahead of time with your asset pipeline tools.
[07:15] But porting those shaders isn't just converting them from HLSL to Metal libraries.
[07:19] There's also the work of preparing to execute those shaders at runtime.
[07:23] Metal Shader Converter provides a runtime that helps with a lot of the common tasks,
[07:27] reducing the porting effort.
[07:29] This includes handling a range of binding models based
[07:32] on how your renderer passes parameters to your shaders,
[07:35] as well as how to execute your shaders in the most efficient way,
[07:38] like translating shaders to other stages such as Tessellation as Metal Mesh Shaders
[07:43] to improve performance,
[07:45] and then to help you adopt shader converter and its runtime.
[07:48] There's a set of simple examples the porting Raytracing pipelines
[07:52] and porting ray query pipeline samples show how
[07:54] to port Raytracing, depending on whether you're using ray tracing
[07:56] pipelines or jQuery.
[07:59] The porting Tessellation geometry
[08:00] and instancing pipeline sample shows the more complex use cases of HLSL geometry
[08:04] and tessellation shaders using metals,
[08:06] mesh shading, API and the Function Constants
[08:10] and Framebuffer Fetch sample show you how you can access Apple Silicon
[08:14] specific features from HLSL.
[08:17] The Get Started with Metal Shader Converter page has a lot more detail
[08:21] on Shader Converter and its runtime.
[08:23] This details on which shader model features are supported.
[08:25] Lots of reusable example code snippets.
[08:27] Performance tips as well as links to those samples.
[08:31] So now that we know the Game Porting Toolkit helps with the source
[08:34] code you already have. Let's talk about Metal.
[08:37] As Alexei said earlier, Metal is Apple's low level graphics, compute,
[08:41] and machine learning API.
[08:43] It is powered multiple generations of complex applications,
[08:46] including the latest games,
[08:47] and this year we introduced Metal 4. Metal 4 is built with the next generations
[08:52] of games, graphics, and compute apps in mind.
[08:55] It unlocks the full performance potential of Apple Silicon,
[08:58] while ensuring you'll find it familiar
[09:00] and approachable. If you're coming from other graphics or compute APIs like DirectX.
[09:07] Metal 4 is supported on devices equipped with the Apple M1 and later,
[09:10] as well as the A14 Bionic found in the iPhone 12 and later.
[09:14] I'll start by introducing you to the fundamentals of how metal works.
[09:19] Metal is how your application on the CPU communicates with the GPU.
[09:23] The first advantage of Apple silicon is that the CPU
[09:26] and GPU have access to the same large pool of high speed unified memory,
[09:30] so you're not constrained by a separate memory pool for the GPU.
[09:34] This means all your buffers and textures are stored in that large
[09:36] pool, and can be accessed from CPU or GPU.
[09:40] You send work to the GPU with a command queue.
[09:43] You encode the work into command buffers to commit to the queue.
[09:47] Encoders fill the command buffer with work for the GPU.
[09:50] Metal has encoders for compute, render,
[09:53] and machine learning and each of those draws
[09:57] or dispatches in an encoder can reference your buffers and textures for inputs
[10:01] and outputs.
[10:02] So your compute can read buffers and textures,
[10:05] generate new buffers that can then drive your rendering
[10:09] to generate an intermediate image that is passed with additional buffer
[10:14] of information to your encoder to generate your final image.
[10:21] And while that covers the basics of how Metal works, and hopefully
[10:24] everybody has an initial understanding,
[10:27] Metal provides a wide range of features built upon that foundation to take advantage
[10:32] of. Apple Silicon. Metal supports the modern features that you depend
[10:36] on from other APIs, whether you're using the GPU to drive your rendering
[10:40] with Indirect Draws and dispatches,
[10:43] or taking full advantage of blindness resources with Sparse Memory Management,
[10:47] or rendering detailed geometry with Mesh Shaders and Raytracing.
[10:51] Similarly, Metal also supports features that are specific to Metal
[10:54] and Apple Silicon GPU architecture to take advantage of.
[10:58] These will typically require extending your renderer. But as I
[11:01] mentioned earlier, Metal Shader Converter already supports Apple Silicon
[11:04] specific features like function specialization and Framebuffer Fetch.
[11:07] And there's that sample if you want to find out more.
[11:11] As you start to use Metal,
[11:13] you'll find that there's a strong focus in its design to make it easy to use.
[11:17] There's a goal to make the overhead of the API as low as possible,
[11:20] while ensuring that the default behaviors make it simple to develop in Metal.
[11:26] However, to reduce CPU overhead, you can choose a path with more control,
[11:30] and this is where Metal 4 comes in. Metal 4 focuses on the best CPU performance
[11:35] for the API and aligns closer to other APIs like DirectX and Vulkan.
[11:40] For example, you can choose to use Metal 4
[11:43] and manage your own resource synchronization,
[11:45] or get started with an earlier version of Metal that handles resource synchronization
[11:49] for you.
[11:51] And to help with your adoption, Metal provides a suite of tools.
[11:57] Once you start putting to Metal
[11:59] and your code is compiling, the next thing you need to know is that you're using
[12:01] Metal correctly, right?
[12:03] Metal API validation checks your use of the API on the CPU side,
[12:07] making sure that your descriptors are correctly configured
[12:10] and your commands are correctly encoded.
[12:12] Metal shader validation checks your use of the GPU,
[12:15] ensuring that your shader inputs are set correctly and that your shaders
[12:18] don't invoke any undefined behavior.
[12:21] This also includes support for those HLSL shaders that you converted
[12:24] with Metal Shader Converter.
[12:27] Both validation mechanisms will stop execution
[12:29] of your game and point the debugger at the location of any fault,
[12:32] whether it is in your game or shader code.
[12:36] Metal API. Validation is enabled by default in a new project.
[12:39] If you need to enable it.
[12:40] The setting is in the Scheme editor under the diagnostics tab
[12:43] and the checkbox underneath enable shader validation.
[12:47] Once your game is rendering happily without any validation issues,
[12:50] you can move to the debugging and optimizing stage.
[12:53] Metal Debugger and Xcode enables you to do step by step debugging in case one
[12:57] of the pixels looks or feels wrong.
[12:59] When everything is looking good, the Metal Debugger and Xcode
[13:02] gives you insights into possible optimizations,
[13:04] and it shows you detailed profiling data for your GPU work
[13:08] to help you optimize further.
[13:10] Getting into the Metal Debugger is a breeze when your app is running.
[13:15] The Metal logo appears in the debug bar.
[13:17] Clicking this button reveals a popover for configuring capture settings,
[13:21] and the capture button brings you to the Metal Debugger.
[13:25] The summary page provides an overview of the Metal workload,
[13:27] with some statistics and insights.
[13:29] To better understand the structure of the workload, use the dependencies viewer.
[13:34] This visualizes the workload in a graph.
[13:36] Starting from a bird's eye perspective. You can zoom in and see the various passes
[13:40] and their output resources in a short amount of time.
[13:44] You can scan across the entire workload,
[13:46] and when you find areas of interest, you can seamlessly take a closer look.
[13:51] As you zoom in, the graph fades
[13:53] in additional details like all the resource attributes, and when
[13:55] there are visual artifacts, you can follow the graph upstream to find
[13:59] the source of the problem.
[14:01] And then when you narrow down the issue to one pass
[14:03] or even a specific draw call in a render pass, you can dive in even deeper.
[14:08] Once you're at that draw call, you can start.
[14:11] You can start to debug that pixel that feels or looks wrong
[14:14] or say you're at a compute dispatch.
[14:16] You can also choose to debug one thread in the attachments viewer.
[14:20] You can zoom in, select one pixel,
[14:22] and then click the debug button in the bottom right corner to start
[14:25] the shader debugger.
[14:29] The shader debugger enables stepping through the shader source code line by line.
[14:33] The variable sidebar on the right shows a quick preview of all of the variable values
[14:37] at each stage.
[14:39] Unlike traditional debuggers,
[14:41] it can capture the full history so you can move both forwards and backwards,
[14:46] and the navigator shows the lines of code that run for that pixel
[14:49] as well as the function calls.
[14:51] And then when there are four loops, you can see the variable values
[14:54] at each stage through the loop. Iterations two.
[14:58] Sometimes you might find it useful
[15:00] to inspect the values from the surrounding pixels running the same shader.
[15:04] Clicking the preview button
[15:05] on the right visualizes the values from those neighboring threads
[15:08] in line with the source,
[15:11] and alongside runtime validation
[15:12] and Xcode's Metal Debugger helping you through your porting journey.
[15:16] The performance HUD and Instruments will help you stay on top of performance
[15:19] after porting. My colleague Lionel will be talking about those tools later
[15:23] in the performance session.
[15:26] And all of these tools are a fundamental part of what makes Metal Metal,
[15:30] and will help you get the best out of your game on Apple Silicon.
[15:34] And now that you know more about Metal and all the tools to help you port,
[15:38] let's talk about where to get started and find more information.
[15:41] I think the first thing you're going to want to do is start
[15:43] with a mac app that you can add your code to if you want
[15:47] to start from a basic application.
[15:48] Skeleton Xcode 26 includes built in templates,
[15:52] including a game template that supports Metal 4 as the rendering technology,
[15:56] and provides implementations for a range of Apple platforms.
[15:59] To give you the basis for your own game,
[16:03] if you want something more detailed, let's go back to the Game Porting Toolkit.
[16:07] Earlier today, Alan showed the game porting sample code included
[16:10] in the Game Porting Toolkit.
[16:12] The sample consists of an interactive tutorial taking you step
[16:15] by step through the main elements of the porting process.
[16:18] The example game that ships in this package makes a great basis for your game,
[16:22] and you can reuse or replace each of the subsystems in the example.
[16:26] And there are several sections you should really look at for more
[16:28] detail on porting your renderer.
[16:31] The first is the shader conversion and loading sections.
[16:34] These sections start from HLSL files, compile them, convert them,
[16:37] and then load them into the game project.
[16:41] The shader conversion project shows step by step how you convert
[16:43] HLSL shaders using the Xcode build system,
[16:47] while the shader loading project shows you how to load the converted shaders
[16:50] into your game. What I really like about this example is that loading
[16:54] the shaders considers the best way to do it for a game,
[16:57] assuming that your shaders are part
[16:59] of a larger package file system that you ship with your game.
[17:01] Whereas most samples like load Metal shader libraries from loose files.
[17:06] Once the libraries are loaded,
[17:08] the shader loading project shows how to create shader pipelines
[17:10] from shaders in the libraries.
[17:13] The other important section for porting your render is the Metal rendering section.
[17:17] The great thing about this section is how it covers practical
[17:19] issues and considerations that can come up when porting,
[17:23] such as how to integrate the Metal Shader Converter runtime with explanations
[17:26] of the resource layout options and metals residency model.
[17:31] Then there's details about how to manage your render thread, how
[17:34] to organize your rendering into passes
[17:36] and achieve the best performance on Apple Silicon,
[17:39] and how to port your GPU-driven indirect rendering.
[17:43] The whole Readme is full of links to wider documentation,
[17:46] and the sample code gets all the rendering technologies in place
[17:49] before bringing it together for the final game.
[17:52] And then whether you start with a game template or the game putting sample code,
[17:56] once you have your game running,
[17:58] there's a range of Metal samples that show the best implementation of Metal features
[18:02] to help you integrate those features into your game.
[18:05] For example, achieving smooth frame rates with metals Displaylink shows how
[18:09] to use metal displaylink to give you more control of the pacing of your games frames
[18:14] to minimize latency. Rendering a scene with Deferred Lighting has implementations
[18:19] in Objective-C, C++, and Swift to let you pick the language you prefer.
[18:24] It shows how to use Apple Silicon specific features to implement a renderer
[18:28] with Deferred Lighting rendering reflections in real time.
[18:32] Using ray tracing. Implements a Hybrid renderer that draws the scene
[18:35] using rasterization, and then creates ray traced reflections to apply
[18:38] to the scene's reflective surfaces.
[18:40] And then my favorite modern rendering with Metal uses metal's advanced features such
[18:45] as Indirect Command Buffers Sparse Textures variable rate rasterization
[18:49] to implement Modern Rendering algorithms.
[18:52] This sample demonstrates effects like GPU based mesh culling,
[18:55] tile based Deferred Lighting, ambient occlusion, volumetric fog,
[18:58] and cascaded shadow maps.
[19:01] I really recommend you take a look at the Metal sample code page.
[19:04] There's a lot of inspiration in every Metal sample to keep you warm
[19:07] as you adopt Metal.
[19:10] But let's remember where we started with Game Porting Toolkit evaluation environment.
[19:15] You can run your PC game on Mac today.
[19:20] Metal-cpp and Metal Shader Converter will help you get started with Metal
[19:23] in your renderer, and Metal supports all of the features you need to port
[19:27] and enhance your game for Apple Silicon,
[19:29] with a strong suite of tools in the background to help you,
[19:33] and then Metal samples and documentation are there
[19:35] to support you on your Metal journey.
[19:38] And while I've covered getting your renderer running on Mac,
[19:41] my colleague Lionel will tell you more about improving the performance of your game
[19:44] and getting it running on iOS.
[19:46] Thank you. Over to you, Lionel.

## Code

Not available on page
