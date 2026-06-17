---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/236/"
video_id: "meet-with-apple-236"
title: "Hands-on experience with Spatial Audio for Apple Immersive Video"
year: 2025
fetched_at: "2026-06-17T14:41:04+00:00"
---

# Hands-on experience with Spatial Audio for Apple Immersive Video

## Title

Hands-on experience with Spatial Audio for Apple Immersive Video

## Description

Join David Lebolt from Blackmagic Design to discover how to work with Apple Spatial Audio Format using Fairlight tools. Learn how to setup your session as well as mix, spatialize, and deliver audio correctly with APAC codecs. This session was originally presented as part of the Meet with Apple activity “Create immersive media experiences for visionOS - Day 2.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/236/3/b3b9141f-229e-4586-a364-c470f2f9d2bf/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/236/3/b3b9141f-229e-4586-a364-c470f2f9d2bf/downloads/meet-with-apple-236_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/236/3/b3b9141f-229e-4586-a364-c470f2f9d2bf/downloads/meet-with-apple-236_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 1](https://developer.apple.com/videos/play/meet-with-apple/209)
- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:07] Hello, everybody. Welcome back.
[00:10] Round three. Yeah. Hello, and welcome back to our Spatial Audio Workshop.
[00:17] I am Alex. I am still the audio lead of the Apple Immersive Video team.
[00:23] Before we launch into the Fairlight portion with Dave,
[00:27] I'd like to share a couple of lessons that I've learned
[00:28] in the last few years of working on audio for Apple Immersive Video.
[00:34] First, design for the entire visual frame.
[00:37] This sort of seems obvious when you hear it, but remember that in immersive,
[00:41] your viewers only see part of your frame at a time.
[00:45] They are free to explore the environment, shift their attention,
[00:49] and explore the entire world.
[00:53] So let's look at a brief scene here from another wildlife episode,
[00:56] as experienced when looking straight ahead in Apple Vision Pro.
[01:03] So we see there's a big rhino lumbering here onto a scale.
[01:06] That's actually a scale about to enjoy a little snack.
[01:13] If you listen to my talk this morning, you know that likely
[01:16] we would want good foley
[01:17] for this to really sell this. So probably some nice big footsteps on metal,
[01:21] a little bit of like of the lip smacking
[01:23] and the eating sort of that sort of stuff.
[01:30] Excuse me. Cool, so we basically sound designed our scene from this point
[01:35] of view, but let's see now what happens
[01:37] when instead we look a little bit to the right for this exact same section.
[01:46] All the way on the right of the frame,
[01:47] there's like an adorable baby rhino right behind the wooden fence
[01:52] that's suckling on some milk.
[01:55] In 2D, this would just be a tiny detail all the way on the right of the frame.
[02:01] In immersive, it's a whole separate mini story that the audience can focus
[02:05] on if they want to.
[02:09] So make sure you have sound design ready for all of these little pockets
[02:12] of interest your viewers may want to focus on.
[02:17] Because lack of spatial audio breaks immersion.
[02:20] There's nothing worse than you exploring the frame, looking around,
[02:24] and suddenly you see something that really interests you
[02:26] and you don't hear anything for it.
[02:31] Cool. So we focus on everything in the frame.
[02:33] But with spatial audio, we can actually do even better.
[02:37] Because remember, there's a whole sonic world, not just in front of you,
[02:40] but also behind you.
[02:43] But looking at this full frame right here,
[02:45] it's not immediately obvious where we'd visually place sounds here in order
[02:49] for them to play back behind us.
[02:53] So for spatial audio, we often work with a different representation of picture.
[02:57] We take our lens space video right here and convert,
[03:01] or sometimes we also call it, unwrap it to equirectangular.
[03:06] Now we have a nice square frame, but we're not done.
[03:10] We put that square into the middle of a two by one container with black
[03:14] on either side.
[03:16] And then you can superimpose a grid on this new frame.
[03:20] Each grid line now is another 90% section, sorry,
[03:24] 90 degree section of your world.
[03:27] Let's visualize this on one of our dummy heads.
[03:31] When you work in spatial audio, you're going to see these guys a lot.
[03:35] So when you go out from the center of the frame to the first set of grid lines,
[03:39] you basically get the front half of your sound field.
[03:43] And then going further, all the way to the edge of the frame,
[03:47] gives you back the other half of your sound field.
[03:54] So with this knowledge now,
[03:56] we can easily place objects not just in front of us or even just to the sides,
[04:01] but fully behind us by just placing them on either of these black sides.
[04:09] For ambisonics, you can also use a heat map to get a visual confirmation
[04:15] of where your sounds are coming from in the sound field.
[04:18] The warmer or redder an area is, the more sound is emanating from that area.
[04:25] Next, let's talk about headlocking.
[04:29] Most of your objects in Apple Spatial Audio will be what we call head-tracked,
[04:34] meaning they remain fixed in space relative to your environment.
[04:38] All right, here's our dummy head again.
[04:41] As you turn your head, the sound stays anchored to a specific location.
[04:45] This, of course, is how sound works in the real world, and it's what
[04:48] makes spatial audio work.
[04:51] However, occasionally you may want certain elements
[04:55] to not play back spatially around you, but instead just as regular stereo.
[05:01] We call those elements headlocked.
[05:04] One way to visualize this is that the sounds are basically glued to
[05:08] and sticking to your ears and sort of moving with you.
[05:11] But honestly, a much easier way
[05:13] to think about it is that it's just standard stereo,
[05:16] the standard that you've all known for forever.
[05:19] meaning the left signal is fed directly into the left ear,
[05:22] right signal into the right ear.
[05:24] There's no spatialization.
[05:25] The sound doesn't change when you move your head, very normal stereo.
[05:31] So when would you use this?
[05:33] Headlocked stereo is great whenever you want certain sounds
[05:36] to not play inside your scene, but on top of it or outside of it.
[05:41] For example, it's great for voiceover and narration.
[05:44] It's unlikely that you would want your voiceover
[05:48] to sound like a disembodied voice that's sort of floating
[05:51] right in front of the viewer and then just sort of hear like a ghost.
[05:56] Similar for score, a lot of times what can happen
[06:00] when you mix your score spatially, at first it sounds nice and full,
[06:05] but then your viewer turns the head and the music sort of just stays there
[06:08] and then stays there even a little bit more,
[06:11] which can sort of take you out
[06:12] of the experience unless you specifically want the music to emanate from, say,
[06:16] a radio in your scene or something like that.
[06:19] All right, I could go on for hours about this, but I won't.
[06:24] Instead, please welcome Dave LeBolt to show you how to do these concepts
[06:28] in Fairlight. Thank you.
[06:35] We're going to be working with the DaVinci Fairlight page
[06:38] and talking about ASAF audio.
[06:40] And one thing that's a good thing to think about up
[06:42] front is that Resolve is a series
[06:44] of pages that lets you go through the entire post-production
[06:47] process collaboratively.
[06:48] So it's worth considering that we've got here something.
[06:53] If I was just over on the edit page, for example,
[06:55] I could be working around in this edit timeline and playing something,
[07:00] and I could flap over the Fairlight page,
[07:02] and I've got all the audio sitting right there.
[07:05] I can be sweetening and doing all the things with the audio
[07:07] in the same app, the same thing with any of the other pages.
[07:10] So there's no exchange of data required in all those things.
[07:13] So that's a good thing.
[07:16] Let's go back to the top of what I'm going to do here.
[07:19] Let's talk about how audio is set up in the page.
[07:22] You've got all the standard tools that you'd expect to see in an NLE
[07:25] or DAW, and that is faders.
[07:28] Let me make this mixer bigger for you so you can see it more clearly.
[07:34] wider tracks, and here we can see our different tracks, faders,
[07:38] we can see panners, and that includes this panner over here that, you know,
[07:44] to give an example of what I mean, is a spatial panner.
[07:47] I can move this around.
[07:48] I can move the controls for that panner.
[07:50] Because these are automated, they're locked,
[07:52] so I'll choose another thing to show that.
[07:54] Let me go over here.
[07:58] So I can move my azimuth control to move left and right.
[08:01] I can move my elevation control
[08:02] to move up and down and so forth.
[08:04] All the things that you'd expect to be able to do to manipulate
[08:06] this in space. And we can also choose to look at this
[08:10] as a Cartesian view as well.
[08:13] So that's the panner.
[08:14] We also have built-in EQ and dynamics.
[08:16] Here's the equalizer.
[08:17] In this case, I'm knocking off some high-end and low-end out of the sound.
[08:21] And by the way, I will actually play sounds and not just talk at you,
[08:24] but I needed to take you through a little bit of what's here.
[08:27] This built-in dynamics processor also.
[08:30] Here is a compressor that we're applying to a VO and a gate
[08:37] and a limiter that are available.
[08:39] So there's also bus routing.
[08:42] and their AI-based effects.
[08:44] And I'm not going to take you through every single thing
[08:46] that's in the mixer, but that gives you an idea of what's
[08:49] sitting here with the mixer.
[08:51] So let's go over to how we can route the audio and monitor it.
[08:55] The first thing I wanted to take you through is that we're working
[08:58] with an ASAF master bus, and that master bus is where everything’s output,
[09:04] in this case to a 7.1.4 speaker system here.
[09:07] But normally when you're mixing with Resolve,
[09:10] you'll be mixing binaurally for Apple Vision Pro.
[09:13] And that's what we can be looking at here.
[09:16] What are we going to be listening to?
[09:17] Here’s our ASAF master bus.
[09:20] I also have some other buses available that I'm mixing to here.
[09:24] stereo and third-order ambisonics.
[09:26] We can switch dynamically between any of these mix formats.
[09:31] And over here is where I can choose, oh,
[09:33] I want to listen to it in binaural or stereo, or in this case,
[09:37] optimized for the speaker system.
[09:39] And because this is all working with ambisonics and ASAF,
[09:43] the sound is naturally positioned
[09:45] and optimized for the environment that it's in. If it's binaural,
[09:48] it's what's going to sound best in a spatial environment in your head, right,
[09:52] in your monitoring source.
[09:54] If it's this speaker system,
[09:56] it's going to be optimized for the points that the speakers reside at.
[10:00] Okay, that's the monitor system.
[10:03] Let's talk about busing.
[10:04] That's the routing of the audio between the different destinations.
[10:08] Bussing is, you know, for those of you who are video-oriented people,
[10:11] busing is where you send the audio signals into a common position
[10:15] and then send it on to another bus
[10:17] or an actual ASAF scene that might be particular
[10:21] to the video area that you're working on, and then to the final output.
[10:25] So we set up our buses in Fairlight by going to the Fairlight menu,
[10:30] and choosing the bus format over here.
[10:34] And I'll zoom in on this just a little bit so you can see it better.
[10:38] And now we can choose which type of format we want.
[10:42] Here are the different things for the ambisonics
[10:44] for the Apple immersive third order scenes.
[10:48] And you can set up your buses the way you want and then route to them.
[10:52] So that's a little bit about an overview of how all that works.
[10:56] Let me zoom back out here.
[10:58] So let's just play finally some audio.
[11:01] Over here, we're looking at this very small viewer.
[11:03] Obviously, if we were working in a normal post environment,
[11:08] we'd have a separate monitor for that.
[11:10] There's no reason we'd be limited to this and moving it around.
[11:13] And I'm going to look at this, instead of looking at this view in this way,
[11:17] I'm going to look at it as a lat-long image.
[11:19] Why am I doing that? Because I want to be able to sometimes accurately position
[11:24] and pan things using what I'm seeing in the viewer,
[11:28] and it can be difficult
[11:29] to work with fisheye to do that.
[11:31] So let's take a look at what's going on over here.
[11:43] We just have a simple sequence with a First Order ambisonics recording
[11:47] of this train passing by.
[11:51] Now, that local first-order ambisonic microphone is picking
[11:54] up a really nice soundscape.
[11:56] If you're listening to that binaurally, it sounds absolutely realistic.
[12:00] And obviously, if you used higher-order ambisonics microphones,
[12:03] you'd get an even better sense of presence from the sound and of space.
[12:07] And here is just a simple train alarm sound, you know, for the crossing.
[12:12] And we’re using some of what’s available in the Apple ASAF Mix environment
[12:16] to be able to position that in an outdoor environment space.
[12:20] And lastly, we have a reinforcing train sound effect that's at the bottom.
[12:26] So all these sounds combine together to create that soundscape.
[12:29] And that's because a lot of times when you're doing audio
[12:31] post, you may need to be augmenting the local sound that's there
[12:35] or replace it entirely.
[12:37] Sometimes you want things to sound hyper-real, hyped up.
[12:39] Sometimes you need more bottom end on something.
[12:41] Sometimes there are other sounds that are interfering
[12:44] with what you're working on.
[12:46] So that's an idea of a simple sound sequence.
[12:49] Let's move over to something that's more involved.
[12:52] Here... We're going to move
[12:54] to a spot where these hikers are moving along this trail.
[12:58] Let's make this image large again. I keep popping back here.
[13:02] And when they're moving along the trail, we have all this bubbling water.
[13:08] Let me turn off this VO
[13:09] and music bed that I have
[13:10] on here for illustrative purposes.
[13:13] Here we go.
[13:20] So in this bucolic scene, we have all these footsteps.
[13:24] They're going off into the distance.
[13:25] We have the water bubbling along beside us.
[13:27] We see some boulders here.
[13:29] We want to be able to make sure we've got the full presence of that stream.
[13:32] And as a viewer, that's off to our right a bit.
[13:35] But of course, it's coming into our left ears as well.
[13:38] Here it's to the left and it's going to come into our right ear.
[13:41] We have birds that are up in the canopy of the trees,
[13:44] and that's what we've played with here.
[13:46] So if we go to the source files here, here are the river sounds individually.
[13:51] There are first-order ambisonic sounds.
[13:55] And here's a more present, bolder kind of water.
[13:59] So when we have those sources, then we're dealing with something,
[14:05] when combined, that sounds like this.
[14:09] All right, let's go on to the birds.
[14:12] These birds are up in the forest canopy.
[14:14] This is just a stereo sound that I positioned.
[14:17] I'm going to get this out of the way for the moment
[14:18] because it's not critical.
[14:24] If we go over to these birds and we look at the panner.
[14:30] It's positioned upwards.
[14:31] That’s what we’re doing with ASAF and ambisonics.
[14:34] We're just taking the stereo sound
[14:36] and placing it into the ambisonic sound field,
[14:38] and it sounds a lot more realistic in that sense, upper canopy of sound.
[14:44] And that's combined with a first-order ambisonic sound that's playing here.
[14:49] That sounds pretty immersive.
[14:51] I'm hearing it here in this room.
[14:52] That sounds great. All right.
[14:54] Now we're going to combine those two together,
[14:56] and we get more of a sense of space with the birds higher up.
[15:00] Sorry, we got this guy plopping along here.
[15:03] I think I want to turn this option on over here.
[15:07] Stop and go to last position.
[15:09] This is the audio person's favorite thing to do,
[15:11] which video people never want to do.
[15:14] Okay.
[15:16] There we go.
[15:18] I feel like I could just hang out there all day.
[15:22] Now let's go on to the footsteps.
[15:24] Here with these footsteps,
[15:25] we wanted to get a sense of them diminishing in space
[15:28] and eventually also getting duller
[15:30] because they're moving off into space.
[15:32] And ASAF is helping with that, but we’re also using an EQ to take care
[15:35] of that task. So here’s our panner.
[15:40] And here I've used a different view, not the spatial view, but the 3D view.
[15:44] I'm going to move this guy around so we can see what it's looking at.
[15:49] And because these footsteps are down at the ground,
[15:51] I position them down over there.
[15:56] And something is going on because this guy's dead.
[15:59] It's not normal.
[16:03] There we go.
[16:08] So that's an example of the pan move that I'm making.
[16:10] And then I'm also fading them out over time. And I think I was doing
[16:13] some EQ automation here.
[16:16] Maybe that's not working.
[16:22] So it's fading down over time, so it sounds natural that way.
[16:24] And now when we combine it all together, this is what we have.
[16:33] Okay. The other thing that I have as part of this section is a music bed
[16:37] and a VO. And like Alex was talking about before about head tracking
[16:41] and whether you want to do things that are headlocked,
[16:43] this is a good example of that.
[16:45] Here we have a stereo score mix and a VO.
[16:49] So if we played these... This is what we get.
[16:53] Notice as I turn my head, the voice is not changing its position.
[16:58] It's headlocked to the center.
[17:01] How do we get that headlocking to happen in the Fairlight page?
[17:05] All right, let's grab this guy.
[17:07] I'm going to bring up this inspector.
[17:09] And here is the ASAF object control.
[17:12] I bust this voiceover to the main ASAF output.
[17:16] That makes it an object.
[17:17] And then I'm able to select the track
[17:20] and in the inspector say that I want it to be headlocked.
[17:22] It's that simple. And when I was saying, where am I going to position it?
[17:27] I'm positioning it slightly above and behind the head.
[17:29] It could be right at the head point.
[17:32] Over here, I've got this music bed, and it's got the same thing.
[17:36] The headlock is turned on, and here's my pan for the music.
[17:41] It's a little bit more spread out because it's stereo,
[17:44] but you can basically see what it's doing there.
[17:47] So that's what we're doing with headlocking.
[17:49] There's another thing I wanted to tell you about here, too,
[17:52] and it'd have to be set to binaural.
[17:55] that's when head tracking will work.
[17:56] So I'll turn this off before I play audio again, but if I go over to here,
[18:04] and now I say head tracking display, I can turn that on.
[18:07] And when I do, I get this little head image over here.
[18:10] And if I had, for example, AirPods Pros or AirPods on my head,
[18:17] I'd be able to turn my head
[18:18] and I'd get to see this image moving around. I even made a little
[18:20] video of that working.
[18:22] So let me just play that for you really quickly.
[18:24] Let me just turn this guy off so we're not dealing with it
[18:26] any longer. Put this guy away.
[18:28] And go away from binaural, lest I make a mistake.
[18:34] Hopefully I'm in the right place there.
[18:36] Let's see. If I pop out of my timeline here,
[18:38] I should be able to get to that little movie.
[18:40] And all I wanted to do is to show you the little head tracker moving around.
[18:44] Here we go.
[18:53] So I'm not sure if that's clear to you guys watching this,
[18:55] but what this has to do with is that if I'm using some AirPods on my head,
[19:01] I can see what it's going to be.
[19:02] I can hear what it's going to be like for somebody to be able
[19:04] to turn their head with Vision Pro
[19:06] and how the mix will change along with my headlocked objects
[19:09] and check my audio mix that way.
[19:11] That's a pretty powerful feature.
[19:14] All right. Let's move this pack.
[19:18] The next thing I wanted to show you is a helicopter shot.
[19:22] Wake up, please.
[19:26] Here we have this helicopter pass by, and it's kind of a strong soundscape.
[19:34] Sitting up at the top of the mountain waiting for that big old helicopter
[19:36] to come in. Let's play this a little bit.
[20:02] That is a fun little pass-by there.
[20:05] So what we've got going
[20:06] on is we have the main copter sound that is an immersive recording.
[20:13] It is first-order ambisonics.
[20:15] And by the way, a lot of these ambisonics recordings are placed
[20:18] on third-order ambisonic tracks.
[20:21] And the reason I've done that is because while it would be incredible
[20:24] if all this was captured with third-order ambisonic microphones,
[20:27] in this particular case it wasn't.
[20:29] So by placing this first-order sound on a third-order track,
[20:33] it actually sort of does sort of up-rezzing of it, in a sense,
[20:37] by having more precision about the placement of the sound.
[20:43] So that's what the main bed is of this copter,
[20:46] and you can hear it's got a lot of spacers.
[20:53] And then there's something that's missing to me,
[20:56] which is as the copter is really getting close to the pad,
[20:59] it just doesn't have a lot of oomph on the bottom end.
[21:01] And a lot of sound designers will augment these types of sounds in order
[21:05] to give them more presence, maybe even a hyper-real presence.
[21:08] So we put in this sound, which is actually synthesized.
[21:17] All right. That sounds nice when it's put together with the copter.
[21:20] The thing is, is that that copter is moving along.
[21:23] How are we going to get it to track?
[21:24] And of course, we could be sitting with that panner
[21:27] and playing around with it for a long time in order to get that to happen.
[21:32] But there's a feature in Resolve.
[21:34] DaVinci Resolve Fairlight, which is called IntelliTrack.
[21:38] And AI IntelliTrack, it's kind of a magic feature.
[21:41] So what we can do is I'll turn on these controls
[21:43] to show you what it's going to be doing.
[21:46] We'll turn on the tracker controls.
[21:48] I'm going to select the track, the sub-track.
[21:51] There's a tracker.
[21:53] And what this is doing, the same kind of stuff you do in VFX and color,
[21:57] where you want... I just want to pull up this panner.
[22:00] It's the same type of thing where you want to be able to see...
[22:04] some object tracked in order to create a matte or to change a color,
[22:11] whatever it is. In this case, it's to do panning.
[22:14] So I'll show you the result of what happens when I do this.
[22:17] You click on azimuth and elevation, you select the track,
[22:20] you set an in and out point, and then you run the tracker.
[22:23] But this is the result.
[22:35] If I plop this down and start with the view turned a little bit more this way,
[22:39] you'll see what it's doing.
[22:40] Moving over to the left,
[22:43] eventually the elevation's changing and it's moving down.
[22:46] Yeah, it's moving all the way down and parking.
[22:51] So if I had to do these moves,
[22:53] I'd be really approximating because I'd be doing them one at a time.
[22:57] I could manually grab this and place points, but because I was able to do this,
[23:02] I can automatically track it.
[23:04] That's the power of the AI IntelliTrack, and that's what makes up this sound.
[23:08] So if I now play all of the sounds together,
[23:12] this other one's just a supporting sound that's underneath it,
[23:16] Now this is what I have.
[23:28] The great thing about AI IntelliTrack is the tracker is AI-based,
[23:33] and if an object is occluded, if you had a car, for example,
[23:37] and it went behind a wall and came out the other side,
[23:41] it would actually track it.
[23:42] And this just saves so much time for audio people
[23:45] when they have to do these complex pan moves,
[23:48] whether it's immersive or anything.
[23:50] So that's the main thing I wanted to show you.
[23:53] Let me also bring you over to how do you output the final result,
[23:57] and how do you set up the project in the first place?
[23:59] In order to get Apple Immersive Audio to be working,
[24:02] you have to be using DaVinci Resolve Studio, the paid-for version of Resolve,
[24:06] and you bring up your preferences, and there in the Video and Audio I.O. panel,
[24:12] you are choosing your immersive choices at the bottom, and over here,
[24:19] That's where you enable Apple Spatial Audio.
[24:21] That's how you create that in the first place.
[24:24] You have to have that turned on.
[24:25] And when you want to deliver the final results of this timeline
[24:28] and output it for use in Vision Pro or as a master file,
[24:32] we go to the Deliver page, which you saw Matt showing before.
[24:36] And if we bring it over to... This area here,
[24:40] there's Vision Pro Review as the first choice, but we could create a bundle.
[24:44] That's our master file.
[24:46] When we do that, you get your choices around what you're doing with audio,
[24:49] and you can see here's our master file in 32-bit and so forth,
[24:53] or you create the actual, just the master audio file that's sent to Apple.
[24:58] So that's what I had to show you. I hope it was useful, and thanks very much.

## Code

Not available on page
