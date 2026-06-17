---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/242/"
video_id: "meet-with-apple-242"
title: "Explore power, performance, and scale for games on iPhone and iPad"
year: 2025
fetched_at: "2026-06-17T14:40:59+00:00"
---

# Explore power, performance, and scale for games on iPhone and iPad

## Title

Explore power, performance, and scale for games on iPhone and iPad

## Description

Discover the Apple tools and technologies you can use to optimize game performance and power usage on iPhone and iPad. Learn how to use the Metal Performance HUD, Instruments, and Metal debugger to identify bottlenecks, improve efficiency, and scale your game across Apple devices. This session was originally presented as part of the Meet with Apple activity “Press Start: Game development on Apple platforms.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/242/2/8815931a-275a-4692-9d12-78581be0ea37/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [Metal Developer Resources](https://developer.apple.com/metal/)
- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/242/2/8815931a-275a-4692-9d12-78581be0ea37/downloads/meet-with-apple-242_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/242/2/8815931a-275a-4692-9d12-78581be0ea37/downloads/meet-with-apple-242_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Bring your PC and console games to Mac](https://developer.apple.com/videos/play/meet-with-apple/241)

## Summary

Not available on page

## Transcript

[00:07] Hi, everyone. Lionel here from the Metal Games Performance team.
[00:12] Let's talk about power, performance and scale.
[00:17] With Apple Silicon, we've created a unified gaming platform where
[00:21] the same modern rendering engine can can power your Mac.
[00:26] Yeah, can power your game across Mac iPad and right here on iPhone.
[00:35] Bringing a high end game to a mobile device presents unique challenges.
[00:41] How do you deliver console quality,
[00:44] console quality experience
[00:46] with incredible performance that can be sustained through long play sessions?
[00:51] Over the next few minutes,
[00:53] I'm going to walk you through the tools
[00:55] and methodology we use at Apple to tackle this challenge.
[00:59] You'll live knowing not just what our tools do for you,
[01:02] but how you can apply this process to make your own games run beautifully.
[01:08] First, you'll remember that my colleague Rich just highlighted
[01:12] many advanced features that Metal offers on the Mac.
[01:16] Let's see which of these can be used on the iPhone.
[01:20] Surprise! It's all of them.
[01:23] The iPhone supports hardware accelerated ray tracing, mesh shading, and so much more.
[01:29] Your entire modern rendering engine, with all of its advanced features,
[01:34] can run on this small handheld gaming device,
[01:38] and you can use the MetalFX features,
[01:40] such as upscaling to render high quality frames with even greater performance.
[01:46] As an example, let's look at the modern rendering sample.
[01:50] We've seen that it implements many advanced rendering techniques,
[01:53] and I've been toying with some experimental engine improvements.
[01:57] So does it still offer the smoothest experience?
[02:02] Let's find out.
[02:04] This is the classic approach you can use for performance optimization.
[02:10] It's a systematic loop.
[02:12] First, we observe and measure performance over a long gameplay period.
[02:18] Gameplay session to to to find inconsistencies.
[02:24] Next, we isolate and analyze a problematic area to understand what's happening
[02:29] at the frame by frame level.
[02:32] Then we diagnose and fix the root cause using our GPU debugging tools.
[02:38] And finally, with our game running smoothly, we'll tune for power and scale.
[02:44] We may need to do a few laps of this cycle to get to a good place.
[02:49] So let's begin. The first step is
[02:51] to observe our game's behavior over a realistic PlayStation.
[02:58] And our first tool in our observation toolkit is the is the Metal performance HUD.
[03:03] It's your live dashboard for spotting issues
[03:06] in real time throughout your development cycle and during QA.
[03:11] You can use the Metal performance HUD to get a good sense of your game's performance,
[03:16] and identify particularly particular scenes and areas that will require scrutiny.
[03:23] At the top, you get some important context about your device, your display,
[03:27] your memory usage, and the thermal state.
[03:30] This is crucial for understanding the conditions under
[03:33] which you're capturing performance data.
[03:36] Below that, you'll find your FPS and frame pacing charts.
[03:40] If you have some stutters, this is where they will be tracked.
[03:45] A smooth, flat line. Here is your goal.
[03:47] A jagged line with spikes like we're seeing here,
[03:50] is our first indicator that performance is inconsistent and needs investigation.
[03:57] then a section for the CPU timings where you will see how much work went
[04:02] into populating the common buffers for your frame.
[04:05] This is also where you track your shader compilation.
[04:08] You'll typically have plenty of activity there at load time,
[04:12] and you can keep an eye on any runtime compilation that may be needed
[04:16] to make sure that it matches your expectations.
[04:20] If you see unexpected compilation during gameplay, it could be the source of a hitch.
[04:26] And at the bottom you'll find the GPU timings, the cost of the vertex fragments,
[04:31] and compute shaders. This is also really useful
[04:34] to monitor how the work is overlapping within the frame
[04:37] and across consecutive frames,
[04:39] to make sure that some synchronization is not creating
[04:42] unexpected bubbles of idle time.
[04:46] So the HUD tells us that we have a problem to understand when
[04:50] and why it happens over a long period of time, we need to move on to our next tool.
[04:56] to capture that longer session, we'll use Instruments from Xcode.
[05:01] From Xcode you can profile your game
[05:03] and select the Game Performance Overview template.
[05:08] This tool supports really long captures over multiple minutes
[05:12] or even hours of of gameplay,
[05:14] making it ideal for identifying issues that only appear over time.
[05:20] Here's the first five minutes trace of of our game.
[05:27] There's a lot of data at this scale, so let's break down what we're seeing.
[05:33] Zooming in, we can focus on some key tracks.
[05:36] The FPS and on display tracks display the same Stutter that we spotted before.
[05:41] That's good. We've reproduced the issue.
[05:44] The CPU tracks help us check on the latency.
[05:47] They show how long it took from the start of the frame on the CPU through
[05:51] to being displayed The GPU tracks showed the GPU activity
[05:57] and how long it takes for the frame to reach the display.
[06:00] There, we notice in this case that when we see the status, the GPU activity is high.
[06:07] This leads us to our next step.
[06:10] So we found the problematic area in our long trace.
[06:14] Now we need to take a look more closely at just a few frames within that area
[06:19] to isolate the cause of the GPU activity.
[06:22] For this, we'll use the Metal System Trace template.
[06:26] It provides a detailed low level view
[06:28] of GPU hardware scheduling showing precise encoded timings and dependencies.
[06:35] Let's open the GPU tracks and scrutinize our vertex fragment and compute encoders.
[06:40] One important aspect of
[06:42] of this view is that it would show the GPU work being overlapped
[06:47] between consecutive frames.
[06:48] But here we can see a lot of gaps in the GPU activity,
[06:54] and almost no overlap between the color coded frames.
[06:58] This would point to a potential issue with our resource synchronization.
[07:02] Or maybe we're attempting to reuse resources that are still in use.
[07:08] Now we have.
[07:10] Now we have a great sense of what part of the engine is affected by the issue.
[07:15] Let's take a deeper look.
[07:18] For this step, we'll switch back to Xcode and scrutinize a single frame.
[07:22] We'll use the Metal Debugger and take a frame capture.
[07:26] We run the game up to the challenging scene that we found,
[07:30] and let's click on the GPU capture icon.
[07:33] After a few seconds, you get a summary.
[07:37] There is a lot of information in this tool,
[07:39] so let's take a quick tour to see if we can find where the issue is.
[07:44] In the performance section,
[07:45] you'll find an overview of the GPU timings and a list of the top shaders.
[07:49] This is really useful to identify which shaders to optimize if needed.
[07:56] For even more detail, you can view the timeline
[08:00] which shows the GPU counter charts alongside a timeline of encoders.
[08:05] This is really powerful to dig in and find very specific encoders
[08:09] and shaders that require even more attention.
[08:13] The heatmap is also very helpful
[08:16] to help understand that the GPU is doing a uniform amount of work across all pixels.
[08:22] Other views are available to get all the information
[08:26] on the resources used by each encoder,
[08:29] and this is where you can browse your draw calls.
[08:33] The memory view is also really useful to understand that the assets are
[08:38] in the right pools, properly compressed, are not leaking, and so on.
[08:44] But we were looking for an unexpected synchronization point
[08:48] which prevents good overlap.
[08:52] So let's look at the dependency viewer
[08:53] and see what it shows about the synchronization between the encoders.
[08:58] Sync points can be implicit when the encoder writes into a render target
[09:03] and another encoder reads from a reads the result.
[09:08] Or it could be explicit, such as with metal fences.
[09:12] So I've been playing with the sample.
[09:14] I added a Metal event to ensure that I can alias some resources
[09:19] into the same shared buffer, but the experiment has not paid off.
[09:23] I created a bottleneck in the pipeline right before the gbuffer,
[09:27] and it prevents the overlap that we wanted.
[09:31] So I'll need to use separate render target for those passes
[09:35] to ensure that they can overlap.
[09:37] It involves multiple changes through my resources and encoder setup,
[09:42] and I need to remove this wait for Metal event.
[09:47] After a quick build, let's check the results with the Metal performance HUD.
[09:51] We can see that the stutters are gone.
[09:54] Great. So the tools helped us witness a scene with stutters.
[09:59] Identify a tricky synchronization issue.
[10:02] Find which resources were affected.
[10:05] We fixed it and quickly verified the outcome.
[10:09] We can also take a quick look back at the game performance overview
[10:12] and see that each frame is now perfectly paced.
[10:16] So we're good here, but if needed,
[10:18] we could take another lap of the analysis cycle to find and fix any remaining issues.
[10:26] So finally, we'll tune our game settings
[10:29] to ensure that we're also using power efficiently.
[10:33] Tuning can be a part of the analysis cycle, but is typically also a dedicated,
[10:38] final effort to polish everything.
[10:40] Now that the game is running well.
[10:43] So here's a checklist of the main ways to monitor and control your power usage.
[10:49] First off,
[10:51] make sure that you've marked your game as a game in the info.plist
[10:54] as Alex showed earlier.
[10:56] It enables Game Mode, which ensures that your game has access
[11:00] to all available resources
[11:02] and limits background activity whilst your game is in the foreground.
[11:06] Next, enable Sustained Execution Mode.
[11:09] This gives your game a steady performance state from the start
[11:12] and throughout an extended play session.
[11:16] This will give your player the best experience,
[11:18] but will also give you a good target for optimizations,
[11:23] and you can keep an eye on the thermal metric in the Metal performance hood.
[11:28] It will surface any unexpected issues to catch them early.
[11:31] If you have the Sustained Execution Mode enabled,
[11:34] the thermal state will remain will remain stable.
[11:39] You may also want to track the thermal state within your game,
[11:43] to ensure that it is fully aware and in control of its impact,
[11:47] of its impact on the device's thermal state.
[11:51] You can simply use the NS Process Info API to receive the notifications
[11:57] or to check the current state.
[12:00] This. This can be useful,
[12:01] as there are also external factors that can impact the device,
[12:07] such as ambient high ambient temperatures.
[12:13] And you can use the Thermal Conditioner within the Xcode devices window
[12:18] to pretend that your device is under thermal stress,
[12:23] and that lets you tune your game to ensure that it continues to behave well
[12:27] in the face of unforeseen challenges.
[12:31] And finally, on iOS, you have the Power Profiler in Instruments,
[12:35] which has charts for your CPU, GPU,
[12:37] and display power impact along with other information such as an overview
[12:42] of your Metal performance.
[12:46] And now that you have the tools to track and improve your game's performance
[12:50] and power usage, you need to choose a good performance target
[12:54] for the different devices.
[12:56] Should you run at 30 FPS with medium settings, maybe on an older device?
[13:01] Or can you aim for 60 FPS with high settings on the latest device?
[13:06] Let's briefly discuss some of the choices to consider
[13:11] when targeting a range of small to large devices,
[13:14] each with their own power and performance characteristics.
[13:19] When tuning your game, here are three main levels that that you can pull.
[13:24] The most impactful is rendering resolution.
[13:27] Depending on the complexity of your frame,
[13:29] you may be able to display to target the display native resolution.
[13:34] Otherwise, MetalFX can help bridge the performance gap.
[13:37] You can choose a fixed reduced resolution for your render target
[13:41] and use the MetalFX spatial
[13:45] or temporal upscaler to get a high quality final frame to display.
[13:50] MetalFX also supports dynamic resolution changes in case you want
[13:54] to adapt the quality of your image at runtime based on performance.
[14:00] Next is your assets and feature quality.
[14:02] Things like geometry, levels of detail, texture,
[14:06] resolution with graphical effects are enabled.
[14:09] It's important to design good quality presets for the different devices.
[14:16] And and this is also where you can have a tight loop around observing and tuning
[14:21] and the Metal performance and gain performance overview tools are essential here.
[14:27] And finally, you can tailor the experience for the unique device capabilities
[14:32] of each display. With a gorgeous HDR display,
[14:37] your game can shine even brighter, and with ProMotion,
[14:40] you're not limited to just 30 or 60 fps,
[14:44] you could experiment with a smooth 48
[14:46] or even 40 fps to get additional headroom
[14:50] to either increase the quality settings or reduce power usage.
[14:56] Which brings us back to our original challenge.
[15:00] How do you deliver a console quality experience
[15:03] with incredible performance that can be sustained through a long play session?
[15:08] Well, we've discussed the tools and features that you can use to improve performance
[15:12] and control power usage on the iPhone,
[15:15] and with the unified gaming experience on all Apple devices.
[15:19] These same methods also work on Mac, iPad and Vision Pro.
[15:24] So thank you for taking this journey with me through power
[15:28] and performance optimization.
[15:30] And now Dylan will go over important design considerations for your game. Thank you.

## Code

Not available on page
