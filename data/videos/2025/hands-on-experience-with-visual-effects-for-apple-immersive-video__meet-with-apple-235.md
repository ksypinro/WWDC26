---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/235/"
video_id: "meet-with-apple-235"
title: "Hands-on experience with visual effects for Apple Immersive Video"
year: 2025
fetched_at: "2026-06-17T14:41:03+00:00"
---

# Hands-on experience with visual effects for Apple Immersive Video

## Title

Hands-on experience with visual effects for Apple Immersive Video

## Description

Join Matt DeJohn from Blackmagic Design to discover how you can approach visual effects for your Apple Immersive Video projects. Working in Fusion, you'll learn about stereoscopic title placement, simple patching, and advanced workflows, like stabilization. This session was originally presented as part of the Meet with Apple activity “Create immersive media experiences for visionOS - Day 2.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/235/1/6945f3cf-51a6-4755-be33-93cc377f7967/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/235/1/6945f3cf-51a6-4755-be33-93cc377f7967/downloads/meet-with-apple-235_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/235/1/6945f3cf-51a6-4755-be33-93cc377f7967/downloads/meet-with-apple-235_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 1](https://developer.apple.com/videos/play/meet-with-apple/209)
- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:07] Hello again. I'm Tim, as you may have heard earlier,
[00:10] and I run the post team for Immersive at Apple.
[00:13] But I'm really actually here speaking on behalf of Andrew Rakestraw,
[00:17] our Immersive VFX lead,
[00:18] who unfortunately couldn't be here today.
[00:21] Andrew and I have worked together in Immersive
[00:23] and with him leading visual effects for about a decade now.
[00:27] And one of Andrew’s common quotes when we work with new folks is, with two lenses,
[00:32] immersive visual effects is at least twice as complicated as traditional.
[00:36] And then you add 90 frames per second, and then 8K per eye,
[00:39] it's really easy to get intimidated.
[00:41] But the good news is that in visual effects for immersive,
[00:45] even the simple stuff can be twice as impactful when you get it right.
[00:49] Even a simple title floating in space when it's done well feels novel to people
[00:53] because it's just not things they've seen before,
[00:55] especially when you pay attention to the small details.
[00:57] And as you'll see later in the walkthrough,
[00:59] the new immersive tools in Fusion are making this simpler than ever.
[01:03] So just a few small examples to get ahead of the actual practical walkthrough.
[01:07] One, you've heard it before,
[01:09] but previsualization in 180 degrees serves a lot of functions.
[01:12] You can plan your blocking, you can plan your production design,
[01:15] camera movement, speed of movement, editorial feasibility,
[01:18] cutting things together, and of course,
[01:20] planning for visual effects placement and methodology.
[01:23] One pro tip, if you can't justify Previz budget from a VFX perspective,
[01:28] you can justify the production cost savings
[01:30] of a shot list where you've already cut every shot and made
[01:33] sure the edit works before you spend a dime on locations and crew and all that.
[01:36] So just a tip. Also, data capture on set and special appearance here.
[01:42] This is Andrew. Since he couldn't be with us, I figured I
[01:45] got to include Andrew somewhere. Data capture on set
[01:48] for VFX is really important.
[01:49] Just like a lot of traditional cinematic effects, capturing HDRIs,
[01:53] photogrammetry, LiDAR scans, chrome and gray spheres, color charts,
[01:57] all of these will help you when it comes to either Adding elements into a shot,
[02:02] like when we did prehistoric planet immersive was something
[02:06] where we were adding dinosaurs into real-world environments.
[02:09] But also even cleanup for shots,
[02:12] having those references will be really helpful if you have to clean
[02:15] something up or take an element out. Blurring logos,
[02:19] there's things we have to contend with, all considered in stereo.
[02:22] So it just really helps to have as much data as you can justify capturing
[02:26] on production that carries through into the VFX pipeline.
[02:31] Really another thing, spatially aware details really stand out.
[02:35] So inserting titles and other assets into shots,
[02:39] a few things to consider when I, what I mean by spatially aware is
[02:43] rather than thinking of something as being centered, you
[02:45] actually have to think of like, is it aligned to the surface that people see?
[02:49] You know, if I'm standing here on the stage and you're putting a title,
[02:52] well it matters what the line of the stage is,
[02:54] not necessarily the center of the frame.
[02:56] And so really thinking through if you're putting a title in front of a fence,
[02:59] Well, if it's not aligned to the fence,
[03:01] it's going to look like the title is wrong
[03:02] when actually the fence is just not perfectly centered to camera.
[03:06] People will always believe that the graphic is wrong even when it might be that
[03:11] your camera was a little off of alignment. So really taking
[03:15] into account the visual effects process, the idea that you
[03:17] have to actually adjust
[03:19] for the production rather than just making your CG perfect graphics.
[03:24] Camera tracking is really important to get right for realistic integration.
[03:28] Again, because you have the realistic stereoscopic depth that you're contending
[03:32] with, getting camera tracking just right, there's gonna be a lot
[03:34] of scrutiny on that. And another one that kind of sounds obvious,
[03:38] but when you're doing paintout fixes or painting logos,
[03:42] and you have artists that are working on a flat screen, make
[03:45] sure you're planning for how to regularly vet that work in stereo
[03:49] in Vision Pro, because it's really easy
[03:51] to have something that looks perfectly like it's disappeared on a monitor,
[03:55] and then you pop it into Vision Pro, and you see that plate
[03:57] floating off, and it's not quite right.
[03:59] So just another thing to consider.
[04:02] Like I said, reviewing in Apple Vision Pro at all phases. So one thing
[04:06] with visual effects for immersive, there's a lot of corners
[04:08] you can cut, just like in regular visual effects. They're just
[04:11] not really the same corners that people cut for 2D screens.
[04:14] So being aware that when you're bringing in somebody that's
[04:17] not used to working in immersive visual effects,
[04:19] having them do extra rounds looking at things in context
[04:23] and understanding if the tricks of the trade that they're using
[04:26] actually apply to immersive.
[04:28] There's too many for me to list here in a short introduction,
[04:30] but I think that's just a really good principle to remind
[04:33] everybody that's working
[04:34] in it, get in the medium, get in the format, get reviews going that way.
[04:39] So really, now let's just have a look at some VFX workflows in real time.
[04:45] Please welcome up Matt Dijon,
[04:47] a workflow expert at Blackmagic Design to take you through a Fusion workflow.
[04:54] All right, thanks a lot. My name is Matt DeJohn, and yeah,
[04:58] we're going to be walking through some visual effects workflows
[05:01] in DaVinci Resolve for Apple Immersive Video.
[05:04] And so let's go ahead and dive right in. So if you're not familiar,
[05:09] the DaVinci Resolve, it has the Fusion tab,
[05:12] which is our visual effects package with inside of DaVinci Resolve.
[05:16] And so as a quick intro to that, if we navigate right to the Fusion page here,
[05:22] I'm just going to cover a couple of things about the UI so
[05:24] we can get our bearings here.
[05:26] So we're presented automatically with several nodes.
[05:31] So we have immediate in one node and we have immediate out
[05:36] one node. And that represents the left eye.
[05:39] And then the media into and media out to represents the right eye
[05:43] and anything that you do between those two nodes is the effect
[05:47] you're applying to these clips.
[05:49] And then if you want to view any of these nodes a little bit
[05:51] different than the color page,
[05:53] you can actually drag these nodes into one of the two viewers.
[05:57] And so here I can drag that media in one to the first
[06:01] and second viewer if I want, or I can use my number keys.
[06:04] And so if I press one and two,
[06:06] I can unload those or load the left eye into each of those respective viewers.
[06:12] You also see that there's a color difference between my left monitor
[06:16] and my right monitor. That's
[06:17] because I've got a View LUT applied in my right monitor.
[06:20] And so what that lets you do is work
[06:23] in a different color space than you're actually reviewing.
[06:26] So I have a View LUT set up on my right monitor
[06:29] to convert this from the camera film log space to Rec.
[06:33] 709. So it's a little bit more pleasing to look at.
[06:37] So in terms of immersive specific features,
[06:42] you will find several of those under the tool menu.
[06:46] So you can access that by right clicking and then going to add tool
[06:50] and then down to our VR section.
[06:52] So you'll see an immersive patcher, a latlong patcher and a panomap tool.
[06:59] And so we're going to go ahead
[07:01] and we're just going to start with our first one here.
[07:04] And we're going to look at what does that immersive patcher do?
[07:07] Because it's kind of the core of
[07:10] what you're going to do in visual effects within DaVinci Resolve.
[07:13] So if we go ahead and connect these nodes up.
[07:16] And if we view our immersive patcher, it's already changing our image.
[07:21] If we look at our inspector over here, you'll see we have a couple
[07:24] of different settings.
[07:25] If we choose undistort,
[07:27] what that'll do is it will actually convert our lens space image
[07:30] to a rectilinear image, which we're seeing on screen right now.
[07:34] And so once you've done that,
[07:36] it's a little bit more conducive to doing paint work
[07:39] or compositing work in this space.
[07:41] You can control what your angle is of view.
[07:45] um you know how you're orienting this kind of 90 degree field
[07:49] of view you're looking at and you can even adjust your angle
[07:53] of view that this tool is producing
[07:56] so i can have you know a zoomed in extraction
[07:59] or something even wider than 90 degrees
[08:01] but in general i'll work at this 90 degree field of view
[08:04] for my visual effects work So that's the immersive patcher.
[08:08] There's also an extra input here,
[08:10] and this actually allows you to borrow the metadata from a Blackmagic RAW file.
[08:15] So as you've been hearing throughout the last few days,
[08:19] ILPD metadata is very important.
[08:21] And so if you want to apply ILPD metadata from a Blackmagic RAW clip to,
[08:28] let's say, a 2D clip or a graphic,
[08:31] you would use that second green input to basically borrow that metadata.
[08:35] And I’ll show you a bit more about that later.
[08:39] Next tool we’re going to kind of talk about is the latlong patcher.
[08:44] Actually, no,
[08:45] we’re not going to talk about the latlong patcher because
[08:47] the immersive patcher essentially is our immersive version of that.
[08:50] The other tool we're going to talk about is panomap.
[08:54] And panomap is really useful to convert to various different types
[08:58] of formats. So here we're converting from immersive to a lat long space.
[09:03] And so that can be useful for certain workflows,
[09:06] which we'll get into in terms of like stabilization.
[09:09] But this is also useful,
[09:11] let's say you have a CG render that's been delivered to you
[09:13] and you want to map that CG render from this equirectangular render
[09:19] into an immersive space,
[09:21] you could swap your settings here to set your from setting to lat long
[09:27] and then your to setting to immersive.
[09:29] So a couple of tools to keep an eye on.
[09:33] And let's go ahead and go to our next shot.
[09:38] Oh, actually, two other things to note.
[09:41] There is an immersive viewer, like all the other pages,
[09:44] available in the Fusion page.
[09:47] If you right-click inside your viewer, you can go to 360 view
[09:50] and then select immersive,
[09:52] and that will give you a rectilinear preview of whatever node
[09:55] you're viewing right now.
[09:58] In addition to that, you can also
[10:01] preview your work in
[10:04] the Apple Vision Pro headset.
[10:06] And you would do that because
[10:08] right now we have a separate left and right eye pipe,
[10:11] so we actually need to combine these. And we would use a node
[10:14] called the combiner node. And I'll just bring up my tool search
[10:19] and then connect up my left and my right.
[10:25] And then you would set your combined mode to either horizontal.
[10:30] Actually, let's view that node.
[10:32] There we go.
[10:34] Or more kind of conducive to this whole workflow is I would select layers.
[10:40] And that actually combines both your left
[10:43] and right eyes into layers that the Vision Pro can recognize from the stream
[10:47] and then unwrap in the headset so you can check your work.
[10:50] So that's a brief overview on how to
[10:54] preview in the headset.
[10:56] Let's go to our kind of first practical example here.
[11:01] So tripods, we try to remove tripods, we try to keep the tripods out of frame,
[11:07] but you're not always successful.
[11:09] So in this case, we see a tripod just peeked into our frame here at the bottom,
[11:14] so we're gonna have to paint that out.
[11:16] This particular project was shot really well, so there wasn't
[11:19] many examples. This is one of the few that snuck in there.
[11:22] So let's take a look at what a simple tripod removal would be with inside
[11:26] of Fusion.
[11:32] All right, so if we start with our media in one, that is our left eye
[11:37] media in.
[11:38] And we'll go ahead and let that load for a second.
[11:43] There we go, we got our left eye and then our right eye is media in two.
[11:47] And coming back to the left pipe,
[11:50] basically we can work on one eye first
[11:53] and then we can apply a lot of that work from the left eye to the right eye.
[11:57] And this is a relatively simple thing to do in this kind
[12:00] of a shot where you have a flat ground plane you're working with.
[12:03] So this technique can be used in those types of shots.
[12:07] I'll show a slightly more complex situation in just a few shots.
[12:13] So we're going to feed that through into the immersive patcher
[12:16] and we're going to set that to undistort. So we are now getting
[12:20] a rectilinear projection and we've actually adjusted our angle here.
[12:25] So we're looking directly down so we can see that tripod.
[12:29] Let's go ahead and zoom in, see what we're looking at there.
[12:31] And then if we view our paint node.
[12:34] We've done just a few different paint strokes to remove that tripod leg.
[12:39] And then we need to actually map this back into lens space.
[12:43] So if we copy this immersive patcher and we paste it after the paint node,
[12:49] we can remap that work back to the proper position in the lens space.
[12:54] All we need to do is leave all our settings the same except
[12:57] for we change our mode to distort instead of undistort.
[13:01] And that basically puts that image back in the proper lens space.
[13:06] And from there,
[13:08] I have defined a polygon just to define the area I want to replace.
[13:12] And I've merged that over our original.
[13:14] And here's our before and our after of that.
[13:19] Now, that's one eye. That's great.
[13:20] We have to get all that work transferred over to the right eye. And
[13:25] as I mentioned, in this case, it's going to be a relatively
[13:27] simple workflow. So let's go ahead
[13:29] and walk through what we're doing for the right eye.
[13:32] We have our same immersive patcher. And then let's actually
[13:35] compare what we're looking at if we overlay the left eye
[13:38] with the right eye by viewing this merge node.
[13:47] Let's go ahead and zoom in here.
[13:50] There we go.
[13:52] So we can see that we're overlaying these, but they're not quite aligned.
[13:57] If we add a transform just before our right eye gets merged
[14:03] into this merge node,
[14:05] we can adjust the position of that right eye so that our ground
[14:08] plane is well aligned between those two perspectives. And
[14:12] so once we've done that, and we'll just fine tune it here,
[14:18] You can see now everything looks pretty sharp right around
[14:21] the area we want to paint out.
[14:22] If we had something to remove over here, that's still a little
[14:25] bit blurry, it's not quite aligned, so this technique wouldn't
[14:28] work. But since we have a relatively small area we wanna remove,
[14:31] this technique's gonna be kind of the simplest way to apply
[14:35] this paint work to the right eye.
[14:37] And so we can take our left eye paintwork and copy it
[14:41] and paste it into our right eye pipe here.
[14:44] And it's going to use the same paint strokes that we laid down
[14:47] for the left eye. And so we're actually going to get a very
[14:50] consistent result that's going to play properly in depth.
[14:53] So if we go ahead and load the left eye and then load the right eye,
[14:58] you'll see that we're getting a very consistent patch there
[15:03] between those two eyes.
[15:04] And then just like we did
[15:06] for the left eye, we have to reverse out some of the transforms that we did.
[15:10] Let's see, we'll zoom out here. So the first one we need
[15:14] to reverse out is this transform we used to align the right eye
[15:18] to the left eye. So we copy that and paste it after our Paint node.
[15:22] And we actually invert the transform.
[15:25] So when I check that box, it actually undoes the earlier transform.
[15:30] So moves this back into the proper position.
[15:33] And then we do the same thing with the immersive patcher. We copy
[15:36] and paste that and change that to distort.
[15:39] And we'll see that it is remapped to the proper position in lens space.
[15:44] and then merging that over the original background, we've now
[15:47] effectively painted out our right eye in a consistent way
[15:50] that matches the left eye. So that's a relatively simple paintout technique.
[15:56] Let's look at another very common thing.
[15:59] So
[16:00] here we can see we have our right eye lenses visible.
[16:04] And if we actually view this in our immersive viewer, you'll see it's not even
[16:08] as subtle as what we're seeing in this lens space.
[16:13] So if we pan over to the right, it's actually a pretty big lens in our field
[16:17] of view. Now we can mask that out with Edge Mask,
[16:20] which we'll be going over a little bit later in one of the later
[16:23] sessions, or we can actually borrow the image data from the other camera
[16:28] to paint out that lens so we can get a complete 180 degree field of view.
[16:33] So let's dive into what that looks like.
[16:40] Okay, starting with our left eye.
[16:43] And then let's look at our right eye as well.
[16:46] Make sure we're getting what we want.
[16:51] We'll just reload that.
[16:53] There we go. So we got our right eye,
[16:55] we have our left eye, and you can see we have two immersive patchers right next
[17:00] to my left eye, my media N1. That's for the left eye
[17:05] and also for the right eye.
[17:07] I've set those to undistort and the y-axis to 90 degrees,
[17:12] so we're looking directly at that lens.
[17:16] And you can see we have some image information we can use to
[17:20] paint out that lens. And so with a simple transform,
[17:24] we can roughly align the other camera with this camera
[17:31] so that we can use it as a source.
[17:34] And this will work for relatively consistent depths.
[17:39] If you have much more
[17:43] complexity near the camera,
[17:45] you will need to use a more advanced technique. But for simple
[17:48] scenarios, this works pretty well.
[17:50] And so I'm defining my lens area with this mask
[17:53] and then merging over the right eye image over the left eye image.
[17:59] And then I've actually set this merge to actually multiply
[18:01] it by the mask so I don't have to do a separate garbage mat later on.
[18:06] And we're copying and pasting our immersive patcher like we did before to push
[18:11] that image back to the proper position in lens space.
[18:15] And then we merge that in,
[18:17] and we've effectively painted out our lens from the left eye.
[18:22] And you would repeat that same process for the right eye's left side
[18:26] of the frame. So that's a relatively simple paintout method.
[18:31] Let's talk about a little bit more of a complex scenario for, let's say,
[18:35] painting out a tripod.
[18:36] So in this particular case, let's go into our viewport mode here.
[18:45] All right, we have our tripod, but what we don't have is a flat
[18:48] ground plane. So we can't use the same technique
[18:50] because the stuff we need to paint out is all
[18:53] at various different depths in the scene.
[18:56] So this is a little bit more of a complex scenario. In fact,
[19:00] if we go ahead and look at our same technique
[19:02] of aligning our left eye with our right eye,
[19:05] we will see the limitation here.
[19:10] All right, so that's our left eye.
[19:12] This is going to be our right eye.
[19:14] And I'm going to go ahead
[19:16] and force that to re-render that current frame. There we go. And we're going
[19:19] to feed both of those through the immersive patchers.
[19:23] A little bit of a transform.
[19:25] And then we can see here...
[19:30] that right under the foot of this tripod, it's pretty well aligned, but
[19:35] it's not aligned here where we need to paint out some of the shadow
[19:39] or in some of those cracks. And so this generalized method of doing
[19:43] the paint out is not gonna work in this particular case.
[19:45] We have to get something that's a little bit more accurate
[19:48] on a per pixel level.
[19:49] So in order to do that,
[19:51] we're going to do the same thing we did with the left eye.
[19:54] So the left eye is going to be nice and simple.
[19:56] We're doing our paint work. We're using our immersive patcher to put it back
[20:00] into the proper position. There
[20:02] we go. And merging that over the top of our original, totally fine.
[20:06] It's when we come into the right eye, we have to do a bit
[20:09] more of a complicated technique, which is using the disparity generator.
[20:15] So that's a disparity tool
[20:16] and we're gonna basically feed the left eye immersive patcher
[20:20] and the right eye immersive patcher into this tool. What this tool
[20:24] does is it actually calculates the difference between those eyes
[20:27] on a per pixel basis so that you can basically borrow the pixels
[20:32] from the left eye to push to the right eye.
[20:36] And so one thing that we are missing here is we are actually
[20:39] missing some image data that's going to make our disparity channel not quite
[20:45] as useful as we want.
[20:46] So I'm actually doing some clean plate work to remove that gap and gap fillet.
[20:53] So if I look at this clean plate tool here.
[20:56] It's using as an input this set of masks.
[21:01] And then it's cutting a hole in my disparity channel. And then
[21:04] I am actually growing that disparity and then filling it
[21:08] so that I have a good quality disparity to work with.
[21:11] And with that, I
[21:15] then use
[21:16] the channel booleans to combine that disparity with the image data
[21:20] and feed that to a stereoscopic tool called NuEye.
[21:24] And so what we essentially want to do with NuEye is NuEye takes image data
[21:29] and it takes disparity data
[21:32] and it allows you to remap pixels from one eye to the other.
[21:35] So it's been useful for stereoscopic workflows for years and years
[21:39] and also applies to this immersive workflow.
[21:41] So in this case, I don't really need the left eye. So I've
[21:44] disabled it. All I need is a new right eye.
[21:47] And then my X interpolation factor that defines if you want a left eye
[21:52] or right eye or somewhere in between 1.0 equals my right eye.
[21:56] And then my last selection here is which frame am I going to be using?
[22:01] Well, I want to use the image data from my left eye where I
[22:03] did the paint work. And then I'm using my forward disparity to push that
[22:07] to the right eye position.
[22:09] So let's go ahead and look at a result here.
[22:13] And we can see that that has pushed it into the correct position.
[22:17] So this is our left eye with the paintwork, and then we're pushing
[22:20] that to the right eye with that paintwork intact.
[22:23] And that's gonna include all those fine details of the rock
[22:27] and the differences in the disparity.
[22:29] And we send that through our immersive patcher, and then we merge
[22:32] that in, and now we have an accurate paintout that properly maps to the nuances
[22:38] of this uneven ground plane.
[22:40] So that's a more complex paintout method.
[22:44] That same kind of idea can be used
[22:47] in more complex scenarios for lens paintouts.
[22:51] So in this case, we have some bushes that are very close
[22:55] and some that are very far. And that same technique of creating a disparity
[22:59] to get a more nuanced mapping from one eye to the other can be used
[23:04] in this kind of a scenario as well.
[23:06] For the sake of time,
[23:08] I'm just going to briefly go over that
[23:10] and then jump to a couple other scenarios.
[23:14] So just to see how that's mocked up here, we have our left eye.
[23:24] we're just gonna load here there we go and we've got a right eye
[23:28] and just like the other lens paint out we're using our immersive patcher
[23:33] to reorient towards the right side
[23:35] and we see we have some image data we can use from the opposing
[23:39] eye we feed that through a disparity we do our same clean plate method here and
[23:45] we'll let that process
[23:47] and then we use our new eye just like we did for the tripod paint out to get
[23:54] our new left eye patch.
[23:56] There we go. So this is our original left eye,
[23:59] and now this is our new left eye, and we can just merge that in
[24:03] to remove that lens in a more nuanced way.
[24:08] So that's
[24:10] a more advanced lens paintout method.
[24:13] And let's go back to our timeline view.
[24:16] Let's talk about another really common scenario. In this particular shot,
[24:21] we have our two characters here.
[24:23] They're looking at a phone, and so we want to do a screen
[24:27] insert that's composited into this shot.
[24:30] This same concept we're going to go over is going to also
[24:33] apply to 2D footage. You can use this same technique. And so in this case,
[24:37] I actually have these two layers as separate layers on the edit page.
[24:43] And we're going to want
[24:44] to reference the underlying Blackmagic RAW clips ILPD data.
[24:49] So I'm going to go ahead and select that BRAW clip and find
[24:52] it in the media pool so I can pull it into this Fusion comp up here.
[25:01] All right.
[25:03] So let's view our media N1, which is going to be our graphic.
[25:10] There we go. And then I've already dragged in my media in two,
[25:14] which is my Blackmagic RAW file.
[25:16] And you can see we're using an immersive patcher here with both inputs.
[25:20] So the one thing we need to do to this piece of media
[25:24] so that it's properly set up for the immersive patcher is we need
[25:28] to get the canvas to match the format that the immersive patcher is expecting.
[25:33] So I'm using a crop tool.
[25:35] to expand the canvas to 1920 by 1920.
[25:40] So now we have a nice square canvas. And then I'm using a resize tool
[25:44] to get us up to the full resolution that the immersive patcher is expecting,
[25:48] which is 8160 by 7200. That's the resolution that matches
[25:53] our Blackmagic RAW file.
[25:55] And then we feed that into our immersive patcher.
[25:59] along with the Blackmagic raw clip connected to the metadata input.
[26:05] And so the difference there, if we go ahead and zoom into this clip,
[26:08] there we go.
[26:10] If we didn't have that connected, I'll just disconnect that,
[26:13] you can see that the mapping changes slightly.
[26:16] This is a default lens mapping that the graphic is being applied to,
[26:22] but we want this to match the lens mapping of the underlying clip,
[26:26] so we want to use that metadata.
[26:28] So this is the proper lens mapping for this particular camera.
[26:34] And then in terms of dialing in this effect,
[26:36] I have this merge node off to the side
[26:38] so we can just view the effect in context.
[26:43] And within the immersive patcher, I can adjust things like
[26:45] angle of view. So how large do I want this graphic to appear in the frame?
[26:50] I can adjust my orientation.
[26:51] Where do I want it to land in the frame? And it's important
[26:55] to actually check this in your immersive viewer.
[26:59] So if I come back to the edit page, and I'll go ahead
[27:02] and activate my fusion comps here.
[27:05] I want to actually look at this in my viewport.
[27:09] and then pan back over because a lot of times
[27:12] when you're looking at this in lens space, you can lay out
[27:15] your graphics in a way that looks pleasing but is gonna require the viewer
[27:21] to turn their head to view all the things you want them to view.
[27:24] So this blocking here of this graphic with our characters works out really well
[27:29] in order to allow them to see,
[27:33] allow the audience to see the graphic but also the subject at the same time.
[27:39] Now, the last thing to consider is that this is a 2D graphic,
[27:42] and we actually need to dial in the 3D effect of this graphic.
[27:46] And so if we go to our color page,
[27:48] last thing we'll want to do is actually adjust our convergence
[27:51] so that this plays properly in depth.
[27:54] So just to demonstrate that here, we can switch into anaglyph mode,
[27:59] and we can see that we have no depth.
[28:01] And we'll go into our immersive viewer.
[28:06] Here we go. We can see that we have no depth for our graphic.
[28:10] And so what that means is it's actually going to be sinking
[28:12] into these foreground elements, these elements that are nearer to us.
[28:17] So we need to actually shift that graphic out.
[28:20] So if I go and drag that actually forward here,
[28:24] You'll see we can adjust the convergence
[28:26] and the placement in depth of that graphic.
[28:29] And if you're previewing an anaglyph or if you're previewing
[28:31] on a 3D monitor or in the Vision Pro,
[28:33] you can dial that in so you get the effect you're looking for.
[28:37] And so that effectively is doing the shot.
[28:40] Again, the same technique applies for 2D footage as it does
[28:43] for graphics like we're overlaying here. And let's go ahead and back to mono.
[28:51] And let's check out our next example.
[28:53] So in this example, It's a bit more of a complex shot.
[28:57] So let's say you want this graphic
[29:00] but you also want some CG helicopter to be composited in
[29:03] and maybe you want it to actually be mapped to the environment and whatnot. And
[29:07] so, you know, you don't want
[29:09] to have this comp that's a bit more complex active in your timeline.
[29:12] So you want to do a VFX pull
[29:15] and with this shot being kind
[29:16] of the final result we're going to be going for. So in order to do a VFX pull,
[29:22] We're going to go to our original BRAW shot,
[29:25] and you can see we're in linear space now.
[29:27] So what I've done on the color page is I've used a color space transform tool,
[29:31] which let's go ahead and just do that from scratch. I'm going
[29:35] to grab our color space transform tool, drag it onto my node here,
[29:39] and I'm going to set my input color space to match the camera
[29:42] space, which is Blackmagic Design Wide Gamut Gen 4-5,
[29:47] and input gamma of... There we go,
[29:50] Blackmagic Design Gen 5. And then I'll set my output space to ACES APO
[29:57] and my gamma to linear.
[30:00] And so this linearizes the footage.
[30:02] And this is what a visual effects house will expect to be delivered to them.
[30:08] Let's go back to timeline space. So that's our first step.
[30:11] And then in terms of doing the rest of this turnover, we're going
[30:13] to go to the Deliver page.
[30:15] Now, one thing, oh, actually, before we do that,
[30:18] another thing I want to do when I turn over shots
[30:22] to a visual effects house is I actually want to remove the edge mask.
[30:26] By default, the edge mask is going to be on.
[30:30] And so when this renders, it would actually crop the camera image data.
[30:34] So I actually want to remove that by going to the 3D menu,
[30:38] selecting edge blend, going to three dot menu,
[30:41] and then selecting none for edge blend.
[30:46] And so now the compositor is going to have access to the full image
[30:51] for their compositing work.
[30:54] So on the delivery page, we're going to do a custom export,
[30:58] and we're going to select EXR, RGB half, and then zip,
[31:02] which is just a lossless compression,
[31:04] which is going to make a slightly smaller file, still quite
[31:07] large, but slightly smaller file.
[31:09] You can choose to render both eyes as a multi-view EXR,
[31:15] or you can do separate files
[31:16] so there's a separate left and a right. Depends
[31:19] on what your VFX vendor wants to work with. But the key here is that
[31:23] in this version of DaVinci Resolve, we now actually pass
[31:26] through the ILPD metadata into EXRs.
[31:29] So as the visual effects house works on those shots and they deliver
[31:32] it back, as long as they maintain that metadata,
[31:35] that EXR sequence will cut back into this timeline
[31:38] and it maintains that camera ILPD metadata all the way through final delivery.
[31:44] And so I would add this to my render queue, render it out,
[31:48] which I've already done as a separate left and right sequence.
[31:54] Let's go back to Mono. There we go. And actually, I'm going
[31:56] to go ahead and open up Fusion.
[31:58] So Fusion is
[32:00] a page within Resolve.
[32:02] But we also have a standalone application,
[32:05] which is used by a lot of visual effects companies. So it could be Fusion.
[32:09] It could be any other compositing app that the visual effects house is using.
[32:13] But this is the example we're going to use today.
[32:20] Okay, so this is a slightly more complex comp,
[32:22] and that's why we're doing it in this standalone application,
[32:25] probably at a visual effects house. This is our left EXR,
[32:29] this is our right EXR,
[32:31] and then this set of nodes here
[32:34] in the center that I selected there is basically the same
[32:39] effect we had done in DaVinci Resolve.
[32:42] The unique part is all these nodes up here,
[32:44] which is where we're doing all of our CG work and CG compositing.
[32:48] I won't go into complete detail on all the ins and outs of this comp.
[32:53] I'll just kind of highlight a couple things that are of interest.
[32:57] The first of which, if we let that process for a second, there we go.
[33:07] There we go. We'll zoom in here.
[33:09] Perfect.
[33:14] Okay.
[33:16] So the first of which, if we look at our left eye,
[33:20] what we get out of this is we have 180 degree field of view.
[33:23] So it's actually really close to an HDRI image that we would use
[33:29] to light a CG render.
[33:31] So I'm going to actually use my Blackmagic RAW output, my VFX pool,
[33:37] in order to light the
[33:40] CG object. And in order to do that,
[33:42] I'm just going to reduce my size down to 1K
[33:45] because it doesn't have to be as high resolution.
[33:47] And then I have a series of nodes here that I am using basically to convert
[33:53] to lat-long space. And then I'm just duplicating the image
[33:57] so that I have a more realistic image for the full 360 in order
[34:03] to light this helicopter based off of the image.
[34:08] And so if we view this merge
[34:10] and we change our lighting scenario to the scene lights,
[34:14] we'll see that now we're being lit by the 360 image that I've fed into this.
[34:24] Not only that, we're actually getting the reflections from
[34:28] the background image as well.
[34:33] So that's kind of a unique thing.
[34:37] Let's see, other thing to note is this is a USD scene that we've created
[34:42] and we're actually rendering it out with a 90 degree field of view camera.
[34:47] So we're not even rendering out a full 180 or 360 image
[34:51] because we know we're just having our subject in this area.
[34:54] So we're kind of oversampling this region just for our CG render.
[35:00] And then, just like my 2D graphic,
[35:03] I'm using my immersive patcher to map that into the proper space.
[35:07] And then we're just merging that into our comp over our background.
[35:13] And so then that finally gets rendered out as a left and right
[35:16] EXR. And that maintains the metadata so that when we go back into Resolve,
[35:21] we now have our final shot.
[35:25] We'll go to our edit page. We'll re-enable that.
[35:28] And our final shot, as you see, is still properly interpreted.
[35:32] And so we can pan around and it will render with the proper ILPD metadata.
[35:39] All right, next scenario that's gonna be one probably
[35:42] of interest is dealing with camera shake.
[35:45] So in this scenario here, we've got a bit of a shaky camera.
[35:51] Ideally, you wanna shoot things that are level and are completely stable.
[35:56] So this shot in some scenarios might not be usable, but if
[35:58] you have to save it, there are some techniques that you can use inside
[36:02] of Fusion to actually make that happen.
[36:06] So let's take a look at that.
[36:15] Okay, and actually I'm just going to go ahead and drag these nodes
[36:18] off and we'll just do it from scratch so we can talk about it
[36:20] step by step. All right,
[36:22] so I'm actually going to resize this image down
[36:26] because in order to do the tracking,
[36:29] I actually don't need the full resolution image and this will actually
[36:31] process much quicker if I'm working with a lower resolution file.
[36:36] So I'm going to go ahead and select keep frame aspect ratio
[36:39] and then I'm going to drop it down to just 1K.
[36:42] So a nice small file to work with here.
[36:46] And then I'm gonna use the panomap tool
[36:49] which is one of the tools we talked about earlier and it's going
[36:52] to allow me to convert from immersive space to lat-long space.
[36:56] And we're converting the lat-long space because that's the space
[36:59] that the spherical stabilizer is expecting.
[37:03] Currently that tool is only compatible with VR180 mapping equirectangular
[37:08] or half equirectangular or lat-long which is the full equirectangular.
[37:13] So then let's go back to the beginning of our comp
[37:16] and we're going to add our spherical stabilizer.
[37:20] And you can find that tool under,
[37:23] let's see, insert tool, VR, and spherical stabilizer.
[37:31] All right, so we've got that. I'm going to go ahead
[37:34] and increase my stabilized strength up to one because I really
[37:36] want to lock this down.
[37:38] And then we're going to go ahead and track that forward for my current frame.
[37:44] And once it picks up speed, it should go pretty quick. There we go.
[37:48] And so this is tracking that and it's processing as quickly as it is
[37:52] because we are resizing the image down to 1K.
[37:56] So this is able to process out much quicker.
[38:01] So I'm going to go ahead and pause that because I've already done it.
[38:05] And in baking show fashion, we'll just
[38:09] reconnect these nodes back up.
[38:12] And then once basically we have our stabilization,
[38:15] We'll see our, let's do a quick before and after.
[38:18] And we'll do that with a little split here and I'll load my before
[38:25] and then this is my after. And so we can see that result,
[38:31] which is pretty convincingly stabilized.
[38:35] Let's go back to our first frame.
[38:41] So quite a bit more stable.
[38:44] And so now that we've done that,
[38:47] you can actually remove the resize, which I've done here on this top comp,
[38:52] so we can see what our final result looks like.
[39:02] There we go. And so it's quite a bit more stable than it was.
[39:05] I'd probably still trim out the first couple seconds to really get to lock in,
[39:09] but that's a way to stabilize within DaVinci Resolve using the Fusion toolset.
[39:18] All right, next thing probably worth talking about is titles.
[39:21] Let's say you wanted to do some custom titles.
[39:24] As you're maybe familiar with from some of the earlier sessions,
[39:29] let's see, we're going to go ahead and disable that.
[39:36] You can use Resolve's titles, the Fusion titles,
[39:39] and they will automatically map to the proper space in depth and in lens space.
[39:45] So if I drop on this title here,
[39:49] we'll see and we'll go ahead and reset this comp there we go
[39:54] and we'll enable this
[40:03] and if we zoom in nice and close there actually we'll just go
[40:07] and increase our size there we go
[40:11] The great thing about doing fusion titles directly
[40:14] on the edit page is that they map properly
[40:16] to lens space automatically based off of the underlying clip.
[40:20] So as I adjust this position,
[40:22] it's properly mapped to that lens space automatically.
[40:26] That works great for any of our prepackaged titles,
[40:29] but if you want to make your own title or even, let's say, a 3D title,
[40:35] that's what this last example is all about.
[40:37] and so if we go ahead
[40:39] and isolate that this is our mock-up here our mountain adventure graphic
[40:46] and what we've done that's slightly different than the other
[40:48] cg shot we talked about is that we're actually using the inbuilt
[40:52] fusion 3d system and we're using a spherical camera so if we look at that
[40:58] We have two spherical cameras here, a left and a right.
[41:01] And when it renders a left and right, we're actually getting a
[41:06] full left and right render, which we are then mapping into.
[41:12] Let's see. There we
[41:16] go. Oops. Pardon me. Which we're mapping with our panomap tool
[41:21] into the proper lens space.
[41:26] And actually our spherical camera,
[41:27] you can set it to full out long or VR 180.
[41:30] And what we have here is a VR 180 render
[41:35] happening for both perspectives. There we go.
[41:41] And so, yeah, that will do it for that portion.
[41:46] Let me just double check my notes here.
[41:51] Yeah, so that's the main stuff I wanted to go over today.
[41:55] Obviously, inside of Resolve,
[41:58] you have a lot of tools available to you on the Fusion page
[42:01] to do the visual effects you need to do.
[42:03] And then if you do need to turn over,
[42:05] utilizing that EXR workflow where the ILPD metadata is maintained,
[42:10] exporting from Resolve,
[42:13] going through your visual effects house and coming back to you
[42:15] will let you seamlessly integrate those visual effects
[42:20] into your final All right, that's it for me.
[42:23] Thank you for your time.

## Code

Not available on page
