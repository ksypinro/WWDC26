---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/222/"
video_id: "meet-with-apple-222"
title: "Meet the Apple Immersive Video format"
year: 2025
fetched_at: "2026-06-17T14:41:12+00:00"
---

# Meet the Apple Immersive Video format

## Title

Meet the Apple Immersive Video format

## Description

Explore the foundations of the Apple Immersive Video format and learn how the system is engineered to preserve fidelity, presence of space, and world scale. This session introduces acuity targets, acquisition requirements, AIV file format structures, and foveation techniques. This session also focuses on the role of AIV specific metadata such as ILPD and motion comfort data in creating and playing back amazing AIV experiences. This session was originally presented as part of the Meet with Apple activity “Create immersive media experiences for visionOS - Day 2.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/222/1/1a04848a-e08b-4ff3-ac50-0b76e6cc4da3/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/222/1/1a04848a-e08b-4ff3-ac50-0b76e6cc4da3/downloads/meet-with-apple-222_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/222/1/1a04848a-e08b-4ff3-ac50-0b76e6cc4da3/downloads/meet-with-apple-222_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 1](https://developer.apple.com/videos/play/meet-with-apple/209)
- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:07] Good morning. I'm Ryan
[00:08] and I lead the production ecosystem team for Apple Immersive Video,
[00:12] and I am so excited that you guys are all here.
[00:16] So our team partners with the AIV platform architecture team.
[00:19] These folks develop the feature rich technology that enables Vision Pro
[00:23] to deliver magical experiences.
[00:27] Referencing these two teams helps us distinguish content
[00:30] production focused elements from developer focused playback elements of AIV.
[00:36] And today, we're going to talk about what makes Apple Immersive Video
[00:40] different from everything else.
[00:43] We'll start with Fidelity of Presence.
[00:46] The AV ecosystem strives to capture, render,
[00:50] and deliver the world in perfect fidelity.
[00:53] And as a reference point,
[00:54] 2020 vision is considered to be that number with the human can see.
[01:00] Remember. We'll come back to it a little bit later.
[01:03] Next peripheral FOV or field of view.
[01:07] AIV delivers a field of view between 180 and 230 degrees.
[01:11] There are a few reasons for this.
[01:15] The first viewer comfort.
[01:18] Just like when you sit back, relax and watch a 2D or 3D movie in Vision Pro,
[01:23] turning around to see something behind you doesn't feel very natural. So
[01:27] to complete the experience, AIV uses amazing spatial audio technology.
[01:32] We'll go a little bit deeper into that with spatial audio in the next section.
[01:38] The second suspension of disbelief beyond 180 degrees AIV blends
[01:43] into the viewer's periphery. This helps maintain that profound sense
[01:47] of being there without reminding the viewer they're not actually there.
[01:52] And third is efficiency.
[01:55] By keeping pixels in the viewer's normal field of view,
[01:58] AIV maintains a higher sense of presence said slightly differently.
[02:03] Each pixel is maximized for efficient streaming without compromising fidelity.
[02:09] The next pillar dynamic bespoke projection.
[02:12] This is a fancy way of saying AIV has no default or standard projection.
[02:17] It's an interesting concept. This eliminates the need for converting Clips
[02:22] to lat long before you start editing, saving production time, render time,
[02:27] and above all, storage space.
[02:28] You don't have extra files.
[02:31] So instead, AIV uses very short experiences that carry the unique
[02:37] lens metadata from the live action camera
[02:40] or CG camera that was used to create each clip.
[02:44] And last, and probably the most important pillar is world scale.
[02:48] This is that innate human ability to sense distance to an object,
[02:53] reinforcing that feeling of being there.
[02:57] Since Vision Pro projects each pixel as it was captured,
[03:01] AIV is free from warping and stitching artifacts,
[03:04] meaning straight lines are straight and objects have natural roundness
[03:08] and accurate stereoscopic cues.
[03:12] To do this, Vision Pro needs highly accurate lens calibration data per shot.
[03:20] That data comes from the elpd file or the immersive lens processing data file.
[03:26] The Elpd file is a JSON, and it's only about 50kB and sometimes less.
[03:32] And despite that small size,
[03:34] Elpd carries everything to accurately reproject every pixel in an AIV frame.
[03:41] So let's see how that works.
[03:45] Each lens of an AIV enabled camera is individually profiled
[03:49] at the Camera manufacturers facility.
[03:52] You can think of this as the optical fingerprint of that specific
[03:54] serial number camera.
[03:57] This profile is then loaded into the camera
[03:59] and is added to every single clip it records.
[04:03] For virtual cameras in DCC tools,
[04:06] there's even a specific ILP that parametrically defines an AIV
[04:10] projection specific to CG rendering.
[04:16] So using this ILP with Apple Immersive enabled post-production tools,
[04:21] we can eliminate the need for manual lens solving.
[04:24] Terabytes of intermediate file generation and easy compositing.
[04:29] The feed of your CG character hit the ground of your live
[04:32] background. And this makes visual effects workflows that much easier.
[04:39] So these are the fundamental pillars that make AIV different.
[04:42] But there's some other differences worth calling out.
[04:46] And first we'll talk about capture size difference between AIV and 2D.
[04:51] Let's start with frame rate. At minimum AIV is captured
[04:55] and played back at 90 frames a second
[04:59] at minimum, AIV is 7200 by 7200 per eye versus our normal 4K size of 4096 by,
[05:07] say, 2160.
[05:10] And last AIV is always stereoscopic.
[05:15] When you add this all up,
[05:17] you get a 44 times increase in the number of pixels required
[05:20] to achieve the benchmarks that we just talked about, about being there.
[05:23] That sounds like a really big number. A few years ago,
[05:27] but thanks to ProRes Efficiency Media Extensions for codec developers
[05:31] and Apple Silicon Performance, your AIV editing experience should feel like 2D.
[05:39] Now, obviously folks don't stream in their production and archive
[05:41] format, so in a moment we'll talk about how to encode
[05:44] and package AIV for delivery.
[05:49] Having covered what makes Apple Immersive Video different,
[05:52] let's go a little bit deeper into how AIV delivers fidelity of presence.
[05:56] And a hint it is all about acuity.
[06:01] Traditionally we talk about videos in the k value.
[06:03] The problem is, the k value tells us only how many pixels are inside an image.
[06:07] Container tells us nothing about what the viewer is going to see
[06:10] at the end of the day in Vision Pro, so it's not a very useful
[06:14] benchmark for AIV quality.
[06:17] So how do we define the resolution of an AIV file or format or experience?
[06:22] For that we use the term acuity.
[06:26] And this term by itself doesn't really doesn't really help.
[06:29] It's not that useful until we have a scale and a reference point.
[06:33] And for that we use the eye chart.
[06:36] So whether it's the classic eye chart or the contemporary
[06:39] eye chart that most people in this room have seen at the doctor's
[06:41] office or the optometrist, the principles have not changed since 1862.
[06:47] And the important feature of any chart,
[06:50] the important feature of any chart is that the letters are subdivided.
[06:54] The optotypes are subdivided into a grid pattern and used correctly.
[06:58] The eye chart can tell us that someone with 2020 vision acuity
[07:02] can perceive about 60 pixels per degree.
[07:05] It's an interesting number.
[07:08] From this, you can start to quantify that feeling of being there by using 2020
[07:14] as the benchmark and PPD as the scale.
[07:20] Fidelity to presence relies on perception of distance.
[07:24] How far into the world can you can I?
[07:26] Can we see that perception of distance creates that innate sense of connection
[07:31] to the world around us? If you've ever seen a video
[07:34] of someone receiving corrective lenses or Lasik for the first time, and most
[07:38] of us have, you know what that connection is, you know, the power
[07:40] of that connection
[07:43] and that perception of distance is a core function of acuity.
[07:47] And acuity is measured in PPD or pixels per degree.
[07:52] So how does all of this relate to content?
[07:55] We'll do it. We'll do simple.
[07:57] If you take 180 degree lens and you put it on a standard AK camera,
[08:01] you get a 24 PD image or about 2065 Vision.
[08:07] Now take that same camera and put your friend 25ft in front of it at 24 PD.
[08:12] You might be able to tell the difference between your friend's
[08:15] smile and your friend's grin,
[08:18] but at 60ft, that distance becomes a little different.
[08:23] You can't tell the difference between a friend and someone
[08:25] dressed like your friend gets a little blurry.
[08:28] And that definitely falls short of being there.
[08:31] This is why AIV strives for 60 pixels per degree,
[08:35] and why AIV enabled cameras have a minimum of 40 PD,
[08:39] ensuring that content is captured as close to 2020 vision as possible,
[08:44] both for today and future.
[08:48] If you've ever had the pleasure of working in traditional 3D or VR,
[08:51] you know it's complex.
[08:53] The workflows are complex. Cameras are complex, systems are complex. And
[08:57] so we believe that creating Apple Immersive Video shouldn't be tedious,
[09:01] complicated, or take years to learn.
[09:04] This is why AIV is simple and that simplicity becomes its superpower.
[09:10] So the AIV ecosystem was designed to be simple.
[09:14] I mean really simple.
[09:15] Like all in one cameras that operate like a 2D camera
[09:18] that generate a single file.
[09:20] Workflows that feel like editing 2D,
[09:22] and an encode and delivery pipeline that feels normal
[09:27] when something feels simple on the surface.
[09:30] It's usually fairly complex under the hood,
[09:33] and that's why we call Apple Immersive Video a compound format.
[09:38] AIV abstracts the complexity,
[09:40] starting with managing all the various types of metadata in AIV production,
[09:44] like the lens calibration we just talked about a second ago,
[09:48] or per frame motion data.
[09:50] And we'll definitely come back to that one a little bit later.
[09:53] Or dynamic transitions, video transitions rendered by Vision Pro in real time.
[09:58] And there's a few of these. And we do this for a coder.
[10:01] Efficiency, efficiency and also some really cool features of the format.
[10:05] Going a little deeper,
[10:07] let's look at the basic structure of the two AIV file types.
[10:11] Production and delivery developers will recognize this
[10:14] as the QuickTime file format.
[10:16] Creatives. You'll recognize this as the MOV file.
[10:19] Just remember they are one and the same.
[10:22] So it's worth noting that developers like Blackmagic chose to store AIV data
[10:27] in their own format like braw, and also for visual effects workflows.
[10:32] AIV takes advantage of multi-part EXR,
[10:35] and so regardless of the file type that we use to store
[10:38] everything, a few fundamental things are always the same.
[10:42] All video independent individual video tracks audio tracks along
[10:47] with all the per frame metadata.
[10:49] Even usdz assets. Background assets are stored
[10:53] and transported in a single file.
[10:57] This means everything is always in sync and always travels together.
[11:02] No Sidecar files, no groups of files to keep track of.
[11:06] And this makes AIV feel like working in 2D.
[11:10] So quick example a very simple example.
[11:14] You're an editor and you may be working on the timing of a shot,
[11:17] and you're looking at a single lens view. But before you lock your edit,
[11:22] you want a very quickly verify that there's no smudge on either lens.
[11:26] So you quickly click a button,
[11:29] do your checks,
[11:31] and go back under the hood.
[11:35] The NLE is decoding two individual frames two individual tracks.
[11:40] It's not a side by side file.
[11:43] This is just a simple example of how AIV keeps everything
[11:46] at your fingertips without unnecessary files cluttering your timeline.
[11:50] Traditionally, you'd have to link together a single file, a side by side file,
[11:55] and maybe something else, like a proxy to make this work effectively.
[12:00] Now that we've talked about AIV production format using ProRes uncompressed
[12:04] or Raw, let's talk about AIV delivery and specifically the AIV file.
[12:09] Developers, once again, keep in mind this is QuickTime under the hood.
[12:14] I'll come back to media prep and packaging in a moment. But
[12:17] it's important to keep in mind that the Ivue file is intended for sharing
[12:21] and playback on Vision Pro.
[12:22] It's not intended for editing or archive.
[12:25] That being said, because it's QuickTime under the hood,
[12:29] as a developer, you could add editing support to your apps for this.
[12:34] So let's walk through how the file is built.
[12:38] First, the individual ProRes tracks are transcoded
[12:42] into a lightweight video track that MV means multi-view
[12:47] or left and right views.
[12:49] And as the name suggests,
[12:50] it is a variant of the well understood and highly efficient Hevc codec family.
[12:56] Next, uncompressed spatial audio tracks
[12:59] and associated metadata are encoded into lightweight APAC audio tracks.
[13:03] We hear more about spatial audio, the spatial audio format.
[13:07] ASAF the Apple positional audio codec.
[13:10] APAC. In the next session,
[13:13] both of these assets will come from your NLE if it's enabled with audio mixing
[13:18] or a Da to do your final mix.
[13:22] Next is presentation track.
[13:25] This track stores all the metadata that signals per clip dynamic changes,
[13:29] calibration changes, fade transition effects the real time
[13:33] effects in Vision Pro.
[13:35] You can think of this as a real time EDL or real time Fxml.
[13:40] Developer developers.
[13:41] You'll know this as timed metadata and QuickTime.
[13:45] And like audio presentation track data comes from your Apple Immersive
[13:49] enabled NLE or DCC.
[13:52] And finally the Amy file.
[13:55] This is where all of the camera calibrations, edge blends,
[13:59] Backgrounds and all the other AIV experience metadata is stored.
[14:03] This too will come from immersive enabled and or DCC.
[14:09] Now that we've talked about production and delivery formats,
[14:12] let's talk about best practices
[14:13] and the technology used to prep AIV media for delivery.
[14:18] Here again, the name of the game is Acuity Preservation.
[14:22] So first, the best practices to preserve acuity.
[14:25] This simply means not doing things that will negatively impact acuity,
[14:30] like converting AIV into other projection types like latlong or downscaling.
[14:35] Camera source media file before the encoder final delivery.
[14:38] Let that happen in the encoder or shooting with excessively high ISOs
[14:43] in your cameras.
[14:45] Second best practice is image prep.
[14:48] This includes processes like image noise reduction that help
[14:51] with encoder efficiency, or even AI assisted edge detail
[14:55] enhancement that can help preserve acuity
[14:57] when streaming at really low data rates.
[15:02] Now we'll get into the technologies that are specifically built
[15:05] to help preserve acuity for AIV delivery.
[15:08] And the first is foveation.
[15:10] This is a special imaging process and technique
[15:13] for preserving the most essential data while recording AIV image sizes
[15:17] or reducing AIV images image sizes for encoding.
[15:22] Obviously, like we said before, it's impractical to deliver
[15:25] a nearly 11 K by 11 k image to Vision Pro,
[15:29] so we need to make this fit into a target delivery size
[15:32] of 4320 by 4320 per eye.
[15:35] Again, the name of the game is efficiency,
[15:38] but as you can see, a simple downscale decimates the image to 24 PD.
[15:44] We talked about earlier and that's less than ideal.
[15:49] So to preserve acuity we want to preserve the most important parts
[15:52] of the image. And for that we'll employ Apple Immersive Video Foveation.
[15:57] In this step we'll take advantage of the positive effects of oversampling.
[16:03] And as Tim Dashwood mentioned yesterday, the goal of AIV foveation is
[16:07] to achieve a is not to achieve a specific PD target, but instead,
[16:12] like the chart shows,
[16:13] it's to help you balance acuity
[16:15] and pixel preservation to meet your creative needs.
[16:18] And because AIV foveation is not one size fits all,
[16:23] you can use AIV per clip calibration feature to apply user
[16:28] or developer tuned Foveation patterns to each clip.
[16:31] That's a superpower.
[16:34] And that brings us to the most critical AIV technology
[16:37] the MV HEVC tuned encoders.
[16:40] Specifically tuned encoders
[16:43] using an AV tuned MV Hevc encoder combined with Foveation.
[16:48] You can take that 4320 by 4320 ProRes file
[16:52] and encode it to be roughly the same data rate of your typical 2D,
[16:56] 4K 24 frame HEVC file
[17:01] without sacrificing that feeling of being there.
[17:06] As I said earlier, I was going to come back to one of my favorite
[17:08] parts of AIV. So let's talk about Motion data for the content creator.
[17:13] As Eliot mentioned yesterday,
[17:15] planning for Motion and AIV is a responsibility and a tool.
[17:19] AIV Motion metadata can be built into every single shot,
[17:24] so you can take advantage of it throughout the decision making
[17:26] process and the moment in your scenes that really, really matter.
[17:32] In an Apple Immersive enabled NLE,
[17:34] you and your crew can visualize AIV camera motion
[17:37] before you review it in Vision Pro.
[17:40] This is a quick example of what it looks like in Resolve's timeline.
[17:45] There's also a positive
[17:46] and creative benefit to visualizing motion data in the timeline.
[17:51] Previously, creators have had to rely on emotional
[17:53] and psychological BeatsX to complete their narrative and story arcs.
[17:57] With AIV and the visualization of Motion data.
[18:00] AIV also lets you use this
[18:02] as a story tool by visualizing physical camera motion in your timeline.
[18:07] Creators can can craft better emotional beats
[18:10] and arcs to your story before even visualizing it in Vision Pro
[18:15] and not to be left out CG animation or CG content.
[18:19] Animated content for AIV has the exact same principles Motion applies
[18:24] in both mediums.
[18:28] Needless to say, this is a lot of information.
[18:30] But to sum it up, delivering that feeling of being there requires a number
[18:35] of things really high standards, simplicity, best practices,
[18:41] and purposeful technology.
[18:43] But that is only 20% of the story.
[18:46] Audio is the other 80% of the immersive experience story.
[18:49] So to talk about Apple's new spatial audio technologies,
[18:53] I'll hand it over to Deep Sen.

## Code

Not available on page
