---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/216/"
video_id: "meet-with-apple-216"
title: "What’s new in immersive media for visionOS"
year: 2025
fetched_at: "2026-06-17T14:41:18+00:00"
---

# What’s new in immersive media for visionOS

## Title

What’s new in immersive media for visionOS

## Description

Get to know the different types of media you can make for apps, games, and experiences in visionOS. Learn about updates for 2D and 3D video, spatial video, and more immersive media formats like 180, 360, Wide FOV, and Apple Immersive Video. This session was originally presented as part of the Meet with Apple activity “Create immersive media experiences for visionOS - Day 1.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/216/2/1f699e3f-5c9a-45e8-aaf0-843079181a9f/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/216/2/1f699e3f-5c9a-45e8-aaf0-843079181a9f/downloads/meet-with-apple-216_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/216/2/1f699e3f-5c9a-45e8-aaf0-843079181a9f/downloads/meet-with-apple-216_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 1](https://developer.apple.com/videos/play/meet-with-apple/209)
- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:10] Today, we'll explore all of the different types of video media available
[00:13] on visionOS.
[00:15] These include regular 2D video, 3D stereoscopic movies, spatial videos,
[00:21] and for the ultimate immersive media experience.
[00:24] Apple Immersive Video.
[00:27] I'm very happy to say that with visionOS 26,
[00:30] we've added support for three additional immersive media
[00:33] projection types 180 degree, 360 degree, and wide field of view.
[00:39] Let's start by exploring 2D and stereoscopic 3D video
[00:44] and how it can be presented on visionOS, including some amazing new features.
[00:48] Now available in visionOS 26.
[00:52] Vision Pro is a great device for watching movies and TV shows,
[00:56] and as a stereoscopic device, it's the perfect way to to deliver 3D movies.
[01:02] 2D and 3D videos can be played inline anywhere within an app.
[01:07] When using an embedded playback experience where the video
[01:11] appears alongside other UI elements.
[01:14] Here's an example of an inline video playing in Freeform as part
[01:17] of a board full of content.
[01:23] Note that if you embed a 3D video inline,
[01:26] it gracefully falls back to playing in 2D.
[01:30] Your 2D and 3D video can also be played
[01:32] in an expanded experience that fills the entirety of an app's window.
[01:37] Here, 3D content can be played stereoscopically with full dimension and depth.
[01:42] You can also create immersive video experiences for your 2D
[01:46] or 3D content inside an app.
[01:49] Here's an example from Destination Video,
[01:51] a sample code project available from Developer.apple.com.
[01:56] When video plays in the expanded view, pass through video automatically dims
[02:02] But you as a developer can go further.
[02:04] You can enable custom docking regions to allow your video to play back
[02:08] in a system environment like Mount Hood,
[02:12] or create your own custom environment where you can add
[02:17] features like audio reverb
[02:19] and dynamic light spill
[02:20] to make your content feel like an internal part of that environment.
[02:24] Need to show multiple pieces of content in your app at once.
[02:29] visionOS also supports multi-view video,
[02:32] so you can deliver multiple camera angles of a single event
[02:36] or multiple sources of video simultaneously in Vision Pro
[02:41] and new to visionOS.
[02:42] 26. 2D and 3D videos can specify a per frame dynamic mask to change
[02:48] or animate their frame size and aspect ratio,
[02:52] without needing to know to show black bars for letterboxing or pillarboxing.
[02:58] This is really useful if you need to accentuate a story point,
[03:02] or to combine archival and modern day footage in a single scene.
[03:06] And these kinds of seamless transitions are only possible on visionOS.
[03:12] But what if you want to create stereoscopic 3D content without
[03:16] the complex production pipelines of a big studio?
[03:19] Well, in visionOS One we introduced a new kind
[03:22] of stereo media known as spatial video.
[03:26] Spatial Audio is the easiest way to shoot comfortable,
[03:29] compelling stereo 3D content on devices like iPhone
[03:34] or Vision Pro without needing to be an expert in the rules of 3D filmmaking.
[03:40] Spatial video is just stereo 3D video,
[03:43] with some additional metadata that enables both windowed
[03:46] and immersive treatments on visionOS to mitigate common causes
[03:50] of stereo discomfort.
[03:53] By default, spatial video renders through a portal like window
[03:57] with a faint glow around the edges.
[03:59] It can be expanded into its immersive presentation where the content is scaled
[04:04] to match the real size of objects.
[04:12] The edge of the frame just disappears,
[04:15] and the content blends seamlessly into the environment around you.
[04:20] And if you have a media app designed for multiple Apple platforms,
[04:24] spatial videos automatically fall back to a 2D presentation.
[04:28] This enables you to deliver spatial content for Vision Pro,
[04:31] while also providing great 2D content for people on other platforms.
[04:37] Spatial videos can be captured today on many models of iPhone
[04:41] with the camera app or in your own app via AV capture device APIs.
[04:47] Spatial videos can also be captured directly on Apple Vision Pro
[04:52] and with Canon's R7 and R 50 cameras with the canon dual lens.
[04:59] And if you're looking to edit and combine spatial videos in your app
[05:03] to create a longer narrative. The format is now supported in post tools such
[05:07] as Compressor, DaVinci Resolve Studio and Final Cut Pro for Mac.
[05:14] Creators are already capturing
[05:15] and sharing some incredible spatial videos and photos.
[05:20] Check out the Spatial Gallery app for visionOS
[05:23] to experience how people are already using this format to tell
[05:26] stories from new perspectives.
[05:30] We've been talking a lot about spatial video,
[05:33] but visionOS 26 can now present photos and other 2D images in a whole new way.
[05:39] We call these spatial scenes.
[05:47] Spatial scenes are 3D images
[05:49] with real depth generated from a 2D image like this.
[05:53] Was there like a diorama version of a photo with the sense of being able
[05:58] to look around objects as the viewer moves their head relative to the scene.
[06:03] Seen.
[06:05] People are already using spatial scenes in their experiences,
[06:08] like the classic car showcase Paradise.
[06:12] In addition to some spectacular 3D models,
[06:14] people can browse spatial scenes for each car to see them out in the wild.
[06:21] So we've seen how 2D, 3D, spatial videos,
[06:25] and spatial scenes are all presented on a virtual flat surface in visionOS.
[06:30] This is because those videos typically use what's known
[06:33] as a rectilinear projection,
[06:35] as seen in this photo of the Apple Park Visitor Center.
[06:39] Rectilinear just means that straight lines are straight.
[06:44] There's no lens curvature or warping in the video.
[06:47] And because of this, these kinds of videos feel correct
[06:50] when viewed on a flat surface that also doesn't have any curvature or warping.
[06:57] But on a spatial computing device,
[06:59] we're not just restricted to flat to a flat surface in front of the viewer.
[07:03] Sometimes you want to tell stories that break beyond the frame.
[07:09] For that, we can use non-rectilinear projection types that curve
[07:13] around the viewer. visionOS 26 adds support for three
[07:17] of these Non-rectilinear media types 180 degree,
[07:20] 360 degree and wide field of view video
[07:26] in visionOS 26. These immersive video types are supported natively
[07:30] on visionOS via a new QuickTime movie profile called
[07:34] Apple Projected Media Profile or Apmp.
[07:38] A wide range of cameras are already available to shoot these types of videos
[07:42] with Apmp. Let's take a look.
[07:47] 180 degree video is presented on a half sphere
[07:50] or a hemisphere directly in front of the viewer.
[07:54] The video completely fills the viewers forward field of view.
[07:58] In this example, it's a 180 degree video of the pond here at Apple Park.
[08:04] From the viewer's point of view, it's like being there. This is a great way
[08:08] for content creators to transport their viewers to amazing locations.
[08:13] 360 degree video takes things a step further,
[08:16] filling the entire world with content.
[08:18] With 360 degree video, the content literally surrounds the viewer,
[08:23] giving them the freedom to look wherever they like.
[08:28] Here's an example of a 360 video captured underneath the rainbow
[08:32] across the street at Apple Park. The viewer can look around at any angle
[08:36] and feel like they are right there beneath the rainbow.
[08:39] Everything looks just as it would if they were there in person.
[08:45] To achieve this, the 360 video is projected onto the inside
[08:49] of a sphere completely surrounding the viewer,
[08:52] centered on their eyes and filling their field of view whichever way they look.
[08:57] A rectangular video frame twice as wide as it is high is used to achieve this.
[09:03] The video is mapped onto a sphere around the viewer
[09:07] with an equirectangular projection, or Aqua for short.
[09:13] 180 degree video also uses equirectangular projection,
[09:17] but only for half of a sphere, so it's known as half erect projection.
[09:22] Half erect videos have a square aspect ratio
[09:25] and map their video onto a hemisphere in the same way.
[09:28] 360 does for a full sphere.
[09:32] For stereoscopic 180 video, we simply have two squares of video,
[09:36] one for each eye.
[09:39] Many existing stereo 180 videos encode these two squares side by side
[09:44] in a single pixel buffer that's twice as wide as the resolution per eye.
[09:49] This is known as side by side or frame packed encoding,
[09:52] but there's an awful lot of redundancy here
[09:55] because there are two views of the same scene.
[09:58] The left and right eye images are very similar.
[10:01] visionOS takes advantage of the similarity to use a different approach
[10:05] for encoding stereo 3D video.
[10:09] We use multiview encoding.
[10:13] So you're probably already very familiar with High Efficiency video Coding
[10:17] or Hevc for stereoscopic videos.
[10:21] App Nap uses Hevc or Multiview Hevc.
[10:28] MV, Hevc encodes high into its own pixel buffer,
[10:32] and it writes those two pixel buffers together in a single video track.
[10:36] It takes advantage of the image similarity
[10:39] to compress one eye's pixels relative to the other,
[10:42] encoding only the parallax differences for the second eye.
[10:48] This results in a smaller encoded size for each frame,
[10:51] making MV Hevc videos smaller
[10:53] and more efficient than typical frame packed video.
[10:57] This is really important when streaming stereo video.
[11:02] And in fact, MV HEVC is the preferred way to encode all stereoscopic media
[11:07] for streaming to visionOS from Spatial Audio to Apple Immersive Video.
[11:14] So let's turn our attention to one of the most unique types
[11:18] of APM App Nap video,
[11:20] now supported in visionOS 26 wide field of view video from action cams such
[11:26] as GoPro hero 13 and Insta360 Pro two,
[11:31] these action cams capture highly stabilized footage
[11:35] of whatever adventures you take them on.
[11:37] They capture a wide horizontal field of view,
[11:40] typically between 120 and 180 degrees,
[11:43] and often use fisheye like lenses that show visible curvature of straight lines
[11:48] in the real world. This enables them to capture as much
[11:51] of the view as possible.
[11:54] Traditionally, these kinds
[11:55] of videos have been enjoyed on flat screen devices like iPhone and iPad,
[12:00] and this is a fun way to relive the adventure.
[12:03] But in visionOS 26, we're introducing a new form of immersive playback
[12:08] for these kinds of action cams,
[12:10] recreating the unique wide angle lens profile of each camera
[12:15] as a curved surface in 3D space,
[12:18] and placing the viewer at the center of the action.
[12:23] Because that curved surface matches the camera lenses profile,
[12:27] it effectively undoes the fisheye effect,
[12:29] and the viewer sees straight lines as straight, even at the edges of the image.
[12:35] This recreates the feeling of the real world
[12:38] as captured by the wide angle lens.
[12:42] Action cams all have different lenses with different shapes and profiles
[12:47] to model these different lens profiles.
[12:49] App Nap defines a bunch of lens parameters.
[12:52] Camera and lens manufacturers can tailor these parameters to describe
[12:56] a wide variety of lenses,
[12:58] and how those lenses map the real world onto pixels in an image.
[13:03] Because it's defined by parameters,
[13:05] we call this projection parametric immersive projection.
[13:09] And it's how the projection of wide field of view video is understood
[13:13] by visionOS.
[13:16] Playing Apmppe. Apmppe video Immersively puts the viewer's
[13:21] head right where the camera was during capture,
[13:24] even if that camera was strapped to the end of a surfboard.
[13:28] This means that immersive playback is especially sensitive to camera motion.
[13:35] And excessive motion makes viewers uncomfortable.
[13:37] To help mitigate this, in visionOS 26,
[13:41] playback will automatically reduce the immersion level
[13:43] when high motion is detected,
[13:45] which can be more comfortable for the viewer during high motion scenes.
[13:50] The settings app also offers options
[13:53] so viewers can customize high motion detection to their personal level
[13:56] of motion sensitivity.
[14:00] Now, if you're anything like me,
[14:02] you probably have a bunch of old Vr180 and 360 footage,
[14:06] but haven't had an easy way to watch or share those videos on visionOS.
[14:11] So to make converting your 180 and 360 videos from the past a little easier,
[14:16] we've also updated the Avi convert command line tool in macOS 26
[14:21] to convert legacy 180 and 360 content to Apmp.
[14:27] And if you're not comfortable using the command line, we've also
[14:30] added new presets to the Avi convert functionality in Finder on Mac OS,
[14:35] which allows you to simply use the contextual menu on most legacy stereo 180
[14:39] or 360 videos and then choose one of the new Hevc presets.
[14:47] And for developers, this all leads us to playback in your own apps.
[14:52] App Nap can be played
[14:53] on visionOS 26 by all media playback frameworks like RealityKit, AVKit,
[14:59] Quicklook, and WebKit
[15:01] so you can integrate it into whatever type of experience you build.
[15:06] We're very excited to announce that Vimeo now supports upload
[15:10] and playback of 180 degree and 360 degree App Nap content,
[15:15] in addition to 2D and spatial video.
[15:21] So even if you don't have an app of your own yet,
[15:24] you can share your App Nap videos to audiences across all platforms.
[15:30] So that's Apple. Projected media profile.
[15:33] Now, for the ultimate experience, there's Apple Immersive Video,
[15:39] which we're making available to developers and content creators
[15:41] for the first time this year.
[15:44] It's here's an example from the Apple TV series wildlife,
[15:49] which transports viewers to meet the elephants
[15:51] at Kenya's Sheldrick Wildlife Trust.
[15:54] This scene would be almost impossible to experience in reality,
[15:58] but with Apple Immersive Video, it feels like you're truly there.
[16:03] Companies like Canal+, Red bull, CNN,
[16:06] the BBC and Rogue Labs are currently creating Apple Immersive content
[16:10] with Canal+ MotoGP tour de force already available
[16:14] to experience through the TV app.
[16:18] And we're also very excited to be partnering with spectrum
[16:21] to stream a selection of live LA Lakers regional games early next year
[16:25] and Apple Immersive via the spectrum Sportsnet app.
[16:30] This is Apple's very first live Apple Immersive experience,
[16:34] and we can't wait for Vision Pro owners to feel the intensity
[16:37] of a live NBA game as if they were courtside.
[16:43] As a creator, this is the perfect time to explore making content
[16:47] with Apple Immersive Video
[16:49] because you now have an end to end pipeline to help you create, edit, mix,
[16:54] and distribute this content.
[16:56] You can capture Apple Immersive Video using
[16:59] Blackmagic Designs or Immersive Camera.
[17:03] Then do your editing, VFX,
[17:05] Spatial Audio mix and color correction on the Mac .Mac in DaVinci Resolve
[17:09] studio,
[17:12] you can preview and validate using the new Apple Immersive Video utility app,
[17:16] available on the App Store for both Mac OS and visionOS.
[17:20] And then if you're preparing your content for streaming, you can create
[17:23] segments in the upcoming version of Apple's Compressor app
[17:26] for distribution via HTTP Live streaming, or HLS.
[17:33] Many other companies are already working on support
[17:36] for the Apple Immersive workflow,
[17:39] and this includes Color front for dailies and mastering
[17:43] and spatial Gen for encoding and distribution.
[17:48] And we're incredibly excited to announce that Vimeo plans
[17:51] to support hosting Apple Immersive video content.
[17:57] For developers of pro apps,
[17:59] or anyone who wants to create their own tools to work
[18:01] with Apple Immersive Video.
[18:03] There's a framework in Mac OS
[18:04] and visionOS 26 called Immersive Media Support that lets you read, write,
[18:09] and stream Apple Immersive content.
[18:12] And there's a code sample called authoring Apple Immersive Video
[18:15] to get you started.
[18:18] Apple Immersive Video can be played on visionOS 26 by all
[18:22] of our media playback frameworks like RealityKit, AV Kit, Quicklook,
[18:26] and WebKit with support for HLS streaming.
[18:31] But at this point, you might be asking what makes Apple Immersive Video
[18:35] so special? Well, several of you may have already started shooting
[18:40] with the new Blackmagic Ursa Cinema Immersive Camera from Blackmagic Design.
[18:45] If not, those of you here in person will be able to check
[18:48] out the camera later this afternoon during our hands on sessions.
[18:53] The specs for the Ursa Immersive Camera are astounding.
[18:57] Every lens and every camera is individually calibrated
[19:00] at the factory using a parametric approach similar to what we saw earlier,
[19:04] but tuned for each individual lens and sensor pair.
[19:09] The Ursini immersive captures stereo video with 8160 by 7200 pixels per eye.
[19:16] That's 118 megapixels total at 90 frames a second.
[19:22] That's over 10 billion pixels per second.
[19:28] The Ursini immersive captures up to 210 degree field of view horizontally
[19:32] and 180 degree vertically,
[19:34] with a perceptual sharpness approaching that of the human eye.
[19:38] But resolution and framerate isn't the whole story.
[19:43] There are so many more capabilities of Apple Immersive Video unique
[19:47] to the format. I'd like to quickly tell you about a few of my favorites.
[19:52] The first is Dynamic Edge Blends.
[19:56] Every shot in an Apple Immersive Video can define a custom
[20:00] edge blend curve that best suits its content and framing.
[20:04] This isn't a baked in mask,
[20:06] it's a dynamic alpha blend curve that feathers the edges of the shot
[20:10] at playback time to transition seamlessly into the background.
[20:16] Another feature unique to Apple Immersive Video is support for static foveation
[20:21] of the final video encode.
[20:25] It would be impractical to stream the full 8-K per eye resolution
[20:29] of Apple Immersive Video over the internet at full resolution
[20:32] at 90 frames per second,
[20:34] but it's also undesirable to just scale the image down to 4K
[20:39] because we'd lose too much pixel density in the image.
[20:43] So instead, a static foveation distribution function can be applied
[20:47] to the image, which dedicates most of the area of the smaller frame size
[20:52] to the pixels of primary importance to the image.
[20:56] Typically the central area of the fisheye lens.
[21:00] This is one of the reasons Apple Immersive Video can have such
[21:03] a high perceptual acuity,
[21:05] with easily streamable file sizes and color front
[21:09] and spatial Gen have already committed to supporting static foveation
[21:13] on their platforms.
[21:17] So we've spoken a lot about video,
[21:19] but let's not forget audio Apple Immersive Video offers such
[21:23] a rich storytelling opportunity that we needed an all new audio experience
[21:28] to match the Apple Spatial Audio Format or ASAF, along with a new codec.
[21:35] The Apple positional audio codec, also known as APAC.
[21:40] We've been using ASAF on all of our Apple Immersive productions,
[21:44] and you'll hear more about it from Doctor Deep send tomorrow, as well
[21:47] as how you can create your own immersive sound mixes using Fairlight.
[21:51] DaVinci Resolve Studio.
[21:54] And with Apple's brand new and free AAX plugin for Pro Tools.
[22:01] It's called the ASAF Production Suite
[22:03] and it's now available for download on Developer.apple.com.
[22:08] I sadly don't have time to cover all of the other incredible capabilities
[22:12] in Apple Immersive Video.
[22:14] So I encourage you to check out some of the many sessions
[22:16] scheduled over the next two days to dive in deep.
[22:20] There really is so much you can create for this platform.
[22:23] 2D and 3D video. Spatial video.
[22:28] Photos and spatial scenes.
[22:30] 180 degree 360 degree App Nap video.
[22:35] Wide field of view. App Nap video
[22:38] and Apple Immersive Video.
[22:42] But that's just the beginning.
[22:44] Your media experiences really shine
[22:47] when you pair them in apps with Apple frameworks
[22:51] like sharing your immersive video experiences with people so
[22:54] so viewers can react in real time with each other, even if they're FaceTiming
[22:58] in from the other side of the world.
[23:01] To tell you more about how you can take advantage of visionOS frameworks.
[23:04] I'd like to welcome Adarsh to the stage.

## Code

Not available on page
