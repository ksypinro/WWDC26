---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/209/"
video_id: "meet-with-apple-209"
title: "Create immersive media experiences for visionOS - Day 1"
year: 2025
fetched_at: "2026-06-17T14:41:25+00:00"
---

# Create immersive media experiences for visionOS - Day 1

## Title

Create immersive media experiences for visionOS - Day 1

## Description

Learn how to create compelling interactive experiences for visionOS and capture immersive video in this multi-day live streamed activity. On Day 1, we'll show how visionOS 26 can help you tell impactful immersive and interactive stories. You'll learn how to frame your creative ideas for formats like Apple Immersive Video and explore real-world examples from past productions. You'll discover how to design for spatial interaction and tell stories that make the audience part of your experience. And you'll find out how to use SharePlay and spatial Personas to help people connect over your ideas. On Day 2, we'll dive deep into Apple Immersive Video with Apple Spatial Audio. You'll discover how to create entirely new media experiences, get started with Apple Immersive Video, explore new production workflows, and dig into previous Apple Immersive productions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/209/3/0fafce6b-89d6-4f2c-827d-11f8b8491d4d/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/209/3/0fafce6b-89d6-4f2c-827d-11f8b8491d4d/downloads/meet-with-apple-209_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/209/3/0fafce6b-89d6-4f2c-827d-11f8b8491d4d/downloads/meet-with-apple-209_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:09] Welcome to the Apple Developer Center in Cupertino.
[00:12] How many of you folks in the room – How many is your first time
[00:15] here in the center? Awesome.
[00:17] This is like half the room. Hi, everybody. Online welcome.
[00:20] We’re so excited to have you here today.
[00:22] My name is Serenity Caldwell, and I'm a visionOS design
[00:25] evangelist with worldwide developer relations. And on behalf of many,
[00:29] many people behind the scenes and people
[00:31] who you hear from over the next couple of days, we're really,
[00:34] really excited to have you here, here at the Developer Center.
[00:38] Our goal is to connect you with content about about visionOS,
[00:43] and connect with your ideas
[00:44] and help you create incredible experiences for Apple platforms.
[00:49] Whether you're immersing somebody in a film or building the next great game,
[00:53] or exploring all new ways to tell stories.
[00:57] And this is one of four developer centers where we regularly host content
[01:01] and workshops, sessions and labs, and we also stream content worldwide.
[01:06] So no matter where you live, you can always learn something new.
[01:10] We're excited to have so many of you, of all of you joining us online as well.
[01:14] Thank you for tuning in. And speaking of streaming,
[01:18] we do ask that you please refrain from doing your own video recording
[01:21] or live streaming while you're in this theater.
[01:22] You are welcome to take photographs or screenshots if you're online,
[01:26] but please leave the video to us at least until you're back on your own sets.
[01:30] You are welcome to use your iPhone, iPad, computer, Vision Pro,
[01:34] or other device to take notes.
[01:36] And if you're in the room with us, you can also get online if
[01:38] you haven't already with the Apple Wi-Fi network.
[01:41] And if you need to recharge at any point, everybody has power
[01:44] at their seats here in the room.
[01:46] And if you're online, I hope you know where your power is. So
[01:49] with that administration out
[01:50] of the way, let's get into the fun stuff. This week,
[01:53] we've taken over the Developer Center to help you learn how
[01:56] to make great immersive and interactive experiences for visionOS,
[02:00] we've got not just one, but two full days of sessions for everybody,
[02:05] both in person and online.
[02:07] And three days of activities for our in-person audience,
[02:10] including hands on time
[02:12] with the Blackmagic Cinema Immersive camera community mixers
[02:15] and seminars on Apple Immersive video production.
[02:18] You'll hear from Apple designers, engineers and production teams,
[02:21] as well as a couple special guests.
[02:24] TBD on day one, we're going to set the scene for you.
[02:28] We'll start with an overview of what you can do as a media
[02:30] creator and a developer on this platform.
[02:33] Then Elliott will take us through the core foundations to keep
[02:35] in mind when creating immersive video.
[02:38] We'll break for a nice little lunch,
[02:40] and then I'll share how you can design impactful,
[02:42] immersive and interactive narrative experiences for visionOS,
[02:46] Nathaniel will explore how you can bring those designs
[02:49] to life using visionOS frameworks like SwiftUI and Realitykit.
[02:54] And Ethan and Alex will help us learn how to create experiences
[02:57] for visionOS that can be shared with people nearby or around the world.
[03:02] And if you have a question for any
[03:03] of our presenters throughout the day, you can drop us your question online.
[03:07] At the end of the day, we'll be answering the most upvoted
[03:09] questions in a live Q&A panel.
[03:12] And after our Q&A, we will say goodbye to our friends on the live
[03:14] stream. Sorry folks, but the folks in the room will have you go out
[03:17] to the lobby for a community mixer,
[03:19] and we'll have a special hands on experience
[03:22] with Blackmagic's Ursa Immersive Camera,
[03:25] the world's first camera designed for capturing Apple Immersive video.
[03:29] For those of you online, don't fret. We do have plenty about
[03:32] Apple Immersive Video for you starting tomorrow at 10 a.m. Pacific,
[03:36] when we'll be back online and in person to dive deep into the format
[03:41] and what you need to consider as a creator.
[03:44] We'll have a full day
[03:45] of sessions on the technology behind Apple Immersive Video
[03:47] and Apple Spatial Audio Format,
[03:49] as well as production post-production workflows,
[03:52] and we'll hear from some of the crew of past Apple Immersive
[03:55] productions as they share takeaways from working
[03:57] with this new storytelling medium.
[03:59] It's going to be an incredible couple of days. You folks ready to get started?
[04:03] Ready on the line. All right, let's get started.
[04:08] So quick show of hands in the theater. Who here has already
[04:11] started developing a project or content for Apple Vision Pro?
[04:14] All right, half of you.
[04:16] Awesome. Anybody new to the platform in the theater?
[04:20] Just a couple of you. Okay. Well,
[04:22] for those of you who are new
[04:23] and those of you online, let me tell you, if you make media
[04:25] experiences, visionOS offers so many ways to pull your audience into the story.
[04:31] That's because experiences on this platform give people an unparalleled sense
[04:35] of presence.
[04:37] Whether your audience is immersed in your video content,
[04:40] meeting characters face to face, or exploring new places,
[04:46] and the stories that you can tell impact people long after the experience ends.
[04:52] We think Apple Vision Pro has the potential
[04:54] to be the ultimate storytelling device, and there are a few reasons for that.
[04:59] First, media content looks incredible on this device.
[05:03] Vision Pro features high resolution displays that are packed
[05:06] with 23 million pixels, which means that stories are crisper, more vivid,
[05:11] and more lifelike than ever before.
[05:13] And just for some context, setting this screen behind me has 22 million pixels.
[05:17] Shrink it. Put it in front of your eyes. That's what you're looking
[05:20] at. And these high quality visuals, they pair with high fidelity spatial audio.
[05:25] So that sound from an experience or a place or a piece of media,
[05:28] it feels like it's coming from all around your audience.
[05:32] This carries over to content outside of a frame, too.
[05:35] Vision Pro is also a spatial computer, so it has depth and dimension,
[05:38] and that means you can unlock some incredible educational
[05:41] moments with 2D and 3D content.
[05:43] And you can use immersion to bring your audience even further into your story.
[05:47] So they feel like they're really there. and they can even experience this
[05:51] with their friends. Now,
[05:54] all of these are incredible reasons to create content for Vision Pro,
[05:58] but add interaction and you unlock the power
[06:00] to create stories that give your audiences agency inside your work,
[06:05] although sometimes at their own peril.
[06:08] Now there are a lot of storytelling possibilities.
[06:11] Clearly. So what we want to do this morning is lay out in more detail the kinds
[06:17] of work that you can make with Vision Pro and the platform
[06:19] that powers it. visionOS we're going to start with some
[06:22] of the basics media on this platform.
[06:25] I'd like to invite Tim Dashwood up on stage.
[06:28] He's going to tell you a bit more about the tools you have available
[06:30] to create incredible 2D, 3D, and immersive media experiences.
[06:35] Tim.
[06:40] Good morning.
[06:43] Today we'll explore all of the different types of media available on visionOS.
[06:48] These include regular 2D video, 3D stereoscopic movies, spatial videos,
[06:54] and for the ultimate immersive media experience.
[06:57] Apple Immersive Video.
[07:00] I'm very happy to say that with visionOS 26,
[07:03] we've added support for three additional immersive media
[07:06] projection types 180 degree, 360 degree, and wide field of view.
[07:12] Let's start by exploring 2D and stereoscopic 3D video
[07:17] and how it can be presented on visionOS, including some amazing new features.
[07:21] Now available in visionOS 26
[07:25] Vision Pro is a great device for watching movies and TV shows,
[07:29] and as a stereoscopic device, it's the perfect way to deliver 3D movies.
[07:35] 2D and 3D videos can be played in-line anywhere within an app.
[07:40] When using an embedded playback experience,
[07:43] where the video appears alongside other UI elements.
[07:47] Here's an example of an inline video playing in Freeform as part
[07:51] of a board full of content.
[07:56] Note that if you embed a 3D video inline,
[07:59] it gracefully falls back to playing in 2D.
[08:03] Your 2D and 3D video can also be played
[08:05] in an expanded experience that fills the entirety of an app's window.
[08:10] Here, 3D content can be played stereoscopically with full dimension and depth.
[08:15] You can also create immersive video experiences for your 2D
[08:19] or 3D content inside an app.
[08:22] Here's an example from Destination Video.
[08:24] A sample code project available from Developer.apple.com.
[08:29] When video plays in the expanded view, pass through video automatically dims,
[08:35] but you as a developer can go further.
[08:37] You can enable custom docking regions to allow your video to play back
[08:41] in a system environment like Mount Hood,
[08:46] or create your own custom environment where you can add
[08:50] features like audio reverb
[08:52] and dynamic light spill
[08:53] to make your content feel like an internal part of that environment.
[08:57] Need to show multiple pieces of content in your app at once.
[09:02] visionOS also supports multi-view video,
[09:05] so you can deliver multiple camera angles of a single event
[09:09] or multiple sources of video simultaneously in Vision Pro.
[09:15] And new to visionOS.
[09:17] 26. 2D and 3D videos can specify a per frame dynamic mask to change
[09:23] or animate their frame size and aspect ratio,
[09:26] without needing to know to show black bars for letterboxing or pillarboxing.
[09:32] This is really useful if you need to accentuate a story point,
[09:36] or to combine archival and modern day footage in a single scene,
[09:40] and these kinds of seamless transitions are only possible on visionOS.
[09:46] But what if you want to create stereoscopic 3D content without
[09:50] the complex production pipelines of a big studio?
[09:53] Well, in visionOS One we introduced a new kind of stereo media known
[09:58] as Spatial Audio. Spatial video is the easiest way to shoot comfortable,
[10:04] compelling stereo 3D content on devices like iPhone
[10:08] or Vision Pro without needing to be an expert in the rules of 3D filmmaking.
[10:14] Spatial video is just stereo 3D video,
[10:17] with some additional metadata that enables both windowed
[10:20] and immersive treatments on visionOS to mitigate common causes
[10:24] of stereo discomfort.
[10:27] By default, spatial video renders through a portal like window
[10:31] with a faint glow around the edges.
[10:33] It can be expanded into its immersive presentation,
[10:36] where the content is scaled to match the real size of objects.
[10:46] The edge of the frame just disappears
[10:49] and the content blends seamlessly into the environment around you.
[10:54] And if you have a media app designed for multiple Apple platforms,
[10:58] spatial videos automatically fall back to a 2D presentation.
[11:02] This enables you to deliver spatial content for Vision Pro,
[11:05] while also providing great 2D content for people on other platforms.
[11:11] Spatial videos can be captured today on many models of iPhone
[11:15] with the camera app or in your own app via AV capture device APIs.
[11:22] Spatial videos can also be captured directly on Apple Vision Pro,
[11:26] and with Canon's R7 and R 50 cameras with the canon dual lens.
[11:34] And if you're looking to edit and combine spatial videos in your app
[11:37] to create a longer narrative.
[11:39] The format is now supported in post tools such as Compressor,
[11:42] DaVinci Resolve Studio and Final Cut Pro for .Mac.
[11:48] Creators are already capturing and sharing some incredible spatial videos
[11:52] and photos. Check out the Spatial Gallery app for visionOS
[11:57] to experience how people are already using this format to tell
[12:00] stories from new perspectives.
[12:04] We've been talking a lot about spatial video,
[12:07] but visionOS 26 can now present photos and other 2D images in a whole new way.
[12:13] We call these spatial scenes.
[12:21] Spatial scenes are 3D images
[12:24] with real depth generated from a 2D image like this.
[12:27] Was there like a diorama version of a photo with the sense of being able
[12:32] to look around objects as the viewer moves their head relative to the scene.
[12:39] People are already using spatial scenes in their experiences,
[12:42] like the classic car showcase Paradise.
[12:46] In addition to some spectacular 3D models,
[12:48] people can browse spatial scenes for each car to see them out in the wild.
[12:55] So we've seen how 2D, 3D, spatial videos,
[12:59] and spatial scenes are all presented on a virtual flat surface in visionOS.
[13:05] This is because those videos typically use what's known
[13:08] as a rectilinear projection,
[13:10] as seen in this photo of the Apple Park Visitor Center.
[13:13] Rectilinear just means that straight lines are straight.
[13:18] There's no lens curvature or warping in the video.
[13:21] And because of this, these kinds of videos feel correct
[13:24] when viewed on a flat surface that also doesn't have any curvature or warping.
[13:31] But on a spatial computing device,
[13:33] we're not just restricted to flat to a flat surface in front of the viewer.
[13:38] Sometimes you want to tell stories that break beyond the frame.
[13:43] For that, we can use non-rectilinear projection types that curve
[13:47] around the viewer. visionOS 26 adds support for three
[13:51] of these Non-rectilinear media types 180 degree,
[13:54] 360 degree and wide field of view video
[14:00] in visionOS 26. These immersive video types are supported natively
[14:04] on visionOS via a new QuickTime movie profile called
[14:08] Apple Projected Media Profile or Apmp.
[14:12] A wide range of cameras are already available to shoot these types of videos
[14:16] with Apmp. Let's take a look.
[14:21] 180 degree video is presented on a half sphere
[14:24] or a hemisphere directly in front of the viewer.
[14:29] The video completely fills the viewers forward field of view.
[14:32] In this example, it's a 180 degree video of the pond here at Apple Park
[14:38] from the viewer's point of view. It's like being there. This is a great way
[14:42] for content creators to transport their viewers to amazing locations.
[14:47] 360 degree video takes things a step further,
[14:50] filling the entire world with content.
[14:52] With 360 degree video, the content literally surrounds the viewer,
[14:58] giving them the freedom to look wherever they like.
[15:02] Here's an example of a 360 video captured underneath the rainbow
[15:06] across the street at Apple Park. The viewer can look around at any angle
[15:11] and feel like they are right there beneath the rainbow.
[15:13] Everything looks just as it would if they were there in person.
[15:19] To achieve this, the 360 video is projected onto the inside
[15:23] of a sphere completely surrounding the viewer,
[15:26] centered on their eyes and filling their field of view whichever way they look.
[15:32] A rectangular video frame twice as wide as it is high is used to achieve this.
[15:38] The video is mapped onto a sphere around the viewer
[15:41] with an equirectangular projection, or Aqua for short.
[15:47] 180 degree video also uses equirectangular projection,
[15:51] but only for half of a sphere, so it's known as half erect projection.
[15:56] Half erect videos have a square aspect ratio
[16:00] and map their video onto a hemisphere in the same way.
[16:02] 360 does for a full sphere.
[16:07] For stereoscopic 180 video, we simply have two squares of video,
[16:10] one for each eye.
[16:14] Many existing stereo 180 videos encode these two squares side by side
[16:19] in a single pixel buffer.
[16:20] This twice as wide as the resolution per eye.
[16:23] This is known as side by side or frame packed encoding.
[16:27] But there's an awful lot of redundancy here
[16:29] because there are two views of the same scene.
[16:32] The left and right eye images are very similar.
[16:35] visionOS takes advantage of the similarity to use a different approach
[16:39] for encoding stereo 3D video.
[16:43] We use multiview encoding,
[16:47] so you're probably already very familiar with High Efficiency video Coding
[16:51] or Hevc for stereoscopic videos.
[16:56] App Nap uses Hevc or Multiview Hevc.
[17:02] MV HEVC encodes each eye into its own pixel buffer,
[17:06] and it writes those two pixel buffers together in a single video track.
[17:10] It takes advantage of the image similarity
[17:13] to compress one eye's pixels relative to the other,
[17:16] encoding only the parallax differences for the second eye.
[17:22] This results in a smaller encoded size for each frame,
[17:25] making MV HEVC videos smaller
[17:28] and more efficient than typical frame packed video.
[17:31] This is really important when streaming stereo video.
[17:36] And in fact, MV HEVC is the preferred way to encode all stereoscopic media
[17:41] for streaming to visionOS from Spatial Audio to Apple Immersive Video.
[17:48] So let's turn our attention to one of the most unique types
[17:52] of App Nap App Nap video now supported in visionOS 26 wide field
[17:57] of view video from action cams such as GoPro hero 13 and Insta360 Pro two,
[18:05] these action cams capture highly stabilized footage
[18:09] of whatever adventures you take them on.
[18:11] They capture a wide horizontal field of view,
[18:14] typically between 120 and 180 degrees,
[18:17] and often use fisheye like lenses that show visible curvature of straight lines
[18:22] in the real world. This enables them to capture as much
[18:25] of the view as possible.
[18:28] Traditionally, these kinds
[18:30] of videos have been enjoyed on flat screen devices like iPhone and iPad,
[18:34] and this is a fun way to relive the adventure.
[18:38] But in visionOS 26, we're introducing a new form of immersive playback
[18:43] for these kinds of action cams.
[18:45] Recreating the unique wide angle lens profile of each camera
[18:49] as a curved surface in 3D space,
[18:52] and placing the viewer at the center of the action.
[18:57] Because that curved surface matches the camera lenses profile,
[19:01] it effectively undoes the fisheye effect,
[19:04] and the viewer sees straight lines as straight, even at the edges of the image.
[19:09] This recreates the feeling of the real world
[19:12] as captured by the wide angle lens.
[19:17] Action cams all have different lenses with different shapes and profiles
[19:21] to model these different lens profiles.
[19:23] App Nap defines a bunch of lens parameters.
[19:27] Camera and lens manufacturers can tailor these parameters to describe
[19:30] a wide variety of lenses,
[19:32] and how those lenses map the real world onto pixels in an image.
[19:37] Because it's defined by parameters,
[19:39] we call this projection parametric immersive projection,
[19:44] and it's how the projection of wide field of view video is understood
[19:47] by visionOS.
[19:50] Playing App Nap App Nap video Immersively puts the viewer's
[19:55] head right where the camera was during capture,
[19:58] even if that camera was strapped to the end of a surfboard.
[20:02] This means that immersive playback is especially sensitive to camera motion.
[20:09] And excessive motion makes viewers uncomfortable.
[20:11] To help mitigate this, in visionOS 26,
[20:15] playback will automatically reduce the immersion level
[20:17] when high motion is detected,
[20:19] which can be more comfortable for the viewer during high motion scenes.
[20:24] The settings app also offers options
[20:27] so viewers can customize high motion detection to their personal level
[20:31] of motion sensitivity.
[20:34] Now, if you're anything like me,
[20:36] you probably have a bunch of old Vr180 and 360 footage,
[20:40] but haven't had an easy way to watch or share those videos on visionOS.
[20:45] So to make converting your 180 and 360 videos from the past a little easier,
[20:51] we've also updated the AV convert command line tool in macOS 26
[20:55] to convert legacy 180 and 360 content to Apmp.
[21:01] And if you're not comfortable using the command line, we've also
[21:04] added new presets to the AV convert functionality in Finder on Mac OS,
[21:09] which allows you to simply use the contextual menu on most legacy stereo 180
[21:13] or 360 videos and then choose one of the new MV HEVC presets.
[21:21] And for developers, this all leads us to playback in your own apps.
[21:26] App Nap can be played
[21:27] on visionOS 26 by all media playback frameworks like Realitykit, AV Kit,
[21:33] Quick Look, and WebKit.
[21:35] So you can integrate it into whatever type of experience you build.
[21:40] We're very excited to announce that Vimeo now supports upload
[21:44] and playback of 180 degree and 360 degree App Nap content,
[21:49] in addition to 2D and spatial video.
[21:55] So even if you don't have an app of your own yet,
[21:58] you can share your App Nap videos to audiences across all platforms.
[22:04] So that's Apple. Projected media profile.
[22:07] Now, for the ultimate experience, there's Apple Immersive Video,
[22:13] which we're making available to developers and content creators
[22:16] for the first time this year.
[22:18] It's. Here's an example from the Apple TV series wildlife,
[22:23] which transports viewers to meet the elephants
[22:26] at Kenya's Sheldrick Wildlife Trust.
[22:28] This scene would be almost impossible to experience in reality,
[22:32] but with Apple Immersive Video, it feels like you're truly there.
[22:37] Companies like Canal+, Red bull, CNN,
[22:40] the BBC and Rogue Labs are currently creating Apple Immersive content
[22:44] with Canal+ MotoGP tour de force already available
[22:48] to experience through the TV app.
[22:52] And we're also very excited to be partnering with spectrum
[22:55] to stream a selection of live LA Lakers regional games early next year
[22:59] and Apple Immersive via the spectrum Sportsnet app.
[23:04] This is Apple's very first live Apple immersive experience,
[23:08] and we can't wait for Vision Pro owners to feel the intensity
[23:12] of a live NBA game as if they were courtside.
[23:17] As a creator, this is the perfect time to explore making content
[23:21] with Apple Immersive Video,
[23:23] because you now have an end to end pipeline to help you create, edit, mix,
[23:28] and distribute this content.
[23:31] You can capture Apple Immersive Video using
[23:33] Blackmagic Designs or Immersive Camera.
[23:38] Then do your editing, VFX,
[23:40] Spatial Audio mix and color correction on the Mac in DaVinci Resolve Studio.
[23:46] You can preview and validate using the new Apple Immersive Video utility app,
[23:50] available on the App Store for both macOS and visionOS.
[23:54] And then, if you're preparing your content for streaming,
[23:56] you can create segments in the upcoming version of Apple's Compressor app
[24:00] for distribution via HTTP live streaming or HLS.
[24:07] Many other companies are already working on support
[24:10] for the Apple Immersive workflow,
[24:12] And this includes color front for dailies and mastering
[24:17] and spatial gen for encoding and distribution.
[24:22] And we're incredibly excited to announce that Vimeo plans
[24:25] to support hosting Apple Immersive video content.
[24:31] For developers of pro apps,
[24:33] or anyone who wants to create their own tools to work
[24:35] with Apple Immersive Video.
[24:37] There's a framework in macOS
[24:38] and visionOS 26 called Immersive Media Support that lets you read, write,
[24:43] and stream Apple Immersive content.
[24:46] And there's a code sample called authoring Apple Immersive Video
[24:49] to get you started.
[24:52] Apple Immersive Video can be played on visionOS 26 by all
[24:56] of our media playback frameworks like reality Kit, AV Kit, Quick Look,
[25:00] and WebKit with support for HLS streaming.
[25:05] But at this point, you might be asking what makes Apple Immersive Video
[25:09] so special? Well. several of you may have already started shooting
[25:14] with the new Blackmagic Ursa Cinema Camera from Blackmagic Design.
[25:19] If not, those of you here in person will be able to check
[25:22] out the camera later this afternoon during our hands on sessions.
[25:27] The specs for the Ursa Immersive Camera are astounding.
[25:31] Every lens and every camera is individually calibrated
[25:34] at the factory using a parametric approach similar to what we saw earlier,
[25:38] but tuned for each individual lens and sensor pair.
[25:43] The Ursa Immersive captures stereo video with 8160 by 7200 pixels per eye.
[25:50] That's 118 megapixels total at 90 frames a second.
[25:56] That's over 10 billion pixels per second.
[26:02] The Ursa Immersive captures up to 210 degree field of view horizontally
[26:06] and 180 degree vertically,
[26:09] with a perceptual sharpness approaching that of the human eye.
[26:12] But resolution and frame rate isn't the whole story.
[26:17] There are so many more capabilities of Apple Immersive Video unique
[26:21] to the format. I'd like to quickly tell you about a few of my favorites.
[26:26] The first is Dynamic Edge blends.
[26:31] Every shot in an Apple Immersive Video can define a custom
[26:34] edge blend curve that best suits its content and framing.
[26:38] This isn't a baked in mask,
[26:40] it's a dynamic alpha blend curve that feathers the edges of the shot
[26:44] at playback time to transition seamlessly into the background.
[26:50] Another feature unique to Apple Immersive Video is support for static Foveation
[26:55] of the final video encode.
[26:59] It would be impractical to stream the full 8-K per eye resolution
[27:03] of Apple Immersive Video over the internet at full resolution
[27:07] at 90 frames per second,
[27:08] but it's also undesirable to just scale the image down to 4K
[27:13] because we'd lose too much pixel density in the image.
[27:18] So instead, a static foveation distribution function can be applied
[27:21] to the image, which dedicates most of the area of the smaller frame size
[27:26] to the pixels of primary importance to the image.
[27:30] Typically the central area of the fisheye lens.
[27:34] This is one of the reasons Apple Immersive Video can have such
[27:37] a high perceptual acuity with easily streamable file sizes and color front
[27:43] and spatial. Jen have already committed to supporting static foveation
[27:47] on their platforms.
[27:51] So we've spoken a lot about video,
[27:53] but let's not forget audio Apple Immersive Video offers such
[27:57] a rich storytelling opportunity that we needed an all new audio experience
[28:02] to match the Apple Spatial Audio format, or ASAF, along with the new codec.
[28:09] The Apple positional audio codec, also known as APAC.
[28:14] We've been using ASAF on all of our Apple Immersive productions,
[28:18] and you'll hear more about it from Doctor Deep send tomorrow, as well
[28:22] as how you can create your own immersive sound mixes using Fairlight.
[28:25] DaVinci Resolve Studio.
[28:28] And with Apple's brand new and free AAX plugin for Pro Tools,
[28:35] it's called the ASAF Production Suite
[28:37] and it's now available for download on Developer.apple.com.
[28:42] I sadly don't have time to cover all of the other incredible capabilities
[28:46] in Apple Immersive Video,
[28:48] so I encourage you to check out some of the many sessions
[28:50] scheduled over the next two days to dive in deep.
[28:54] There really is so much you can create for this platform.
[28:58] 2D and 3D video spatial video,
[29:02] photos and Spatial scenes 180 degree 360 degree App Nap video,
[29:09] wide Field of view App Nap video
[29:12] and Apple Immersive Video.
[29:16] But that's just the beginning.
[29:18] Your media experiences really shine
[29:21] when you pair them in apps with Apple frameworks
[29:25] like sharing your immersive video experiences with people so
[29:29] so viewers can react in real time with each other, even if they're FaceTiming
[29:32] in from the other side of the world.
[29:35] To tell you more about how you can take advantage of visionOS frameworks.
[29:39] I'd like to welcome Adarsh to the stage.
[29:48] Thank you Tim.
[29:51] Hi everyone! My name is Adarsh. I'm a technology evangelist
[29:54] for Apple Vision Pro.
[29:56] You just learned how you can deliver an incredible cinematic
[29:59] experience using immersive media.
[30:03] But what if I tell you that you can go beyond the screen
[30:07] and add a deeper level of immersion,
[30:09] where your audience can even interact with the characters in your story? Well,
[30:13] you don't have to take my word for it.
[30:16] Here's encounter dinosaurs.
[30:19] That's a visionOS app, and it starts out with a magical interaction,
[30:24] where a butterfly flies to you
[30:26] and lands on your finger as you extend your hand out.
[30:31] Then a portal to a prehistoric world opens up
[30:35] and the butterfly flies right into that world.
[30:45] But the real thrill of the experience begins when a lightning strikes.
[30:53] And there's an earth shattering thunder that fills up the space.
[30:59] The story then introduces Izzy, a curious yet friendly little baby dinosaur.
[31:05] And as you continue with the experience, you come across Raja, the Rajasaurus
[31:12] who comes out of the portal into your room
[31:16] and looks you in the eye.
[31:21] But be careful if you fiddle with him, he may even try to bite you.
[31:26] Oh,
[31:28] the last one especially was bone chilling.
[31:32] Well, luckily I have a full blown presentation to warm you up to the idea
[31:35] of bringing similar capabilities into your storytelling apps
[31:39] on Apple Vision Pro
[31:42] this morning, I'll take you through some of the capabilities
[31:45] in our native tools and frameworks that act as fundamental building blocks
[31:50] for making a great interactive experience.
[31:54] In particular, I'll cover some of the latest features in SwiftUI reality Kit
[31:59] and ARKit.
[32:01] Broadly speaking, SwiftUI helps you create great 2D and 3D spatial interfaces.
[32:10] Reality Kit gives you the ability
[32:11] to add fully interactive 3D scenes that can blend
[32:15] with the real world surroundings,
[32:18] and ARKit helps you connect that content to the physical world.
[32:23] Together, these frameworks offer the best and the easiest ways to add immersion
[32:27] and interactivity to your experiences.
[32:30] Hey, but again, don't take my word for it.
[32:34] Just go to developer.apple.com
[32:35] and check out these amazing sample code projects.
[32:39] These samples show you how to utilize the various capabilities on visionOS,
[32:43] like how to playback immersive media, create custom environments,
[32:48] utilize custom hand gestures to interact with 3D content,
[32:52] build interactive games, and much more.
[32:57] In fact, there are samples that even demonstrate the capabilities
[33:00] in the latest release of visionOS visionOS 26.
[33:05] I want to talk about some of the newest and the coolest
[33:07] features, alongside showing some inspiring examples that will help
[33:12] you create amazing storytelling experiences with rich 3D content
[33:17] and engaging interactions.
[33:20] I'll start with a quick overview of immersion on visionOS.
[33:24] Then I'll go through some new capabilities in visionOS that can help
[33:27] you create more immersive spatial experiences and interfaces.
[33:34] I'll also show you how you can bring 3D content to life
[33:37] so that it blends seamlessly with the real world surroundings.
[33:41] I'll take you through different ways in which people can interact
[33:43] with 3D content. I'll cover how multiple people can enjoy an immersive
[33:48] experience together using SharePlay.
[33:52] And lastly, I'll go through some cool capabilities for creating
[33:55] spatial experiences for the web.
[33:59] Let's start with a quick overview of immersive scene types.
[34:03] visionOS experiences are made possible using windows volumes and Spaces,
[34:09] and visionOS 26 adds new capabilities to each of these scene types.
[34:14] I want to focus on Windows and Volumes first.
[34:19] When an app is launched on Vision Pro,
[34:21] it opens into a shared space where it exists side by side with other apps,
[34:26] and apps typically start out with a window or a volume,
[34:29] which help people stay grounded to their surroundings
[34:34] while maintaining consistent and familiar interaction patterns.
[34:37] Like these are all windowed apps.
[34:41] With visionOS 26, people can log these windows
[34:44] and volumes to particular locations in their physical surroundings,
[34:48] and the device will remember these positions even after a reboot.
[34:53] Also, windows can be snapped to vertical surfaces,
[34:56] while volumes can be snapped to horizontal surfaces.
[35:01] One cool characteristic of volumes is that they can be looked at from any side,
[35:06] and you can even customize the content based on the direction
[35:08] from which a person is looking at your content. Like in this example,
[35:12] the sidewall fades away when the volume is looked at from the side.
[35:16] So imagine a 3D scene come to life on someone's coffee table,
[35:20] where your audience can explore
[35:22] and interact with your story from multiple angles
[35:25] while your content adapts to their point of view.
[35:29] So that was windows and volumes.
[35:32] Next, I want to talk about Spaces.
[35:34] To give you an idea of this scene type, I want to show you the mindfulness app.
[35:40] It's a meditative experience and Apple Vision Pro
[35:43] when you use a space scene type like this, your app is the only one running.
[35:48] It adds a deeper level of immersion by expanding into three dimensions
[35:52] and filling up the entirety of the room.
[35:55] And you have a lot of different ways to take advantage of this kind
[35:58] of immersion.
[36:00] You can use the mixed style immersion,
[36:02] where your app can blend 3D content with physical space.
[36:06] That way, your app can continue to keep people grounded to their surroundings
[36:10] while offering a deeper level of immersion.
[36:13] Or, you could use progressive immersion that lets people
[36:16] choose an immersion level that fits their experience the best,
[36:19] and they can change that immersion level by turning
[36:22] the Digital Crown on Apple Vision Pro.
[36:26] And there is also an option to completely immerse them using
[36:28] the full immersion.
[36:30] Now there are a couple of interesting additions to immersive spaces this year.
[36:35] Like previously, progressive immersion style was only supported
[36:39] in the landscape aspect ratio.
[36:42] Now, in addition to landscape aspect ratio,
[36:44] progressive immersion style also supports a portrait aspect ratio.
[36:49] This can work really well with your vertical screen content.
[36:53] For example, if you have an existing iPhone experience that showcases
[36:57] the characters from your stories, you can recompile it for visionOS
[37:01] while maintaining its original aspect ratio.
[37:05] The example here on screen is Petite Asteroids.
[37:09] It's a sample project that utilizes the portrait style aspect ratio
[37:13] to take advantage of its vertical design.
[37:16] Later this afternoon, my colleague Nathaniel will show an end to end workflow of how some
[37:20] of the features of this experience were built.
[37:24] Another great addition to visionOS 26 is your immersive space.
[37:28] Content can blend in with system environments,
[37:31] so now your audience can choose to interact with your story in any
[37:35] of the system environments. Like, for example, people can watch
[37:38] immersive content on the moon,
[37:41] and yes, even on Jupiter's moon Amalthea,
[37:43] which is a new system environment in visionOS 26. Six.
[37:47] By the way, isn't that cool?
[37:51] Together, these scene types, windows, volumes,
[37:54] and spaces offer a spectrum of immersion that you can utilize
[37:57] for telling great stories on visionOS.
[38:01] Here's one more example.
[38:03] This is the museum's app that takes advantage of all three scene types
[38:07] to show off historic art and sculpture.
[38:10] While it tells the story behind each of those artifacts through an audio tour.
[38:16] Next, I want to talk about how you can create spatial interfaces that work
[38:20] with these immersive scene types.
[38:24] A great starting point for creating immersive interfaces
[38:27] on visionOS is using SwiftUI.
[38:30] And if you're familiar with building 2D apps on SwiftUI,
[38:34] you can use the same APIs
[38:37] and create rich 3D layouts the same way you're used to.
[38:41] visionOS 26 gives you some new ways to build 3D experiences
[38:45] and make them even more immersive, like the SwiftUI layout tools
[38:49] and viewmodifiers that you may already be familiar with.
[38:53] Have added first class 3D analogs to give your views, depth and a z position,
[38:57] along with some functionality to act on those.
[39:01] A couple that I like to highlight today are the depth,
[39:04] alignment and rotation 3D layout
[39:07] starting with depth alignment.
[39:09] It's an easy way to handle composition for common 3D layouts.
[39:16] For example, a front depth alignment is applied to the name card here
[39:20] to automatically place it in front of the volume containing the 3D model,
[39:24] so any text callouts in your experience can really remain visible.
[39:28] Very simple.
[39:31] Another addition is the rotation 3D layout modifier.
[39:34] Notice how the top airplane model makes way
[39:36] for the middle one to rotate comfortably.
[39:39] Another really smart feature in SwiftUI these kind of features
[39:43] in SwiftUI can come really handy
[39:45] when you take your audience through an interactive, non-linear story.
[39:49] For example, in a non-linear story that has multiple endings,
[39:53] you may want to present text panels alongside a call to action.
[39:57] And based on the viewer's choice,
[39:59] you can decide which of the pre-determined climaxes you want to show them
[40:03] to.
[40:04] Build a feature like this.
[40:05] You need to use presentations in SwiftUI or presentation component.
[40:09] If you are using Realitykit.
[40:11] With presentations, you can enable transient content like this content card.
[40:15] About the trail that shows a call to action at the bottom.
[40:20] You can also display menus, tooltips, popovers, alerts,
[40:25] and even confirmation dialogs alongside your 3D content.
[40:31] Normally, windows and volumes act as containers for your app's UI
[40:36] and its content in shared space.
[40:39] And now a new feature in visionOS 26, called Dynamic Bounds.
[40:43] Restrictions can allow your apps content like the clouds here
[40:47] to peek outside the bounds of the window, or the volume,
[40:51] which can help your content appear more immersive.
[40:55] One great aspect of visionOS 26 is that many
[40:58] of these new features were designed to create tight alignment between SwiftUI,
[41:02] Realitykit, and ARKit,
[41:04] which can make your 3D content
[41:06] and UI elements work in lockstep with each other.
[41:10] For instance, you can have observable entities in Realitykit.
[41:14] And what that means is that your 3D entities in reality kit can send updates
[41:19] to SwiftUI elements. For example,
[41:22] the temperature indicator here can be updated
[41:25] as the 3D hiker's position changes over time.
[41:29] Another example of tight integration between SwiftUI
[41:32] and Realitykit is the new coordinate system that allows you
[41:36] to seamlessly move objects between different scene types.
[41:41] For example, notice how the robot on the right that's within the SwiftUI window
[41:46] in a 2D coordinate space can be brought over to the one
[41:49] on the left that belongs
[41:50] to an immersive space within a 3D coordinate system, all very seamlessly.
[41:57] Switching gears. visionOS 26 also makes interacting
[42:01] with your 3D objects very easy.
[42:03] So if your storytelling experience requires people to pick up
[42:07] and move 3D objects, they can do so using interactions that feel natural
[42:11] and mimic the real world like picking them,
[42:15] changing their position and orientation,
[42:18] scaling them by pinching and dragging with both hands,
[42:21] or even pass an object from one hand to the other.
[42:24] There's no need to implement a complicated set of gestures.
[42:29] You can apply this behavior to objects in your experience
[42:32] in literally one step.
[42:35] You can use the manipulable view modifier if you were building
[42:37] with SwiftUI or if you were using Realitykit.
[42:41] You can add the manipulation component to your 3D entity.
[42:45] It's really that simple.
[42:47] The goal of making these features so simple to adopt was really
[42:50] so that you can keep your focus on the core content
[42:52] of your immersive experience.
[42:55] That brings me to the next topic. 3D content.
[42:59] Let me start with an inspiring example.
[43:02] This is CarAdvice, a special car museum that takes you back in time
[43:07] with some history of vintage cars rendered in beautiful detail.
[43:11] Notice how it starts out with a window and some images,
[43:14] a description of the car alongside a 3D model,
[43:17] and you can drag that 3D model out of that window
[43:20] and into your space to render it in life size.
[43:24] And check out its interiors in great detail.
[43:27] This experience was built with reality Kit, which is a very powerful 3D engine.
[43:36] It gives you complete control of your content,
[43:39] and it seamlessly blends your digital content with the real world surroundings.
[43:45] Realitykit provides a ton of functionality to make your 3D content engaging,
[43:48] like defining the look of your objects, lighting particles,
[43:53] and even adding physics to the objects in your scene.
[43:56] I want to highlight three new features in visionOS
[44:00] in reality Kit that will be very useful for creating immersive experiences,
[44:06] in particular anchoring, environment blending, and mesh instancing.
[44:12] Let's start with anchoring. The example that I just showed you uses anchoring
[44:18] in reality kit to attach the 3D model of a car to a table or a floor plane.
[44:23] To attach your 3D models to real world surfaces,
[44:26] you would need to use a feature called Anchor Entity.
[44:29] In reality Kit, you can think of anchor entities as anchors position position
[44:34] in 3D space that can tether your 3D models to real world surfaces like a table.
[44:40] You can even use anchor entity to filter
[44:42] for specific properties of your anchor.
[44:44] For example, if your app experience is looking for a table
[44:48] with specific dimensions, you can use anchor entity to do that.
[44:52] And once the system finds an anchor matching your criteria,
[44:55] it will Dock the content right onto it.
[44:59] Next, I want to talk about how you can include your virtual content
[45:02] with real world surroundings using environment blending component.
[45:07] Think of 3D characters flying out of the screen and blending in seamlessly
[45:11] with your physical space
[45:12] while the objects in the room occlude them very realistically.
[45:17] You can achieve that kind of effect using the environment blending component.
[45:22] Just to give you an example, check out this virtual tambourine
[45:26] that's getting occluded by the real world ways in front of it.
[45:30] To enable this kind of an effect.
[45:31] All I had to do was add the environment blending component
[45:35] to the virtual tambourine and set it to blend with the surroundings.
[45:39] Very easy.
[45:42] Next up, mesh instancing.
[45:45] In your 3D experience,
[45:46] there are oftentimes scenarios where you need to render hundreds
[45:49] of copies of a 3D object.
[45:51] For example, when you have pebbles on a beach, birds flocking,
[45:55] school of fish swimming, or some magical rock swirling
[46:00] in such scenarios, creating a large number of clones will result
[46:04] in a large memory and processing footprint,
[46:07] especially since the system will have to draw each entity individually
[46:11] while maintaining their position and orientation in space.
[46:15] Mesh instances. Component solves for that problem by using low level APIs
[46:19] to draw multiple copies of the 3D object while maintaining the position,
[46:23] rotation, and scale. You can even customize the look of each
[46:27] of those instances. It's super easy to use,
[46:31] yet an extremely powerful feature in reality.
[46:33] Kit.
[46:34] So those were some of the newest and extremely useful features
[46:37] in reality kit that can help you add interactive content to your stories.
[46:44] Before I move on to the next section, there is one thing I wanted to call out.
[46:48] Reality Kit is just one of the ways in
[46:50] which you can bring 3D experiences to visionOS.
[46:54] There are in fact several other choices. For example,
[46:57] you can bring your own proprietary rendering system
[46:59] to visionOS using Compositor Services framework
[47:02] and draw directly to the displays using metal.
[47:07] Or you could use one of the game engines like unity,
[47:10] Unreal or Godot to bring your existing content to Vision Pro.
[47:15] Here's an experience built by Mercedes Benz to show the various key features
[47:21] of their GLC EV.
[47:24] It's an experience that was built with unity,
[47:28] And it renders the car in beautiful detail.
[47:35] Next, I'll move on to various ways in
[47:38] which you can interact with content on visionOS.
[47:41] Eyes and hands are the primary input methods on Vision Pro.
[47:45] You can navigate entire interfaces based on where you're looking
[47:49] and using intuitive hand motions.
[47:52] And now on visionOS 26,
[47:55] hand tracking is as much as three times faster than before.
[47:59] This can make your apps and games feel very responsive,
[48:02] and there's no additional code needed.
[48:04] It's all just built in.
[48:07] There's also a new way to navigate content using just your eyes
[48:11] called Look to Scroll.
[48:13] It's a nice improvement, a very lightweight interaction that works
[48:16] right alongside scrolling with your hands.
[48:19] And you can adopt this into your apps with APIs, both in SwiftUI and UIKit.
[48:26] Along with hands and eyes.
[48:28] There is a new way to interact with 3D content and visionOS 26.
[48:31] Using spatial accessories.
[48:34] Spatial accessories give people finer control on the input,
[48:38] and visionOS 26 supports two such spatial accessories via
[48:41] the Game Controller framework.
[48:43] First is the PlayStation vr2 sense controller from Sony,
[48:47] which is great for high performance gaming
[48:49] and other fully immersive experiences.
[48:51] It has buttons, joysticks, and a trigger, but most importantly,
[48:56] you can track its position and orientation in six degrees of freedom.
[49:01] The other new accessory is Logitech Muse,
[49:04] and it's great for precision tasks like drawing or sculpting.
[49:08] It has a pressure sensitive tip and two side buttons.
[49:17] One thing I wanted to call out is that you can anchor virtual content
[49:21] to these accessories using an anchor entity in reality. Kit,
[49:25] I spoke about Anchor Entity a second ago
[49:29] and you can do so using reality Kit and Anchor Entity class.
[49:35] And I have an example to demonstrate that
[49:39] this is Pickle Pro from Resolution Games, where you can play
[49:41] a game of pickle ball
[49:43] and have anchored a virtual paddle onto the grip of one of the controllers
[49:47] and the ball onto the other one.
[49:49] So even in a fast paced interaction, such as swinging your paddle
[49:52] to play pickleball, the system can track the controller very precisely.
[49:58] Using these accessories,
[49:59] you can introduce precise interactions into your stories,
[50:02] like using the Logitech Muse as a magic wand
[50:06] or drumming with the PS VR controller.
[50:09] Since both these accessories support haptic feedback,
[50:12] your audience can really feel the interactions
[50:15] as you take them through an action or adventure scene,
[50:18] and it's all supported using the game controller framework alongside Realitykit
[50:22] and ARKit.
[50:25] All right, next let's talk about SharePlay
[50:29] using SharePlay.
[50:30] Multiple people can go through your immersive storytelling experience together,
[50:35] and the way people see each other in a shared experience
[50:38] in visionOS is using spatial personas.
[50:42] Spatial personas are your authentic spatial representation
[50:45] when you're wearing the Vision Pro, so other people can see
[50:49] your facial expressions and hand movements in real time.
[50:55] In visionOS 20, spatial personas are out of beta
[50:58] and have a number of improvements to hair complexion, expressions,
[51:02] representation and more.
[51:06] Also in visionOS 26, SharePlay
[51:08] and FaceTime have a new capability called Nearby Window Sharing.
[51:12] Nearby window sharing lets people located
[51:15] in the same physical space share an app and interact with each other.
[51:20] This is defined by rock, paper, reality.
[51:22] By the way, it's a multiplayer tower defense game,
[51:25] and it comes to life right there in your space.
[51:29] And all of this starts with a new way to share apps.
[51:32] Every window now has a share button next to the window bar,
[51:36] and giving it a tab shows the people nearby
[51:38] so you can easily start sharing with them.
[51:42] The shared context isn't just for those in the same room, though.
[51:46] You can also invite remote participants via FaceTime,
[51:50] and if they are using Vision Pro, they'll appear as special personas,
[51:54] but they can also join using an iPhone and iPad or a mac.
[51:59] SharePlay is designed to really make it easy for you
[52:02] to build collaborative experience across devices.
[52:06] Let me show you an example.
[52:09] This is DeMeo, a cooperative dungeon crawler from Resolution Games
[52:13] that's really fun to play with a group.
[52:17] One of the players here is having an immersive experience using Vision Pro,
[52:22] and our friends have joined in on the fun on an iPad and from a Mac.
[52:26] So that's SharePlay.
[52:30] Next, I'll show you some cool features with spatial web that can enable you
[52:34] to take your storytelling experiences online.
[52:38] Safari on visionOS 26 brings in support for a variety of spatial media formats.
[52:44] So in addition to displaying images and 2D videos in Safari,
[52:47] you can also add support for spatial videos in all of the supported formats,
[52:52] including Apple Immersive Video.
[52:55] And you can do that by simply using the HTMLMediaElement.
[53:00] Alongside spatial media,
[53:02] you can also immerse your audience inside a custom environment
[53:05] using another feature in Safari called Web Backdrop.
[53:09] The example shown here is an immersive environment from
[53:12] the Apple TV show severance.
[53:17] Another cool feature is that you can embed 3D models within
[53:20] a web page using the HTML model element,
[53:25] and you can even drag that model out and bring it into your space.
[53:29] These features are really useful when you deploy
[53:32] your immersive stories to the web.
[53:35] I covered a lot today.
[53:37] I showed you how you could make your experiences more immersive
[53:40] with 3D content. I showed you how
[53:43] to make them more engaging using spatial interfaces and enhanced interaction,
[53:48] how multiple people can experience your story simultaneously using SharePlay,
[53:53] and even take those stories online with the latest additions to Spatial Web.
[53:58] Together, these features make it very easy for you to tell compelling stories
[54:02] on Apple Vision Pro.
[54:04] But visionOS 26 offers many more features that I couldn't get to today.
[54:09] Again, one more time.
[54:12] Don't take my word for it.
[54:14] Just go to Developer.apple.com and if you haven't done so already,
[54:18] please check out the WWDC sessions on visionOS.
[54:22] They cover everything from enhancements to using metal with compositor services
[54:27] to updates to SwiftUI enhancements to reality kit support
[54:31] for third party accessories.
[54:33] The new video technologies, and so much more.
[54:37] And with that, I'll hand it back to serenity.
[54:39] Thank you.
[54:46] All right. So we've got a lot of information to digest there.
[54:49] So we're going to take a quick break so you can digest this digest
[54:52] some croissants have a little coffee and we'll be back in about ten minutes.
[54:55] See you back.
[54:58] All right. Welcome back from break, everybody.
[55:02] Hope folks got some coffee, some croissants, some conversation,
[55:06] all the important C's.
[55:08] As folks start to come back,
[55:10] I want to tell you a little bit about our next presenter.
[55:13] so Elliot works with creators
[55:15] to help them realize their Apple Immersive video dreams,
[55:19] hopes and all of that fun stuff.
[55:21] He's going to come out here and talk to you a little bit
[55:24] about the possibilities of creating content
[55:26] with immersive formats like Spatial Video, Apple Immersive Video, and App Nap.
[55:33] Elliot, take it away.
[55:37] Thanks, Auntie.
[55:43] Good morning folks. It's great to be here.
[55:47] My name is Elliot and I help creators bring to life their spatial
[55:51] and immersive projects for Apple Vision Pro.
[55:54] I picked up my first 360 camera many moons ago,
[55:59] but my journey with spatial video
[56:01] and Apple Immersive Video began a little over four years, and since,
[56:06] I've directed and produced some of our exciting Apple Immersive titles.
[56:12] More recently, though,
[56:14] I've been supporting some incredibly talented independent creators
[56:18] as they bring their own stories to Apple Vision Pro,
[56:22] whether that's through Apple Immersive Video or Spatial Gallery.
[56:27] And in fact, I think I can see a few familiar faces,
[56:31] so maybe it's a good time just to say hello.
[56:35] You know. Pioneering new storytelling methods, new formats,
[56:40] new technologies is always an industry wide effort.
[56:43] And so it's awesome to see so many of the immersive,
[56:47] creative community here with us today.
[56:49] And not forgetting those of you joining us online all over the world.
[56:54] I can't wait to meet more of you, hopefully later today.
[56:58] Hear more about your projects and how your productions are going.
[57:02] And speaking of those productions, I wanted to share a little thought.
[57:09] Whilst supporting creators as they bring their stories to Apple Vision Pro.
[57:13] There's always one question that comes up right at the start of every project,
[57:18] and it didn't matter if it was here on submerged with a complex studio shoot
[57:23] with underwater filming,
[57:26] or maybe a simple spatial capture with just one subject,
[57:30] like here with RTX spatial gallery posts.
[57:34] It was always the same question and it went something like this.
[57:39] Usually, okay, this is really cool, but where do I actually start?
[57:47] And so today I want to do as much as I can to help you get started.
[57:53] Now we have a packed event for these types of technologies full of lots
[57:57] of deep dives tomorrow for example.
[58:00] So you'll get to know everything you need to know. But in this session,
[58:03] I want to focus on what the foundations that Apple use are
[58:07] when we create compelling and powerful linear media stories for Vision Pro.
[58:14] First, I want to touch on how you can design your projects for difference.
[58:19] We'll look at how you choose formats and create differentiation in your story.
[58:26] Then I want to introduce you to what I like to think of
[58:29] as the creative superpowers of spatial and immersive mediums presence,
[58:35] authenticity, proximity, and connection.
[58:42] And who knows, I may even introduce you
[58:44] to a mysterious little side project that I'm in the works on.
[58:48] But more on that later.
[58:51] Let's dive in with how we can design our immersive stories for difference,
[58:55] and keep that in mind
[58:58] when setting out designing Apple Immersive media for Vision Pro,
[59:03] one of the most important questions you can ask is why choose
[59:07] immersive for this project?
[59:10] Because today there are so many incredible storytelling formats to choose from.
[59:15] From the simple but effective like books,
[59:18] the traditional flat screen film
[59:20] and TV perhaps where most
[59:22] of us get our favorite content today there's Podcasts,
[59:26] where just audio alone can take us to new worlds and immerse us.
[59:31] And there's even theater with its power
[59:34] to create a shared human experience that's live.
[59:38] The most important part of choosing immersive media presentation is
[59:42] to make sure that your story is the right fit for it.
[59:46] That, compared with all these other formats, when told on Apple Vision Pro,
[59:50] it's the best and the most compelling version of it.
[59:54] If you feel this, so will your audience.
[59:59] And so when it comes to immersive formats,
[01:00:02] there's really been no better time to start creating.
[01:00:06] So whether you're just getting started in your career
[01:00:09] or perhaps you're a seasoned professional working in a studio,
[01:00:13] we're in this really exciting moment where there's now an immersive tool
[01:00:17] for every type of story, creator and ambition,
[01:00:23] just like Tim showed us,
[01:00:25] we've now got an incredible choice of formats covering different types
[01:00:30] of immersion, presentation and application.
[01:00:35] But tools alone can't bring our stories to life.
[01:00:38] So it's worth considering each of these formats
[01:00:41] and what their creative potential could be for you, your stories,
[01:00:45] and your projects. Ambition.
[01:00:49] Maybe you want to capture something genuine, a real moment,
[01:00:53] but with a sense of depth.
[01:00:55] But that said, you don't want to dive in at the deep end of 3D filmmaking
[01:00:59] to make it work. That's where spatial really shines.
[01:01:03] It's a great way to explore how dimension can pull people into your stories,
[01:01:08] whether that's for a short film or you just need a simple
[01:01:11] and approachable capture setup.
[01:01:15] Working with 180 and 360 can be fantastic,
[01:01:19] especially if you're creating immersive experiences from
[01:01:22] footage that perhaps you already have.
[01:01:25] It's perfect for when full immersion is essential,
[01:01:29] like you're producing an educational experience.
[01:01:31] Or perhaps you want to bring someone inside a travel story.
[01:01:36] Or maybe, just like it's crossed everyone's minds at some point,
[01:01:41] you want to capture an extreme sport from a truly intense point
[01:01:46] of view perspective. And with immersive presentation, well,
[01:01:50] then something like wide Field
[01:01:52] of View using App Nap would be a great choice for that.
[01:01:57] And if you're ready to tell a truly cinematic story,
[01:02:01] one where presence and incredible detail become part of the language
[01:02:05] of storytelling than Apple Immersive could be the perfect choice.
[01:02:10] It's built for creators who want professional quality,
[01:02:13] advanced industry workflows,
[01:02:15] and a way to tell stories that simply didn't exist before.
[01:02:21] Of course,
[01:02:23] your format choice is also going to depend
[01:02:26] on where your audience find your stories.
[01:02:30] So if you can, it's important to choose your distribution as early on
[01:02:34] in the project as possible.
[01:02:37] That could be here on the App Store building an app,
[01:02:41] and it's with an approachable way to create a bespoke experience,
[01:02:46] perhaps one that brings your immersive videos together
[01:02:49] with interactive 3D elements.
[01:02:52] It's a powerful way to design for branded experiences or enterprise,
[01:02:56] or even just custom experiences that feel totally unique.
[01:03:01] Or if your goal is to reach as many people as possible as quickly as possible,
[01:03:06] then you could stream your film directly through Safari
[01:03:09] on visionOS 26. It's a fast
[01:03:12] and effective way to share immersive stories with a wide audience.
[01:03:16] No app build required,
[01:03:20] and one I'm really excited about. You could upload and share
[01:03:22] your work directly on Vimeo.
[01:03:24] It's a great option for
[01:03:26] when self-hosting might not be practical within your scope,
[01:03:29] such as those working on educational, cultural, or perhaps public projects.
[01:03:36] And if you are a professional network
[01:03:38] or studio where we're continuing to support the distribution
[01:03:42] of the highest quality Apple Immersive Video through the Apple TV app
[01:03:46] and Federation, it's the best way to deliver premium Apple Immersive stories
[01:03:51] to audiences all around the world.
[01:03:56] Whatever your distribution plans are,
[01:03:58] it's important to remember that the audience expectations are very high
[01:04:04] to truly capture their attention.
[01:04:06] Your stories need to stand apart and offer something that feels different,
[01:04:10] something that makes people want to explore new forms of entertainment.
[01:04:16] So be it for scripted entertainment like here with submerged or non-scripted,
[01:04:22] like Canal Plus's documentary tour de force,
[01:04:26] or even enterprise experiences like the training app flight site by Rogue Labs.
[01:04:32] Make sure your story feels different in immersive formats.
[01:04:37] Audiences expect more than just a new view.
[01:04:40] They expect a new feeling.
[01:04:42] And to deliver that, you're going to have to ensure that your story
[01:04:46] has differentiation.
[01:04:49] For example, I'm a little bit of a nature buff,
[01:04:51] and I've seen lots of natural history documentaries on the TV.
[01:04:55] And I don't know about you, but diving with sharks and wildlife.
[01:04:59] Episode two felt completely different.
[01:05:02] It wasn't just another documentary.
[01:05:04] It gave me a chance to genuinely feel what it would be like
[01:05:07] to swim alongside sharks, to share a space with them.
[01:05:12] And that's not something we can get on TV or even at an aquarium.
[01:05:18] It's only possible through immersive video experiences.
[01:05:24] Now, these new formats have introduced storytelling tools
[01:05:28] that have changed how we can create
[01:05:33] and how audiences can connect.
[01:05:36] But discovering how you can use them isn't always obvious.
[01:05:42] When the teams at Apple set out several years ago,
[01:05:45] they expected the true power of the medium to be
[01:05:49] in teletransportation the idea that you could take anyone,
[01:05:54] anywhere in the world instantly.
[01:05:57] They could take you, for example, to the northernmost reaches of Norway,
[01:06:02] the Lofoten Islands. The landscapes were breathtaking.
[01:06:06] You could see the wind sweeping over the summits,
[01:06:09] the waves breaking gently on the ocean.
[01:06:14] And with Apple Immersive Video,
[01:06:15] you could even see the horizon in remarkable detail.
[01:06:20] But in trying to tell a story,
[01:06:22] it was clear that there had to be something deeper.
[01:06:26] After a wee while of looking around,
[01:06:28] it felt a little bit like looking at the front of a postcard.
[01:06:32] The feeling of immersion alone wasn't quite enough.
[01:06:37] That's why in boundless you don't just travel to the Lofoten Islands,
[01:06:42] you spend time there with those that make it their Playground meeting
[01:06:47] and surfing alongside what I think are some pretty brave souls
[01:06:52] in wildlife. For example, you don't just see the rainforest of Borneo's region,
[01:06:58] you meet those that call it their home.
[01:07:01] You get to play, share glances that feel unmistakably human.
[01:07:07] And if you're lucky, you might even get a little scratch on the cheek.
[01:07:12] If you look closely at the heart of these experiences and what sets them apart.
[01:07:19] You'll find some key foundations that are repeated.
[01:07:22] And these are the same foundations we're going
[01:07:25] to be talking about today presence, authenticity, proximity and connection.
[01:07:36] As you bring your immersive or spatial stories to life,
[01:07:40] these elements can become the building blocks
[01:07:43] of what makes your experience delightful
[01:07:45] and meaningfully different for your audience.
[01:07:49] You can think about them as your creative superpowers.
[01:07:53] But as I'm sure all the immersive heroes amongst you know, with great power
[01:08:01] comes great responsibility.
[01:08:04] So let's keep that in mind as we look at each one a little bit more carefully.
[01:08:12] Rather than just show you the final result, though,
[01:08:15] I'd love to bring you along on the journey to share what it takes on how
[01:08:20] to bring these foundations to life in your own projects,
[01:08:24] and maybe some of the new considerations and responsibilities
[01:08:27] that come with leveraging them.
[01:08:29] So with that, I want to introduce you to a little side project of mine.
[01:08:34] I'm exploring what's possible to bring to life.
[01:08:37] Are we sci fi short film I've been wanting
[01:08:39] to make using Apple Immersive Video based in a mysterious planet.
[01:08:45] It's about a friendly astronaut's wacky adventures through
[01:08:48] a shimmering desert landscape.
[01:08:51] And who knows, maybe even some mysterious creatures too.
[01:08:56] Now, alien planets and spaceships are pretty expensive, right?
[01:09:02] So we're going to be using Pre-visualization or previs
[01:09:06] and hear how it's shaping up so far.
[01:09:09] We've got our astronaut friend what looks to be their spaceship,
[01:09:13] and it looks like we've landed in a mysterious desert.
[01:09:17] Perfect.
[01:09:18] Now, whilst this is just my pet project,
[01:09:21] sadly it is one of the best ways that I can show you what I
[01:09:25] and the team have learned over the past few years.
[01:09:28] So we'll be seeing more of our friend in just a moment.
[01:09:31] But for now, let's dive in to the first Foundation
[01:09:35] presents.
[01:09:39] With spatial and immersive formats on Apple Vision Pro,
[01:09:42] your audiences can experience your story as if they were right there
[01:09:47] at the moment it was captured.
[01:09:50] And that changes everything,
[01:09:51] because the viewer can now feel present
[01:09:54] and a new set of creative considerations come into play.
[01:09:59] No longer are you directing stories for a flat, rectilinear screen.
[01:10:03] In that world, every frame had edges
[01:10:07] and filmmakers had complete control over what the audience could see.
[01:10:11] Every shot, every cut designed to guide the attention
[01:10:16] of the audience inside a fixed window.
[01:10:19] But in immersive storytelling, that frame disappears.
[01:10:25] You're now presenting within a boundless space a volume where
[01:10:30] once what was just a camera has now become the audience.
[01:10:34] The eyes of all of your audiences,
[01:10:37] with the power of presence,
[01:10:39] you now have access to some fundamental Mental differences
[01:10:42] from traditional flat screen video production.
[01:10:46] Human peripheral vision, for example,
[01:10:49] and accurate scale and depth.
[01:10:52] And together, these allow your audience to experience a place
[01:10:55] or a story as if they were really there.
[01:11:00] Presence can enable you to create a deeper connection with your audience.
[01:11:04] They can sense the pressure, feel the atmosphere.
[01:11:07] But most importantly, they also feel like they're truly part of it.
[01:11:11] The NBA All Star Weekend film is a great example of this.
[01:11:15] It doesn't just show you what happened.
[01:11:17] It lets you feel what it was like to be there.
[01:11:22] Now, this type of new experience is one that can be experienced physically
[01:11:27] and emotionally. And unlike film, TV, or even theater,
[01:11:32] you can now take your audiences anywhere.
[01:11:36] And we call this high fidelity of presence.
[01:11:40] It's fundamentally new to both audiences and creators.
[01:11:45] But how do we create presence and how do we craft it?
[01:11:50] Well, a great place to start with that is composition,
[01:11:54] crafting the basics of the scene that our audience will visit and be a part of.
[01:12:00] Let's see what that looks like in practical terms though.
[01:12:04] It's time to bring in our sci fi project,
[01:12:06] and I'm going to begin by establishing an opening shot.
[01:12:12] This will look pretty similar to anyone
[01:12:14] who spent time in traditional filmmaking, but remember, in immersive formats,
[01:12:20] that familiar frame is now unbounded.
[01:12:23] There is no single point of view.
[01:12:26] The first place we'll see that difference is on the camera monitor itself,
[01:12:31] because it won't look like this.
[01:12:34] Instead, it will look like this.
[01:12:37] And in practice, this is the same image presentation you'd see
[01:12:41] when using an immersive camera,
[01:12:43] just like the Blackmagic Ursa Immersive Camera, for example.
[01:12:47] That's the one I'm hoping to use. It's the exact view you'd see
[01:12:51] on the onboard camera monitor.
[01:12:54] You'll notice a few key things here.
[01:12:56] The image is now a one by one aspect ratio.
[01:13:00] Around the edges you'll notice a little bit of compression, right?
[01:13:03] Objects that should be straight are now distorted,
[01:13:06] and across the entire frame you can see a full 180 degree scene.
[01:13:14] But this new perspective is only half of the puzzle.
[01:13:18] Because just as important as how we see this on
[01:13:22] on set is how our audience will see it.
[01:13:26] And for exactly the same composition.
[01:13:28] This is how our audience would see it in Vision Pro.
[01:13:33] Here you'll notice a few differences, such as the edges of our view,
[01:13:38] are softly feathered.
[01:13:39] That creates a natural sense of focus.
[01:13:42] The image is now perfectly rectilinear.
[01:13:45] There's no distortion or curvature, and most importantly,
[01:13:50] the viewer's field of view stays focused until they move their head
[01:13:55] and explore the scene.
[01:13:59] When we view them side by side,
[01:14:01] you can really see how big that difference is and what we need to think about
[01:14:06] when we're on location.
[01:14:07] With immersive content, we're no longer just framing a shot.
[01:14:11] We're responsible for managing a viewer's agency inside a 360 degree world.
[01:14:18] So what's the best way to compose with these considerations?
[01:14:23] Well, let's take a look at what we have.
[01:14:27] Here's the scene I'm working with. I've framed up
[01:14:30] on our slightly confused astronaut,
[01:14:33] perhaps wondering what brought them to crash upon the planet
[01:14:36] and their ship to fail on them.
[01:14:38] But I've composed this scene using traditional techniques, right?
[01:14:42] The rule of thirds balances out the frame.
[01:14:44] I've lowered and tilted the camera to make the shot feel more dynamic
[01:14:48] and interesting, perhaps even cinematic.
[01:14:52] But I can already see a few of you seasoned,
[01:14:55] immersive filmmakers wincing in the audience
[01:14:57] because whilst this looks great here on our camera monitor,
[01:15:01] things are about to look very different
[01:15:03] when we step inside the audience's view.
[01:15:06] And in Apple Vision Pro, the audience would experience this pretty differently.
[01:15:11] That exact same composition now leaves them staring at,
[01:15:16] well, nothing really.
[01:15:20] There are going to be unsure
[01:15:22] on perhaps where they're looking or even what they're looking
[01:15:24] at, and it could take several seconds for them to explore the scene
[01:15:28] and finally discover that focal point of the story.
[01:15:31] Those are seconds. They're not going to be looking at our astronaut,
[01:15:34] the ship, or even thinking about the story I'm trying to tell.
[01:15:39] Combined with unnatural camera height and the tilt.
[01:15:43] Also, this could make for a pretty disorientating scene.
[01:15:47] So how can we improve this?
[01:15:51] Well, first we're going to want to be careful about relying
[01:15:55] on rectilinear framing techniques.
[01:15:57] That might be approaches like balancing the frame with waiting
[01:16:01] or using overlay grids like the rule of thirds.
[01:16:05] Yes, even Fibonacci's golden ratio might not help you here.
[01:16:13] And inconsistent camera angles.
[01:16:15] They can feel pretty disorientating and disturb that sense of presence.
[01:16:20] With immersive cameras, we need to get comfortable with a different approach,
[01:16:24] one that's built around space, distance,
[01:16:27] and how people actually experience the world.
[01:16:32] So instead I'm going to compose this shot using depth and dimension.
[01:16:37] By using distance and parallax,
[01:16:39] we can guide the audience's eye through the space instead
[01:16:43] of across a rectangle, and in the end,
[01:16:45] we can end up with results that still feel cinematic.
[01:16:49] Let's check it out
[01:16:51] for this composition.
[01:16:53] I started by backing the camera away to create a stronger sense of depth.
[01:16:58] In the foreground, we've got this large rock.
[01:17:01] It relieves our eyes into the mid-ground,
[01:17:04] and there you'll find our astronaut in the background.
[01:17:07] We have a few cactus to anchor the environment.
[01:17:13] You'll also notice the horizon is now level,
[01:17:15] and that matches our audience's natural expectations.
[01:17:19] And the camera height aligns with the eyeline of our astronaut.
[01:17:24] So we feel like we're present with them, like we're together in the same space.
[01:17:31] Now, this looks pretty flat on this screen here,
[01:17:34] but if I move the camera a little bit, you'll see that depth come to life.
[01:17:39] This setup lets us use stereoscopic depth to guide the viewer's eye right
[01:17:44] into the scene. For Apple Vision Pro
[01:17:48] and in Vision Pro, the audience's perspective finally feels right.
[01:17:53] We're immediately drawn into the space
[01:17:55] and our attention goes exactly where it should.
[01:17:58] It's clear what's happening, and we can instantly feel present in the moment,
[01:18:02] with our astronaut just looking a little sorry for himself.
[01:18:07] And if we add a little simulated parallax to mimic the 3D effect of being
[01:18:12] in device, you can see how proximity of the rocks
[01:18:15] and the distance cacti naturally guide our eyes right towards
[01:18:19] the middle of the scene.
[01:18:24] Here we're using depth itself as a compositional tool,
[01:18:28] but techniques like leading lines
[01:18:30] or concentric circles would equally have worked as well.
[01:18:35] Nice. So there's our first shot in the bag,
[01:18:38] and at least when we do this for real, I hope I'll know exactly what I'm doing
[01:18:43] and hopefully that will make some producers happy.
[01:18:46] But for your own spatial and immersive projects,
[01:18:49] think about how strong composition can help build a true high fidelity
[01:18:54] of presence, one that draws your audience in and keeps them there.
[01:19:00] And as you do remember,
[01:19:03] watch out for rectilinear traditional techniques like rule
[01:19:07] of thirds, camera tilt instead.
[01:19:10] Adapt your approach for immersive capture and prioritize depth and layers.
[01:19:16] And lastly, always consider the perspective of the audience.
[01:19:22] The only people who will see your film as a fisheye
[01:19:26] on a flat review monitor is you and your team.
[01:19:32] And if you're looking for some great examples of this high fidelity
[01:19:36] of presence, I'd recommend checking out wildlife,
[01:19:39] especially the elephants episode.
[01:19:41] It's a beautiful example of presence that creates empathy and emotion.
[01:19:46] And for spatial video, the Arthrex winter climbing clips are very powerful.
[01:19:51] Their high presence and they also play with verité capture techniques,
[01:19:55] so they're pretty authentic.
[01:19:58] And speaking of authenticity, our next foundation is authenticity.
[01:20:03] So let's look at it
[01:20:06] with spatial video and Apple Immersive Video.
[01:20:10] We now have the opportunity to present stories
[01:20:13] with unprecedented amounts of authenticity.
[01:20:17] We can achieve that because as we've just explored, we're now capturing depth
[01:20:23] and scale.
[01:20:25] And in the case of Apple Immersive Video, we're also capturing lifelike acuity.
[01:20:31] So whether your story is scripted, a live performance,
[01:20:34] or perhaps a documentary moment in Vision Pro,
[01:20:38] you're going to sense a subject as if you're meeting them in person,
[01:20:43] surrounded by a full 180 degree scene,
[01:20:46] complete with all the tiny details that make it real.
[01:20:51] And this opens up pretty new,
[01:20:53] exciting opportunities like presenting non-scripted moments just like here
[01:20:57] in ice diving as part of adventure
[01:21:01] through Ant's body language alone.
[01:21:04] We can sense the genuine pressure of the moments before his world record dive.
[01:21:08] There's no editorialization needed.
[01:21:12] And when he begins that dive,
[01:21:14] there is no question about the scale of what he's undertaking.
[01:21:18] As we swim with him, we can perceive the scale
[01:21:20] and distance of that world record being set before our own eyes.
[01:21:27] Authenticity in immersive formats gives us the opportunity
[01:21:31] to tell powerful stories that now feel true to life,
[01:21:36] but to make sure we don't trip up on using this power.
[01:21:39] There are some things we'll want to consider carefully. One thing
[01:21:43] in particular, and that's creative motivation.
[01:21:47] So let's look at what that means in practical terms
[01:21:51] are it appears our astronaut is getting to work on some repairs
[01:21:55] on their spacecraft. So let's plan the next shot.
[01:22:00] And this is what I'm thinking. With this shot we can see the nose cone of the
[01:22:04] of the spaceship open, and our astronaut is busy with their computer console.
[01:22:09] We're going to be able to follow the entire repair process perfectly.
[01:22:13] And I think the audience are going to love it.
[01:22:16] But there's an important consideration, right?
[01:22:19] We can see everything.
[01:22:23] When we look at this audience's perspective,
[01:22:25] we can see everything inside the spacecraft, even the buttons,
[01:22:30] the wiring, every tiny detail.
[01:22:33] And if my motivation is to make this a realistic moment,
[01:22:37] then our astronaut can't fake it.
[01:22:40] They're going to have to actually perform a real repair.
[01:22:44] They're going to need the right tools.
[01:22:46] They're going to need to move those tools correctly,
[01:22:49] perhaps remove some wiring, reconnect intergalactic capacitors.
[01:22:54] Suddenly it's all becoming very real,
[01:22:56] and getting some creative license here is a little harder to find
[01:23:02] with the power of authenticity.
[01:23:04] It's important to recognize how artifice can sometimes
[01:23:08] undermine both your story and the immersive experience.
[01:23:14] Now, considering artifice isn't new in filmmaking,
[01:23:17] but to the to the degree that we have to consider it in immersive,
[01:23:22] it absolutely is
[01:23:24] like we've just discussed, it's now possible to see even the tiniest details,
[01:23:30] like the subtle twitch
[01:23:31] of a contributor's body language that perhaps tells the audience
[01:23:35] that they're nervous in front of the camera,
[01:23:38] or how close someone is to real danger.
[01:23:41] Important, perhaps, if you're attempting to up the stakes
[01:23:45] and produce something that feels more dangerous than it is,
[01:23:48] audiences can now tell how large or small a character really appears to be.
[01:23:56] And if you want them to sense something as fast,
[01:23:59] then you're going to have to move the camera just as fast as you want it to be.
[01:24:05] These new realities challenge us as filmmakers
[01:24:08] to think carefully about how we editorialize and sensationalize our stories.
[01:24:14] We might not be able to use smoke
[01:24:16] and mirrors in the same way we have before to keep authenticity.
[01:24:19] We can't just rely on Foley sounds or zooms
[01:24:23] or fast cuts in the edit to cover us.
[01:24:26] So how can we ensure that we keep this scene authentic
[01:24:31] and avoid undermining our story?
[01:24:34] Well, I found it easier to get started
[01:24:37] with these new mediums by carefully selecting your subject.
[01:24:44] And making sure that they're showing authentic skills and performances.
[01:24:51] So in the case of our repair,
[01:24:54] I'm going to keep it simple and focused on the computer console.
[01:24:59] And I'm also going to make sure that our astronaut has enough time
[01:25:03] to rehearse it properly.
[01:25:04] That way when we roll, they'll know exactly what to do.
[01:25:11] Now, while what's in front of our camera is essential
[01:25:16] to establishing authenticity.
[01:25:18] Preserving that authenticity means thinking about something else carefully.
[01:25:24] And that's audience agency.
[01:25:28] Specifically, we need to consider their agency with the spatial
[01:25:32] and immersive content that we have.
[01:25:33] Our audience can now look anywhere whenever they choose to.
[01:25:39] As a result, as filmmakers,
[01:25:41] we're now sharing that storytelling process with our audience.
[01:25:46] We're meeting them in the middle. And in pursuing authenticity,
[01:25:50] that becomes a new responsibility.
[01:25:53] And it's one I'm going to try to keep front of mind as we shape our next scene.
[01:26:00] I want to surprise both our astronaut
[01:26:03] and our audience with the arrival of this slightly curious looking creature.
[01:26:08] But in practical terms,
[01:26:10] how will this affect our audience's agency
[01:26:14] and my ability to keep that sense of surprise?
[01:26:18] I want our alien to pop up from the rock behind there on the right hand side,
[01:26:22] just enough to give our astronaut a little fright.
[01:26:25] Now, in traditional filmmaking, it might make sense for me
[01:26:28] to exaggerate this in the moment with something like a quick pan like this.
[01:26:34] That way we can show the audience what's really happening
[01:26:38] and maybe give them a little fright as well.
[01:26:40] But in spatial and immersive storytelling,
[01:26:43] I need to remember that the camera is the audience.
[01:26:47] And I don't know about you, but the idea of someone grabbing my head
[01:26:50] and forcing me to look at something doesn't sound very pleasant.
[01:26:54] It's a sure way to break both agency and authenticity.
[01:26:58] So it's something I'll probably want to avoid.
[01:27:01] So how do we fix it? Well,
[01:27:04] one approach is by giving some of that storytelling agency back
[01:27:08] to the audience.
[01:27:10] To do that, we can let the audience discover the creature for themselves.
[01:27:15] That way, they'll feel like they've noticed something that our astronaut
[01:27:19] hasn't. And that moment will feel genuine and entirely of its own.
[01:27:24] We'll keep the camera positioned pretty much exactly where it was,
[01:27:28] but we'll meet the audience in the middle by using Spatial Audio
[01:27:32] to guide their attention to the event.
[01:27:34] Just like this.
[01:27:38] Now, here on the screen, that might not seem all that exciting,
[01:27:42] but in Apple Vision Pro,
[01:27:44] the audience gets a chance to look over their shoulder and discover
[01:27:47] something delightful, if a little strange.
[01:27:50] Like this.
[01:27:55] With this approach, we're preserving the audience's agency, and in doing so,
[01:27:59] making the story feel more authentic and more immersive.
[01:28:05] So as you're pursuing your own authenticity.
[01:28:09] Consider your motivation as a creator and the agency of the audience.
[01:28:17] Watch out when introducing artifice or heavily producing a story and
[01:28:22] when working with talent, choose them carefully,
[01:28:24] prioritizing authentic skills and behaviors
[01:28:29] and always think through your creative motivation.
[01:28:36] Do what you can to preserve the agency of the audience.
[01:28:42] There are moments in Canal+ latest experience tour de force
[01:28:46] that I think do this perfectly,
[01:28:48] especially when we get to celebrate with Johan as he sprays you
[01:28:51] in the face with champagne.
[01:28:53] It feels so honest and so real, and it was exactly like being there in person.
[01:28:58] So go check it out if you haven't.
[01:29:02] Okay, so we've talked about presence and authenticity,
[01:29:06] But underpinning both of these is the concept of proximity.
[01:29:12] One of the most powerful foundations of spatial
[01:29:16] and immersive media is the ability to make our audiences feel physically close
[01:29:21] to both you and your stories and your characters.
[01:29:26] With that, filmmakers can now give audiences the chance
[01:29:29] to experience moments that they might never do otherwise.
[01:29:32] Just like here in Open Hearts from the weekend where audiences
[01:29:36] sit opposite their favorite artists to experience an intimate music performance
[01:29:40] and a story unfold.
[01:29:43] Using proximity allows you to craft stories that are felt
[01:29:47] as personal experiences
[01:29:49] and could even be remembered as memories, not just a video.
[01:29:55] But how can we establish proximity?
[01:29:58] Well, that's going to start with camera distance.
[01:30:02] With the introduction of this perceived physical space between your audience
[01:30:07] and the story. You now need
[01:30:08] to think about proximity very differently than how filmmakers have before
[01:30:14] in traditional flat screen filmmaking.
[01:30:17] We zoom in and enlarge the image to bring the viewer a greater sense
[01:30:22] of proximity, perhaps a moment of intensity.
[01:30:26] But with immersive and spatial, we often have to think about fixed lenses.
[01:30:31] So we'll want to think about using physical space instead,
[01:30:35] and how it corresponds to the scene that we're trying to create.
[01:30:42] But what do I mean by relative space?
[01:30:45] Well, to show you, I'm going to ask Sarah to join me on stage.
[01:30:49] Sarah is one of our incredible directors.
[01:30:56] In our day to day lives,
[01:30:58] we're all used to different kinds of space
[01:31:00] and the proximity that comes with them.
[01:31:04] Right now, Sara and I are about 25ft apart.
[01:31:08] And that's a familiar space for public space, like an airport.
[01:31:12] Here, Sara and I could walk past each other
[01:31:16] and we might not even notice one another.
[01:31:20] If Sara and I step in a little bit closer together.
[01:31:23] Let's say to around 12ft,
[01:31:25] we'd be in what many people would call professional space.
[01:31:29] Here, we'd likely know each other's names,
[01:31:32] but we might not be ready to invite each other to our birthday parties. Sorry,
[01:31:36] Sara. All right,
[01:31:39] then, if we come even closer together, perhaps to around six feet,
[01:31:44] this is likely to be a private space.
[01:31:47] Let's say it's a friend's house where Sara
[01:31:49] and I can be comfortable in each other's spaces.
[01:31:54] And finally, if Sara and I step even closer together,
[01:31:58] let's say less than an arm's reach.
[01:32:01] This is what we would call personal space.
[01:32:05] And this is the type of proximity that we usually reserve for our close friends
[01:32:09] and our loved ones.
[01:32:11] Now, Sarah and I, we've been on a few intense shoots together,
[01:32:14] so we're pretty comfortable in this space. But if we hadn't met before,
[01:32:18] this would be pretty uncomfortable, to say the least.
[01:32:21] Thanks, Sarah. You're welcome.
[01:32:22] Thank you.
[01:32:28] Now, while Sarah and I could move across the stage here today,
[01:32:32] these types of relative spaces are still important to consider
[01:32:35] when you are crafting your stories.
[01:32:38] Because in immersive and spatial experiences,
[01:32:41] your audiences can't simply step back if they feel uncomfortable
[01:32:46] cutting to a new shot.
[01:32:48] That someone to show someone that you've never seen before
[01:32:51] and they're inside your personal space staring at you is likely going
[01:32:56] to feel uncomfortable.
[01:32:58] Or may end up leaving the experience altogether if that happens.
[01:33:04] So let's take a look at how we can use these considerations.
[01:33:10] Are it looks like our alien is becoming a little bit more confident. So
[01:33:14] in this next shot I want to introduce them to the audience properly.
[01:33:18] It would be rude not to. I also want
[01:33:21] to make sure that we really get a sense of who our alien is.
[01:33:25] So I'm going to say something that I'm sure everyone here
[01:33:28] has heard before, probably from a director or maybe an excited client.
[01:33:33] Let's get a close up.
[01:33:36] And in traditional flat screen filmmaking, this is probably what we'd want.
[01:33:42] We can see the alien nice and big in frame,
[01:33:44] and with a little bit of depth separating them from the background.
[01:33:49] It's a great shot for introducing a character, and it also feels cinematic.
[01:33:54] But with an immersive camera.
[01:33:58] I'd have to think a little bit differently if I tried capturing
[01:34:02] the exact same perspective as this setup.
[01:34:04] I'd need to place the camera less than three feet from our alien.
[01:34:10] Now that's well within an arm's reach,
[01:34:12] and definitely inside our audience's personal space.
[01:34:16] And while that might look okay here on the screen in Apple Vision Pro,
[01:34:21] it's a very different story.
[01:34:24] We are now way too close,
[01:34:26] and that's going to cause some technical problems like closed captions
[01:34:30] or even viewer comfort.
[01:34:32] But it would also cause issues from a story perspective
[01:34:37] when presented like this.
[01:34:39] What was meant to be a cute
[01:34:40] and playful introduction to a character has now turned
[01:34:43] into something that looks more like a horror film.
[01:34:47] And whilst that might be exciting for the horror producers
[01:34:49] out there, that wasn't my motivation.
[01:34:52] So let's solve it. To establish a more suitable sense
[01:34:57] of proximity will place the camera at about six feet.
[01:35:01] It's still plenty close, but now it's not in our personal space.
[01:35:06] And when I add a little camera movement, you can get a sense of that distance.
[01:35:13] In Apple Vision Pro, we can now get a sense of the real creature's size
[01:35:18] and their cuteness too.
[01:35:21] By keeping a little distance,
[01:35:22] I can save that feeling for intense proximity for later on.
[01:35:27] Perhaps once the audience has got to know our creature a little bit better.
[01:35:32] Great. So there's no doubt that using proximity as a foundation
[01:35:37] in our stories can help surprise and delight audiences.
[01:35:41] But as you do, rethink what a close up really means,
[01:35:46] question your motivation and consider how it will make your audience feel.
[01:35:52] Apply proximity through camera distance,
[01:35:54] remembering the four P's of space public, professional, private and personal.
[01:36:02] And finally, use moments of extreme proximity that's closer than an arm's reach
[01:36:08] to the camera, thoughtfully and perhaps a little more sparingly.
[01:36:14] If you'd like to check out some of the incredible moments of proximity we have
[01:36:18] on platform, then submerged on Apple TV would be a great place to start.
[01:36:22] And for spatial video, Red Bull Air Force's wingsuit is a powerful example.
[01:36:31] Now, proximity might seem like the most visceral foundation you can use
[01:36:36] in immersive storytelling, but to close out today,
[01:36:39] I'd like to discuss connection.
[01:36:42] Now get your capes ready
[01:36:44] because it comes with the most significant responsibilities.
[01:36:48] Spatial and immersive formats are often described as being able
[01:36:52] to transport people to new places,
[01:36:55] and while just showing someone a world can be impressive,
[01:36:58] you can also make the audience feel like they're more
[01:37:01] than just a fly on the wall.
[01:37:03] You can now make them feel like they're sharing a space and sharing a moment.
[01:37:09] The orangutans episode of wildlife does this beautifully.
[01:37:12] You get an experience of the world with these playful young orangutans
[01:37:16] as they grow up preparing for a life in the wild.
[01:37:20] But at the same time,
[01:37:22] there are these incredible moments where just a single stare
[01:37:26] can creates a connection that feels almost human.
[01:37:31] In these moments, the power
[01:37:33] of connection can give your audience an experience that feels deeply intimate
[01:37:37] and personal, something no other medium can quite match.
[01:37:43] But as creators, how can we establish connection?
[01:37:48] Well, like we've just seen a great place to start experimenting is
[01:37:52] with eye contact.
[01:37:55] But there's another technique I've seen creators get very excited
[01:37:59] to try almost right away.
[01:38:03] Any guesses?
[01:38:05] It's movement.
[01:38:07] Okay, out of curiosity.
[01:38:09] Pop up your hand. If you've ever tried moving an immersive or spatial camera.
[01:38:15] Pretty much everyone.
[01:38:16] That's awesome. I've often seen teams at Apple
[01:38:20] and independent creators I've worked with use movement not just
[01:38:24] to increase production value,
[01:38:26] but also to deepen the audience's connection to the story.
[01:38:31] As long as both you and your story are grounded
[01:38:36] in clear creative communication,
[01:38:39] connection through movement is incredibly powerful.
[01:38:44] But as you've probably guessed, It also comes with a responsibility,
[01:38:50] and that's Motion comfort.
[01:38:54] Now, it's worth noting that Motion comfort has long been a consideration
[01:38:59] for folks working in giant screen and Imax.
[01:39:03] But with spatial and especially immersive 180 and 360 formats,
[01:39:08] you are now responsible for the audience's entire field of view.
[01:39:12] And while that presents a unique frame for storytelling,
[01:39:15] it's also a huge responsibility.
[01:39:18] That means if your camera is slung out over a 3000 foot cliff
[01:39:23] and it happens to wobble a little bit,
[01:39:25] your audience are going to feel that exact wobble, too.
[01:39:31] Now there's someone I'd love you to meet. I'm going to invite Igor to join us
[01:39:35] on stage and share a little bit more about the research.
[01:39:38] He and his team have been leading into motion comfort
[01:39:40] for immersive media experiences.
[01:39:43] Igor.
[01:39:51] Thanks, Elliot. Hi, I'm Igor.
[01:39:54] I'm a research scientist at Apple.
[01:39:57] And as we know, Apple Vision Pro gives you an opportunity
[01:40:01] to share all new kinds of immersive stories with your audience.
[01:40:05] And as Elliot mentioned,
[01:40:06] with an immense field of view comes an immense responsibility.
[01:40:11] According to the US National Library of Medicine,
[01:40:14] 1 in 3 people are susceptible at least to some form of Motion discomfort
[01:40:20] in their everyday lives.
[01:40:22] So when we are building experiences with Motion,
[01:40:25] we want to prioritize people's comfort.
[01:40:30] Today, I want to talk about how we find the right balance
[01:40:33] and make immersive content that is both enjoyable
[01:40:37] and accessible to more people.
[01:40:41] First, it's important
[01:40:42] to understand Stand why people experience Motion discomfort.
[01:40:49] The leading cause is a conflict between the Motion we see with our eyes,
[01:40:54] and the vestibular sensation that we sense with our ears
[01:41:00] or inner ears. When we move through the real world,
[01:41:04] there is typically absolutely no conflict.
[01:41:06] The visual and vestibular senses are perfectly aligned.
[01:41:10] They both communicate motion.
[01:41:14] However, when you move through a virtual world, you're typically stationary,
[01:41:20] as when you're sitting in a theater like this,
[01:41:23] and the only motion you sense is with your eyes, like so.
[01:41:29] So let's consider some of the factors that you can control
[01:41:34] to minimize motion discomfort
[01:41:38] starting with camera motion
[01:41:41] Because immersive content can offer viewers such an expansive field of view,
[01:41:46] we have to be very aware of camera motion.
[01:41:50] Unlike in traditional media,
[01:41:51] anything that happens
[01:41:53] to the camera makes it feel like the viewer
[01:41:56] themselves is moving within the scene.
[01:42:01] Even if your camera remains stationary,
[01:42:04] your scene might still communicate motion.
[01:42:07] If the content within it is moving.
[01:42:10] For example, if your story contains moving objects that take up the majority
[01:42:14] of the audience's field of view,
[01:42:17] that can cause a similar sensation to a moving camera.
[01:42:22] This means that it matters how much visual space objects occupy.
[01:42:29] This varies with proximity from the camera
[01:42:33] as well as object size.
[01:42:38] In other words, Camera
[01:42:40] or object motion is less
[01:42:41] of a factor if the objects are far away from the camera and are smaller,
[01:42:46] as you see on the left.
[01:42:48] This means that they occupy less visual space compared to the scene
[01:42:52] on the right.
[01:42:56] Texture and contrast within an immersive scene are also important.
[01:43:01] Let's see this in motion.
[01:43:04] Notice how simple textures with low luminance contrast,
[01:43:08] like the scene on the left,
[01:43:09] make potential camera motion less susceptible than textures on the right.
[01:43:17] We call the combination of these four factors motion intensity.
[01:43:27] And there are other factors that also warrant mention like camera orientation.
[01:43:32] It's best if the camera is aligned with the horizon
[01:43:36] as we know All Motion predictability also matters.
[01:43:41] Motions that the users can anticipate are generally more comfortable.
[01:43:49] And finally, scene cuts its best
[01:43:52] when the scene cuts don't have sudden changes in object proximity
[01:43:57] or camera angles, and that is to avoid disorienting the viewer.
[01:44:05] Back to Motion intensity.
[01:44:06] One effective way to reduce it is, of course,
[01:44:09] to decrease the amount of visual space Motion occupies on the screen.
[01:44:14] And this can be done by the viewer, but it comes at a cost.
[01:44:20] One of the features of motion sensitive people can use is a detect
[01:44:25] high motion setting,
[01:44:27] and this visionOS feature is enabled by default
[01:44:31] for consumer created App Nap content
[01:44:35] and it can automatically pause video or reduce immersion
[01:44:39] when large motion is detected.
[01:44:45] And people have who have extreme sensitivity to motion,
[01:44:48] can always choose to watch any immersive content in a windowed mode,
[01:44:53] including Apple Immersive Video.
[01:44:56] But of course, the trade off is then.
[01:44:58] These people then miss out on the immersive nature of the content.
[01:45:03] And that is why the best place to deal with motion is during production.
[01:45:09] Of course, just because motion intensity can lead
[01:45:12] to motion discomfort doesn't mean that you need
[01:45:15] to eliminate it from your content.
[01:45:20] Your goal is creators is to balance motion intensity throughout your story.
[01:45:26] Let's use an analogy to help visualize this balance.
[01:45:31] You can think of motion discomfort as the water level in the bucket.
[01:45:36] The higher the water level, the greater the discomfort.
[01:45:42] We also know that Motion discomfort symptoms subside over time,
[01:45:46] and we'll represent this with a hole in the bucket.
[01:45:51] For example, when there is no camera motion,
[01:45:54] the faucet is closed and there is no water in the bucket.
[01:45:58] So no discomfort.
[01:46:01] Importantly, even if there is motion,
[01:46:04] as long as the motion intensity is within certain limits,
[01:46:08] the leak should be able to keep up with the flow,
[01:46:11] preventing a build up of discomfort.
[01:46:17] But when the motion intensity is high,
[01:46:19] the faucet is wide open and the bucket is filled rapidly.
[01:46:25] Keep in mind that the size of the bucket
[01:46:28] and the hole also vary from person to person.
[01:46:32] So folks with a small bucket may experience discomfort from even minor motion,
[01:46:37] while those with a larger bucket can tolerate a lot more.
[01:46:45] And although you can't control the size of the bucket,
[01:46:48] you can control the input.
[01:46:51] As creators, the point is not to avoid motion altogether,
[01:46:55] it is to manage this flow over time.
[01:47:01] In other words, when you plan moments of motion within your scene
[01:47:07] the same way you might mapping out emotional highs and lows in your narrative,
[01:47:12] you can potentially improve the experience for everyone watching.
[01:47:18] Now back to Elliot to show you how you can manage this in your own projects.
[01:47:28] Thanks, Igor. It's pretty exciting, I think,
[01:47:31] to see some tangible research being applied to this topic.
[01:47:34] We all know how much it can spark plenty
[01:47:37] of subjective debate amongst us filmmakers as we make our projects.
[01:47:43] So let's see how we can apply some of these learnings
[01:47:46] to my short film by adapting our capture for better motion comfort.
[01:47:54] It looks like our astronaut is making some speedy repairs
[01:47:59] and is already off to another planet,
[01:48:01] so hopefully it wasn't our creepy alien that scared him off.
[01:48:05] But for the final shot of this scene,
[01:48:07] let's take a look at how I can plan camera movement to follow the ship.
[01:48:12] I want the audience to feel connected,
[01:48:14] like they're right there with the astronaut taking
[01:48:17] this next step on the journey.
[01:48:20] First, I'll want to make sure that I'm not moving on too many axis.
[01:48:25] If I do a simple dolly Push for example, moving towards the ship.
[01:48:30] That's one axis like this.
[01:48:34] We could move on to axis, right?
[01:48:37] If we did a dolly in and a jib up like this.
[01:48:43] Or if we had a really strong creative motivation,
[01:48:48] we could dolly in jib up and tilt the camera all at the same time.
[01:48:53] Like this. But in the case of this scene,
[01:48:57] I'm going to keep it simple just to axis.
[01:49:01] Next, I'm going to want to think about the speed of the movement,
[01:49:05] as Igor explained. Broadly, the faster the camera moves,
[01:49:09] the more discomfort our audience will feel.
[01:49:12] So moving the camera quickly towards the ship might feel a little
[01:49:17] bit less comfortable and less accessible than a slower,
[01:49:22] more deliberate move like this.
[01:49:25] However, as we just heard,
[01:49:28] speed is also closely tied to the camera's proximity to objects
[01:49:33] in the environment.
[01:49:35] For example, if we move the camera very slowly
[01:49:39] but keep it close to the ground like this,
[01:49:42] we get a huge amount of detail and a strong sense of motion intensity.
[01:49:48] Moving slowly this close
[01:49:49] to the ground might actually feel more uncomfortable than a faster
[01:49:54] camera move from a higher increased height.
[01:49:57] So for now, I'm going to keep the camera higher up
[01:50:00] and at the same altitude as our ship.
[01:50:04] Right. So we pull that all together and let's see what we have.
[01:50:09] We lift up, we gradually start our two axis move
[01:50:13] and our ship flies off into the distance.
[01:50:17] And I really hope there's going to be some budget for sound design.
[01:50:21] Okay, so I've got my considerations for when we shoot.
[01:50:25] But what else can I do
[01:50:26] to make sure this is going to be comfortable for everyone
[01:50:29] watching in Vision Pro?
[01:50:30] I want them to love it.
[01:50:33] And while with all shoots, things don't always go to plan,
[01:50:37] and that's totally okay because that's what post-production is for.
[01:50:42] I'm only joking.
[01:50:44] But in post we can fine tune the motion that was captured.
[01:50:49] We can amend it, and we can make decisions that can improve the comfort.
[01:50:55] First, we can fine tune the duration of the movement that we've created.
[01:51:01] Let's say I get a little bit of feedback that the shot feels
[01:51:03] uncomfortable. Well, then I can just trim it down with the editor.
[01:51:07] I get to keep the movement, but simply show less of it.
[01:51:12] And secondly, I can work with the editor
[01:51:15] to increase the predictability of the movement.
[01:51:18] Just like looking forward in a car on a windy road,
[01:51:21] the more predictable emotion feels, the more comfortable it will be.
[01:51:27] In the shot we've just created.
[01:51:29] I've noticed that it runs a little bit long
[01:51:31] and it starts without a clear cue for the viewer.
[01:51:34] So let's fix it.
[01:51:37] I've started the shot with a gradual fade up,
[01:51:40] and then accelerated the camera gradually as the ship lifts off.
[01:51:46] I've also shortened the shot,
[01:51:48] and I'll make sure to follow it with a static moment in the edit later on,
[01:51:53] just to give our audience a chance to reset.
[01:51:56] There's going to be no overflowing buckets here, Igor.
[01:52:04] So as you consider adding motion to your immersive and spatial projects,
[01:52:08] remember that you can draw your audience in with a deeper sense of connection
[01:52:12] as you do. But if you add motion lead by establishing your creative motivation,
[01:52:20] move only when it serves the story without undermining the other
[01:52:24] foundations that we've covered today.
[01:52:27] Be precise and deliberate with your camera moves.
[01:52:30] Choose your axis. Set an appropriate speed.
[01:52:33] And mind the proximity to objects.
[01:52:37] And refine it in post-production.
[01:52:40] Fine tune movement by adjusting its duration
[01:52:43] and making it as predictable as possible.
[01:52:45] With these considerations,
[01:52:47] your audience can stay immersed in your story and enjoy every second of it.
[01:52:55] And if you're looking for some great examples
[01:52:57] of how motion can be used for connection, then check out the series elevated.
[01:53:02] The team here have used movement as the primary storytelling device,
[01:53:05] offering a unique perspective on a place beautifully combined with narration.
[01:53:12] After all, who wouldn't rather fly down a valley like a bird than just look
[01:53:15] at it from a static viewpoint?
[01:53:19] And for those of you seeking a thrill,
[01:53:22] the Hill Climb episode of adventure shows what's possible
[01:53:25] when you Push Motion to an extreme,
[01:53:27] and both are available today on the Apple TV app.
[01:53:32] As I said earlier, there really hasn't been a better time
[01:53:36] or a more exciting time to create immersive experiences with spatial
[01:53:41] and Apple Immersive Video.
[01:53:44] So as you venture out to tell your own stories,
[01:53:48] remember to design for difference
[01:53:51] and lean in to those creative superpowers of these incredible formats,
[01:53:56] considering presence, authenticity, proximity, and connection.
[01:54:04] By embracing these new considerations and responsibilities that come with them,
[01:54:08] you can craft experiences that are not just immersive,
[01:54:13] but that drive forward this frontier of immersive storytelling.
[01:54:16] Retelling.
[01:54:19] The whole team and I can't wait to see what you create
[01:54:22] and to meet many of you here later today.
[01:54:25] But for now, I'm going to hand it back to serenity. Thank you.
[01:54:34] Oh man. I know that was just preface,
[01:54:37] but I really hope you make that short film. It's really fun.
[01:54:39] I want to meet that little creature. So that was awesome.
[01:54:43] And we are going to take a break for food and lunch
[01:54:46] and more digestion of delicious ideas, after which we'll all come back here.
[01:54:51] And I'll tell you a little bit about how you can use design to make
[01:54:54] more interactive experiences.
[01:54:56] Have a nice lunch everyone. We'll see you back here at one.
[01:55:01] Hello, hello, hello.
[01:55:05] Welcome back from lunch, everybody.
[01:55:07] Hope folks got themselves fed,
[01:55:10] chatted with some nice humans that you may
[01:55:12] or may not have known before. And for you online, no matter what time it is.
[01:55:16] I'm very glad you're joining us.
[01:55:18] So we're back, and we're back to talk about one of my personal favorite topics,
[01:55:22] which is designing immersive and interactive experiences.
[01:55:26] The excitement about the story.
[01:55:28] It's a new medium, right?
[01:55:30] And that means you've got new opportunities to impact your audience.
[01:55:34] Now, speaking of new mediums and impacts,
[01:55:36] one of my favorite and kind of apocryphal stories comes from the early days
[01:55:40] of filmmaking. You might have heard of these folks, the Lumiere brothers,
[01:55:44] right? There were some of the first to experiment with making movies.
[01:55:47] And one of their first films was this one, arrival of a Train at La Ciotat.
[01:55:53] It's about 50s long. And so the story goes.
[01:55:56] When it premiered, audiences were
[01:55:58] so frightened by the train coming towards them that they ran
[01:56:00] out of the theater in droves.
[01:56:03] If you're in the media, you probably know this story,
[01:56:06] and you also probably know it's not quite accurate.
[01:56:10] Well, it's a fun idea that a piece
[01:56:12] so moved people that they fled their seats for fear of a runaway train.
[01:56:16] I actually like the real reports from those early viewers even more.
[01:56:20] Listen to this.
[01:56:22] The locomotive appears small at first, then immense,
[01:56:26] as if it were going to crush the audience.
[01:56:28] One has the impression of depth and relief,
[01:56:30] even though it is a single image that unfolds before our eyes.
[01:56:35] You'd think you were there.
[01:56:38] Now, this is a quote from Phyllis Reynolds,
[01:56:40] one of the first viewers of this piece, and it's clear he wasn't scared.
[01:56:44] Some word play about crushing the audience aside, he was captivated.
[01:56:49] And I think that's what we're all chasing as storytellers,
[01:56:52] that moment where the audience dives in.
[01:56:56] Now, earlier, Elliott spoke about how you can create immersive
[01:56:59] video that captivates your audience,
[01:57:01] but keeping them connected if your story goes beyond this frame.
[01:57:05] Well, that's what we're here to talk about today. So I'm going
[01:57:08] to share some best practices and some design fundamentals for
[01:57:11] when you're making media apps, games and experiences for visionOS.
[01:57:15] We'll start with talking about immersion, then explore how
[01:57:19] you can add interaction to your stories.
[01:57:21] And I'm excited to share that we'll have a special guest
[01:57:24] speaking about their studio
[01:57:25] and how they're using immersion and interaction, so stay
[01:57:27] tuned for that. Then we'll take a look at how
[01:57:30] to craft great spatial interfaces that enhance your content,
[01:57:33] rather than distracting from it, and find out how to make our environments
[01:57:37] and experiences come alive with sound.
[01:57:40] For all of these, I'm going to have some examples of some of the great
[01:57:43] apps already available and on this platform to help get you started.
[01:57:48] All right, let's dive in. So immersion, as I mentioned this morning,
[01:57:53] creators can make experiences
[01:57:54] for this platform that start at any level of immersion.
[01:57:58] And they can also change that immersion for their experiences
[01:58:00] throughout. And this means that immersion is not just a setting.
[01:58:04] Immersion is a tool.
[01:58:07] Now, we're no stranger to storytelling tools if we're filmmakers or artists
[01:58:12] or designers, if I'm shooting content on iPhone with an app like Keynote,
[01:58:15] for example, I can frame my subjects, zoom in for emphasis,
[01:58:19] and I can even change focus if I want to help tell a story.
[01:58:23] But these tools aren't designed for making apps,
[01:58:26] especially on a spatial platform, because when you're designing for visionOS,
[01:58:30] your content's frame is potentially your viewers entire field of view.
[01:58:34] They see the world in front of them by default, and also they get
[01:58:38] to control what they look at.
[01:58:40] That's fundamentally different because it would feel wrong
[01:58:42] to a viewer if a visionOS suddenly zoomed in on something, right?
[01:58:46] Or worse, change the viewer's pass through to emphasize something in your app.
[01:58:51] We take away our audience's agency if we did this and alienate them.
[01:58:55] And that's the opposite of what we want to do on a platform
[01:58:58] like this. Instead, we want to keep people in control of their experience
[01:59:01] because we want to bring them into the story.
[01:59:04] And for that, we can turn to new tools like immersion,
[01:59:08] How we choose to immerse people in our content is a core part
[01:59:11] of any visionOS experience, and we can change immersion at any time.
[01:59:16] Like I said, to help tell our stories.
[01:59:18] So I want to share three of the most common patterns I've seen for using
[01:59:22] and changing immersion.
[01:59:24] Let's start with a media app like Vimeo and visionOS. This opens
[01:59:27] in a large window, and it's pretty familiar
[01:59:30] and comfortable to most of us who've used computers
[01:59:32] for the last 20 or 30 odd years.
[01:59:34] And in this window, people can browse content like filmmaker
[01:59:37] Jake Olson's Currents while staying connected to their surroundings.
[01:59:41] It's pretty standard stuff. But let's watch what happens once
[01:59:45] someone selects a piece of content.
[01:59:47] Immersion changes, the room goes dim, and our eyes immediately go to the video.
[01:59:53] This is a small change.
[01:59:54] All the apps really done is dim the pass through feed,
[01:59:57] but it immediately draws the audience's eye and helps them focus.
[02:00:01] Focus is a great reason to change immersion in an app.
[02:00:05] Them. It brings attention to a specific piece of content.
[02:00:08] Or if you have content that's more immersive, like a 180
[02:00:11] video, you can even hide the outside world completely to bring people
[02:00:14] into your story. And this pattern can also apply really well to immersive
[02:00:19] and interactive work.
[02:00:21] Let's take a look at Tiago's immersive World War Two documentary, D-Day.
[02:00:25] During the experience,
[02:00:26] if you haven't tried it already, we follow a woman learning
[02:00:30] about her father's time as a camera soldier in World War Two.
[02:00:33] We'll check out a clip from the experience. The documentary starts
[02:00:37] with stereoscopic video played back in a window.
[02:00:40] But when the woman discovers a box of her father's World War Two
[02:00:42] artifacts, the audience gets to explore these, too.
[02:00:46] The scene transitions into a fully immersive darkroom with the objects in front
[02:00:51] of the audience.
[02:00:53] And here people can examine the artifacts
[02:00:55] of the past without the present coming back in.
[02:00:59] And they get to learn more about the man behind them.
[02:01:02] And when this moment finishes the app seamlessly returns the audience
[02:01:06] to the documentary footage and their surroundings. This is a great example
[02:01:10] of using immersion to help someone focus on a moment
[02:01:13] and further bring them into your story at the same time.
[02:01:16] Now, you might also want to change immersion to transport somebody.
[02:01:20] This can bring your world to the audience
[02:01:24] and really immerse them in your content.
[02:01:27] Rewild and interactive documentary from Foria does this really well.
[02:01:31] Like D-Day, rewild starts simple video playback above a model of Earth
[02:01:35] to help people learn about our changing ecology.
[02:01:39] But as the documentary progresses
[02:01:40] and the viewer dives into this underwater world.
[02:01:47] The world starts to come in to us.
[02:01:51] What I love about this example is how well it brings the world to the audience.
[02:01:56] And it's subtle. The audience never leaves their own room,
[02:01:59] and Fourier doesn't try and turn the Turned the entire room
[02:02:02] into an ocean, right?
[02:02:04] Instead, they bring in immersive content only for key elements in the story,
[02:02:08] providing those wow moments that really pull someone in.
[02:02:12] You can use any level of immersion to provide this sort of transportation,
[02:02:16] but I particularly love that Fourier chose
[02:02:18] to blend their content with the audience's surroundings.
[02:02:21] And that's because the message of this documentary, it's about
[02:02:23] our stewardship of the planet.
[02:02:25] So it makes sense that the audience is living in the audience's,
[02:02:28] or the content's living in the audience's room. It's making them part
[02:02:32] of the bigger picture.
[02:02:34] Now, experiences can also use higher levels
[02:02:37] of immersion to fully transport people where appropriate. For instance,
[02:02:40] Apple Inc. Explore POV uses 180 video
[02:02:43] and also Apple Immersive Video to bring people to entirely new places.
[02:02:47] And you've also got apps like Disney+,
[02:02:50] which use full immersion to put audiences in the worlds of their stories
[02:02:53] while they watch content like the Containment Room from fxx's Alien Earth.
[02:02:58] Focus and In transportation there.
[02:03:00] The most common reasons for media apps to change immersion
[02:03:03] levels. But there's one more.
[02:03:06] It's the trickiest, but it can be incredibly effective
[02:03:09] when it's used appropriately. And that's narrative.
[02:03:14] Now, immersing someone for narrative reasons, it's going
[02:03:17] to look very different depending on the experience
[02:03:19] and the app that you're making.
[02:03:20] But there are a few patterns I've seen in apps that do this well. Let's look
[02:03:24] at a few examples, starting with encounter dinosaurs.
[02:03:28] Here the audience comes face to face with prehistoric creatures.
[02:03:33] Once we press start, they encounter their first one, a small butterfly.
[02:03:38] This is a creature that doesn't feel terribly out of place
[02:03:40] in a real room. As it eases people into the interaction and the experience,
[02:03:46] and when the butterfly leaves,
[02:03:47] it creates a portal or a doorway for people to meet some
[02:03:51] of the other creatures of that period.
[02:03:54] And the audience, they're now ready for that next prehistoric encounter.
[02:03:59] The pacing here is really great and it helps bring people into the story.
[02:04:04] It starts in someone's surroundings to set the stage, then
[02:04:07] slowly builds up to bigger moments.
[02:04:10] And while you can change immersion more abruptly if you want
[02:04:13] to provide shock value,
[02:04:14] an app that starts with you meeting a giant carnivore is going
[02:04:18] to provide a very different and
[02:04:20] visceral opening experience.
[02:04:23] You might lose people right off the bat if you're Rajasaurus is not
[02:04:26] an idea of a warm welcome.
[02:04:29] So the more you can build trust with your audience early on in the experience
[02:04:33] and build up to big moments, the more you can do with immersion in your story.
[02:04:38] To show you what I mean, let's return to D-Day, the World War Two
[02:04:40] documentary I mentioned earlier.
[02:04:43] I love that this experience increases immersion
[02:04:46] for the audience whenever the protagonist immerses herself
[02:04:50] in her father's history.
[02:04:51] We already saw this at work earlier when exploring those artifacts,
[02:04:55] but it happens at other moments in the story, too, when
[02:04:58] she travels to Normandy.
[02:04:59] The film frame changes to an immersive 180 degree video,
[02:05:03] and when the audience sees her father's footage from Normandy
[02:05:05] for the first time, they're placed behind the lens.
[02:05:09] But it's this next moment that really gets me.
[02:05:12] The audience sees photographs from the battle site.
[02:05:15] The frame briefly blinks,
[02:05:18] and then the scene is suddenly real in 3D around them.
[02:05:23] Now, on paper, this is a huge jump in immersion, right?
[02:05:27] But because the documentary has been building to this,
[02:05:30] it earns that crucial moment. We have the context.
[02:05:34] The audience understands where we are, where where we're going to be,
[02:05:38] what's what's we're going, what we're doing, all of these things we understand.
[02:05:43] And it's a perfect example of what you can do with the power
[02:05:46] of immersion and narrative.
[02:05:48] Now, as you start to think about how you can use immersion in your experiences,
[02:05:52] whether it's to help audiences focus on content.
[02:05:55] Transport them or bring people into your narrative.
[02:05:59] There are a few best practices that you should keep in mind.
[02:06:03] No matter where you plan
[02:06:04] to go in your media experience, it's really helpful to start
[02:06:07] with the familiar. In media apps,
[02:06:09] people like to navigate content libraries and windows, and they also
[02:06:12] like to stay connected to their surroundings whenever possible.
[02:06:15] It's worth starting there, even if you plan to move to a more
[02:06:18] immersive viewing area later.
[02:06:20] In interactive experiences. This is even more important
[02:06:23] because this is still a newer medium for storytelling.
[02:06:26] Familiar UI helps ground people.
[02:06:28] Before you take them into the unknown, now with someone's entire field of view
[02:06:33] at your disposal, it is tempting to try and design the entire frame,
[02:06:37] but try and keep your experiences focused.
[02:06:40] Too many bells and whistles can distract people from the core
[02:06:43] of your content. The story.
[02:06:45] Here are a few examples of how to do that well. Media apps,
[02:06:49] when switching between browsing and playback,
[02:06:51] will hide the browsing window when playback starts to help people focus.
[02:06:55] Experiences with more immersive content like rewild here.
[02:06:58] Place. Audience. Place all these things in front of the audience
[02:07:01] so they're not searching for the story and environments that sit alongside.
[02:07:05] Content like FX's Containment Room from Alien Earth have different animations,
[02:07:10] sounds, and lighting depending on whether you're browsing media or watching it.
[02:07:15] When you decide to change immersion,
[02:07:17] smooth transitions make all the difference in keeping people connected
[02:07:20] to your content.
[02:07:22] In a media experience,
[02:07:23] you might use a slow fade
[02:07:25] when you're dimming or tinting, pass through to match content,
[02:07:28] or combine movement and a portal opening when you want to take
[02:07:30] someone into a fully immersive viewing environment.
[02:07:33] And you can get a little bit more experimental
[02:07:36] with interactive experiences like the butterfly
[02:07:38] and encounter dinosaurs flying back to open a portal.
[02:07:41] You can even add animations like this sample we made from a few years ago.
[02:07:45] Botanist. This little robot companion literally leaps from the tabletop
[02:07:50] into someone's surroundings to tend their virtual garden.
[02:07:53] Now, I do want to close this section with a few words of advice
[02:07:56] on bigger looking animations like this.
[02:07:58] If you're going to use them,
[02:07:59] make sure you ground your virtual content in reality
[02:08:01] in some way so it feels real.
[02:08:04] Let's watch this robot again as he lands on the real floor.
[02:08:07] See how he reacts from the landing. We see physics at work
[02:08:10] and he instantly feels more real to us.
[02:08:14] It's also helpful to keep the majority of the room or environment
[02:08:17] visible and unmoving during the animation for Motion comfort.
[02:08:21] To show you what I mean, let's isolate the animation in this scene.
[02:08:25] So here's our little robot. Despite how big this looked in the previous
[02:08:28] clip, if we as we play it,
[02:08:30] you can actually see that it takes up a very small part of someone's field
[02:08:33] of view while they can move, and they can have big actions to follow the scene.
[02:08:38] The animation itself is small and compact,
[02:08:40] and everything else in the virtual scene remains stationary
[02:08:43] so people can stay comfortable and connected to their surroundings.
[02:08:47] You can do bigger immersion changes like we saw with D-Day.
[02:08:51] And this is where prototyping, testing and testing again becomes crucial.
[02:08:56] Let's look at an example from the spatial puzzle game Black Box.
[02:09:01] There are lots of moments where black box plays with immersion,
[02:09:03] but my favorite one asks players to physically lift their hands up
[02:09:08] and rip the existing world apart.
[02:09:11] If you haven't tried this game yet, I can confirm this works and it feels wild,
[02:09:16] but it works honestly because it's driven by a gesture.
[02:09:20] Even though this changes someone's entire field of view
[02:09:23] because they're driving the action, they feel in control.
[02:09:27] Let's imagine this same moment without that gesture. You're sitting
[02:09:30] in your surroundings.
[02:09:31] You're playing a game
[02:09:33] when suddenly a rip in space sucks you into a new environment without warning.
[02:09:39] This action is technically immersing you in content fully
[02:09:41] yet, but it actually breaks the feeling of immersion entirely.
[02:09:45] Just like we talked about at the beginning of this section,
[02:09:47] if you take away your audience's agency,
[02:09:50] they get yanked out of your story just when you're trying to draw them in. And
[02:09:54] as cool as something like this might sound in your head, you have
[02:09:57] to think about how you can take care of your audience.
[02:10:01] Immersion is a powerful tool for media experiences,
[02:10:05] but we have a responsibility as storytellers to consider the audience
[02:10:08] experience whenever we use it.
[02:10:10] And remember, this is still a new platform.
[02:10:13] Your app might be the first thing someone sees on visionOS
[02:10:16] and the first thing they try.
[02:10:18] So it's important to make sure that that experience is a great one.
[02:10:23] Of course, immersion is not the only tool at our disposal.
[02:10:27] Your visionOS experiences can add interaction
[02:10:30] and give audiences the chance to be part of the story
[02:10:34] in a way that they just can't with traditional media.
[02:10:37] And that's because even minor interactions on a spatial platform, they matter.
[02:10:42] Let's take Haleakala.
[02:10:44] I want you all to go ahead
[02:10:45] and look at this. This is an environment built into visionOS
[02:10:48] that people can view on its own, or pair with background content.
[02:10:52] Now it's a beautiful vista.
[02:10:55] It's really nice. Good to sound, good to just like, listen to it.
[02:10:58] But I got a question for folks in the room. Would you call this interactive?
[02:11:04] No I would. Now, it's not a big interaction.
[02:11:08] It's passive for sure.
[02:11:09] And it's more of what I'd call a lean back experience. There's not a lot to do,
[02:11:13] but because a spatial platform like visionOS can target the audience's
[02:11:16] field of view, it's always interactive for them in some way.
[02:11:21] The viewer has agency to look around, listen to the world,
[02:11:24] and enter or exit the experience.
[02:11:26] These are all verbs that the audience is doing. We're interacting here.
[02:11:30] Now, this kind of interaction, it's not going to change
[02:11:32] the world of the story, right?
[02:11:33] If I stare at this rock,
[02:11:34] it's not going to suddenly sprout eyes and run away from me.
[02:11:37] But this world still might affect me.
[02:11:40] It might make me calmer or transport me.
[02:11:43] an even passive interaction like this can be a compelling experience
[02:11:47] for people, especially if you already have great content like
[02:11:50] this virtual environment.
[02:11:52] That said, there's so much more you can do with visionOS. We already
[02:11:56] saw how D-Day offers limited
[02:11:57] but meaningful pieces of interaction taking place at key moments in the story.
[02:12:01] And while these interactions only temporarily affect the world
[02:12:04] in the story, they definitely impact the audience.
[02:12:07] There are lots of different Vision experience visionOS
[02:12:10] experiences that take advantage
[02:12:12] of limited interaction like meditation experiences, guided stories like D-Day.
[02:12:16] You'll even find limited interaction in another one of our system environments,
[02:12:19] Jupiter, which offers controls to change the time of day.
[02:12:22] Essentially, almost any experience where the audience can be momentarily part
[02:12:27] of your world would fall into this category. Now,
[02:12:30] there is a special type of limited interaction that I personally love,
[02:12:33] and that's hidden interactions.
[02:12:36] These tend to not be crucial to an audience or an experience,
[02:12:39] but they add so much delight.
[02:12:42] Now to show you what I mean, let's return to the mountains and Haleakala.
[02:12:47] Now, I lied a little bit.
[02:12:48] I told you this was a passive experience. And it is.
[02:12:51] But if you're willing to explore and say, shout to the mountaintop.
[02:12:56] Echo.
[02:12:58] Echo.
[02:13:01] Cool, right? The environment can use sound from my mic
[02:13:05] and play it back with a custom reverb,
[02:13:07] making it feel like my voice is really echoing back from those distant cliffs.
[02:13:12] This is such a tiny little thing,
[02:13:14] but it's the kind of interaction that visionOS does so well.
[02:13:18] It feels natural, and it makes such a big difference to how present I feel
[02:13:22] in this environment. And I really encourage all of you with visionOS
[02:13:25] and Vision Pro yourself to go try this.
[02:13:27] It's very fun. There are a couple of environments where you'll
[02:13:29] get different reverbs depending on how large, how loud you yell,
[02:13:33] and when you're trying
[02:13:34] to make spatial experiences feel like you can live in them.
[02:13:38] Interactions make all the difference.
[02:13:40] Like this. Especially if you're doing experiences that offer more active,
[02:13:45] in-depth moments of interaction of all the apps you can build
[02:13:49] and the stories you can tell. These kinds are the most game
[02:13:52] like stories like encounter dinosaurs.
[02:13:55] Invite the audience to talk and interact at multiple points,
[02:13:59] and these interactions often affect the world, the story, the characters,
[02:14:03] as well as how the audience experiences it.
[02:14:06] I mean, for those of you who haven't played this, how the audience
[02:14:09] interacts in an encounter dinosaurs literally changes the ending of the story.
[02:14:13] And while this is really cool,
[02:14:15] you also have to take a step back and say not every experience
[02:14:18] for visionOS needs to be this active right?
[02:14:21] In their interaction. They may not even need limited interaction. So
[02:14:25] when you're thinking about your stories, the first question
[02:14:27] you should always ask yourself is when and why you should add interactions.
[02:14:33] When I meet with people about their visionOS projects and we talk design,
[02:14:37] I have a few questions about their interactions I'd like to ask
[02:14:39] to help dig into this.
[02:14:41] First, is this interactive moment meaningful
[02:14:44] or is it more of a distraction to your audience?
[02:14:47] Is it helping make them part of the experience?
[02:14:51] Does interacting reveal a hidden element of the story?
[02:14:54] Something I wouldn't be able to learn just from looking
[02:14:56] around, watching a video, or reading a page.
[02:15:00] And lastly, does this moment progress your story or does it distract from it?
[02:15:06] I want to look back one more time
[02:15:07] at that artifacts from D-Day, because I think it has some really,
[02:15:11] really great answers to all of these questions.
[02:15:15] First, is this moment meaningful?
[02:15:17] 3D objects on their own aren't incredibly meaningful,
[02:15:20] but here it's all about context.
[02:15:24] In that moment, the narrator has just described the feeling
[02:15:27] of opening these boxes,
[02:15:29] and when the audience transitions from that video to interaction,
[02:15:32] they take the narrator's place.
[02:15:34] They're now physically handling the objects she's just described,
[02:15:38] and they become more connected to the content as a result.
[02:15:42] When they get to examine these objects, they can turn them
[02:15:44] around or read an inscription,
[02:15:47] and that gives them information they wouldn't otherwise get
[02:15:49] from the video. And this adds to the story by giving the audience space
[02:15:54] to process the emotional weight of what it feels like
[02:15:57] to go through a parent's belongings and perhaps see them in a new light.
[02:16:02] All in all, it's a really impactful moment of interaction.
[02:16:06] Now, while D-Day has great answers for all of these,
[02:16:09] your interactive moments don't have to check off every box
[02:16:11] here. But if you're thinking about something
[02:16:13] and you can't answer a single one of these questions,
[02:16:16] it might be a good gut check to go back to the drawing board.
[02:16:21] Now, if you are planning for more interaction in your experience,
[02:16:23] how can you do it really well on this platform?
[02:16:27] The first thing you need to do is identify the actions that you want
[02:16:31] to help your audience do in your story.
[02:16:33] These will help you define the inputs and interactions you'll
[02:16:36] need to design. For example, if you're making a media experience,
[02:16:40] you'll likely want your audience to select or watch content,
[02:16:44] and these verbs tie really well to indirect actions like looking and tapping.
[02:16:49] If you're building an experience where people should examine
[02:16:51] objects up close, you might want to use direct manipulation.
[02:16:55] Should people be able to speak in your experience, like the Haleakala
[02:16:58] environment, or use their bodies in some way?
[02:17:01] In that case, you may want to use voice or take custom head
[02:17:04] and hand motions into consideration.
[02:17:07] And if you're building a game where your audience needs to do a lot
[02:17:09] of things in quick succession like run, jump, bounce, fall,
[02:17:14] you might want to design custom gestures for that, or even
[02:17:16] think about building in controller support because you're asking
[02:17:20] more from your audience when they interact.
[02:17:22] It's important to make these moments comfortable for people.
[02:17:25] Most people are going to use Vision Pro while seated, and they expect content
[02:17:29] to be positioned at the right height in front of them, centered
[02:17:32] in their field of view. You also have
[02:17:35] to think about the proximity of this content.
[02:17:37] If you place content beyond your viewers reach,
[02:17:40] their initial instinct will be to interact indirectly by looking
[02:17:43] and tapping their fingers with their arms at their side or in their lap.
[02:17:47] This is great, and it's a super comfortable way to interact
[02:17:49] for most window based experiences.
[02:17:51] But if you're building a moment where you want people to physically interact,
[02:17:55] you should consider placing that content within arm's reach
[02:17:58] so they can pick it up without strain.
[02:17:59] And they're not trying to, like, reach over to grab your thing.
[02:18:02] This is also really important if you're doing repetitive
[02:18:04] actions, right. If you're asking someone to press a button over and over again,
[02:18:08] you don't want to push this button all the way out in front of them 50 times,
[02:18:12] because I can guarantee you, after about the fifth time, you're like, nope.
[02:18:16] Goodbye. Let's try something else.
[02:18:19] So you can see some direct manipulation right here.
[02:18:23] And sometimes experiences like this, they aren't so
[02:18:25] straightforward. Maybe you need somebody to stand
[02:18:28] so that they can comfortably interact, or you're switching
[02:18:30] between immersive lean back moments or interactive lean forward moments.
[02:18:35] This is where inviting interaction with cues
[02:18:37] for your audience is incredibly important.
[02:18:40] They need to know when something's interactive and when it's not.
[02:18:43] And if they're not sure what to do, this can break their connection
[02:18:46] to your story. You can do this in a few ways,
[02:18:50] like with clear signposting at the beginning of your experience
[02:18:53] here, encounter dinosaurs tells people that they can interact
[02:18:55] naturally with any creature, so they're not constantly looking for UI.
[02:19:00] And you can also bring up hints during interactive moments
[02:19:02] like D-Day does here.
[02:19:04] But you can also do this in-world,
[02:19:06] directing the audience's attention with patterns like sound, light, and motion.
[02:19:10] One great example I want to show is from the interactive
[02:19:12] experience Auto's Planet.
[02:19:14] When the audience needs to interact, the experience cues
[02:19:17] those moments with subtle glows,
[02:19:19] similar to system hover effects
[02:19:20] to indicate that the audience should look or tap on items to help
[02:19:23] its tiny protagonist.
[02:19:25] And when the interaction is complete, the glow will disappear.
[02:19:30] Lastly, if you offer the audience interactions in your experience,
[02:19:33] it's important to remember that you're giving your audience agency,
[02:19:36] and that means you kind of have to respect the choices they make.
[02:19:40] Taking counter dinosaurs.
[02:19:42] If you tell the audience that they can interact naturally, I'm really sorry
[02:19:47] to say that some people are going to try and fight a dinosaur.
[02:19:50] I mean, I wouldn't, but as designers, we have to step outside our own desires,
[02:19:56] our own desires, and our own intentions and expect the unexpected.
[02:20:00] Because if someone tries to smack Raja over here and he doesn't react,
[02:20:06] that immediately breaks immersion for that person
[02:20:09] and their belief that their choices matter in your story.
[02:20:12] So instead, you can find creative ways to incorporate their choices.
[02:20:16] For instance, the first time that the audience does something
[02:20:19] that Raja doesn't like encounter dinosaurs.
[02:20:21] He shakes his head like a horse.
[02:20:23] And if the viewer decides to keep tormenting him?
[02:20:26] Well, sometimes you have to design characters
[02:20:29] who have firm personal boundaries.
[02:20:32] One last thing on audience agency.
[02:20:35] No choice. Still a choice.
[02:20:38] If the audience decides to lean back and not interact,
[02:20:41] your experience should acknowledge that. Let's go back
[02:20:44] to encounter dinosaurs one last time,
[02:20:46] and I'll show you what they did.
[02:20:49] This is a high interaction experience, right? Creatures want to meet you.
[02:20:53] But what happens if people aren't so thrilled to meet them?
[02:20:57] If the audience stays wary and doesn't interact with the butterfly
[02:21:00] or the small first dinosaur,
[02:21:03] the app actually recognizes this lack of interaction, and the story falls back
[02:21:07] to a more traditional cinematic experience.
[02:21:10] The app still delivers an end to end story,
[02:21:12] just one that doesn't involve the audience.
[02:21:15] Now, you don't have to make it a 0% interaction or 100% interaction thing.
[02:21:20] You can always split the difference. Kung Fu Panda.
[02:21:22] School of Qi does this really, really well in the experience.
[02:21:26] Po the Panda helps the audience learn a series of tai chi moves
[02:21:30] for inner peace, of course.
[02:21:32] And when people follow along and the experience senses their hand motions,
[02:21:37] Po will make encouraging facial expressions.
[02:21:40] His eyes light up. He smiles.
[02:21:42] He nods. He's really excited.
[02:21:46] But if they do the wrong thing, or if they stand back and do nothing at all,
[02:21:50] he starts to become more and more exasperated.
[02:21:55] And if people repeatedly dismiss or skip the move,
[02:21:57] then the experience offers on screen UI with hints to emphasize how
[02:22:01] to get people back to the story.
[02:22:04] And this progression is great.
[02:22:05] People can choose not to interact,
[02:22:07] but they also get space to see how that impacts the story.
[02:22:11] And it doesn't stop them from being able to interact in the future.
[02:22:14] The experience doesn't just shut down because you stopped interacting.
[02:22:18] Now, I could probably spend the rest of this hour and maybe
[02:22:21] even the day talking about interaction design for this platform. But instead,
[02:22:25] I'm going to take a break for a second, because I actually want
[02:22:27] to invite a very special guest speaker up on stage
[02:22:30] to share their experience designing stories for visionOS.
[02:22:34] Now, spoiler you have seen some
[02:22:36] of this person's work on stage already. He's the co-founder
[02:22:38] of the immersive studio Tiago,
[02:22:40] and most recently produced one of my personal favorite pieces
[02:22:43] for visionOS D-Day The Camera Soldier. So I'm very excited.
[02:22:47] And please, all of you, give a warm welcome to Victor on the stage.
[02:22:57] Hello everyone. First of all, thank you serenity.
[02:23:01] Thank you Elliot, and thank you everyone at Apple for holding this event.
[02:23:05] It's truly incredible to see the entire community,
[02:23:08] the immersive community here,
[02:23:09] and I'm thrilled to be presenting.
[02:23:12] So my name is Victor Agulhon and I'm the co-founder of Tago.
[02:23:16] Today I'm here to talk about crafting interactive
[02:23:18] and immersive stories for Vision Pro. But before,
[02:23:22] I'd like to start with a quick word of introduction on what we do at Tago.
[02:23:26] At Tago, we believe in the power
[02:23:28] of immersive technologies to connect with the real world.
[02:23:31] From the very beginning, we fell in love with the sensation of presence.
[02:23:36] We love the feeling of being there, of meeting real people,
[02:23:39] of exploring real places, of being inside real stories.
[02:23:44] Tago. With an immersive documentary studio, we create original,
[02:23:47] immersive experiences for mainstream audiences.
[02:23:50] I co-founded this company eight years ago with the immersive director
[02:23:54] of our films.
[02:23:57] Our team handles everything in-house from concept to post-production,
[02:24:00] and we're constantly pushing the boundaries of immersive
[02:24:03] storytelling, both narratively and technically.
[02:24:07] Over the last eight years, we have published dozens of documentaries,
[02:24:11] a series on women chefs in gastronomy, true crime investigations,
[02:24:15] historical experiences that take you back in time. And we leverage
[02:24:19] all technologies. Immersive video 3D video, 3D modeling,
[02:24:23] 3D real time environments.
[02:24:25] We always start with the story.
[02:24:27] And then we choose the right technology. But today I'm here
[02:24:31] to share learnings about an experience that we created and designed
[02:24:33] specifically for Vision Pro called D-Day The Camera Soldier.
[02:24:37] It is a 20 minute documentary that we produced
[02:24:39] in collaboration with Time Studios.
[02:24:42] We released it last May and is now available on the App Store.
[02:24:47] The documentary tells the story of Jennifer Taylor. She is the daughter
[02:24:50] of the World War Two soldier Richard Taylor. For most of her life,
[02:24:54] she knew very little about whether her father had done in the war.
[02:24:57] She knew that he'd been a soldier. She knew that he'd been a photographer,
[02:25:00] but he never spoke about what he'd seen.
[02:25:03] Until one day she received a message from a historian,
[02:25:06] and he shares photos and films that her father took on D-Day
[02:25:10] when she discovered the footage.
[02:25:12] Everything completely changes for her.
[02:25:15] For the first time, she understands what he went through. He was
[02:25:18] in the very first waves.
[02:25:20] He filmed everything, but he never spoke about it.
[02:25:24] His footage turns out to be the only existing film of the D-Day landings, and
[02:25:28] for Jennifer, it became the great way to connect with her father,
[02:25:32] and this documentary follows her on this journey to reconnect with him.
[02:25:37] Over the past years, we've really been shaping our own
[02:25:39] philosophy for immersive storytelling, and today I want to share three
[02:25:43] of its core ideas applied to Vision Pro, starting with the most
[02:25:46] important one for us being intentional about immersion.
[02:25:50] For every project, we always ask ourselves this very simple
[02:25:53] question that you've heard before why does this story need
[02:25:56] to be immersive? What can we achieve here that we couldn't possibly achieve
[02:26:00] with any other medium?
[02:26:03] With this documentary,
[02:26:04] we used immersion to transform time
[02:26:06] into a place that you can explore more than showing you the past,
[02:26:10] you can literally move through it
[02:26:12] in the documentary the audience will find themselves
[02:26:15] in the exact same location 80 years apart,
[02:26:18] and it creates a sense of wonder that I've only ever experienced in immersive.
[02:26:23] The second concept was the idea that immersion should mirror the story.
[02:26:27] The whole documentary is built around this idea. The more Jennifer dives
[02:26:31] into her father's story, the more she's immersed in it,
[02:26:33] the more the viewer is immersed alongside her.
[02:26:36] So let's see what it means. The documentary begins
[02:26:39] with the 16 by nine 3D video.
[02:26:41] At this stage of the story, Jennifer doesn't have the full
[02:26:43] picture yet, so visually she is literally boxed in
[02:26:48] to capture this moment in 3D and in 8-K,
[02:26:50] we built our own custom Blackmagic 3D camera system.
[02:26:53] It creates this beautiful magic window effect,
[02:26:55] and it gives the feeling that the audience is looking right into her world.
[02:27:01] The turning point in the documentary is when she learns about
[02:27:04] her father's role on D-Day. That's when the experience becomes fully immersive.
[02:27:09] She returns back to Normandy to immerse herself into his memories.
[02:27:12] The frame expands and the audience is immersed alongside her.
[02:27:16] They are now part of the story with this beautiful, crisp, immersive video.
[02:27:22] For us, immersive video is the most powerful way
[02:27:24] to capture the authenticity of a moment.
[02:27:26] It's the closest you'll ever get to meeting a person in real
[02:27:29] life, especially with the new Blackmagic Assassin Immersive Camera.
[02:27:33] But crafting meaning through a 180 lens is a real art.
[02:27:37] Finding the right, framing the geometry, the perspective,
[02:27:41] the distance it's all very subtle.
[02:27:44] For us, the craft of immersive video is about mastering that feeling
[02:27:47] of belonging to a moment.
[02:27:50] The final step of immersion in the documentary is about
[02:27:53] bringing the audience back in time.
[02:27:55] At one point, she returns exactly
[02:27:57] to the spot where her father landed on Omaha Beach.
[02:28:00] She closes her eyes to remember the D-Day, and the audience
[02:28:03] will be transported back to 1944, on the day of the landings.
[02:28:07] They see the photos and suddenly they're inside the frame.
[02:28:11] They're in the exact moment the photo was taken with incredibly
[02:28:14] immersive sound design.
[02:28:16] You really have to picture an immersive and interactive 3D bullet time
[02:28:19] of iconic moments. And this actually builds on top
[02:28:24] of our immersive video capture,
[02:28:25] because the scenes here are fully built in 3D from the ground up.
[02:28:30] The audience can literally move inside of them.
[02:28:33] This this is a crop that we've developed at TOG over the years
[02:28:36] that truly brings the past back to life for us.
[02:28:39] It is the ultimate immersion.
[02:28:42] And this is how by being intentional with immersion,
[02:28:44] we can truly serve the story.
[02:28:47] But immersion in the documentary or in any immersive experience
[02:28:49] doesn't come only from expanding your field of view. It also
[02:28:52] comes from bringing people closer to the story physically by
[02:28:56] letting them interact with it.
[02:28:59] For these experiments,
[02:29:00] there are two rules that guided our interactive design.
[02:29:03] First of all, it's the belief that someone's action is more
[02:29:07] important than someone's attention is more important than their actions.
[02:29:11] Interactions should only enhance your experience. They should never
[02:29:14] take anything away from it.
[02:29:16] Even if you don't interact, you won't miss a crucial element of the story.
[02:29:20] There is no sense of winning.
[02:29:22] There is no sense of losing when interactions are simple.
[02:29:26] They also let your story be the focus.
[02:29:28] Interactions in the experience make you connect with Jennifer.
[02:29:31] They're your literal touchpoint in the story. And this is why
[02:29:34] in the documentary, we give you the sensation of being alongside her here.
[02:29:39] As you can see, she's looking at her father's letters
[02:29:42] and a few seconds later you're going to be in front of the exact
[02:29:44] same thing in 3D. It's your turn to grab them, to hold them, to look at them.
[02:29:50] You look at what she's doing, and naturally you want to do the same.
[02:29:54] You truly feel like you're her guest.
[02:29:57] Later, she opens a box of historical objects to look at them.
[02:30:01] When it's your turn to hold them, you can literally touch history.
[02:30:05] And during all these interactions.
[02:30:07] The narration always continue as sets after
[02:30:09] and ends after a set duration of time.
[02:30:12] It ensures that the story keeps on moving forward, but
[02:30:16] interactions don't always require the viewer's input.
[02:30:20] In the documentary, we wanted to convey the idea that we all
[02:30:23] live in a world that's been shaped by D-Day, that the legacy of the event
[02:30:26] still lives around all of us.
[02:30:28] We wanted to create a very personal experience with the events. So we decided
[02:30:32] to use a viewer's room as our canvas.
[02:30:35] We used Vision Pro to scan automatically the surroundings of the users,
[02:30:39] which gives us a 3D map of the room on which we could apply our effects.
[02:30:44] At the start of the experiment, the viewer's surroundings
[02:30:46] slowly become covers with photos and films of the dead ending,
[02:30:49] bringing that legacy to life all around you.
[02:30:53] For us, it's a great example of how you can create a very personal experience
[02:30:56] for each viewer without their inputs.
[02:31:00] So now let's take a step back
[02:31:01] and recall how we use the field of view to increase immersion
[02:31:05] With interactivity. We can now engage viewers even more
[02:31:09] and you can see why. Featuring such a wide diversity of media, video,
[02:31:12] 3D models, interactions all with such,
[02:31:15] this high fidelity was absolutely essential.
[02:31:18] This truly is the core reason
[02:31:20] of why we built this experience for Vision Pro, because it
[02:31:22] allowed us to unleash our creativity across all technologies
[02:31:26] without any trade off.
[02:31:29] To bring together so many technologies into one single experience.
[02:31:33] We also created our custom system behind the scenes.
[02:31:36] We created the experience in the game engine UDC using Unity Spatial to build
[02:31:40] for visionOS,
[02:31:42] we customized the timeline to create a next generation editing
[02:31:45] tool for interactive experiences.
[02:31:47] This is truly what enabled us to bring this life to life.
[02:31:50] This concept of growing immersion.
[02:31:53] So now that we've seen how we can create highly differentiated
[02:31:56] experiences with interactions,
[02:31:58] I want to talk about how we can bridge the gap with what
[02:32:00] people already know and watch at a high level.
[02:32:03] It doesn't matter how complex your technology is,
[02:32:06] it should always feel natural to viewers.
[02:32:10] And this is why, for this documentary, we decided to lean
[02:32:12] heavily into the film and TV language. It creates a sense of familiarity.
[02:32:18] The app design was inspired by the TV experience in visionOS.
[02:32:21] The main screen that you see
[02:32:23] when you open the app looks like a streaming service, and we give
[02:32:25] information that you would find in One. The duration of description.
[02:32:29] We use words that people are familiar with. Watch play starts.
[02:32:32] People have to know what they're signing up for.
[02:32:35] The UI is also inspired from streaming services.
[02:32:38] It shows a timeline, a countdown that lets you know where
[02:32:40] you are in the film. It allows people to skip, to go to chapters, to play,
[02:32:44] pause all the things you will do when you're watching a film.
[02:32:48] And in case people wanted to show it to their friends, we also
[02:32:51] included a quick tutorial at the beginning to bring users up to speed on how
[02:32:55] to pinch and recenter their view.
[02:32:58] Finally, this logic is also baked into the content itself.
[02:33:02] In this presentation, I've shown you a lot of frame content.
[02:33:06] It follows the exact same logic.
[02:33:08] It's about creating an environment that users are familiar with.
[02:33:12] It's how we guide people gently toward immersive. It also creates moments
[02:33:16] of contrast that means the immersion truly shines
[02:33:20] for us.
[02:33:21] This is how we make immersive content more accessible and more mainstream.
[02:33:26] Before I wrap up, I want to share one final note with you. Since the release,
[02:33:30] we've been truly blessed by the reception of the experience.
[02:33:33] The film has gotten thousands of downloads on the App Store.
[02:33:35] It's been finalist at the Emmy Awards. It was selected
[02:33:38] at the Venice Film Festival. It only has five star ratings
[02:33:40] on the visionOS App Store.
[02:33:42] But this. This would have never been possible without the support
[02:33:45] of this immersive community when we started the project.
[02:33:49] The immersive community truly is our most precious asset and I really mean it.
[02:33:54] In June 2024, we launched a prototype on a private beta on Testflight.
[02:33:59] We had hundreds of Vision Pro users signing up and sharing
[02:34:02] their feedback with us.
[02:34:03] We learned a lot in the process.
[02:34:06] So today I want to thank everyone who contributed for your time, your ideas,
[02:34:10] your conversations with us because it truly changed the game. And finally,
[02:34:15] I want to say a special thanks to the incredible team at Tago.
[02:34:18] Because you're brilliant, you're talented. It's just a pleasure.
[02:34:20] And I'm so proud of what we're building together. And I want to thank
[02:34:23] everyone here for your time today and online and serenity back to you.
[02:34:34] Amen.
[02:34:36] I get a little touch listening to Victor talk about this.
[02:34:38] This community is really special.
[02:34:40] I love seeing the support that everybody's been giving to each
[02:34:43] other over the last year or so that this platform has been active,
[02:34:47] especially the immersive media creators.
[02:34:49] And I really, really love seeing the work that some of you have already put out
[02:34:53] and what's what else has come out so far.
[02:34:56] And I'm looking forward to hearing what else you folks have are cooking up now.
[02:35:01] Immersion and interaction on this platform.
[02:35:03] They get a lot of glory, and rightfully so.
[02:35:05] It's really, really cool what you can do, but great interfaces
[02:35:09] and laying out your content well in 3D space.
[02:35:12] This can also make all the difference between your audience diving
[02:35:15] into the details of your story, or being yanked right out to the surface.
[02:35:20] So we're going to talk a little bit about those two areas now.
[02:35:24] Interfaces. They are the backbone of your apps
[02:35:26] and experiences on this platform.
[02:35:28] They're used for navigation and hierarchy and to easily read about
[02:35:31] or find content. And on a spatial platform like visionOS,
[02:35:35] your interfaces will move off screens and live in the audience's world.
[02:35:40] They might be used in a small space, like a train car
[02:35:43] or a wide open living room.
[02:35:46] And whether you've designed interfaces for years or your learning
[02:35:48] design to support your immersive media content, there are some unique
[02:35:52] considerations for this platform.
[02:35:54] I'm going to highlight two areas today that I think are particularly
[02:35:57] relevant for media apps and experiences.
[02:36:00] Best best practices for spatial placement of your content,
[02:36:05] as well as how to make your interfaces easy to use.
[02:36:09] Let's start with placement. Now, because visionOS is a spatial platform,
[02:36:13] you can take advantage of depth
[02:36:15] and people surroundings in laying out your content.
[02:36:18] If your experience starts in a window or a volume,
[02:36:22] it's placed automatically in front of the viewer on launch,
[02:36:25] centered in their field of view. This applies even if they're laying back
[02:36:29] at an angle, like on a couch.
[02:36:31] And this way, your audience can immediately start enjoying
[02:36:34] content no matter where they are.
[02:36:36] When you're placing virtual objects, however,
[02:36:38] by default they're placed a little bit differently. They're relative
[02:36:41] to a coordinate space on the floor in front of the viewer.
[02:36:45] Now, this does mean that
[02:36:47] because content is placed relative to the floor in front
[02:36:49] of the viewer, if they're angled in some way or standing,
[02:36:53] they might not quite get the scene that you originally planned.
[02:36:57] So there are a few different ways to solve for this in your apps. One way is
[02:37:02] to start in a window,
[02:37:03] then have your audience place content themselves. I want
[02:37:06] to check out How Paradise,
[02:37:07] an educational experience that you saw a little bit earlier,
[02:37:09] does this Now card lets people explore a fantastic vintage car collection.
[02:37:16] It begins the experience in a browsing window,
[02:37:18] which appears right in front of the viewer, and when they select a car,
[02:37:21] you've got this small 3D model appears that appears
[02:37:23] and it's attached to the window.
[02:37:25] So when people move the window, the car comes with.
[02:37:27] But that's not where this experience ends.
[02:37:30] The viewer can tap and drag on the model
[02:37:32] to physically place it wherever they'd like.
[02:37:35] And if they want to make that a little bit bigger, they can pinch
[02:37:37] or they can double tap and it becomes life size in their room.
[02:37:41] This is a great example of a progressive and scaffolded flow for your audience.
[02:37:46] They still get an awesome experience, even if they just want
[02:37:49] to browse from a window. And if they have some free space,
[02:37:52] they can pinch and size the 3D model to where they'd like it.
[02:37:55] But if they want that full vintage garage experience,
[02:37:59] they can opt in. This is helpful if you're starting in a window,
[02:38:03] but you might be asking,
[02:38:04] what if your environment has 3D content from the start?
[02:38:07] What if you have an environment?
[02:38:09] Well, there are a few things you can keep in mind as a designer
[02:38:12] to ensure that your content gets laid out well for your audience.
[02:38:16] Vision Pro and visionOS.
[02:38:18] They let you request the current head position of your viewer.
[02:38:22] So instead of just placing content in front of them at floor
[02:38:24] origin, you can also observe their head
[02:38:27] to make sure they get the right picture.
[02:38:29] This is also really useful in experiences where you're building
[02:38:32] a fully immersive environment, and you're not quite sure if
[02:38:34] someone's sitting or standing.
[02:38:37] Now, one last tip in this vein.
[02:38:39] Did you know that there's a way for people wearing Vision Pro
[02:38:42] to quickly recenter every piece of content in their space in front of them? No.
[02:38:47] Some half. Yeah, I can see people making hardware button.
[02:38:49] It's the Digital Crown.
[02:38:50] So if you press and hold on the Digital Crown, all of the content will snap
[02:38:54] in front of the viewer. And remember, the audience always
[02:38:56] has agency in visionOS experiences, this is really crucial.
[02:38:59] And that means that yes,
[02:39:01] they're going to have content or control over where
[02:39:03] content is placed relative to them.
[02:39:05] So at any time your viewer can press
[02:39:07] and hold it on Vision Pro to recenter all content, windows volumes,
[02:39:11] and even 3D elements in front of them.
[02:39:14] So if they start sitting or they later decide to lay back,
[02:39:18] they can press and hold the crown and they move their content
[02:39:21] without ever having to physically pick it up and reposition it.
[02:39:24] Now this works for Windows and volumes, right?
[02:39:27] They automatically reappear in front of the viewer, while 3D
[02:39:29] content will recenter relative to the floor, environments will not recenter,
[02:39:33] right? You're not going to recenter, and all of a sudden the floor
[02:39:36] shifts up to to meet you.
[02:39:38] That would feel a little bit disorientating to people.
[02:39:41] But if you want your 3D content to be positioned in other ways,
[02:39:45] you can observe this button press in your experience
[02:39:48] to let your experience know that a recenter is happening.
[02:39:51] I want to show you our Mount Hood environment, which does
[02:39:54] this. So if I'm watching media in Mount Hood
[02:39:56] and I decide to go from a sitting position to laying down
[02:40:00] when I press the recenter,
[02:40:01] as I said, this environment's not going to change.
[02:40:03] Environment will stay at that position,
[02:40:06] but the screen itself will recenter to match my relative eyeline.
[02:40:11] This is a small thing,
[02:40:12] but these sorts of actions make all the difference to your audience
[02:40:16] as they experience your content.
[02:40:19] Now, there are a few specific considerations if you're designing
[02:40:22] for the viewer's real world surroundings.
[02:40:24] When we're talking about placement. The first is considering
[02:40:27] someone's physical free space.
[02:40:30] For example, if you're designing a portal based experience
[02:40:32] and you're like, oh, I want to put this up against a wall,
[02:40:36] that docking might look great in a large living room,
[02:40:39] but what happens if someone has a bunch of paintings on the wall,
[02:40:41] or they want to use it in a much smaller space?
[02:40:44] I want to show you how encounter Dinosaurs approaches this because
[02:40:47] I think it's really smart. In the background, as it launches,
[02:40:50] it makes a scan of the room,
[02:40:52] both to understand the space available to it and
[02:40:54] to find an appropriate surface to place that portal.
[02:40:57] But if there's not enough space to just stick the Cretaceous period on the back
[02:41:01] of a wall, the experience automatically adapts in tight spaces,
[02:41:05] the portal turns into more of this wraparound style experience
[02:41:09] and an even smaller areas like, say,
[02:41:11] you want to Watch encounter dinosaurs on a train.
[02:41:14] The portal will shrink and float in front of the viewer like that.
[02:41:18] Maybe you want to make content that feels like part of your audience's
[02:41:21] room, not just using a wall.
[02:41:23] Well, visionOS has a ton of tools to help here.
[02:41:25] It can recognize floors and walls,
[02:41:27] but it can also recognize angled planes and certain objects like tables.
[02:41:32] Victor just showed us how D-Day and the documentary is mapping the walls
[02:41:35] and the furniture and to to really bring people into that narrative.
[02:41:39] But you can also use these sorts of tools to make content feel real in a scene,
[02:41:44] Like building a tabletop story that snaps to an actual surface,
[02:41:48] or an experience where items have physics in your world and bounce
[02:41:51] off furniture and even get occluded.
[02:41:54] Finally, you'll want to consider whether you need movement
[02:41:57] in your experience and place content accordingly.
[02:42:00] For example, here the game blackbox has a puzzle that requires the viewer
[02:42:04] to stand up and spin.
[02:42:07] Now it needs to hint them in the right direction, so it
[02:42:09] actually provides a visual cue where when the puzzle launches,
[02:42:12] it's placed high above the viewer's head position if they're sitting.
[02:42:16] This encourages them to stand to see over the content,
[02:42:19] and if they shift at all, they might inadvertently begin the puzzle
[02:42:22] and realize what they have to do.
[02:42:25] These are just a couple of different ways that you can start
[02:42:27] to think about placement in your experiences.
[02:42:30] And once you're happy with that, it's important to understand
[02:42:32] how people are going to interact with it to get to the story.
[02:42:35] That's where your experience is. Interface comes in
[02:42:39] and the good news is in visionOS you get
[02:42:41] so much for free if you design with our system components,
[02:42:44] windows and volume styles, materials, buttons and presentations,
[02:42:49] perfectly sized elements, hover effects,
[02:42:52] and even support for platform accessibility features, there's a lot here,
[02:42:56] and for some of you in the room who are newer to visionOS development
[02:42:59] or even development in general,
[02:43:01] if you're a filmmaker or a creative technologist who wants
[02:43:04] to start building apps, this is a great place to get you
[02:43:06] started without you having to think about designing everything from scratch.
[02:43:10] For example, if you're building a media player,
[02:43:13] you get the player controller UI for free as well as controls not only
[02:43:16] in mixed immersion, but also in more immersive playback.
[02:43:20] You also automatically get access
[02:43:21] to system environment playback for media experiences
[02:43:24] and the option to invest in your own custom environment.
[02:43:28] And there are lots of resources on the developer website
[02:43:31] for building beautiful browsing experiences.
[02:43:34] So if you're new at this,
[02:43:36] you don't have to reinvent the wheel or the button when you're making an app.
[02:43:40] And yes, this is true even if you're a creative technologist who uses unity,
[02:43:44] our user interface framework actually interoperates
[02:43:47] with unity poly spatial experiences,
[02:43:49] and it's a great starting point to check out if
[02:43:51] unity is your preferred system of choice.
[02:43:55] But if you're going beyond the window and designing more
[02:43:57] immersive moments, you'll still need navigation.
[02:44:00] And fun fact you can use system UI components here too.
[02:44:03] You don't have to reinvent buttons just because you're going
[02:44:05] fully immersive. Whether you're making primarily an app with 3D content,
[02:44:10] if it's in a volume or an immersive environment,
[02:44:14] you can always think about creating custom window sizes
[02:44:17] for your content or attach something like an ornament if you
[02:44:19] want to create great utility controls.
[02:44:22] This would be useful if you needed a panel close to the viewer
[02:44:25] or separate from the content.
[02:44:26] And I'll give you an experience of something,
[02:44:29] or an example of something we already have on the platform that's doing that.
[02:44:31] And that's the Jupyter environment.
[02:44:33] This offers a control panel to adjust the time of day
[02:44:36] and watch the planet's rotation
[02:44:38] And the audience can reposition it using the window bar
[02:44:43] if they want it out of the way, and they can even press done
[02:44:46] when they're finished with it to continue enjoying
[02:44:48] the environment without closing it.
[02:44:52] Now, your 3D content can also support our system presentations.
[02:44:55] And those are things like menus, tooltips, popovers, alerts, and confirmations.
[02:45:02] These can be useful in a narrative experience like this little
[02:45:04] asteroids speech bubble right here.
[02:45:07] But it's also a great way to offer controls tied
[02:45:09] to a specific piece of content.
[02:45:12] And of course, you can design custom experiences where needed.
[02:45:16] But it's important to make any custom components you're building
[02:45:19] feel familiar. D-Day is a great example
[02:45:21] of an experience that needed a custom solution, as Victor was saying,
[02:45:24] for their for their story.
[02:45:26] But what Targo did is they designed their media player to feel very similar
[02:45:30] to the system player, like tapping to click or show UI
[02:45:35] as well as building in chapter support or easy play pause controls.
[02:45:40] All of these things can help even custom components feel
[02:45:43] familiar to your audience.
[02:45:46] Lastly, in fully immersive experiences that also have interactive content,
[02:45:50] you might want to keep the viewer largely focused on the content,
[02:45:53] but still offer them a way to easily enter or exit.
[02:45:56] Now, if your experience is highly interactive,
[02:45:59] you may already be using the tap gesture for something,
[02:46:02] so a tap to show and hide controls might conflict
[02:46:04] with something you're already doing.
[02:46:06] Instead, you can consider reserving the bottom of someone's field of view
[02:46:10] for persistent UI, like the way that the photos app does
[02:46:13] when showing a panorama. You've got that exit view button at the very
[02:46:16] bottom, and you can also consider, again, building components on 3D content.
[02:46:22] If I can leave you with one piece of advice on usability for interfaces
[02:46:26] whenever possible, keep it simple.
[02:46:29] Simplicity will help power your storytelling
[02:46:32] and help people focus on your story, not trying to navigate it.
[02:46:37] Now, we've covered a lot about the look and feel of your content and visionOS.
[02:46:42] But there's one more feature you can incorporate to elevate
[02:46:44] your audience's experiences.
[02:46:46] Sound.
[02:46:48] Now, if you're a filmmaker, you know the power of visuals
[02:46:51] paired with a great soundscape. Whether you're setting the scene
[02:46:54] of the world, giving life to characters,
[02:46:57] or even building tension without sound, you lose a part of the story.
[02:47:03] And that's true for experiences in visionOS, too,
[02:47:06] where other Apple platforms are often used, muted sound is on by default
[02:47:11] in visionOS, and that means it can be just as important as the visuals
[02:47:15] in helping people explore.
[02:47:17] Sound is also spatial on this platform.
[02:47:19] That means that someone wearing Vision Pro hears audio from
[02:47:22] an app or experience just the same way that you hear my voice.
[02:47:26] Audio reflects off of surfaces, objects, and materials.
[02:47:29] It feels real to someone wearing Vision Pro and externalized.
[02:47:33] And you can make some pretty cool experiences as a result of that.
[02:47:37] Today I want to share three examples of experiences
[02:47:42] on the platform that are doing sound really, really well.
[02:47:45] We'll look at them and we'll listen to them too.
[02:47:48] First, we're going to explore how to build a peaceful soundscape
[02:47:51] for an immersive environment like Mount Hood.
[02:47:56] Then we'll discover how apps like Disney+ are building
[02:47:58] environments that sound real, although
[02:48:03] maybe a little bit too real.
[02:48:08] This is a little too real too.
[02:48:10] We also are going to consider how sound can help define characters
[02:48:14] in an interactive experience, like encounter dinosaurs.
[02:48:18] So let's go away from the scary creatures
[02:48:20] for a second and start our journey in the forests of Mount Hood.
[02:48:24] I'm going to ask you all to close your eyes for a moment and just
[02:48:26] listen to the soundscape.
[02:48:32] What do you hear here?
[02:48:34] Light ripples on the water.
[02:48:38] The drip of a stream.
[02:48:40] A slight wind in the air.
[02:48:43] Even without seeing this environment,
[02:48:46] this soundscape helps you start to get a sense
[02:48:48] of the space you're in. The world around you and what you can expect.
[02:48:54] Go ahead and open your eyes.
[02:48:56] Now this environment,
[02:48:57] Mount Hood is a fully immersive experience for visionOS users,
[02:49:02] and it has a light and a dark version,
[02:49:04] as well as a realistic spatial soundscape to match both of those daytime
[02:49:08] and nighttime experiences.
[02:49:10] Now, it doesn't demand the audience's attention.
[02:49:13] It's here to add subtle emotion to the scene,
[02:49:16] and that's perfect because this environment is designed to live
[02:49:19] in the background as people use other apps.
[02:49:22] Now, I want to talk a little bit about how this environment was designed
[02:49:26] from a sound perspective.
[02:49:28] Our design team first took a trip to the actual Mount Hood,
[02:49:32] and they sampled some of the naturally occurring sounds there. As designers,
[02:49:36] this is a great starting point, but as our team found,
[02:49:39] you can't just expect to replicate the sounds of a place one on one.
[02:49:43] There are always surprises.
[02:49:45] For example, here's a clip from right next to the picture
[02:49:48] of the lake that we just saw that Danielle Price, one of our sound
[02:49:51] designers, got on location.
[02:49:52] I'm going to go ahead and play this.
[02:49:57] Hear that loud gurgling noise?
[02:50:00] That's a large water drainage system right off screen.
[02:50:04] Yeah. The noise is so loud you can't actually hear any
[02:50:07] of that pretty nature. We were listening to 3 or 4 slides
[02:50:09] ago. In fact, without context, it kind of sounds a lot like.
[02:50:14] Yeah, not really the vibe we're going for.
[02:50:18] So when you're designing soundscapes for your experience,
[02:50:21] reality can be a good place to start.
[02:50:23] But remember, you can also curate it if you want
[02:50:26] to make something more pleasant or weird or fun,
[02:50:30] you have the power to make your sounds complement their visuals
[02:50:33] in the best way possible.
[02:50:36] There are two main categories of sounds our designers use
[02:50:38] when they're curating a soundscape, and the first one is spatial audio sources.
[02:50:43] These are like sound elements that occupy a point in space, like birds,
[02:50:48] crickets, and frogs. And we also like to think about ambient background audio.
[02:50:52] This is the overall ambiance of a place.
[02:50:55] This audio is usually a surround mix,
[02:50:57] anchored to play all around the viewer
[02:50:59] and loop continuously without being noticeable.
[02:51:03] In 2023, at our Worldwide Developers Conference,
[02:51:05] we actually had a few members of our sound design team share
[02:51:08] how they use these categories to build the realistic soundscape of Mount Hood.
[02:51:12] And I'd like to play that excerpt for you today, because I
[02:51:14] think it's a really great example
[02:51:16] of how you can put all of these pieces together. So without further ado,
[02:51:20] I'm going to introduce Danielle from three from three two years ago.
[02:51:24] Take it away, Danielle.
[02:51:30] Maybe. Let's see. There we go.
[02:51:32] First, let's try placing the sounds of the crickets and frogs on the left
[02:51:35] and the right.
[02:51:40] Now let's adjust this.
[02:51:42] It's way too loud and feels too close.
[02:51:44] So we need to do two things first.
[02:51:47] Turn down the volume of each a few decibels,
[02:51:49] and then push the location of the sound into the distance
[02:51:53] so it can sound further away.
[02:51:55] Let's listen again.
[02:52:01] It's starting to feel more natural. Now let's add a couple frogs
[02:52:04] in the foreground on the shoreline.
[02:52:11] That sounds really great,
[02:52:12] but we don't want to hear the same frog over and over again from the same spot.
[02:52:17] So if we use randomization, we can create a more natural soundscape.
[02:52:22] We could achieve that by alternating between a collection
[02:52:25] of different frog recordings, as well as the location they are playing from.
[02:52:29] From there we can randomize the timing of when they are played.
[02:52:33] Now let's listen to everything together.
[02:52:40] There's still one more thing we need to add the overall ambiance of a place.
[02:52:44] These sounds are played and surround softly,
[02:52:46] adding ambiance to the space around you.
[02:52:53] Now let's listen to all the sounds together as it's experienced in the mix.
[02:53:07] That's pretty cool, right?
[02:53:10] It's all comes back together in a really, really nice way.
[02:53:13] And if you haven't checked out that session before, I really encourage it.
[02:53:17] Danielle goes into some really, really great detail about how to build
[02:53:20] spatial soundscapes for visionOS.
[02:53:22] Now, not every environment is designed to be subtle.
[02:53:25] Like Mount Hood. The environments
[02:53:27] of Disney+ are incredible standalone experiences for fans of shows and films.
[02:53:32] They're great for watching content in, but they're also rewarding to explore.
[02:53:38] And FX's Containment Room, which places us inside the world of alien Earth,
[02:53:42] is one of the absolute best examples of this.
[02:53:46] Let's watch and listen.
[02:53:49] Inside the containment room, we hear the sounds of the room,
[02:53:53] the crackle of electricity.
[02:53:58] Some clanking of chains.
[02:54:00] Some dripping water.
[02:54:07] And then we hear the hiss.
[02:54:12] Cool. Anybody have a flamethrower?
[02:54:15] So the goal for any environment here is to use sound
[02:54:19] and visuals to place you in the scene,
[02:54:21] and the containment room nails this on both fronts.
[02:54:26] The ambient background.
[02:54:27] It makes us feel right at home in this sci fi universe.
[02:54:30] And if you know alien or any of the alien properties,
[02:54:33] you also know what's lurking the second you hear that hiss.
[02:54:37] I want to look at this scene again, though, and I'm going
[02:54:39] to take the soundscape away.
[02:54:43] So here we are. We still have strong visuals and FX's containment room,
[02:54:47] flashing lights, creepy containers, dripping water.
[02:54:51] But there's less build up here.
[02:54:54] The tension is just not the same.
[02:54:57] And when I finally look around, if I see that Xenomorph,
[02:55:01] it feels more like a jump scare than a wary search.
[02:55:05] Listening to my environment without the cues that the sound brings,
[02:55:10] we lose out on some of the story.
[02:55:11] FX is trying to tell here.
[02:55:14] Sound can help direct people's attention,
[02:55:17] and that's really important for an experience like this one.
[02:55:21] And I kind of want to share something even cooler or more terrifying,
[02:55:24] depending on your feelings about Xenomorphs that FX did here
[02:55:28] to direct attention the aliens not just hiding behind that pillar watching you,
[02:55:32] it actually stalks you around the environment.
[02:55:36] Let's go ahead back and return to where we left it behind this pillar
[02:55:40] so you can start to hear the xenomorphs clicks and hisses,
[02:55:43] and in Spatial Audio it feels right above you.
[02:55:48] But in addition, as you hear that, you hear it move around the environment.
[02:55:52] You hear him crawling around.
[02:55:54] You can tell exactly where it might be lurking, including, yes,
[02:55:57] it climbs over you. And this sound not only directs attention
[02:56:02] when you're wearing Vision Pro, but it also helps set
[02:56:05] expectations as the viewer.
[02:56:08] Now, for me personally,
[02:56:10] I love the alien films and I also am terrified of horror and thrillers.
[02:56:16] It's a weird dichotomy here, I know,
[02:56:17] but this environment I actually feel really good in,
[02:56:21] and it hits that exact right balance for me because I can hear the Xenomorph,
[02:56:26] I can hear the hisses and growls, but in hearing those sounds,
[02:56:30] because it's Spatial Audio, it's positioned in such a way,
[02:56:33] and it's far enough from me that I know that it's very unlikely
[02:56:37] that the Xenomorph is going to jump in my face and try and eat me.
[02:56:40] I know exactly where it is in the room, and exactly how scared
[02:56:44] or how wary I should be.
[02:56:46] And especially if you're building something that's thriller in nature
[02:56:50] or horror sound can just add that extra beat to really help ground your viewer
[02:56:55] and make them feel comfortable in their environment, or at least as comfortable
[02:56:59] as they can be if there's an alien stalking them.
[02:57:03] Let's leave our immersive environments for now. I think we've talked
[02:57:05] enough about Xenomorphs
[02:57:07] and head back in time to the Cretaceous period specifically,
[02:57:11] and take a listen to the interactive world of encounter dinosaurs
[02:57:15] as a narrative experience that lives partially in the real world.
[02:57:19] Encounter dinosaurs has a really interesting balance to strike.
[02:57:22] Even though it's interactive, it's still a very cinematic experience.
[02:57:26] It's a narrative story first and foremost,
[02:57:28] and it's important that sound reflect these cinematic environments.
[02:57:33] And the experience also has a job to do, though it needs
[02:57:36] to make viewers feel transported millions of years into the past,
[02:57:40] and to make characters from that past world feel real in someone's space.
[02:57:45] So I want to look at how Encounter Dinosaurs approached each
[02:57:48] of these three BeatsX.
[02:57:50] Now, while the entire experience isn't scored
[02:57:53] with music that might feel a little bit heavy, there is a brief
[02:57:56] musical introduction to help set the tone of the narrative.
[02:57:59] Let's go ahead and listen.
[02:58:05] Now, this plays around in sort
[02:58:07] of that surround ambient background mix that we talked about earlier
[02:58:11] while you have this interaction with the butterfly,
[02:58:14] and the score continues while you're interacting with the butterfly.
[02:58:17] But the second that that butterfly leaves you to return
[02:58:21] to the Cretaceous period, as that portal's opening,
[02:58:25] the sound fades away.
[02:58:27] We transition to the sounds of prehistoric volcanic life, and we get thunder
[02:58:34] instantly. We have been moved inside this environment,
[02:58:38] and one of the reasons that we're doing this, this sound, is reverberating
[02:58:42] inside the environment of the portal,
[02:58:44] but that sound is also bleeding out into the viewer's space.
[02:58:47] This causes a boundary that's been breached between the inside
[02:58:50] and the outside. And it sounds really, really cool.
[02:58:54] And now that the scene is set,
[02:58:55] encounter dinosaurs can use specific sound sources with its characters
[02:58:59] to make them feel real.
[02:59:02] So you'll see as characters enter the scene,
[02:59:05] there are audiometers on their feet, their mouths,
[02:59:09] their tails to ensure that every stomp on the ground
[02:59:12] or guttural growl feels like it's coming from that point in space.
[02:59:17] When something sounds real, it can feel that much more real.
[02:59:23] These sounds can help give weight and dimension to the characters,
[02:59:27] and they're also used to direct attention
[02:59:29] in the scene, just like Alien Earth does. Before the first dinosaur arrives,
[02:59:33] for example, the audience will hear a small chirp erupt from the fissure.
[02:59:39] It's really cute
[02:59:41] when the larger rajasaurus is first introduced, the experience plays loud,
[02:59:46] booming steps coming from the left
[02:59:49] before you ever see the rajasaurus.
[02:59:54] By the time the experience ends,
[02:59:56] the audience knows these dinosaurs by sound almost as well as by the visuals.
[03:00:02] And I don't have the sounds of this
[03:00:04] because I don't want to spoil how cute this moment is for you
[03:00:07] in real life if you haven't gotten this ending yet,
[03:00:09] I encourage you to go back and check it out because they're very sweet.
[03:00:14] Now, no matter what experience you're looking to make in visionOS,
[03:00:17] I hope you're starting to get an idea that sound is a crucial part
[03:00:21] to help you bring your story to life and make it feel real.
[03:00:26] We've covered a lot of ground today,
[03:00:29] and no matter your experience,
[03:00:31] I do hope you've learned at least one new thing about
[03:00:33] designing for this platform.
[03:00:35] And if you want to learn more,
[03:00:37] we've got a ton of incredible resources on the developer website
[03:00:41] to help you get started. For those of you in the room,
[03:00:43] we'll also be hosting design consultations
[03:00:46] on Wednesday evening and all day Thursday.
[03:00:48] So if you want to talk in more detail about how you can apply
[03:00:50] these design principles and many more to your own experiences,
[03:00:54] I'd love to chat with you.
[03:00:55] In part, I just love nerding out with this group. It's really fun.
[03:00:59] Now, if I can leave you with one final piece of guidance,
[03:01:03] start with what you know. Well, there's a lot of room to experiment here.
[03:01:06] Many of you already have great ideas you've produced for other
[03:01:09] mediums or platforms,
[03:01:11] and it's worth starting your explorations or continuing your explorations
[03:01:14] if you're already on Vision Pro right there.
[03:01:16] And as you're starting to think about making something new
[03:01:19] or going beyond that,
[03:01:21] ask yourself what excites you about making work for this platform?
[03:01:25] What elements have we talked about today that can help your storytelling?
[03:01:29] How do you want to use the spectrum of immersion to better tell your story?
[03:01:33] How are audiences going to interact in your story,
[03:01:36] and how can you use sound
[03:01:38] and other tools to really enrich your content for Vision Pro?
[03:01:43] I'm hopefully looking forward to speaking more with everybody
[03:01:45] about this this evening at the mixer, but for now,
[03:01:48] we're going to take a quick break and then we'll return as Nathaniel
[03:01:51] shows us how to build some of the things that I've just been talking
[03:01:54] about, and to take us behind the scenes of creating an experience
[03:01:57] for Vision Pro and Reality Composer Pro.
[03:02:00] Enjoy, folks, and thank you so much.
[03:02:04] So next up we've been talking a lot about conceptualization for visionOS.
[03:02:09] Right. How we can make really great immersive video. How we can design
[03:02:13] really great interactive experiences. The second half
[03:02:15] of the day is all about turning those conceptualizations into action.
[03:02:20] So I'm really excited to introduce Nathaniel.
[03:02:23] He works in reality Kit and helps developers and creators make really,
[03:02:28] really cool experiences for Vision Pro.
[03:02:30] Nathaniel is going to take us through a little bit of what went into building.
[03:02:34] One of the experiences that we released as a sample project this last summer.
[03:02:38] So without further ado, Nathaniel.
[03:02:46] Prompter I need the clicker.
[03:02:50] The clicker. I got you.
[03:03:00] Hello, my name is Nathaniel and I'm an engineer here at Apple.
[03:03:04] So you've dreamed up the perfect experience you want
[03:03:07] to bring to life on visionOS.
[03:03:09] Apple Vision Pro is the most capable platform for bringing spatial experiences
[03:03:13] to your audience. How do you actually start building?
[03:03:17] Today, we'll explore how you can bring 3D immersion
[03:03:20] to your storytelling experience with Vision Pro with Realitykit.
[03:03:25] During this presentation,
[03:03:27] I'll be using assets and examples from a sample project Petite Asteroids,
[03:03:31] that we released earlier this year.
[03:03:33] This is a vertical slice of a complete spatial experience on Vision Pro.
[03:03:38] The full Xcode project, including the assets you'll see today,
[03:03:41] is available for download on the Apple Developer website.
[03:03:45] You can build a project for yourself and experience it in Xcode,
[03:03:47] simulator or on device.
[03:03:51] There's a lot more to this project that I won't be able to get
[03:03:53] into today, so I hope you're able to download this project
[03:03:55] after the presentation and try it for yourself.
[03:03:59] We know many of you are eager to see your content on visionOS.
[03:04:04] We want you to know that you don't have to start your project
[03:04:06] from scratch. You can bring your existing experiences to visionOS.
[03:04:11] There are several different pathways to getting your content
[03:04:13] on device, so let's go over a couple of them
[03:04:17] first.
[03:04:18] Existing projects built
[03:04:19] with native Apple frameworks like Realitykit will have the easiest
[03:04:23] time bringing their experience to visionOS, because Realitykit
[03:04:26] works great across Apple platforms.
[03:04:31] You can also build new experiences,
[03:04:33] new experiences from the ground up with Apple frameworks.
[03:04:36] The Encounter Dinosaurs Experiences was built with Realitykit.
[03:04:41] Alternatively, if you have a project built with unity, Unreal or Godot,
[03:04:47] you can configure your project to target visionOS.
[03:04:52] These game engines all have a well-established track record
[03:04:55] for building Triple-A games
[03:04:57] and fully immersive experiences using workflows many people are already
[03:05:00] familiar with,
[03:05:03] and you can also take advantage
[03:05:04] of your existing skills in these game engines to create
[03:05:07] groundbreaking experiences for Vision Pro like Tiago did
[03:05:10] with D-Day the Camera Soldier,
[03:05:12] the studio uses Unity Poly Spatial to design a custom immersive player
[03:05:16] for their experience.
[03:05:19] Let's talk about why you might want to go with native Realitykit
[03:05:22] over other options, like third party game engines.
[03:05:26] First, Apple frameworks naturally work great across Apple platforms.
[03:05:33] If you've already built an AR app with Realitykit for iOS and iPadOS,
[03:05:38] you can bring that same code to visionOS.
[03:05:40] And new this year, Realitykit is now available on tvOS.
[03:05:48] Realitykit is built to work together with other Apple frameworks
[03:05:52] to create unique experiences.
[03:05:54] This means you can use tools like AV Kit
[03:05:57] and SwiftUI to bring additional functionality to your app.
[03:06:01] Let me give you some examples.
[03:06:04] AV Kit gives you tools for playing back audio and video on visionOS.
[03:06:09] To the right is a recording of an app you can make to playback spatial videos.
[03:06:15] If you bring reality Kit into your app,
[03:06:17] you can elevate the immersion with rendering effects
[03:06:19] and immersive environments.
[03:06:24] Another powerful framework is SwiftUI.
[03:06:27] SwiftUI gives you everything you need to define your apps, windows, volumes,
[03:06:32] and spaces, as well as the content that exists inside them.
[03:06:37] And when you combine SwiftUI with Realitykit,
[03:06:40] you can build UI controls that directly interact with 3D models in your scene.
[03:06:48] Of course, going with Apple's first party APIs means you'll always have access
[03:06:53] to the latest technologies as we make them available, like Nearby Sharing,
[03:06:57] which you'll hear more about from Ethan and Alex later this afternoon.
[03:07:02] Today, I'm going to introduce you to one of my favorite frameworks,
[03:07:08] Realitykit.
[03:07:10] We announced Realitykit in 2019. Since then,
[03:07:13] we've continued to improve Realitykit, and today it is more capable than ever,
[03:07:17] works across Apple devices,
[03:07:19] and is part of a complete suite of frameworks for building interactive apps.
[03:07:25] So what kind of experiences can you create with these technologies?
[03:07:31] You can make robots shoot sparks
[03:07:33] and fall in love without ever leaving a window.
[03:07:41] You can explore the Grand Canyon from your tabletop.
[03:07:52] You can build an amazing theater environment for your audience
[03:07:55] to enjoy your movies.
[03:08:00] You can help a little chondrite get back to her friends from
[03:08:03] the comfort of your living room.
[03:08:07] Or fully immerse someone in the beauty of the Wild West.
[03:08:17] We built all of these experiences with reality Kit,
[03:08:20] and today I'm going to show you how you can get started.
[03:08:25] For this presentation, I'll first go over how to work with 3D assets.
[03:08:30] Then after a quick demo, I'll move on to talk about designing immersive scenes.
[03:08:38] Next, I'll talk about bringing interactivity to our experiences,
[03:08:42] and then we'll take what we've learned and apply it in another
[03:08:44] demonstration. So let's get started.
[03:08:50] In order to build apps that take advantage of a 3D space,
[03:08:53] you'll need to understand how to work with 3D assets.
[03:08:57] 3D assets can come in many different file formats,
[03:08:59] so let's take a high level look at some of the other formats out there today.
[03:09:05] The most basic format is obj,
[03:09:08] which often essentially contains just a single 3D model.
[03:09:11] It has limited support for materials and no support for animations.
[03:09:18] Then there's a large group of more modern formats, including FBX and Gltf.
[03:09:23] These usually support multiple models that can be laid out in a scene
[03:09:26] graph, and have varying levels of support for materials and definitions.
[03:09:30] Many are tied to proprietary tools.
[03:09:35] USD supports all of this and is additionally designed to be highly scalable.
[03:09:40] Pixar developed USD for its use in films,
[03:09:44] so representing millions of objects is the typical case.
[03:09:50] And USD is built with collaboration as a core feature,
[03:09:54] allowing for many artists
[03:09:55] to work on a single scene without getting in each other's way.
[03:10:02] USD stands for Universal Scene.
[03:10:04] Description.
[03:10:07] It was originally created by Pixar for movies or as we like to call it,
[03:10:11] linear media.
[03:10:13] Today, USD is quickly becoming an industry standard for 3D content thanks
[03:10:19] to widespread adoption by companies like Apple and Nvidia.
[03:10:24] Usdc, Usdc, and USDA are types of USD files, each for different purposes.
[03:10:36] To create USD files, you'll need to use a digital content creation
[03:10:40] or DCC app like blender, Maya, Houdini or ZBrush.
[03:10:48] These are professional grade tools with complex workflows
[03:10:51] and are used to create assets for film and Triple-A video games.
[03:10:57] With the DCC, artists can manipulate the vertices of an object directly
[03:11:01] or even sculpt the shape out of virtual clay.
[03:11:05] When the asset is ready, these apps can export 3D content to USD.
[03:11:12] But what do you do with the USD file?
[03:11:15] That's where Reality Composer Pro comes in.
[03:11:19] Reality Composer Pro is Apple's scene authoring tool
[03:11:23] for building spatial content with USD for Realitykit without code.
[03:11:30] Reality Composer Pro is included with Xcode.
[03:11:33] When you create a new project targeting visionOS,
[03:11:36] Xcode will create a Reality Composer Pro package inside your project,
[03:11:40] and this is where you'll organize your spatial assets.
[03:11:46] Here's a screen capture of Xcode just after I created a new project.
[03:11:50] On the left side under packages is the reality Kit content package.
[03:11:56] So let's click to expand it.
[03:12:00] Inside you can see the source assets in my project.
[03:12:04] There isn't much here yet because this project is new.
[03:12:07] But as I import assets into Reality Composer Pro,
[03:12:10] they will begin to show up here.
[03:12:14] And I can open this in Reality Composer Pro by clicking this button.
[03:12:21] Reality Composer Pro lets you design scenes for spatial apps
[03:12:24] and experiences without code.
[03:12:27] So let's jump to the first live demo of this presentation
[03:12:30] and see what Reality Composer Pro looks like
[03:12:32] and how you can use it to build scenes from 3D assets.
[03:12:36] For this demonstration,
[03:12:38] I'll be using assets from a larger sample project, Petite Asteroids.
[03:12:42] There's a lot to this project.
[03:12:44] It's a vertical slice of a complete volumetric experience on Vision Pro.
[03:12:51] The full project, including all the assets you'll see today and more,
[03:12:55] are available to download on Apple's developer website.
[03:12:59] So let's go over to the podium and I'll start the demonstration.
[03:13:05] So I'm going to go ahead and open up this project that I
[03:13:08] prepared ahead of time.
[03:13:10] So what you see on screen now is Xcode.
[03:13:12] And this is very early on in the development of petite asteroids.
[03:13:17] So we've started with one of the default Xcode visionOS
[03:13:20] templates that Xcode provides.
[03:13:22] And on the left here, all we've done so far is really we've added we've brought
[03:13:26] in some some assets into our reality kit content package.
[03:13:29] And to show you that, I'll just go down here
[03:13:32] to click on this package button and let's open up Reality Composer Pro.
[03:13:37] I'm just going to quickly close this tab so we can start from a fresh canvas.
[03:13:42] So here we have Reality Composer Pro open
[03:13:44] in front of us. We don't have any scenes open yet, so we can change that.
[03:13:49] I'm going to go to the models folder
[03:13:52] here.
[03:13:53] We have our source assets in our project.
[03:13:56] And you'll notice they're all pink. They're pink and that means
[03:13:59] they're missing textures. This pink striped color means they don't
[03:14:02] have a text or don't have a material yet applied. So in order
[03:14:06] to apply a material, we'll create a new scene in Reality Composer Pro.
[03:14:11] So in the project browser I'll click this button here.
[03:14:15] And what I want to do is bring in a USD reference to one of my source assets.
[03:14:19] And so I can do that using the plus button here on the left side
[03:14:23] in the scene hierarchy window.
[03:14:25] I'll go down to reference.
[03:14:29] I'm going to look for the model that I want to edit. I'm going
[03:14:32] to select this five container.
[03:14:35] You'll notice that it comes in offset from the origin.
[03:14:38] That's just how the artist had prepared it ahead of time.
[03:14:41] You'll see with the other pieces in this butte that I'm going to create later,
[03:14:45] that they'll kind of fit together like a puzzle piece.
[03:14:47] And that's thanks to the way the artist was able
[03:14:49] to offset the mesh ahead of time.
[03:14:51] But what we want to do for this demonstration is apply a material
[03:14:54] to this pink striped rock.
[03:14:56] And so we can do that
[03:14:59] with another USD reference.
[03:15:02] So I'm going to reference a material that I've already prepared ahead of time.
[03:15:05] And later on I'll show you how to create materials.
[03:15:08] But for now let's use a reference to an existing material.
[03:15:12] And I'll go here to my scene.
[03:15:15] I'm going to click this material I've created.
[03:15:19] So now in Reality Composer Pro we've created a new scene.
[03:15:23] We're using USD. References to a source asset in a prepared material.
[03:15:27] And in order to apply the material, I'll click the entity.
[03:15:31] The entity I'll go over here to the right side
[03:15:35] in the materials binding section I can now select route material.
[03:15:42] And there we go.
[03:15:44] So that's one way we can start to modify our source assets.
[03:15:47] But we don't want to stop here.
[03:15:49] We can continue to use USD
[03:15:51] and USD references to build up layers of complexity in our scene.
[03:15:55] So for this demonstration,
[03:15:56] I'm going to show you how we can build a fully immersive
[03:15:58] environment in Reality Composer Pro.
[03:16:00] And I'll start with a new scene.
[03:16:06] A great place to start
[03:16:07] when you're building fully immersive environments is with a SkyDome
[03:16:10] asset, and Reality Composer Pro does provide a default one out of the box,
[03:16:14] and you can add it to your scene with this plus button.
[03:16:17] You can go down to environment, click SkyDome.
[03:16:22] You'll notice our viewport just changed. That's because we've added
[03:16:25] a new entity to our scene.
[03:16:28] And if I zoom out a little bit we can see what that looks like.
[03:16:35] So really all this SkyDome is,
[03:16:36] is just a very large asset that completely surrounds the user
[03:16:40] and all its faces are facing inward.
[03:16:43] But this is kind of a gray void.
[03:16:45] It's not very interesting yet.
[03:16:47] And of course I've prepared a more interesting asset ahead
[03:16:49] of time. So I'm going to delete this default skydome.
[03:16:55] And now I'm going to bring in a USD reference to an asset
[03:16:57] I've prepared ahead of time.
[03:16:59] So reference
[03:17:02] scenes,
[03:17:04] find my SkyDome scene here and I'll select that.
[03:17:09] Now if I zoom in to the center.
[03:17:14] I can use the controls in the bottom left to sort of look around the scene
[03:17:19] as if I was on device in the headset.
[03:17:21] And you can see that this skydome now fully immerses me in this environment
[03:17:26] on all angles. I can look up and I can see the sun, and I can see
[03:17:29] this kind of dry desert landscape in all directions.
[03:17:33] But I'm going to show you how we can continue to bring in our other
[03:17:36] prepared assets that we like.
[03:17:37] The five piece that I just prepared earlier.
[03:17:40] So we're going to skip ahead a bit.
[03:17:42] I prepared these other scenes for us.
[03:17:47] I'm going to show you a quicker way we can bring in a USD
[03:17:49] reference to our scene.
[03:17:50] And that's just dragging and dropping into the scene hierarchy.
[03:17:55] Let me zoom out a bit.
[03:17:59] So that's a distant terrain piece that kind of blends in the color
[03:18:02] of the background. I'm going to bring in another piece a ground piece.
[03:18:07] And now you can see how I mentioned these are kind of starting
[03:18:09] to fit together like puzzle pieces.
[03:18:11] And that's just because of the way the artist had prepared these assets ahead
[03:18:14] of time. So I'm going to select shift select to select multiple assets.
[03:18:20] I'll select the platforms as well.
[03:18:23] I'll drag all of those into my scene.
[03:18:29] And there we go. So now we've assembled an entire immersive
[03:18:33] scene using these prepared assets
[03:18:36] in Reality Composer Pro without using any code.
[03:18:39] But of course, we want to see what this looks like
[03:18:41] on device or in the simulator.
[03:18:43] So I'm going to switch back to Xcode.
[03:18:49] And open up this project that I've built ahead of time.
[03:18:54] And if I click play.
[03:18:58] It should build very quickly and launch inside the simulator.
[03:19:03] If I show the immersive space,
[03:19:06] there we go.
[03:19:08] And so if you were on device, you could imagine yourself
[03:19:10] standing here at the at the base of this enormous butte. You could look around
[03:19:14] in every direction.
[03:19:17] And that's one way you can really quickly build a fully immersive environment
[03:19:21] in Reality Composer Pro without using any code.
[03:19:25] So that's the end of the first demo. I'm going to jump back
[03:19:28] to the The presentation,
[03:19:31] and we'll learn more about how we can use Reality Composer Pro
[03:19:33] to add more interest to this scene.
[03:19:37] So now that we know how to how we can bring our content
[03:19:39] into Reality Composer Pro, we've even built our first spatial scene.
[03:19:44] Let's dive deeper into the powerful scene design tools
[03:19:46] available in Reality Composer Pro.
[03:19:50] To the right is a screen capture of the project browser and petite asteroids.
[03:19:54] It shows all the USD assets I've already imported into this project.
[03:20:00] From the previous demo.
[03:20:02] You know, I like to call these source assets because I haven't
[03:20:05] yet been further refined with added materials or custom behavior.
[03:20:10] To build with source assets.
[03:20:11] Create a new scene and use USD references to bring in other USD files.
[03:20:16] Here's our five piece open in a new scene.
[03:20:21] You can tell that we're working with a USD reference to our entity
[03:20:25] by the blue arrow and italicized entity names.
[03:20:30] Let's explore how we can apply a material to this. These usds.
[03:20:36] The pink stripes on our model mean no material is applied
[03:20:41] to apply material. Select the entity and if there are materials in your scene,
[03:20:46] you can select them in the drop down inside the materials
[03:20:48] binding section of the inspector.
[03:20:51] This will apply to all descendant entities as well.
[03:20:55] That looks great.
[03:20:58] You can use different types of materials depending on what
[03:21:01] you want your model to look like. So let's dive deeper
[03:21:04] into how you can create materials inside Reality Composer Pro.
[03:21:10] We built these materials with Shader graph.
[03:21:14] Shader graph lets you work visually with material properties, inputs,
[03:21:18] and outputs to design the logic that renders your spatial content.
[03:21:24] In petite asteroids, we use Shader Graph to optimize the look
[03:21:27] and feel of the characters on the butte.
[03:21:30] The shadows below the characters you see on screen are actually being drawn
[03:21:34] by a custom shader graph material.
[03:21:36] They aren't real shadows like what you'd expect from a stage light.
[03:21:41] And for the character, when she jumps,
[03:21:44] we apply a subtle squash
[03:21:46] and stretch effect using a shader graph material as well.
[03:21:49] There's a lot to cover,
[03:21:50] but let's look at some of the basics so you can get started.
[03:21:56] Here's one of the scenes from the earlier demo. This is the Butte three piece,
[03:22:01] and it's somewhere in the middle of the structure.
[03:22:06] In the bottom of the window. You can see the shader graph
[03:22:08] editor. Open the panels inside represent the rendering logic for my material.
[03:22:16] Let's take a moment to walk through what this material is doing
[03:22:18] because it isn't very complex.
[03:22:22] You can start to understand the shader graph by reading from right to left,
[03:22:26] starting from the outputs node.
[03:22:30] The outputs node has a single input for the surface, an unlit surface.
[03:22:35] These are simple, highly performant shader graph nodes
[03:22:38] because they don't interact with lighting in our scene.
[03:22:44] The unlit surface has a single input for color an image node.
[03:22:48] This is where you can input the textures for your model.
[03:22:54] This is the texture of one of the butte pieces from petite asteroids.
[03:22:58] You might be able to imagine wrapping this image around the surface
[03:23:01] of an object, kind of like papier maché,
[03:23:03] so that the cracks and shadows
[03:23:05] in the texture perfectly match the geometry of the model.
[03:23:10] And that's exactly what we're doing. This source asset was prepared
[03:23:13] by an artist who also provided the texture,
[03:23:16] so the faces on the model will line up exactly
[03:23:18] with the pixels inside the image.
[03:23:23] This process is called UV mapping.
[03:23:26] When you configure a simple unlit shader like this
[03:23:29] and apply it to the source asset,
[03:23:31] the model instantly appears beautifully rendered in our scene,
[03:23:35] just as the artist intended.
[03:23:40] The materials and petite asteroid were created in Reality Composer Pro
[03:23:44] with Shader Graph, in combination
[03:23:46] with other advanced shader techniques made possible by Realitykit
[03:23:50] to create these beautiful scenes in your living room.
[03:23:57] Next, I want to talk about the timeline feature in Reality Composer Pro
[03:24:03] timeline is a no code solution for sequencing actions
[03:24:07] and behaviors in your scene.
[03:24:11] For petite asteroids,
[03:24:12] we wanted to tell the story of a chondrite after she crash lands on Earth
[03:24:16] and is separated from her rocky friends.
[03:24:19] When a person opens petite asteroids for the first time,
[03:24:22] they're presented with this intro sequence, which was made
[03:24:25] possible by timeline feature in Reality Composer Pro.
[03:24:31] Here's what the timeline editor looks like.
[03:24:34] Timeline lets you sequence actions to be executed in a particular order
[03:24:38] at a particular time.
[03:24:41] On the left panel is a list of all the timelines.
[03:24:47] The center is the main timeline editor,
[03:24:51] and the right panel is a list of all the available built in actions.
[03:24:58] And the play button will let you preview your timeline in the viewport.
[03:25:02] You can go further with timeline by sending notifications
[03:25:04] that you respond to in code.
[03:25:08] In petite asteroids. We use timeline notifications
[03:25:11] to trigger procedural animations,
[03:25:13] like the ramping fire particles trailing behind this meteorite. And
[03:25:17] to show you I like the speech bubbles above characters.
[03:25:23] Now let's talk about how Realitykit enables you to add interactivity
[03:25:27] to the entities and scenes you design inside Reality Composer Pro.
[03:25:34] We've been working with entities in the previous demo and throughout
[03:25:36] this presentation.
[03:25:40] For example, when you load a USD asset into your scene using Realitykit APIs,
[03:25:46] an entity gets created with components like model, component, and transform.
[03:26:00] Let's fast forward a bit in the development of petite asteroids,
[03:26:03] and take a look at how you can attach components to your entities
[03:26:06] to give them additional functionality. Here's a new scene we've created
[03:26:09] for our main character.
[03:26:14] With the entity selected.
[03:26:16] The Inspector now shows information about the components
[03:26:19] attached to the entity.
[03:26:23] The transform contains data for the entity's position, rotation,
[03:26:28] and scale in 3D space.
[03:26:30] If I were to move or scale this entity, that change would be reflected here.
[03:26:37] I further customized this entity by giving it a Charactercontroller component.
[03:26:42] Charactercontroller component works great for entities that move
[03:26:45] and slide around on surfaces in response to input.
[03:26:50] To learn more about the different components available to you,
[03:26:53] visit the developer website.
[03:26:57] Let's build a mental model of how to design entities in Realitykit.
[03:27:02] Here's a simplified view of our character entity.
[03:27:07] Realitykit lets you build up functionality
[03:27:09] and behavior by composing entities from sets of components.
[03:27:15] All entities in reality Kit have at least a transform component.
[03:27:20] This makes it possible for the entity to have a position, orientation,
[03:27:24] and scale in the scene.
[03:27:28] To create a ball entity,
[03:27:31] you can give an entity a model component for the mesh and materials.
[03:27:34] A collision component to register collision events, and a physics
[03:27:38] body component so that it can move in response to forces.
[03:27:45] For character entity, you can also use a model component,
[03:27:49] but instead of using a collision or physics body component,
[03:27:52] use a character controller component to interact with the physics simulation.
[03:28:00] And then for a portal entity.
[03:28:03] The key is to use a portal component in combination with a model component.
[03:28:10] As an exercise, let's investigate how we can create portals using entities
[03:28:15] and components.
[03:28:18] Petite asteroids uses an L-shaped portal
[03:28:21] to frame the content inside a volumetric window,
[03:28:23] and this looks amazing on device.
[03:28:27] To create a portal setup,
[03:28:29] start with an entity with a mesh with the portal shape you want.
[03:28:33] I created this L shape inside blender.
[03:28:38] Then add a portal component to this entity.
[03:28:43] Next, add a portal material to your model component.
[03:28:48] But without a world to render, portal material doesn't do much on its own.
[03:28:54] Choose a second entity as your world entity and give it a world component.
[03:28:59] For petite asteroids, our world entity is the container entity for our SkyDome,
[03:29:05] the Butte assets and everything in our scene.
[03:29:10] You then specify this root entity as the target entity for your portal.
[03:29:17] So when you start with a portal entity
[03:29:21] and your world entity.
[03:29:25] You'll get something like this.
[03:29:27] Hold on.
[03:29:31] The butte is getting clipped when we look at it from certain angles.
[03:29:36] At a portal crossing component
[03:29:38] to the entities that should be rendered outside the portal.
[03:29:44] Perfect.
[03:29:48] Additionally, we've set the crossing mode on this portal component
[03:29:51] to be positive Y. This ensures the entities across the portal
[03:29:55] in the way that we expect.
[03:30:02] You may have heard of entities and components in the context of X
[03:30:06] or entity component systems.
[03:30:09] Systems contain logic for working with entities and components,
[03:30:13] and are the third piece of the way Realitykit enables you
[03:30:16] to create interactive spatial experiences.
[03:30:22] Custom systems are written in Swift inside your Xcode project.
[03:30:27] Systems allow you to provide custom logic to your spatial experience.
[03:30:33] Create a system by defining a new Swift class that implements
[03:30:37] the system protocol.
[03:30:41] Systems have an update function that is called each frame.
[03:30:45] This is where you can modify your entities over time.
[03:30:50] Create queries to search for specific entities,
[03:30:53] such as all entities that share a specific component.
[03:30:56] Then each frame you can use the query
[03:30:58] to iterate over your desired set of entities.
[03:31:04] Let's move on from looking at code and talk about how you
[03:31:07] can bring interactivity to your realitykit entities with SwiftUI gestures.
[03:31:16] With gestures. People can pick up virtual content naturally
[03:31:20] using the advanced hand tracking capabilities of Vision Pro.
[03:31:26] You can use gestures to allow people to interact with your content
[03:31:30] in ways that they expect,
[03:31:32] like pinching and dragging to move items around a space.
[03:31:40] In petite asteroids. We use a spatial tap gesture to tell our character to jump
[03:31:46] when the person holds and drags the character roles in the direction
[03:31:50] of the drag.
[03:31:55] When using the simulator,
[03:31:57] you can simulate gestures with the mouse and keyboard.
[03:31:59] In the next demo, I'll show you how you can wire up the gesture
[03:32:02] to your reality view in code so you can bring gestures to your own experience.
[03:32:09] We just went over a lot.
[03:32:11] Shader graph and timeline let you design your scenes
[03:32:14] in Reality Composer Pro without code.
[03:32:18] You can build entities through composition by mixing
[03:32:21] and matching different components.
[03:32:26] We just saw how SwiftUI gestures can add interactivity to our entities.
[03:32:31] So let's revisit the Petite Asteroids project
[03:32:33] to see what has changed during development,
[03:32:35] and see how we can use all that we've learned to enhance
[03:32:38] the experience we've created so far.
[03:32:40] So on to the demo.
[03:32:47] So let me go over to the next project that I prepared for this demonstration.
[03:32:55] So we have been hard at work on petite asteroids.
[03:32:59] We've added some code to our project.
[03:33:01] We've added some more USD files to the of the project.
[03:33:04] But first, I want to show you exactly what's changed since we last left off.
[03:33:08] So I'll just go ahead and click play.
[03:33:14] Let me move our view up a little bit.
[03:33:18] Look down.
[03:33:20] So there we go. So right off the bat,
[03:33:23] you'll notice we're no longer in a fully immersive scene.
[03:33:26] We're now inside a volumetric window.
[03:33:29] And you can see at the bottom of this window there's a menu
[03:33:31] bar that the person can use to move the the volume around their window
[03:33:36] so they can place it on the floor or their table.
[03:33:39] Additionally, we framed our scene inside that portal I just
[03:33:43] talked about earlier. So we're using this L-shaped portal that I recreated
[03:33:46] in blender. And inside the simulator.
[03:33:49] I can use these controls at the right to kind of swivel my head around.
[03:33:54] And you can see what that that effect looks like in the simulator.
[03:33:57] And it'll look amazing on device as well.
[03:34:01] Let me zoom in a bit so you can see our character.
[03:34:10] There she is.
[03:34:12] But if we click around, nothing's really happening.
[03:34:15] That's because we haven't hooked up our SwiftUI gestures yet.
[03:34:18] So let me show you how we can do that in code very quickly.
[03:34:26] So.
[03:34:29] I'll go over to contentview.
[03:34:31] So if you've used SwiftUI gestures before,
[03:34:34] this will look very familiar to you because it's just like
[03:34:36] any SwiftUI gesture you might create using SwiftUI.
[03:34:40] So we're creating a tap gesture here.
[03:34:43] It is a spatial tap gesture,
[03:34:47] and it's targeted to any entity.
[03:34:48] So we can tap anywhere in our scene
[03:34:50] and we’ll be able to execute the code that we want. And that code is
[03:34:54] when this gesture ends,
[03:34:56] we call a function called handle spatial tap that we wrote.
[03:34:59] And this is where we'll tell our character to jump.
[03:35:03] Because this is a SwiftUI gesture,
[03:35:05] we'll need to install it in our Swift in our Swift view, and we can do that
[03:35:09] with the SwiftUI modifier,
[03:35:11] the gesture modifier.
[03:35:13] And that's all you'll need to do to install a gesture onto your reality view.
[03:35:18] But of course we we don't want
[03:35:20] to do this much in code. We want to go over to Reality Composer Pro
[03:35:23] and see what we can add to the scene.
[03:35:26] So let's just go ahead and open up our project.
[03:35:33] One second. There we go.
[03:35:35] I'm going to close out this tab.
[03:35:38] So what I want to do for this demonstration is create an intro
[03:35:41] sequence using timeline in Reality Composer Pro.
[03:35:45] So I'm going to find the scene that we were working on earlier.
[03:35:48] It's going to be in our scenes folder.
[03:35:52] It's the static scene object.
[03:35:54] And once it's finished loading there we go. So it looks just like we left off.
[03:35:59] However, I've been organizing our scene a bit.
[03:36:02] I've got these container entities here.
[03:36:05] I've got a container entity here.
[03:36:07] I've got it. We can see we have a USD reference to our character.
[03:36:12] And so like I mentioned, I want to create a an intro sequence using timeline.
[03:36:17] And what I'm imagining is going to happen is maybe this butte, this sorry,
[03:36:22] this Butte container entity here,
[03:36:26] we can have it sort of slowly animate up out of our portal
[03:36:30] when the user loads the scene for the first time.
[03:36:33] So to set this up, I'm going to give this butte an offset so of two meters.
[03:36:39] So because we're working in centimeters I'll do 200.
[03:36:42] And you can see in the transform component here I'm using cm centimeters.
[03:36:47] So that's two meters below our scene.
[03:36:50] And now we can create a timeline by going over to the timelines tab
[03:36:55] I'll click this plus button to create a brand new timeline.
[03:37:00] And in order to move our entity around the scene,
[03:37:03] we can use the timeline action that we can find over here in the right panel.
[03:37:08] So let me drag this transform.
[03:37:10] This transform to timeline action.
[03:37:14] I'll slide it all the way over to the left so that it starts
[03:37:16] immediately. When this timeline plays,
[03:37:19] this yellow icon means we haven't set our target yet.
[03:37:23] So of course we want that to be this container entity
[03:37:26] that I was just sliding around.
[03:37:29] I'm going to click done.
[03:37:33] It took that default -200 position when I added this transform two action.
[03:37:37] So I'm just going to reset that to zero because I want to transform
[03:37:40] it back to zero from that offset.
[03:37:44] And if I click play well if I go over here
[03:37:48] and I should be able to click play, there we go.
[03:37:52] It's a little fast. So I can speed this up by stopping the timeline.
[03:37:57] Going back over to the inspector,
[03:37:59] setting this duration to seven seconds instead of one second.
[03:38:02] Enter. Let me zoom out the timeline.
[03:38:07] Let me. Let's play that and see what that looks like.
[03:38:12] There we go.
[03:38:15] One thing I'm noticing right away that looks a little bit
[03:38:18] awkward is our character entity is sort of floating around in space while this,
[03:38:24] this butte is rising up around her.
[03:38:26] So to quickly fix that, I'm going to use another timeline action.
[03:38:31] I'm going to go over to this actions panel.
[03:38:34] I'm going to find the disable entity action.
[03:38:36] I'll drag that into my timeline.
[03:38:39] I'll slide that over to the left because I want to disable
[03:38:41] this entity immediately. When the timeline starts again,
[03:38:45] there's this yellow icon,
[03:38:46] which means I need to select a target.
[03:38:49] I'm going to choose this character. Entity. Be done.
[03:38:55] Now if I click play.
[03:38:58] She's disappeared.
[03:39:00] Of course we want to bring her back.
[03:39:04] With an enable entity action.
[03:39:08] Again, I need to choose a target.
[03:39:14] And I want to bring her back.
[03:39:15] About six seconds into our our intro sequence.
[03:39:18] So I'll set the start time to six.
[03:39:21] So now if I press play,
[03:39:25] I scroll over here, press play.
[03:39:27] Let me stop that.
[03:39:29] Try one more time. She's vanished.
[03:39:33] Our buttes rising up.
[03:39:35] And then right around six seconds. There she goes.
[03:39:41] One more thing I want to show you that you can do in timeline,
[03:39:44] which is very powerful,
[03:39:45] is to use notification actions to communicate with your code base.
[03:39:50] So for this demo, I've prepared a procedural animation to fade from black.
[03:39:55] The whole scene when the the intro sequence starts.
[03:39:58] But in order to trigger that animation to start, I need to send
[03:40:00] a notification to my code base. So I'll go over to the right under actions
[03:40:05] and I'll bring in a notification action.
[03:40:09] Again, I need to choose a target, but for this notification
[03:40:11] the target doesn't really matter and I'll just choose the route of the scene.
[03:40:16] Done.
[03:40:18] And I'll set the start time at about two seconds
[03:40:21] so that the fade from black happens two seconds
[03:40:23] after the timeline animation starts.
[03:40:27] But of course, if I press play now, we're not going
[03:40:30] to see that fade from black effect yet because our code isn't running.
[03:40:34] So we'll need to jump back into Xcode and press play.
[03:40:37] And we can see this running in the simulator.
[03:40:42] So I'll jump back over to a project,
[03:40:45] the Xcode project.
[03:40:48] So just to reiterate what we've done, we've added we've installed a tap gesture
[03:40:52] to our reality view.
[03:40:54] And we've also created a timeline sequence
[03:40:56] in Reality Composer Pro without any code.
[03:41:00] So now if I press play
[03:41:04] project should build.
[03:41:09] One moment. Let me close the the previous demo that's running.
[03:41:17] Just so we aren't confused about what we're looking at.
[03:41:30] Let me go back here. Press play.
[03:41:37] There we go. Our scene is black.
[03:41:40] We're playing that intro sequence we just created inside
[03:41:42] Reality Composer Pro.
[03:41:44] Our characters disappeared, and.
[03:41:46] But she came back. And if we zoom in, in our character,
[03:41:51] let's test to see if we've installed our SwiftUI gestures
[03:41:54] correctly. And if I click around, there we go.
[03:41:58] So of course we can continue to refine and tune this.
[03:42:01] This game mechanic to make it feel the way we want.
[03:42:04] But that's all I have for this demo today. Let's go back to the presentation
[03:42:09] and finish up from there.
[03:42:13] So there's a lot more to petite asteroids.
[03:42:15] And you can find the complete project in all of these assets
[03:42:18] on the Apple Developer website.
[03:42:21] You can build petite asteroids in Xcode
[03:42:23] and experience it for yourself on Vision Pro.
[03:42:29] We've gone over a lot.
[03:42:31] So let's take a moment to recap.
[03:42:37] We walk through how you can work with 3D assets to build spatial experiences.
[03:42:42] USD enables collaboration across large teams when working on your scenes,
[03:42:48] and lets you build up complex scenes from smaller pieces.
[03:42:54] Reality Composer Pro is Apple's scene authoring tool for spatial content.
[03:42:59] Shader Graph and Timeline enable you to design your scenes without code.
[03:43:08] Finally, we talked about how Reality Kit's X framework makes all
[03:43:12] of this possible and how you can bring interactivity
[03:43:15] to your entities by taking advantage of SwiftUI gestures.
[03:43:22] I want to leave you with one more piece of advice. Find us
[03:43:25] on the developer forums.
[03:43:27] Apple engineers, including myself,
[03:43:29] hang out on the forums answering questions about APIs and bugs.
[03:43:33] So please reach out to us during development with any questions you might have.
[03:43:37] Thank you.
[03:43:42] We've got one more session for you.
[03:43:44] I hope you're ready.
[03:43:47] Those of you who are in the room, those of you online,
[03:43:51] I think we love all of our sessions children equally over the next two days.
[03:43:55] But what I will say is I'm really excited about this session.
[03:43:59] I've been excited about this session since I first talked to these presenters.
[03:44:03] One of the things that visionOS does incredibly well is the way
[03:44:08] that it can bring and connect people together,
[03:44:11] and as Ethan and Alex are going to show you in just a few seconds,
[03:44:16] I find that this can be incredibly impactful
[03:44:19] when we're talking about media experiences
[03:44:21] and interactive experiences where you're doing things together,
[03:44:24] whether that's sharing video content or playing a game together
[03:44:28] or discovering something.
[03:44:30] So I'm really, really excited to introduce Ethan to you.
[03:44:34] He is a member of the SharePlay team, and he's going to talk a little
[03:44:36] bit about how we can connect people through experiences.
[03:44:40] Ethan.
[03:44:50] Hello. My name is. Ethan Custers
[03:44:52] and I'm an engineer on the visionOS FaceTime team.
[03:44:56] Today I'll be joined by my colleague Alex Rodriguez,
[03:44:59] and we are really excited to talk to you all about how
[03:45:01] to build compelling shared experiences for Apple Vision Pro.
[03:45:07] One of the most powerful features of visionOS is its deep integration
[03:45:11] with FaceTime and SharePlay that allow apps
[03:45:14] to create a shared context among participants in a group activity.
[03:45:19] You can build experiences where people who are both nearby
[03:45:22] and remote see the same virtual content in the same place,
[03:45:26] and visionOS does all the heavy lifting of creating that shared space for you.
[03:45:33] I'll kick things off today with an intro to SharePlay,
[03:45:36] the underlying technology that enables shared experiences on visionOS.
[03:45:42] Next, we'll take a look at some existing SharePlay experiences available today
[03:45:46] and how they intersect with the API available to you
[03:45:49] to build similar functionality into your own apps.
[03:45:53] Finally, I'll hand things off to Alex,
[03:45:55] who will dive into a case study prototyping a shared
[03:45:59] escape room for Vision Pro.
[03:46:02] So what is SharePlay?
[03:46:05] Well, SharePlay is the core technology that enables real time collaboration
[03:46:09] with others on Apple platforms.
[03:46:11] If you've ever played Apple Music
[03:46:13] or watched Apple TV together with someone on a FaceTime call,
[03:46:17] you've used SharePlay. Typically,
[03:46:20] SharePlay sessions happen as part of a FaceTime call.
[03:46:23] For example, if you're in a FaceTime call
[03:46:25] and start to play a song in Apple Music,
[03:46:28] the app will prompt you
[03:46:29] and ask if you'd like to SharePlay that song with the group. If you decide
[03:46:32] to SharePlay it, the music app will be launched on everyone's devices
[03:46:36] and everyone will hear the selected song played
[03:46:39] in sync across the group together.
[03:46:43] visionOS takes SharePlay even further by allowing participants
[03:46:46] to experience these activities together in a shared coordinate system.
[03:46:51] So when you watch TV with someone on visionOS,
[03:46:54] the player window is in the same position for all participants.
[03:46:59] I think it will be helpful to take a high level look at how
[03:47:02] developers actually adopt SharePlay in their apps.
[03:47:05] Starting with the Non-spatial components of a SharePlay session.
[03:47:10] When adding SharePlay support to an app, you start with group activities.
[03:47:14] The core framework that powers SharePlay.
[03:47:17] Within group activities, you'll find a number of helpful APIs.
[03:47:20] But to start, you should be aware of at least two.
[03:47:23] That's group session and group session.
[03:47:26] Messenger A group session is provided to your app whenever SharePlay is active,
[03:47:31] and it provides information about the state of the activity.
[03:47:34] It's also where you'll access the sessions Group Session Messenger,
[03:47:37] which is used to send messages between participants
[03:47:40] to synchronize the app's state.
[03:47:43] An important thing to understand about SharePlay is that state
[03:47:46] synchronization is entirely up to your app, and it's done in a distributed way.
[03:47:52] Let's walk through an example of how a music SharePlay session might work.
[03:47:57] Here Alex is in a FaceTime call with Willem and Gabby.
[03:48:01] Gabby recently started playing music and when prompted,
[03:48:04] decided to share it with the group, starting a SharePlay session.
[03:48:09] Alex's device then receives a message about the new activity,
[03:48:13] causing FaceTime to launch the music app on his behalf
[03:48:16] and providing the app with a group session.
[03:48:19] At this point, Alex's music app is unaware of Willem and Gabby,
[03:48:23] but then it joins the group session
[03:48:26] and the system establishes a communication channel with the other devices.
[03:48:32] So this is now a representation of an active music SharePlay session
[03:48:36] with three participants.
[03:48:38] Notice that each participant is running their own independent copy
[03:48:41] of the music app, just as they would outside of SharePlay.
[03:48:45] So the only thing that makes this a SharePlay session from
[03:48:48] the music apps perspective is that it was given a group session
[03:48:51] and has access to a group session messenger.
[03:48:55] Next, let's say one participant, Alex, presses pause on his music player.
[03:49:01] His music app will pause the song locally,
[03:49:03] and then we'll send a message to the other participants
[03:49:06] informing them of the new state.
[03:49:08] They'll receive that message, process it,
[03:49:11] and each pause their own local players
[03:49:13] so that it feels like Alex has direct control of a single copy
[03:49:17] of the music app that has just shared among three participants.
[03:49:22] If Willem decides to press play,
[03:49:24] the same thing will happen from his perspective.
[03:49:27] His local player starts playing and a message is sent to Gabby and Alex
[03:49:31] so that they know to match his state.
[03:49:35] You can imagine then the music app implementing support for a number
[03:49:38] of messages for controlling play, pause state, track selection,
[03:49:42] shuffle mode, and more.
[03:49:44] There might also be state that the music app decides to not
[03:49:47] synchronize. Maybe the team decides it makes for a better user experience.
[03:49:50] If one person can be reading lyrics without activating lyric mode
[03:49:54] for all participants.
[03:49:56] A major benefit of this architecture, versus something like screen mirroring,
[03:50:01] is that group activities allows the experience to scale
[03:50:04] across different platforms.
[03:50:06] I can be on FaceTime on my Mac and SharePlay,
[03:50:09] the music app with my friend on an iOS device,
[03:50:11] and we'll both have a great app experience designed for the platform we're on.
[03:50:18] A huge reason to build for visionOS with the native SDK.
[03:50:22] Adopting technologies like SwiftUI and Realitykit directly,
[03:50:26] is that SharePlay is integrated into many of the APIs you'll be using,
[03:50:31] and this is especially true for the media experiences that many
[03:50:35] of you are working on. So if you were building a music player experience,
[03:50:39] the platforms built in player API has SharePlay support that handles all
[03:50:43] of the synchronization I just talked about for you.
[03:50:47] I'm going to be covering many of these APIs in the next section.
[03:50:50] But first, let's take a closer look at the spatial component of SharePlay
[03:50:53] on visionOS.
[03:50:56] On visionOS, SharePlay apps are placed in a shared coordinate system,
[03:51:00] allowing you to make use of a shared context with both spatial
[03:51:03] and visual consistency.
[03:51:06] When you're in a FaceTime call on visionOS using your spatial Persona,
[03:51:10] you'll be able to point and gesture at content in the shared app,
[03:51:13] and all other participants will see that content in the exact same place.
[03:51:18] It really creates an incredible sense of presence with others.
[03:51:24] And with visionOS 26, those participants can be a mix of people who are nearby,
[03:51:29] appearing naturally via pass through and remote people
[03:51:32] who appear as their spatial persona.
[03:51:36] Critically, your app doesn't need to do anything to get this.
[03:51:40] Windowed apps like Freeform in this video are automatically
[03:51:43] placed by the system in a single coordinate system
[03:51:46] that guarantees spatial consistency.
[03:51:49] So, as serenity points to an object on the board,
[03:51:52] a niche knows exactly what she's referencing,
[03:51:54] and you can also choose to support multiple platforms.
[03:51:57] Here I'm joining the call from macOS,
[03:51:59] and I'm able to seamlessly collaborate with Serenity and Anish.
[03:52:05] When building for visionOS. There are two additional API you should be aware of
[03:52:09] and group activities.
[03:52:11] The System Coordinator is an API unique to visionOS that enables apps
[03:52:15] to coordinate the spatial placement of elements in a SharePlay activity.
[03:52:20] A key thing you'll configure there is your spatial template
[03:52:22] preference, which is how you influence where spatial participants are placed
[03:52:27] relative to your app.
[03:52:30] So a typical visionOS FaceTime call with spatial personas begins
[03:52:33] with them arranged in a circle,
[03:52:35] allowing participants to easily interact with one another.
[03:52:39] But at any moment, a participant could start a SharePlay activity
[03:52:42] and the call will transition into a spatial template,
[03:52:45] rearranging each participant's spatial Persona relative
[03:52:49] to that newly shared app.
[03:52:51] This placement is handled automatically by the system
[03:52:54] and is what establishes spatial consistency among participants.
[03:52:59] Importantly though, this template is just defining the starting point
[03:53:02] or seat of each participant.
[03:53:05] Participants can get up and walk around leaving their assigned
[03:53:08] seat, but maintaining the spatial consistency.
[03:53:13] If a participant recenters by holding down their Digital Crown,
[03:53:15] or if the app changes its spatial template preference, the participant
[03:53:19] will be placed back in their seat.
[03:53:22] There are a handful of templates provided to you by group
[03:53:25] activities that your app can use to influence the way spatial
[03:53:27] personas are arranged relative to your content during SharePlay.
[03:53:31] And if you're building something that doesn't fit into a system
[03:53:34] standard template, you can design your own custom template,
[03:53:37] deciding exactly where each persona in the session should be placed.
[03:53:41] Alex will cover this in more detail later on.
[03:53:44] This shared context doesn't just apply to windowed apps either.
[03:53:47] Immersive apps also benefit from the system's handling of shared
[03:53:50] placement and the use of spatial templates,
[03:53:53] allowing you to decide where participants should be placed in a shared
[03:53:56] immersive space with a shared coordinate system.
[03:54:01] So that SharePlay. And what makes SharePlay special on visionOS.
[03:54:05] I think it's time to dig into some more concrete examples.
[03:54:08] Let's start with media playback.
[03:54:11] The TV app is a great way to watch both immersive
[03:54:15] and non immersive media together.
[03:54:17] It really exemplifies how to build a cohesive end to end SharePlay experience,
[03:54:24] a critical piece of TV is synchronized real time media playback.
[03:54:28] It's so important that all participants are seeing the exact same frame
[03:54:32] of video and hearing the same audio at the same time.
[03:54:36] Fortunately, there are system standard API for this.
[03:54:41] AVPlayer is an API provided by the AVFoundation framework,
[03:54:44] and is the most common way to play media on Apple platforms.
[03:54:48] It's a powerful and flexible API, and in my opinion,
[03:54:51] one of its coolest features is SharePlay support.
[03:54:55] You're already familiar with group session. This is your link
[03:54:57] to group activities and SharePlay.
[03:55:00] So to synchronize media playback across your group,
[03:55:03] you just pass that group session to your AVPlayer via
[03:55:05] the coordinate with session method.
[03:55:09] With just this handful of APIs,
[03:55:10] you can create a really compelling shared media experience for visionOS.
[03:55:15] Your shared window will be placed in the same location for all
[03:55:17] participants. The correct spatial template will be applied
[03:55:20] to give every participant a good view of each other, and the app
[03:55:23] and AVFoundation will synchronize playback as participants pause and play,
[03:55:27] creating the illusion that all participants are looking at the same
[03:55:30] video window together.
[03:55:32] I know many of you are especially interested in Apple Immersive Video playback,
[03:55:36] while AVPlayer supports shared playback of immersive video as well.
[03:55:40] When playing content like AIV that has a single good viewpoint,
[03:55:43] it will automatically hide spatial personas
[03:55:46] so that all participants can be placed in the ideal viewing location.
[03:55:51] Playback of the video will still be in perfect sync, and participants
[03:55:54] will be able to hear each other as they view the content
[03:55:56] in their private, immersive space.
[03:55:59] If you're building a more custom, immersive experience and you'd
[03:56:02] like to include spatial personas, you'll likely want to use reality kits.
[03:56:05] Video player component.
[03:56:08] You can use Video Player Component to embed an AVPlayer
[03:56:11] into a reality kit entity
[03:56:12] and create fully custom video experiences like 180 degree wraparound video
[03:56:17] or projecting video onto a 3D model,
[03:56:20] and the placement of your immersive space will be synchronized
[03:56:23] across the SharePlay session,
[03:56:25] meaning all participants will see each other
[03:56:27] and the entities in the space in the same place.
[03:56:31] Now this is all great if your media is stored on a server or ships
[03:56:34] with your app. But what if you want to bring personal media
[03:56:37] into a SharePlay session?
[03:56:40] Experiences like photos that involve sharing your own media
[03:56:44] can be really powerful,
[03:56:45] especially when combined
[03:56:46] with the feeling of physical presence provided by spatial personas
[03:56:50] and nearby sharing
[03:56:53] group activities.
[03:56:54] Provides a dedicated API for use cases like photos,
[03:56:58] where participants can share larger files with each other.
[03:57:01] The Group session journal enables efficient file transfer between participants
[03:57:06] and solves common problems like providing files to participants
[03:57:09] who joined even after that file was initially shared.
[03:57:12] You can think of Group Session Journal as a companion
[03:57:15] to group session messenger.
[03:57:17] You should use the messenger for small real time messages
[03:57:20] and the journal for larger experience.
[03:57:22] Establishing file transfer.
[03:57:25] I'd really encourage you to think of the types of experiences
[03:57:28] that journal unlocks.
[03:57:29] Participants can bring their own media to an experience, or even
[03:57:32] create media on the fly that is shared with others.
[03:57:37] Finally, for a bit of extra magic,
[03:57:39] I recommend checking out the image presentation component.
[03:57:42] You can use this component to generate a spatial scene from
[03:57:45] an existing 2D image,
[03:57:46] and these scenes can be even more amazing when viewed with others.
[03:57:52] Possibly my favorite new experience with visionOS, 26,
[03:57:56] is sharing a 3D model with someone nearby.
[03:57:59] Physically handing a virtual object to someone standing next
[03:58:03] to me is just truly mind bending.
[03:58:07] The gestures used by Quicklook to enable these kinds
[03:58:09] of interactions are available as APIs,
[03:58:11] so you can integrate them into your own apps.
[03:58:15] If you're building an experience that involves manipulating
[03:58:17] 3D content, you should start by looking
[03:58:19] at the Manipulation Component API offered by Realitykit.
[03:58:23] Adarsh went in depth on this earlier today. You can use this API
[03:58:26] to enable rich gestures that will be familiar to your users.
[03:58:30] Manipulation component is designed for local interactions though,
[03:58:34] so you'll need to observe your entities transform as it's being manipulated,
[03:58:38] and use Group Session Messenger to synchronize those updates
[03:58:41] to remote participants.
[03:58:43] By default, any interactions done
[03:58:45] with the manipulation component will only be seen by the person
[03:58:48] actually performing the interactions.
[03:58:51] When you're using group session Messenger to synchronize real
[03:58:53] time interactions like this,
[03:58:55] I recommend taking a look at the unreliable delivery mode.
[03:58:59] This removes some of the network overhead involved in the Messenger's
[03:59:02] default mode. So for scenarios like this where you're sending a lot
[03:59:05] of transform updates in real time
[03:59:07] and none of the individual transforms are very important,
[03:59:11] it's perfect Use of the unreliable mode is a place where your app
[03:59:14] can really differentiate itself.
[03:59:16] It will make your app more complicated,
[03:59:18] but when done correctly, the performance improvements can be the difference
[03:59:21] between an experience that feels lifelike and real time,
[03:59:25] and one that feels slow and immersion breaking.
[03:59:29] Game room is a standout SharePlay experience on the platform.
[03:59:32] I love getting together with friends who might be across the country
[03:59:36] and playing hearts or Battleship or chess while catching up
[03:59:39] and feeling like we're all actually together.
[03:59:42] This is an experience that works really well with a mix of people
[03:59:46] who are nearby and remote,
[03:59:48] and this is partly due to its use of a volume based virtual tabletop.
[03:59:52] This design pattern of placing interactive elements
[03:59:55] on a virtual tabletop is a great one to consider
[03:59:58] when building any kind
[03:59:59] of interactive experience for visionOS, whether it's a game or not.
[04:00:03] With visionOS two, we released a new purpose built framework
[04:00:07] to make it even easier to build experiences like this.
[04:00:10] It's called tabletop kit.
[04:00:13] Tabletop kit automatically handles state synchronization
[04:00:16] during SharePlay by keeping items like player tokens
[04:00:19] and scenery in perfect sync during a multiplayer session,
[04:00:22] and it has great support for gestures as well.
[04:00:26] If you can think of a way to model your experience in the language
[04:00:30] of a tabletop game, tabletop kit can solve a lot of problems for you.
[04:00:37] Beat punch is one of my personal favorite SharePlay experiences.
[04:00:41] It's a great example of an app that really pushes the limits of what's possible
[04:00:46] with shared experiences on visionOS.
[04:00:48] And the result is something really special.
[04:00:51] It's thrilling to look over
[04:00:53] and see a friend struggling to keep up with the beat in perfect sync with me
[04:00:57] and my experience, and it scales really well up to five spatial personas,
[04:01:01] making it great for group get togethers.
[04:01:05] I think this example is really relevant for this audience in particular.
[04:01:09] Even if you're not thinking of building a game, the combination
[04:01:12] of a custom spatial template
[04:01:13] with a large virtual environment where the app is placing personas
[04:01:17] and custom locations around the space is really inspiring to me.
[04:01:22] Beat punch is the first app we've looked at today that uses a group
[04:01:25] immersive space.
[04:01:27] Group immersive spaces are really powerful on visionOS.
[04:01:31] When your app has an active SharePlay session and opens an immersive
[04:01:34] space, the system can automatically position your space
[04:01:37] so that its origin is in the center of your spatial template,
[04:01:41] and all participants have a shared context
[04:01:44] to opt into this behavior,
[04:01:46] you just set the supports group immersive space flag on the system coordinator,
[04:01:50] and the system will move your immersive space to a shared origin.
[04:01:54] This means that with no additional changes to your app, you can go
[04:01:57] from an incredible solo environment to a shared one.
[04:02:02] You can combine this with a custom spatial template
[04:02:04] to place participant spatial personas in specific positions
[04:02:07] of your immersive space.
[04:02:09] So in Beat Punch, they are able to place each player on their own platform
[04:02:13] while maintaining the immersion of a fully custom environment.
[04:02:17] Finally, if you're considering building an immersive interactive experience,
[04:02:21] I would definitely take a look at AV Delegating Playback coordinator.
[04:02:25] This is maybe the API I'm most excited about for this audience.
[04:02:30] It's an API from AVFoundation that gives you direct access
[04:02:33] to the underlying system that powers AV players sync,
[04:02:36] and allows you to apply it to any time based synchronization.
[04:02:40] So, for example, if your immersive space contains some animations,
[04:02:44] you can use AV Delegating Playback Coordinator to guarantee that everyone
[04:02:48] in the session sees the same frame of that animation at the same time.
[04:02:55] Okay, so that was a lot.
[04:02:57] Before I hand things off to Alex to take us through the prototyping
[04:03:00] process for designing a new SharePlay app,
[04:03:02] I'd like to really encourage you to check out our SharePlay.
[04:03:05] Sample code. If you go to the sample code section of Developer.apple.com
[04:03:10] and look for a guessing game, you'll find the Guess Together sample app,
[04:03:13] which is a really great end to end example of how
[04:03:17] to build a SharePlay experience for visionOS.
[04:03:20] I think it will help put a lot of the API I've been talking about in context,
[04:03:24] and it's the way I recommend all developers get started with SharePlay
[04:03:28] on the platform.
[04:03:32] With that, let's see how we can put these APIs together in a new
[04:03:35] app my colleague Alex has been working on.
[04:03:38] Alex.
[04:03:45] Thanks, Ethan. So we just took a look
[04:03:47] at several great SharePlay experiences already available on visionOS today.
[04:03:52] Now I want to walk you through my process
[04:03:54] for prototyping a new experience built from the ground up
[04:03:58] for excellent SharePlay support and collaboration.
[04:04:02] The first core principle of a great SharePlay experience
[04:04:05] on visionOS is shared context.
[04:04:08] Spatial personas have a unique ability to allow participants to interact
[04:04:12] with virtual content as if it was really physically there.
[04:04:16] I can point at features on a window or in an immersive space,
[04:04:19] and everyone will see exactly what I'm gesturing at.
[04:04:23] I can draw directly on a canvas in Freeform,
[04:04:25] and everyone will see my strokes appear at the end of my personas fingertip.
[04:04:30] I can even pick up a chess piece in game room,
[04:04:32] and everyone will see exactly where I place it on the board.
[04:04:36] SharePlay will handle positioning the shared app in the same place
[04:04:40] for all participants,
[04:04:41] but it's the developer's responsibility
[04:04:43] to preserve shared context within your app.
[04:04:46] Shared context consists of two key pieces.
[04:04:49] First, visual consistency.
[04:04:52] Visual consistency means that everyone will see the same UI at the same time.
[04:04:56] Think back to the Freeform example.
[04:04:58] Freeform handles placing each sourdough image in the same place for everyone.
[04:05:02] So when one person resizes a drawing,
[04:05:05] everyone will receive an update and Freeform will resize the image as well.
[04:05:11] Second, spatial consistency.
[04:05:13] Spatial consistency means all content will be placed in the same place
[04:05:17] for all participants.
[04:05:19] Think of the Quicklook example. When one participant picks
[04:05:22] up the airplane model, the others see it in their hand directly.
[04:05:25] The developer must preserve both of these types
[04:05:28] of consistency by syncing transforms
[04:05:30] and state updates to maintain shared context in their app.
[04:05:35] The second core principle is to avoid surprises.
[04:05:39] SharePlay and visionOS let developers control
[04:05:41] so much all of the API we've explored today.
[04:05:45] Enable amazing custom experiences,
[04:05:47] but I can easily overwhelm a SharePlay participant by trying
[04:05:50] to do too much all at once.
[04:05:53] So here's a few good strategies for trying to avoid surprises
[04:05:57] in your experience.
[04:05:59] First, it's always best to minimize transitions.
[04:06:03] For example, let participants initiate big transitions like
[04:06:06] switching their template seed beat punch does a great job
[04:06:09] of this by offering a dedicated button to allow players
[04:06:12] to enter their custom spatial template.
[04:06:16] Second, consider placements of all content in your experience.
[04:06:20] Don't assume anything about a player's physical space.
[04:06:23] They might be in a small bedroom or in a giant conference room.
[04:06:27] When you place your content,
[04:06:28] don't require the players to have to physically move to interact
[04:06:31] with your UI, either present your UI close enough to read and to touch,
[04:06:35] or offer ways to virtually move throughout your space.
[04:06:40] And finally, if your app is immersive, it's always best to start out simple.
[04:06:45] Try starting with a window
[04:06:46] or a volume before you transition into your immersive space.
[04:06:49] Beat punch starts at SharePlay activity with a window,
[04:06:52] which gives players a great chance to get set up in their physical
[04:06:55] space before diving into some pretty intense punching.
[04:06:59] And the final principle is to simplify whenever you can.
[04:07:03] We have talked a ton about all of the excellent API available
[04:07:06] to build exactly the experience you're imagining, but that doesn't
[04:07:10] mean you have to customize everything all the time.
[04:07:12] APIs like AVPlayer give you great SharePlay experiences out of the box,
[04:07:16] and system templates like Side by Side often are a great fit for the type
[04:07:20] of window you're trying to share.
[04:07:23] So where do I start? Maybe you have a great single player experience you want
[04:07:28] to bring personas into.
[04:07:29] Or maybe you're starting from scratch with a new multiplayer story,
[04:07:33] or maybe you're just excited about a type of interaction
[04:07:35] you've imagined based off of some new visionOS API.
[04:07:39] Let me show you how I prototype my SharePlay experiences by
[04:07:42] bringing together storytelling
[04:07:44] and the unique capabilities of visionOS as a platform.
[04:07:48] Today I'm going to go into a design,
[04:07:51] a sci fi themed escape room that uses all of the API we've talked about today
[04:07:55] to tell an exciting story with three great interactive puzzles.
[04:07:59] My players are a ragtag crew of astronauts adrift in space.
[04:08:03] Their warp drive is broken when all of a sudden an alien craft appears.
[04:08:08] Players will first work together
[04:08:10] to decode a secret message the aliens are broadcasting.
[04:08:14] Then they will work together to use the transmitter to respond to the aliens.
[04:08:18] And finally, if the aliens are satisfied with their response,
[04:08:21] they will lend them a battery so that they can repair the warp drive
[04:08:24] and return to their home planet.
[04:08:27] So, to give an overview of the prototype I'm designing,
[04:08:31] I'm going to start out with a waiting room where players can get
[04:08:33] set up before they enter their immersive space.
[04:08:36] Next, I'm going to design the space itself
[04:08:38] and all of the mechanics necessary for the players to move
[04:08:41] between puzzles and start solving the escape room
[04:08:45] for the puzzles. I'm going to work with our kit APIs
[04:08:48] to play the decoded message.
[04:08:49] Then I'll work with the players local content to transmit the message.
[04:08:54] And finally, I'll make each piece of the engine manipulable
[04:08:57] so players can interactively work together to repair it.
[04:09:01] But before we throw players into the deep end,
[04:09:03] I want to make sure that I give them a good, simple experience to start.
[04:09:07] I'll start my app with a window where players can get started,
[04:09:10] talk about the game, and hear about the background story of the escape room.
[04:09:13] So first, I'll start out
[04:09:14] with a simple text field where players can enter their username.
[04:09:18] I'll also add a start button so that players can start sharing
[04:09:20] their game, and when they do,
[04:09:22] I can call activate on the group activity to start SharePlay.
[04:09:26] As players join the SharePlay activity, I'll be able to display
[04:09:29] their username on the window, just like a waiting room in any other game.
[04:09:33] Then, since I now have an active group session,
[04:09:36] I can use AVPlayer and AVPlaybackCoordinator to coordinate with the session
[04:09:40] to play synced playback.
[04:09:42] Here I can now play a video from Ground Control,
[04:09:45] where they tell the astronauts about their mission and the broken warp drive.
[04:09:48] This way, if players arrive late,
[04:09:50] the team can pause and rewind
[04:09:52] and make sure that everyone's seen anything they might have missed.
[04:09:56] And then finally, I'll add a lift off button so that everyone
[04:09:59] can mark themselves as ready before they jump into the escape room.
[04:10:02] Once everyone presses it,
[04:10:03] I'll get a final countdown and we'll jump into the immersive space.
[04:10:08] So that's the waiting room.
[04:10:09] Now I have to build the ships actual immersive space.
[04:10:14] I'm going to start out with a little bit of brainstorming,
[04:10:16] using Image Playground
[04:10:17] to get a futuristic spaceship that I have in mind for my escape room.
[04:10:20] So now that I have it,
[04:10:21] I can jump into Reality Composer Pro
[04:10:23] to construct a reality scene just like you just heard about.
[04:10:26] And Reality Composer Pro will give me all the amazing abilities
[04:10:29] like scene editing and timelines and animations,
[04:10:32] but it will also let me place excellent assets for each one
[04:10:35] of my puzzles throughout my scene.
[04:10:38] First, I can place a futuristic monitor in one corner where players can go
[04:10:41] to decode the secret message.
[04:10:44] Then I can place a radio
[04:10:45] in another corner where players can transmit the response to the aliens.
[04:10:49] And then finally I'll have an engine model where players can come
[04:10:52] together to reassemble the engine before they return home.
[04:10:55] So with my spaceship complete,
[04:10:57] I now need to configure my group session to support an immersive space.
[04:11:01] This way, players will be able
[04:11:03] to see the ship's immersive space with shared context.
[04:11:06] When one player starts and enters the ship,
[04:11:09] all the rest will automatically follow so that everyone
[04:11:12] preserves their shared context, whether that's the window or the ship itself.
[04:11:16] And then inside the spaceship, they'll see each puzzle in the same
[04:11:19] place, and if one points to a puzzle,
[04:11:21] everyone else will see exactly what they're pointing at.
[04:11:25] Now I have the immersive space itself,
[04:11:27] and I need to design the mechanics for players to be able
[04:11:30] to solve the escape room.
[04:11:31] So I'm starting out with three puzzles spread out throughout my immersive
[04:11:34] space. The secret Message, the transmitter, and the warp drive.
[04:11:39] Now I can leverage custom spatial templates via spatial
[04:11:41] template Preference custom to allow players to move throughout the room.
[04:11:46] I first need a place for players to arrive when they enter
[04:11:48] the space. So I'll set up a row of seats facing all three of the puzzles.
[04:11:54] I'll preconfigure five seats so that no matter how many players or spatial
[04:11:57] and FaceTime, there is always enough seats for everyone
[04:12:00] to enter the immersive space.
[04:12:03] Next, I want to be able to let players move from the starting area
[04:12:06] to any puzzle they want to work on.
[04:12:08] So to do this, I can set up specific seats next to each puzzle
[04:12:12] with spatial template roles
[04:12:14] in visionOS, participants
[04:12:16] with spatial personas can have spatial template roles.
[04:12:19] These roles assign a purpose to a participant,
[04:12:22] whether that's a specific team on a board game
[04:12:24] or a presenter in a slideshow app.
[04:12:26] I can then specify seats with these roles in my custom spatial template,
[04:12:30] and allow participants to move into the correct position for their role
[04:12:34] in the shared experience.
[04:12:36] In the context of my escape room,
[04:12:37] participants will have roles corresponding to the puzzle
[04:12:40] they're trying to solve. Then I can add seats next to each puzzle
[04:12:44] for those corresponding roles.
[04:12:46] So let's take a closer look at my custom spatial template.
[04:12:50] I'll start out by putting five seats next to the message monitor. This way,
[04:12:53] if everyone wants to come work on the monitor at the same
[04:12:55] time, there's enough space for everyone. From there,
[04:12:58] I can add five seats by the transmitter
[04:13:01] and then another five seats by the engine.
[04:13:03] So for my escape room,
[04:13:05] players are going to come together to solve these puzzles
[04:13:07] one at a time. But all
[04:13:09] of these seats let each player explore the entire immersive
[04:13:12] space however they want.
[04:13:13] This way, they can discover which puzzle comes first and the order
[04:13:16] that they need to solve them.
[04:13:18] To truly make it feel like a real escape room.
[04:13:21] So now if we zoom back out a little bit,
[04:13:23] all players will start without an assigned role.
[04:13:26] This means that they will start in the seats that I set up at the beginning.
[04:13:31] And if a player wants to work on a specific puzzle,
[04:13:33] for example, maybe the secret message puzzle, my app just
[04:13:36] needs to assign the correct role to the player,
[04:13:38] and SharePlay will handle automatically moving that player
[04:13:41] into an open seat next to the puzzle.
[04:13:44] But how will players choose which puzzle they want to work on?
[04:13:48] This is where I can utilize private UI for choosing your position in the room.
[04:13:52] I can make a custom control panel with buttons for each puzzle
[04:13:55] in the room, and then I can present my panel
[04:13:58] with a utility panel window placement.
[04:14:01] This way, visionOS will automatically handle presenting my controls close
[04:14:05] to the player in a convenient place for them to quickly switch
[04:14:07] between whichever puzzle they want to work on. Here,
[04:14:11] I can also abstract away the concept of custom spatial roles
[04:14:14] to just allow players to pick exactly
[04:14:16] which puzzle they want to work on, or if they want to be in the audience.
[04:14:21] So, for example, if one player wants to work on the secret message monitor,
[04:14:24] they collect the monitor button and my app will assign the role to them.
[04:14:29] From there, SharePlay will automatically move them into the seats
[04:14:32] corresponding to the puzzle for the monitor.
[04:14:36] Great. So now we have a rich,
[04:14:38] immersive space and a great set of mechanics for player
[04:14:41] to easily move between puzzles and explore the spaceship.
[04:14:44] Let's jump into building some of the puzzles themselves.
[04:14:46] We're going to start out with the secret message puzzle
[04:14:49] for the first puzzle.
[04:14:51] Players will receive a cryptic transmission from an alien craft.
[04:14:54] And just like I did in the waiting room,
[04:14:56] I can use the AVPlayer coordinator to coordinate with the session
[04:15:00] to sync the video across all the players as the aliens play it.
[04:15:04] This time though, we're inside of an immersive space and I
[04:15:07] already have an excellent 3D asset for my monitor.
[04:15:10] So here I can use the video player components
[04:15:13] to actually render the video itself inside of my monitor model.
[04:15:17] This way, the secret message puzzle will truly feel like part
[04:15:20] of the immersive space that players are in, but it's a trick.
[04:15:24] Aliens don't speak English,
[04:15:26] so the players can't possibly understand what they're saying
[04:15:28] in the recording. So I'm actually going
[04:15:31] to encode the secret message via morse code
[04:15:33] in the monitor's power button. I'll make a monitor light
[04:15:36] blink the code of the message.
[04:15:37] But then how will I sync the message for all of the players.
[04:15:41] I can't just use AVPlayer here because it's not a video.
[04:15:45] This is where Avi delegating playback coordinator comes in. By coordinating
[04:15:49] with a session, I can sync any time series content between players
[04:15:52] in the group session.
[04:15:54] That way I can play the power light blinking for all players in sync
[04:15:58] so that they can work on decoding it together.
[04:16:02] So now if the player successfully decode the message, they'll
[04:16:05] discover that the question is does your planet have water?
[04:16:09] And now we have one puzzle complete we can jump into the next.
[04:16:12] How do the players respond to this message?
[04:16:15] When players decode the message, they now need to provide
[04:16:18] proof that their planet has water.
[04:16:20] So to do this, if a player interacts with my transmitter model,
[04:16:23] I'll open the photos picker to allow them to transmit a photo
[04:16:26] from their own private library as proof that their planet contains water.
[04:16:31] But I want to give the whole team say in
[04:16:33] which photo they choose to respond to the aliens with. So
[04:16:36] this is where I can use the group session Journal to share
[04:16:39] locally generated content like photos with other players.
[04:16:42] In the SharePlay session,
[04:16:44] one player can upload a photo of them swimming, for example,
[04:16:47] and then my app can distribute that shared photo via the group
[04:16:50] session journal and display it in everyone's immersive space.
[04:16:54] So even though we're building an experience for a great,
[04:16:58] great SharePlay interaction, we can also utilize all
[04:17:00] of the other frameworks available on visionOS.
[04:17:03] So when the team agrees to transmit their image,
[04:17:05] my app can use the Vision framework to classify the image.
[04:17:09] I can make a classify image request
[04:17:11] and check for classified keywords for containing water.
[04:17:14] I'll look for keywords like harbor or swimming pool
[04:17:17] or river to see if the photo has the correct information.
[04:17:20] Then, if the player succeed in choosing the correct photo,
[04:17:24] I'll apply the image presentation component
[04:17:26] to convert their picture into a spatial scene.
[04:17:28] This will give a satisfying conclusion to the puzzle, and really
[04:17:31] make the photo feel like part of the immersive space.
[04:17:35] So now we only have one puzzle left.
[04:17:38] The engine itself.
[04:17:41] So, thanks to the player's smart decoding, the aliens have been kind
[04:17:44] enough to donate a charged battery to return to Earth.
[04:17:48] And so my first step for this puzzle is to make sure that each piece
[04:17:51] of the engine becomes interactive.
[04:17:54] To do this, I can apply the manipulation component to each engine entity
[04:17:58] to let a player directly grab
[04:18:00] and reposition pieces into the right configuration.
[04:18:03] But there's a problem.
[04:18:05] The manipulation component is designed for local interactions,
[04:18:08] so if one player comes to visit another
[04:18:10] while they're working on the warp drive puzzle, they won't
[04:18:12] see each other's movements if one is holding and moving
[04:18:14] around the engine pieces.
[04:18:17] This is where shared context gets broken,
[04:18:19] and it's so critical to SharePlay to preserve shared context
[04:18:22] and visionOS that we must make sure that we sync this context.
[04:18:27] Players will end up very confused if they come Si
[04:18:29] and one player is moving a piece that they can't see.
[04:18:33] So here we need to make sure that we have collaboration.
[04:18:36] So I need to sync each piece of the engine as it's being manipulated.
[04:18:40] So the group session messenger is actually a perfect use case for this,
[04:18:43] since it's easy to send quick updates of the positions of each piece.
[04:18:47] It even has the unreliable delivery mode
[04:18:49] so that I can get the best network performance and the smoothest
[04:18:52] movements as players move the pieces.
[04:18:55] This way, as one player moves an engine piece,
[04:18:58] they can quickly send the position to other players who can then
[04:19:01] have their apps update the parts in real time.
[04:19:04] It'll really feel like players are working with the same exact pieces.
[04:19:09] So now players can finally come together to complete the warp drive
[04:19:13] and finish the escape room.
[04:19:15] So as they finish the escape room,
[04:19:17] they can return back to Earth
[04:19:19] and hopefully they make sure the aliens don't follow them,
[04:19:21] because that would make for a pretty interesting sequel to my escape room.
[04:19:27] So earlier, Ethan showed you some of the amazing visionOS apps available today
[04:19:32] and some of the powerful API that back those similar experiences.
[04:19:35] And now I've taken you through a prototype process to conceptualize
[04:19:39] a similar SharePlay experience.
[04:19:41] We started out our prototype using AVPlayer
[04:19:44] and coordinating with the session to player tutorial video.
[04:19:47] Then I drew out the custom spatial template for our ship,
[04:19:50] and I talked about the role API I'd use to enable movement around the ship.
[04:19:58] And then we used AVPlayer again,
[04:20:00] but with Avi delegating playback coordinator to not just sync video,
[04:20:03] but my own custom secret message.
[04:20:06] And then we incorporated the group session journal
[04:20:08] so the players could transmit their own private photos as part
[04:20:12] of the aliens response.
[04:20:14] And then finally, I used the group session messenger
[04:20:17] and the manipulation component together to allow players
[04:20:19] to repair their warp drive in a truly hands on way
[04:20:25] in just one escape room.
[04:20:26] We touched on almost all of the API.
[04:20:28] Ethan showcased earlier. It really goes to show that some of the richest
[04:20:32] and most exciting experiences on visionOS bring together many of these tools
[04:20:36] to build entirely new stories.
[04:20:39] So what's next for you?
[04:20:41] I really hope this talk got you excited to go bring your assets
[04:20:44] and your media into visionOS.
[04:20:46] For a great overview of SharePlay,
[04:20:48] go check out our session from 2023.
[04:20:51] And for custom spatial template information, go check out 2024. And finally,
[04:20:57] to come up with creative ways to incorporate others nearby with you.
[04:21:01] Take a look at our most recent talk from 2025.
[04:21:05] There are so many countless ways to combine all of the API available
[04:21:09] on visionOS and spatial personas
[04:21:12] and others nearby truly bring another level of presence to your experience.
[04:21:17] So think back on old stories, or maybe look forward to new ones, because truly,
[04:21:22] the best experiences are the ones that are worth sharing with others.
[04:21:26] Thank you.
[04:21:32] Oh, gosh. Well, that is almost day one, everybody.
[04:21:37] Thank you so much for coming.
[04:21:39] We have one final thing here in the theater today and that is a Q&A.
[04:21:44] Now all day people have been sending in some amazing questions.
[04:21:48] We've got some we've got questions.
[04:21:50] I'm going to move around here so I don't get knocked over by
[04:21:53] a chair. We've got some amazing questions that folks have been submitting and
[04:21:57] and really and uploading the ones that they're really excited to hear about.
[04:22:00] So we've got these ready to answer you today.
[04:22:03] And we've got all of the panelists that you that you will see
[04:22:07] here are the same, in fact presenters that you saw all day today.
[04:22:11] I just want to call out one thing.
[04:22:12] We got a number of questions on Apple Immersive Video production workflows.
[04:22:17] We're going to hold those questions till tomorrow's Q&A.
[04:22:19] Since all day tomorrow, we're going to be going into the depths of production,
[04:22:24] post-production, all that good stuff. So we want to want to tie
[04:22:26] it to those, those sessions.
[04:22:28] But for today, we're going to talk about some of the content
[04:22:30] that we saw on screen and some of your great interactive questions.
[04:22:34] So without further ado,
[04:22:36] I'm going to bring our panelists up on stage if they're ready. Possibly.
[04:22:41] Here we go.
[04:22:44] Yes, here we go. We've got Elliot coming back as well as Tim Adarsh.
[04:22:49] Thank you. Nathaniel and Ethan.
[04:22:54] And I also want to call out we'll be doing camera tours for folks
[04:22:57] in house at the conclusion of this Q&A.
[04:22:59] So if you've got a group two that's when we will go. All right.
[04:23:03] Well thanks for joining us back up
[04:23:04] on stage in a slightly more comfortable position, everybody.
[04:23:08] Lots and lots of great content today.
[04:23:11] One of the questions I think we got, we got asked quite a few times,
[04:23:15] was talking a little bit about the different video formats
[04:23:17] that are available for visionOS,
[04:23:19] and also talking a little bit about immersive video and what it looks like.
[04:23:23] If you want to ship to Vision Pro
[04:23:25] and you want to create amazing content for Vision Pro. But you might also want
[04:23:29] to publish that content elsewhere.
[04:23:31] What's what's our philosophy on this?
[04:23:33] Do you want to take it? You want me to take it?
[04:23:36] I'll take it. Okay. So obviously,
[04:23:38] Apple Immersive Video is the highest quality of immersive video.
[04:23:44] If you're editing your Apple Immersive Video in resolve.
[04:23:49] There are presets to export.
[04:23:51] The bundle format, as well as the final delivery format.
[04:23:55] They've also added a preset for Vr180,
[04:23:57] so you can start up here with a really high resolution,
[04:24:01] and still end up with a vr180 output that would work on other platforms.
[04:24:07] That's really cool. And you told her this a little bit
[04:24:09] in your presentation earlier, Tim,
[04:24:11] but can you go a little bit more into detail? We had I think
[04:24:13] Wei asked the question,
[04:24:15] where is the difference between 180 stereo video and Apple Immersive Video?
[04:24:20] Wow, such a huge difference.
[04:24:22] If I were to choose one word, it's metadata.
[04:24:25] Absolutely. So regular 180 video, as I mentioned earlier this morning,
[04:24:30] is just half correct projection.
[04:24:32] And really it has one piece of metadata that says, hey, I'm half correct.
[04:24:36] That's it. Apple Immersive Video.
[04:24:39] We try to maintain the actual fisheye
[04:24:42] of the original image that's recorded by the camera.
[04:24:45] So the image is fisheye.
[04:24:48] The coolest thing about it is that at the factory,
[04:24:51] the cameras are calibrated
[04:24:53] and there's this little calibration file called an LPD,
[04:24:56] which is a lens calibration.
[04:24:57] And so that is written into each file as you record on the camera.
[04:25:02] And it's really important that, that that little file, the LPD
[04:25:06] follows all the way through post-production all the way until
[04:25:09] the final final deliverable package.
[04:25:13] So what happens is when the Vision Pro plays the file,
[04:25:17] it reads the LPD and it says, okay,
[04:25:20] I know that this exact lens has these exact parametric distortions
[04:25:27] and it distorts the image for like,
[04:25:31] even if you combine 3 or 4 different cameras from a shot to shot basis.
[04:25:35] And then we have all kinds of other cool stuff like dynamic transitions
[04:25:39] and dynamic flips
[04:25:42] and the edge blends and static foveation.
[04:25:44] There's so much going on.
[04:25:46] It's very rich in metadata and of course, extremely high resolution.
[04:25:51] Yeah, I'm very excited about the static foveation.
[04:25:53] Yeah. Tomorrow we'll have Ryan Sheridan joining us on stage.
[04:25:57] So he'll be able to give everyone the deep dive on that format.
[04:26:00] It's pretty. It's pretty powerful.
[04:26:02] Yeah. Elliot, speaking of the formats,
[04:26:04] I know that we've got quite a number of them available on visionOS right now.
[04:26:08] Do we have any samples that we can share with people
[04:26:11] so that they can check out? Yeah, that's.
[04:26:12] A good question. Yeah.
[04:26:14] If you're looking to test out these formats, we do have sample
[04:26:18] streams available on Developer.apple.com. If you search
[04:26:21] for HLS stream examples,
[04:26:24] you should find some pretty cool examples across App Nap content.
[04:26:28] AIV content. Spatial content.
[04:26:31] And if you're on the front end of that, if you're looking
[04:26:33] for kind of what those files look like, how they work.
[04:26:36] I'd invite you to check out some of the sample content you
[04:26:38] can download from the Blackmagic Design website.
[04:26:41] That way you can get your hands on some b-rolls if you don't
[04:26:43] have access to an Apple Immersive camera at the moment.
[04:26:46] That's awesome. Let's switch over to interactive for a moment. Nathaniel,
[04:26:49] you did a great job kind of talking us through all of the impacts in Xcode
[04:26:54] and Reality Composer Pro.
[04:26:55] We had a couple of questions,
[04:26:57] but I want to call out one from Jerome about how you define
[04:27:01] whether the project starts as fully immersive or starts in a window.
[04:27:04] Where where is that for people who are newer to these platforms?
[04:27:07] So that's going to be in the info.plist of your Xcode project.
[04:27:11] I believe it's in the application scene manifest section of your Info.plist,
[04:27:15] and it's the preferred default scene or something like that.
[04:27:18] So you'll need to set that for like a volumetric window or an immersive scene.
[04:27:22] And if you recall in the demo,
[04:27:24] the first version of the demo was this fully immersive scene,
[04:27:26] and I had to transition that to a volumetric window for the second demo.
[04:27:30] So I went into the application.
[04:27:32] It went to the Info.plist. I found that key value pair,
[04:27:35] the application scene manifest and I changed that.
[04:27:38] One thing I will call out is that you need
[04:27:40] to make sure you have the correct window group in your app,
[04:27:42] or else you'll get an error.
[04:27:44] But yeah, that's all you need to do to to convert your app to one
[04:27:47] of the other types of Spaces.
[04:27:48] Awesome. And Adarsh is a technology evangelist.
[04:27:51] Do you have any sessions that you can recommend to people who are excited
[04:27:54] to learn more about starting to create immersive media?
[04:27:57] Oh, there's so many!
[04:27:59] Well, I would definitely recommend checking out the SwiftUI sessions.
[04:28:04] There's a lot of them. Like with visionOS 26, there's Better Together,
[04:28:08] SwiftUI and reality Kit.
[04:28:09] It really gives you a good sense of the 3D interfaces interacting
[04:28:14] with 3D content. A really useful session for a lot
[04:28:20] of the storytellers here in the room.
[04:28:22] Awesome.
[04:28:23] Talking a little bit about resolution here.
[04:28:26] You know, Tim, you called out the Blackmagic Cinema Camera
[04:28:29] has an incredible resolution.
[04:28:30] And then also, if you're thinking about creating high resolution content
[04:28:34] for a custom experience,
[04:28:36] whether that's 3D content or whether you're bringing in existing formats,
[04:28:39] I know we can use metal via compositor services to
[04:28:42] to get a little bit higher resolution to the device.
[04:28:45] Can you talk a little bit more about how you can kind
[04:28:48] of push the resolution if you if you want to create like a fully
[04:28:50] immersive game or share some existing media?
[04:28:53] Yeah, there's actually a new API called Render Quality
[04:28:57] in Metal Compositor services.
[04:29:00] And you can you can tweak the values of render quality.
[04:29:03] If you set it to one, it will give you the highest resolution over there.
[04:29:07] It will also
[04:29:09] like work with Foveation.
[04:29:11] So it uses the head based Foveation Aviation.
[04:29:13] When you set it to one, but it will come at a cost.
[04:29:18] You'll consume some GPU and CPU resources and memory,
[04:29:22] so make sure that you profile for your app when you do that.
[04:29:25] But yeah, you should get the frame buffer up for that
[04:29:29] and you should get a high resolution.
[04:29:31] Awesome. Ethan, I want to throw a SharePlay question your way.
[04:29:36] Yuri reached out and was asking, when you're doing a shared experience,
[04:29:40] when you're thinking about latency and data rate,
[04:29:43] what are what should you keep in mind
[04:29:44] and what you should you design for when you're considering
[04:29:47] fast quality interactions?
[04:29:49] Yeah. So in general, we design SharePlay
[04:29:53] and the group session messenger API in particular for these kinds
[04:29:57] of real time interactions.
[04:29:59] So I would start off just using the group session messenger
[04:30:02] in its default mode. But then as you start to push things
[04:30:06] and you're doing things more real time, like I said in our session,
[04:30:10] take a look at the unreliable delivery mode.
[04:30:12] And you can think of this as a bit like a TCP UDP divide,
[04:30:15] where we remove some of the network overhead to reduce latency,
[04:30:18] but also provide less guarantees on the delivery of the message. So a mix
[04:30:22] of those is what we tend to use to to create kind of the best,
[04:30:26] most real time feeling experiences.
[04:30:28] Awesome. Let's go back to video for a second.
[04:30:31] We got a couple of different questions on capturing different video types.
[04:30:36] Elliot I actually no, no, Tim I'll start with you and then I'll go to Elliot.
[04:30:40] Tim Steve wants to know,
[04:30:43] do you have an ideal workflow recommendation for shooting
[04:30:47] and editing spatial video from iPhone 17 Pro?
[04:30:51] Well, I would recommend Final Cut Pro.
[04:30:55] I'm shocked. I'm shocked, I tell you.
[04:30:58] Resolve also supports it as.
[04:30:59] Well. Final Cut Pro I think we did a pretty good job
[04:31:04] at designing a very easy workflow,
[04:31:08] so you can just bring that spatial video Audio in, it just
[04:31:10] looks like regular 2D video
[04:31:12] when you first bring it in. But then there's a bunch
[04:31:14] of different viewing modes.
[04:31:15] So even if you don't have a, you know,
[04:31:18] a Vision Pro to check stuff you as an editor, you can edit stuff.
[04:31:23] Even with anaglyph glasses, there's difference mode.
[04:31:25] All that stuff is just in there in the viewer.
[04:31:28] And then the really cool thing is you can add any titles,
[04:31:31] you have convergence, control, you can place those titles anywhere in space
[04:31:35] and then export a video directly to MV HEVC.
[04:31:39] That's that's awesome.
[04:31:40] Are there any tips you'd share for folks who are shooting like
[04:31:43] iPhone specifically as they bring it into this post workflow?
[04:31:48] Get closer with the iPhone for spatial, but not too close.
[04:31:54] So you're you're shooting with two lenses,
[04:31:57] but they're of different focal lengths,
[04:32:00] so they actually have different depth of field.
[04:32:02] So if you're about that far away from your subject,
[04:32:07] you're going to get pretty decent depth,
[04:32:09] but still have everything pretty much match as far as field of view.
[04:32:14] As soon as you start getting closer and the focus comes in closer,
[04:32:17] then you'll notice that the depth of field is a lot shorter
[04:32:20] on the one X lens than it is on the 0.5 x lens.
[04:32:23] So there's a couple of things to watch out for.
[04:32:25] And maybe if you are looking to get closer,
[04:32:28] some of the canon lenses can do that really nicely.
[04:32:30] Yes, the distance between the lenses is even a little bit smaller than than is
[04:32:35] on iPhone, so you can get just a fraction closer.
[04:32:38] Yeah, and those lenses are exactly the same.
[04:32:41] Cool. You're talking about other ways to to capture spatial video.
[04:32:45] Mark Swanson had a particularly fun one.
[04:32:48] How is spatial video capture with using Vision Pro itself?
[04:32:51] What are the opportunities there?
[04:32:54] Should I take that? Yeah.
[04:32:56] Yeah, I'm looking at you.
[04:32:57] It's probably overlooked, right?
[04:32:59] Shooting spatial video on on Apple Vision Pro
[04:33:02] because a lot of people want to go to a device that they're used to shooting
[04:33:05] with. I think one of the interesting things, if you did shoot with,
[04:33:09] with spatial video on Apple Vision Pro is that you'll get a slightly
[04:33:13] taller aspect ratio, so roughly 1 to 1, I think it is 2200 by 2200,
[04:33:19] still 30 frames per second, but that's slightly taller.
[04:33:22] Aspect ratio can be pretty helpful at revealing just a little
[04:33:25] bit more of the scene than perhaps you get on iPhone or on some
[04:33:29] of the canon lenses. So yeah, I mean,
[04:33:32] if you were going to do something creative where you wanted
[04:33:34] a POV, you know, someone like cooking or maybe doing a sport of some sort
[04:33:39] and you're willing to wear a Vision Pro whilst you're capturing
[04:33:41] it, then it could be a pretty cool thing to check out.
[04:33:45] That's awesome. I haven't thought about this
[04:33:47] before, and now I'm now I kind of want to try it, although
[04:33:49] maybe not with the sport. I feel like that might be. It might be challenging
[04:33:53] thinking about how to bring video into an interactive experience.
[04:33:57] Adarsh, I'm looking towards you at Elliot.
[04:33:59] You might have some tips here as well.
[04:34:01] Michael was asking is there a way to use transparency
[04:34:04] with 3D video inside an app.
[04:34:07] For instance, have a 3D video of somebody appear in the viewer's space.
[04:34:12] From what I know, I think you'll you'll have to create a custom material
[04:34:17] or custom shader to render transparency,
[04:34:21] and you would have to use a custom shader in reality Kit or unity,
[04:34:24] I think I would start there. Do you have something that you want to add more?
[04:34:28] Yeah, I mean depending on where the question is coming from,
[04:34:31] if it's like a you have an idea and you just want to execute it.
[04:34:34] I think the biggest gap sometimes we see is if you're working
[04:34:38] in a creative capacities, try find a really keen developer,
[04:34:41] someone that's comfortable in Xcode with Realitykit,
[04:34:44] or perhaps a game dev in unity.
[04:34:47] They'll be comfortable with that type of language and the engineering
[04:34:50] documentation that Adarsh
[04:34:51] and the team have to be able to get
[04:34:53] to the bottom of it and hopefully bring it to life. Hopefully.
[04:34:56] That's helpful. Yeah, I think that makes a lot of sense for developers
[04:35:00] who do want to include other video formats in their experiences.
[04:35:05] Is there a way to have an entity model entity component system for wide field
[04:35:10] of view or App Nap? Trying to understand what you need to do
[04:35:14] to show App Nap video inside a reality kit experience.
[04:35:20] I mean, reality Kit supports video playback across a lot of formats,
[04:35:24] and there's a feature called Video Player Component
[04:35:27] and Video Player component also has support for wide field of view video.
[04:35:33] So I would I would start there. I think that should that should give
[04:35:37] you good support. If you want to learn more.
[04:35:40] I would also point you to support immersive video playback on visionOS session.
[04:35:46] That's a WWDC session from this year.
[04:35:48] Do check that one out. It will give you a good understanding
[04:35:50] of like what video player component supports.
[04:35:54] Yeah. And that shows you how to adopt the the IT into your apps as well.
[04:35:57] Correct. Yeah it goes through all the API.
[04:35:59] Very cool.
[04:36:02] thinking about again, more interactive experiences.
[04:36:04] Nathaniel, I think I've got one for you. Frank is asking,
[04:36:07] can visionOS find the light sources in the room and use them to add light
[04:36:11] and shadow for virtual objects?
[04:36:13] Sure. So one of the ways that Vision Pro is able
[04:36:16] to render things very realistically in your space is it.
[04:36:19] It can take the light that's in your room and create an IBL
[04:36:22] or an image based light to kind of light models
[04:36:24] and materials in a way that the color is realistic in the environment.
[04:36:29] But I think what this question is getting at is maybe like
[04:36:31] detecting a stage light in your environment and then having it cast a shadow.
[04:36:35] That isn't something that happens automatically on Vision Pro.
[04:36:38] So you'll get these really accurate colors,
[04:36:40] but you're not going to get just out
[04:36:42] of the box shadows casting from maybe like a point light like
[04:36:45] a lamp that you have in your room.
[04:36:48] I wouldn't say that's not it's not possible to achieve this.
[04:36:50] I'm sure there's clever solutions,
[04:36:52] but it's not something that we offer out of the box.
[04:36:56] Yeah, that makes a lot of sense,
[04:36:58] Ethan, when you're thinking about doing SharePlay for immersive video
[04:37:02] on visionOS, can you talk a little bit?
[04:37:04] Just as a broad scale,
[04:37:06] when you're talking about SharePlay and you're moving into AIV,
[04:37:08] what does that look like? How is that different than some of the experiences
[04:37:11] that we showed on stage earlier?
[04:37:13] And then also Oli had a specific question about handling
[04:37:16] drift and late joiners.
[04:37:18] Yeah, yeah.
[04:37:20] So what's great is because AVPlayer supports AIV out of the box
[04:37:27] and AVPlayer has great SharePlay integration. A lot of this is doesn't change
[04:37:30] when you go to AIV. So I'll talk about like the AVPlayer integration first.
[04:37:34] So I talked about that a bit in the session.
[04:37:36] But when you have a group session you can coordinate your AVPlayer with it.
[04:37:40] And it handles things like late join or catch up or somebody seeking the video.
[04:37:45] It's also optimized for nearby sharing.
[04:37:48] So when you have two Vision Pro in the same room
[04:37:50] who are nearby sharing with each other, the latency tolerances are very tight,
[04:37:54] so that audio playback is very in sync and you don't hear bleed or anything.
[04:37:57] So there's a lot of great.
[04:37:58] Optimization built into AVPlayer.
[04:38:01] When you bring AIV in, all of that still applies.
[04:38:04] You get the great sync and audio playback and catch up support.
[04:38:08] But whenever you're watching content like AIV that has a single good viewpoint,
[04:38:12] we will hide spatial personas.
[04:38:14] So you'll be each participant will be in like a private, immersive space.
[04:38:19] They'll still be able to hear each other and it'll be a shared
[04:38:21] experience, but they won't be able to see each other until
[04:38:24] they leave that video.
[04:38:25] And there will be indication to the other participants in the UI
[04:38:28] when people enter and leave that immersive space.
[04:38:31] That's awesome. All right, we've got time for a few more questions.
[04:38:36] So we'll call this a lightning round.
[04:38:39] So Tim, here's one from Christian relating to Final Cut Export.
[04:38:44] Maybe you can help.
[04:38:46] Christian's running into an issue where they're exporting
[04:38:49] exporting stereoscopic video from Final Cut.
[04:38:51] But currently it's playing back as two side by side video screens.
[04:38:55] Do you have any idea what's going on there?
[04:38:58] It sounds like it's not MV HEVC.
[04:39:00] So there's two ways to share your stereo.
[04:39:04] Your spatial project.
[04:39:05] In Final Cut Pro, what you want to look for is the Apple Vision Pro preset.
[04:39:10] So you go to Share Menu file share Apple Vision Pro
[04:39:14] and then you'll automatically get MV HEVC.
[04:39:16] If you do File Share export, then that's really good for archiving,
[04:39:21] and it outputs a side by side.
[04:39:23] So you can archive to ProRes
[04:39:26] and keep that in its highest quality without going down to HEVC.
[04:39:31] So that's probably all that's happening.
[04:39:32] Awesome. That's it. Could be a good bit of tech advice to
[04:39:35] to close out some of our questions. Now, before we go, I've
[04:39:38] got a question for all of you.
[04:39:39] We've talked about some really cool things on stage.
[04:39:43] Is there anything that you wanted to mention in your presentation
[04:39:46] but you didn't get to, like some, some cool thing about what
[04:39:49] you spoke about today that you want this audience
[04:39:51] to know about that we didn't get time for.
[04:39:53] Elliot, I'm going to. I'm going to spring it on you first.
[04:39:57] It's a good question. I think a lot of creators have a lot
[04:40:00] of questions around the Blackmagic Ursa Cinema Immersive
[04:40:04] for Apple Immersive Video,
[04:40:05] and one of the things that we didn't talk about that I would encourage
[04:40:09] all creators to do is, is obviously to get out and test things right.
[04:40:12] Try out ideas, figure out what works.
[04:40:15] Previz, as we showed today, is one way of doing that.
[04:40:18] But with Apple Vision Pro also supporting App Nap,
[04:40:21] it's not a bad idea to try and head out with perhaps a camera
[04:40:24] that you already have, like one of the canon VR lenses and just start testing,
[04:40:30] you know, bringing that into the ecosystem.
[04:40:32] The more iteration I think we can do as a, as a community,
[04:40:35] the more we can share footage.
[04:40:37] I thought Victor from target did a great job at encouraging us to just share
[04:40:41] and be open about our projects. The better.
[04:40:43] And that might be a lower bar for entry.
[04:40:46] If you just want to play around and test things. Yeah, maybe a little thought.
[04:40:50] I think that's great. Tim, I know there's 70 different things
[04:40:54] in AIV. I can think of.
[04:40:55] One, though, that I should have had a slide for.
[04:40:58] So I mentioned that you can uplift your archival vr180 and 360 videos.
[04:41:05] You know, from the past decade or so, right?
[04:41:08] And I mentioned that you can use AV convert,
[04:41:11] which is either a command line app or through the Finder.
[04:41:14] You can just right click and bring up the contextual menu and
[04:41:17] and say encode selected files.
[04:41:19] Choose an MV HEVC. But what I forgot to mention is that if you just put one
[04:41:25] of those Google spherical files into visionOS,
[04:41:31] and if you know if it's visionOS 26 and it first goes into photos
[04:41:36] and then you export and you say export unmodified file and you put it in files,
[04:41:43] you'll get an automatic conversion to MV HEVC App Nap.
[04:41:46] So yeah,
[04:41:49] It's a lot easier to do it on a mac, but yeah.
[04:41:52] Still pretty. Fun. I wish I had mentioned that.
[04:41:55] At our show.
[04:41:56] So remember I had mentioned that you can have persistent experiences
[04:42:01] so you can like leave windows and volumes pinned to surfaces
[04:42:05] and you come back even after a reboot,
[04:42:07] everything's in the same place where you left it.
[04:42:10] You could also do that with widgets, which I didn't cover today,
[04:42:13] but widgets could be a really interesting way
[04:42:16] to like bring your interactive characters into people's rooms
[04:42:19] so that everyday changes or maybe evolves as you like go over time.
[04:42:24] So something to look into.
[04:42:26] It's so seamless, like it blends right into your wall or or onto your desk.
[04:42:32] It's a really cool feature, which I couldn't go into today
[04:42:34] because of time and such, but do check that out.
[04:42:37] Awesome. Cool. Daniel.
[04:42:39] Yeah. So I think one of the things that I really would have loved
[04:42:44] to talk more about in this demonstration was.
[04:42:47] So I'm a programmer game developer at heart.
[04:42:49] I would have really loved to talk about how we built all the different
[04:42:52] shaders that we created for petite asteroids,
[04:42:55] especially like the squash and stretch shader for the effect,
[04:42:58] but I just want to highlight how these are available to you
[04:43:00] on the Apple Developer website, so you can download the complete
[04:43:03] project for petite asteroids.
[04:43:05] We also have another sample that we released, Canyon Crosser,
[04:43:08] and these use so many different pieces of the
[04:43:11] of all the different Apple frameworks
[04:43:12] and how they they work together that you don't really get from just sort
[04:43:15] of like a small sample or an isolated sample.
[04:43:18] So I really hope that you guys are able to check out the complete code base
[04:43:24] on your own and are inspired by it.
[04:43:26] Yeah. Awesome.
[04:43:29] Yeah. So Alex and I covered a lot of APIs,
[04:43:32] but one of my favorites we had to cut.
[04:43:35] So there's a new API in visionOS 26 for Dynamic Scene Association.
[04:43:39] So scene association is specific to SharePlay and visionOS.
[04:43:43] It's what like when we show that Freeform example, it's what
[04:43:46] gives you that spatial consistency.
[04:43:47] You have one scene that's associated with the activities that everybody
[04:43:50] sees it in the same place and new and visionOS 26 you can dynamically change
[04:43:54] which scene is associated.
[04:43:55] So you could start with a vertical scene and switch to a volumetric scene,
[04:44:00] or you could start with vertical scene and enter an immersive space
[04:44:04] and associate the vertical scene.
[04:44:06] So you have a lot more power and flexibility in visionOS 26. Just exciting.
[04:44:11] That's really cool. And thinking about the prototype that that you
[04:44:14] and Alex were playing around with an escape room,
[04:44:16] I can definitely see some cool opportunities there.
[04:44:19] Yeah, it unlocks a lot.
[04:44:20] Awesome. Well, thank you all so much for joining us back on stage again.
[04:44:23] And thank you all for coming to our first day of of media experiences.
[04:44:28] Tomorrow. We will be back at 10 a.m. Pacific, both in person and online,
[04:44:34] to dive deep into Apple Immersive Video.
[04:44:36] And I am not using the dive deep metaphor lightly.
[04:44:39] I think. I think we really we have a full day of AIV content for you all,
[04:44:43] so we're really excited to share all of that. So please join
[04:44:46] us again today both in the room and online.
[04:44:49] And for now, to the folks online, thank you for sticking around.
[04:44:52] If you're calling in viewing, live streaming, what is this, a radio show?
[04:44:58] If you're live streaming and it's late out there, have a good night.
[04:45:02] If it's your dinner time, go have some dinner.
[04:45:05] Otherwise, good morning.
[04:45:06] And
[04:45:08] and and good afternoon to all of you.
[04:45:11] We'll have some camera tours right after this.
[04:45:14] Please check the back of your badge.
[04:45:15] We'll start with group two and also a nice little community mixer.
[04:45:18] See you all out there.

## Code

Not available on page
