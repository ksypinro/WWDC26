---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/223/"
video_id: "meet-with-apple-223"
title: "Meet Apple Spatial Audio Format and APAC"
year: 2025
fetched_at: "2026-06-17T14:41:14+00:00"
---

# Meet Apple Spatial Audio Format and APAC

## Title

Meet Apple Spatial Audio Format and APAC

## Description

Discover how Apple Spatial Audio Format (ASAF) brings together Higher Order Ambisonics and object-based audio to create spatial precision that complements Apple Immersive Video. This session also introduces APAC, a highly efficient codec designed to play back high-resolution ASAF mixes at low bitrates while maintaining immersive detail and clarity. This session was originally presented as part of the Meet with Apple activity “Create immersive media experiences for visionOS - Day 2.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/223/1/1142e962-66e6-45bf-9e14-cd1f3ef95148/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/223/1/1142e962-66e6-45bf-9e14-cd1f3ef95148/downloads/meet-with-apple-223_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/223/1/1142e962-66e6-45bf-9e14-cd1f3ef95148/downloads/meet-with-apple-223_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 1](https://developer.apple.com/videos/play/meet-with-apple/209)
- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:06] Good morning. I'm Deep and I'm the lead immersive audio architect at Apple.
[00:12] This year, our team publicly released new end
[00:15] to end immersive audio technology involving a new audio format,
[00:20] the Apple Spatial Audio Format or ASAF, and a new codec called APAC.
[00:26] Today, I'm excited to give you an overview of this new format
[00:30] and the new codec.
[00:32] I'll also dive into the
[00:36] workflow a little bit and tooling to create content in this new format.
[00:48] Let's explore the format a little bit.
[00:52] The format allows content with both HOA objects and metadata.
[00:56] HOA microarrays allow accurate capture of 3D audio,
[01:00] and objects allow creatives to mold the sound field
[01:03] with infinite spatial resolution.
[01:06] Furthermore, the format allows very rich combinations of these
[01:09] to provide the high spatial resolutions required to match human acuity.
[01:15] Most of the content of the Vision Pro, for example,
[01:18] is made up of fifth order Ambisonics along with many objects.
[01:22] That's unprecedented in industry in terms of spatial resolution.
[01:27] Finally, the format uses a metadata driven renderer that generates
[01:31] acoustic cues on the fly during playback.
[01:35] It adapts to object, listener, object,
[01:38] and listener changes in position and orientation,
[01:41] presenting an amazing level of acoustic detail to the listener.
[01:45] None of these are available in an existing spatial audio format.
[01:51] All of these are designed to meet the incredibly high bar
[01:54] for creating realistic, immersive audio on a device like the Vision Pro.
[01:59] Let's discuss why that is.
[02:01] As with any audiovisual content,
[02:03] there is a need to create an acoustic scene that matches the visuals.
[02:08] However, here any slight deviations and incongruencies are easily discernible.
[02:14] In essence, the requirement is to teleport the audience into that scene
[02:18] and feel naturally present in that new soundscape.
[02:22] This is not an easy task.
[02:25] This is very different from the audio system in a theater like
[02:28] this, for example. For example,
[02:31] a movie played on this screen would be at a significant distance to the viewer.
[02:36] Incongruences and precise audio positions
[02:39] and distance from the corresponding video are difficult to discern,
[02:44] and often at this distance the visual cues override incorrect positions
[02:48] of audio sources anyway.
[02:51] Also here, the viewer is never present in the scene.
[02:56] The viewer is always aware of their immediate surroundings.
[02:59] And finally, consider that in a theater like this,
[03:04] sounds are always going to be emanating from loudspeakers, which are,
[03:09] of course, outside of the listener.
[03:12] These sounds are therefore externalized by definition.
[03:16] All existing spatial audio formats were primarily designed to be played
[03:20] in this way. That is, over loudspeakers and externalization is guaranteed.
[03:27] But when listening over headphones,
[03:29] externalization is not guaranteed without significant
[03:33] accommodations in the sound design.
[03:35] Its accurate transport through a specially designed codec
[03:40] and adaptive rendering.
[03:42] The audio experience tends to be mostly internalized or inside of the head.
[03:47] The new format ASAF, on the other hand,
[03:49] has been designed primarily for headphone playback.
[03:53] We've added a level of detail and accuracy that produces the natural
[03:56] and convincingly externalized experience that you've all heard on AIV content
[04:02] on the Vision Pro by now.
[04:06] But before I go too much further,
[04:07] let's quickly formalize what I mean by immersive audio.
[04:14] I've used the terms natural and externalized,
[04:17] and these are the two principal dimensions that lead
[04:20] to an immersive audio experience.
[04:23] There's no doubt that the sense of immersion is most pervasive
[04:27] when the spatial experience is completely natural
[04:29] and convincingly externalized.
[04:34] But let's break that down some more.
[04:36] First, naturalness. What is it really?
[04:38] It's essentially matching the audio experience to our internal
[04:42] and often subconscious expectation of what the audio experience should be.
[04:47] There's almost an internal plausibility metric that dictates that sense
[04:52] of naturalness and externalization.
[04:56] This matching is achieved
[04:57] when key acoustic cues in the rendered audio are accurate and non-conflicting.
[05:02] Listing. This is fairly intuitive and backed up by all recent research.
[05:09] To summarize, in order to get compelling immersive experiences,
[05:13] acoustic cues need to be presented accurately.
[05:17] Let's take one very important cue for now early reflections
[05:22] in a common real world scenario,
[05:25] and consider the challenge of rendering it accurately.
[05:30] I'll start with a panel of sorts that's present in some form
[05:34] in all spatial audio content creation tools.
[05:38] This depicts a listener in a room as seen from above.
[05:43] I'll visually visualize this in 2D for now.
[05:47] The walls of the room are here outlined in white.
[05:50] There's some furniture like a couch and a table.
[05:54] The listener label L is standing in the center of the room,
[05:57] with a directional arrow indicating their orientation
[06:03] and an audio object label.
[06:04] Oh in blue is about to make a sound.
[06:07] The directional arrows indicate the orientation of the object.
[06:12] The direct sound from the object travels to the listener's
[06:14] left and right ears, and if the listener were to rotate their head,
[06:18] the angles of the direct sound change.
[06:21] Now, Apple is already provides the best in class adaptive rendering
[06:25] of this effect. By tracking the head rotations as well
[06:29] as modeling our individual head shapes.
[06:31] We've been doing that for a number of years, but the effect
[06:35] of direct sounds is just one factor.
[06:42] In reality, people don't just listen to the direct path.
[06:45] A listener hears the sound as a combination of both the direct path as well
[06:49] as the reflections from the surfaces in the local vicinity.
[06:53] And this is a lot more difficult to both represent accurately
[06:57] in the mix and to render it.
[07:00] Consider the effect from the closest wall.
[07:03] It's useful to think of the reflection from the wall as a virtual object,
[07:07] reflecting the sound from the original source to the listener's ears.
[07:11] However, notice what happens if the listener rotates their head.
[07:14] The position of the virtual object changes.
[07:20] And if that change is not accounted for,
[07:23] an incorrect acoustic cue would be presented to the listener,
[07:27] even though it might look subtle when considered in isolation.
[07:31] This will contribute to the overall inaccuracy that will
[07:34] at best reduce the immersion effect for the listener.
[07:38] That is, reduce naturalness and externalization,
[07:41] essentially reminding the listener that they're really not part of the scene.
[07:47] And remember, it's not just one virtual object that you have to account
[07:49] for, unless the virtual soundscape is in free space.
[07:53] Reflections have to be accounted for from many different
[07:57] reflective points.
[08:01] And what I showed exemplifies that these reflections change as a function
[08:05] of listener orientation.
[08:07] As such, they cannot be baked in as a constant into the content.
[08:11] Baking in these effects, however,
[08:14] is the norm in existing spatial audio formats.
[08:19] The reflections will also change if the object moves,
[08:22] or if both listener and object move.
[08:25] And remember, this example is just in two dimensions
[08:29] when the effect is really in three dimensions.
[08:32] And remember, reflections emanate not just from the walls and the furniture.
[08:36] They also come from the ceiling and the floor. If the mixer stored the effect
[08:41] in, say, 7.1 channel bed,
[08:44] the effect of the floor and ceilings are seriously underrepresented.
[08:51] It's not just the reflections, however,
[08:54] there are many other such acoustic cues
[08:56] that the listener is subconsciously expecting to match.
[08:58] For each object, there are distance cues.
[09:02] There's the radiation pattern and orientation of each sound source,
[09:06] all of which change when the position of the object or the listener,
[09:10] or both change with time.
[09:13] It would be almost impossible to precisely account for all of these manually,
[09:17] and for hundreds of objects when creating an immersive audio mix.
[09:22] And if you do manage to bake in specific effects during content creation,
[09:26] you're at best only accounting for one possible listener position
[09:30] or orientation. It's impossible for the acoustics to adapt.
[09:35] This leads to unnaturalness and reduced externalization of the audio,
[09:39] which breaks immersion for the audience.
[09:43] Since no existing format supported this level of accuracy and adaptation,
[09:49] while also not having the required high spatial resolution, we built ASAF.
[09:56] To summarize, the new format allows metadata driven,
[09:59] real time rendering of critical acoustic cues that adapt
[10:03] with the listener's position and Orientation.
[10:06] These acoustic cues are not baked in for object based audio.
[10:11] Unlike other formats where the effects are manually generated
[10:14] and baked in during content creation,
[10:17] the effects in ASAF are computationally generated during playback.
[10:22] And all of this is powered by a new spatial renderer built
[10:25] into all Apple platforms.
[10:27] This means that the renderer used during content creation, say on macOS,
[10:32] will maintain artistic integrity on the Vision Pro.
[10:36] These powers are a key part
[10:37] of why this format can help you tell such realistic stories for the audience,
[10:43] and when it's done correctly, the listener is immersed into the scene,
[10:47] disassociated from both the awareness of the device
[10:50] and their immediate surroundings.
[10:55] Apple has already been using this in production for all of them.
[10:58] Apple Immersive Video content.
[11:01] However, the format is only one part of the technology.
[11:05] Most of the content shown here actually delivers that fifth
[11:09] order Ambisonics simultaneously with 15 objects and metadata to the end device.
[11:15] That is an industry leading 51 number of LPCM signals.
[11:20] To transport this high resolution Spatial Audio,
[11:24] Apple developed a brand new spatial codec.
[11:28] It's called the Apple Positional Audio Codec, or APAC,
[11:32] and the primary motivation for the development of the codec was
[11:36] to deliver high resolution ASAF content.
[11:39] APAC is able to do this
[11:41] with very high efficiency that is keeping the bitrate low.
[11:45] This also isn't just for the visionOS.
[11:47] APAC is available on all Apple platforms except watchOS.
[11:54] That content dimension fifth order Ambisonics
[11:57] and 15 objects at 32 bits per sample, that's an 81 megabit per second payload.
[12:02] With APAC, we can encode this at one megabit per second with excellent quality.
[12:08] That's 80 to 1 compression ratio, or 20kbps per channel.
[12:13] This bitrate can actually go down.
[12:15] The total bitrate can go down to as low as 64kbps,
[12:19] while still providing head tracked spatial audio experiences.
[12:23] Consider the fact that audio bitrate for transparent stereo music is 256kbps.
[12:30] That's 128kbps per channel.
[12:35] So how can you take advantage of the new format and the new codec?
[12:40] Well, let's go over the end to end workflow.
[12:46] To start, let's go over the tools to actually create ASAF content.
[12:52] Currently there are two.
[12:54] There's the just released Apple AAX plugins for Pro Tools.
[12:58] This is called the ASAP Production Suite.
[13:01] You can download the suite from Apple's Developer portal for free.
[13:06] Go to.
[13:08] Download and search for Spatial Audio or scan this QR code if you like.
[13:21] And then there is Blackmagic's Fairlight in DaVinci Resolve studio.
[13:26] Both of these allow the creation of up to seventh order
[13:28] Ambisonics, in addition to hundreds of ASAP objects and metadata.
[13:34] Both of these tools provide a 3D panner that facilitates the positioning
[13:39] of audio objects in 3D space and at any distance.
[13:43] A video player that allows for the objects to be overlaid on video.
[13:48] The video player and the panner are synced.
[13:52] The ability to describe the type
[13:53] of acoustic environment that the objects are located in.
[13:58] The ability to provide a radiation pattern,
[14:00] as well as a look direction for each object.
[14:05] Give the object a width and a and height.
[14:08] Convert the object to HOA via room simulation if desired.
[14:13] Room simulation for HOA allows it
[14:16] to have accurate reverb that we talked about that is critical
[14:19] for externalization. HOA signals can be manipulated in various ways as well,
[14:26] tagging objects as music and effects, dialog or interactive elements,
[14:33] and finally saving the entirety to a Broadcast Wave File
[14:37] or optionally also to an APAC encoded MP4 file.
[14:43] Later today, the Blackmagic team will talk about Fairlight,
[14:46] the professional audio production software that supports ASAF
[14:50] and is completely integrated with Apple Immersive Video.
[14:53] The Apple team will also briefly discuss the Apple Pro Tools plugins
[14:57] for creating immersive audio.
[15:01] I'll go over. I'll go through the end to end content creation
[15:04] and distribution process for ASAF.
[15:07] Content is created by the creative mixer,
[15:09] bringing in all kinds of microphone recordings and stems into the tool.
[15:16] This produces a set of PCM signals representing a combination of objects.
[15:20] Ambisonics and channels,
[15:22] as well as a set of time varying metadata such as position direction.
[15:26] Room acoustics.
[15:28] The Creative Mixer is able to listen to that mix by rendering the PCM signals
[15:33] in the metadata, and once the creative mixer is done,
[15:36] of course there's a representation of the format, which are the PCM signals,
[15:41] the metadata, and also the renderer.
[15:44] But it's assumed that the renderer is present in the playback
[15:47] device. So it's really the audio format is really made up of the PCM
[15:50] and the metadata. This is saved on that Broadcast Wave File
[15:56] and then encoded using APAC
[15:59] and subsequently converted using HLS tools
[16:02] to a format that's suitable for streaming.
[16:07] On the playback device.
[16:08] that fragmented MP4 is decoded into the PCM
[16:13] and metadata ingested by the adaptive renderer,
[16:17] which also gets the position and orientation of the listener.
[16:22] This allows then the rendering of the immersive audio experience.
[16:27] To summarize, these tools provide the creative artist
[16:30] with the ability to create both live
[16:32] and post-produced ASAF content using objects.
[16:36] Ambisonics as well as channels and a combination of all of these,
[16:42] Ambisonics allows a tremendous capacity for live capturing
[16:45] of soundscapes using microphone arrays.
[16:48] Artists can also augment an object into Ambisonics.
[16:53] Discrete objects can be described using a comprehensive set of metadata.
[16:58] Multiple alternative audio experiences can be created
[17:02] and delivered in the same APAC bitstream,
[17:05] allowing the audience to select and personalize their experience
[17:09] and the rendering produces key acoustic cues accurately and adaptively
[17:14] and directly to headphones, without a need for intermediate
[17:16] virtualization to loudspeakers.
[17:20] And all of this, especially the ability to efficiently transport spatial audio
[17:25] with industry leading resolutions, is facilitated by the new codec APAC.
[17:33] All right. So that brings me to the end of my presentation. Remember,
[17:37] audio is at least 50% of the experience.
[17:40] I hope you're encouraged to dive in and get immersed.
[17:43] Well, that is dive into creating compelling soundscapes with ASAF and APAC.
[17:49] We're not quite done with audio just yet. Later today,
[17:52] Tim iMac will talk in more depth about post-production,
[17:56] and both the Blackmagic team and Apple team members will discuss ASAF tooling.
[18:01] And with that, I'll hand it back to Elliot.
[18:07] Thank you.

## Code

Not available on page
