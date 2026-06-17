---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/233/"
video_id: "meet-with-apple-233"
title: "Preserving presence for Apple Immersive Video: Learnings from post production"
year: 2025
fetched_at: "2026-06-17T14:41:06+00:00"
---

# Preserving presence for Apple Immersive Video: Learnings from post production

## Title

Preserving presence for Apple Immersive Video: Learnings from post production

## Description

Learn how to protect presence throughout post production for Apple Immersive Video. The session covers how to review dailies on Apple Vision Pro, use editorial transitions to reset depth, maintain accurate spatial cues in audio, ensure proper 3D behavior for VFX, reduce visual noise, and grade toward an idealized yet natural look. This session was originally presented as part of the Meet with Apple activity “Create immersive media experiences for visionOS - Day 2.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/233/1/aaf692df-d837-4b7a-a1ad-659c7009ebd1/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/233/1/aaf692df-d837-4b7a-a1ad-659c7009ebd1/downloads/meet-with-apple-233_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/233/1/aaf692df-d837-4b7a-a1ad-659c7009ebd1/downloads/meet-with-apple-233_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 1](https://developer.apple.com/videos/play/meet-with-apple/209)
- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:07] Hi, everyone. Thank you, France.
[00:10] I'm Tim Amick. I run post-production for the Immersive Media team,
[00:13] and I represent a team of highly technical,
[00:16] creative folks in post that contribute to all
[00:18] of the Apple Immersive videos that are on platform today.
[00:22] When I talk to people about immersive post-production, they often
[00:25] think the post-process must be an unrecognizable workflow that's suitable
[00:29] for engineers only. And the reality is the phases of post are quite similar
[00:33] to a traditional film or television project.
[00:36] The closest analog would probably be a giant screen 3D film,
[00:39] but with the introduction of the new Blackmagic workflow, it moves a lot
[00:43] of the technical considerations around 3D under the hood
[00:46] and lets you focus on creative.
[00:49] So while the stages of post may be familiar, there are definitely
[00:52] some major differences that we consider both creatively and technically.
[00:55] And most of them center around the sense of presence.
[00:59] So for us,
[01:01] really the importance part of presence
[01:03] in what Apple Immersive Video brings is that the viewer feels
[01:07] like they're really there.
[01:08] And so in post, it's our job to protect that.
[01:11] And so when we get the footage, there's 100 things we could do,
[01:16] creative and technical, that either strengthen
[01:18] or weaken that sense of presence.
[01:20] So when we protect that,
[01:22] we want to make sure that any time we're changing that sense of presence
[01:25] and diminishing it, it's for creative intent and it's being done on purpose.
[01:29] And really those efforts begin as soon as the footage hits post.
[01:33] So when you bring in your footage, you're reviewing Daily's Envision Pro,
[01:38] which is crucial to identify the best moments from the perspective
[01:41] of the viewer and to get ahead
[01:43] of anything from the capture that could interfere with your sense of presence.
[01:47] You can do those reviews now directly in Resolve. The Resolve live preview
[01:51] to Vision Pro can work with raw media, but we use a dailies workflow for speed
[01:55] and accessibility across systems
[01:57] and for lighter weight operations during offline editorial.
[02:01] So while the Blackmagic camera is certainly the best immersive
[02:04] camera I've ever worked with, just like any production,
[02:07] there's a lot of unintended outcomes that can lead to issues
[02:10] with what you captured.
[02:12] When the goal is for the viewer to feel like they're really
[02:14] there, fixing or avoiding these elements in post is critical
[02:17] to preserving presence.
[02:21] The good news is, though, that the Apple immersive video
[02:23] enabled cameras, like the Blackmagic camera,
[02:27] take care of some of the most common issues that you'd be typically
[02:30] hunting down and correcting if you worked in immersive before,
[02:33] like bad 3D sync, incorrect projections, and inaccurate world scale.
[02:37] Again, it really lets you focus on the creative first.
[02:41] It simplifies the media workflow as well, keeping camera-specific
[02:44] metadata attached to each shot
[02:45] and eliminating most of the needs for transcodes with different
[02:48] projections, which again, keeps you focused on creative considerations.
[02:52] For the people that have been working in Immersive Post for a long
[02:55] time, there's so many improvements moving in this direction.
[02:59] Now, when you're reviewing your shots, 180 degrees is a big
[03:03] canvas where many small issues can hide.
[03:06] And so we review both on the monitor and in Vision Pro,
[03:09] looking for production gear in the shot, air and crew members,
[03:13] really anything that can get in the way of that sense of presence.
[03:17] Also lens flares. Interestingly enough, lens flares,
[03:20] it's especially important and why I say Vision Pro review is so
[03:23] important. If they're in both eyes,
[03:25] it can actually feel comfortable and interesting and real.
[03:28] even though you may not have seen it if you're really there, it feels natural.
[03:32] For us, it's really important to see it on the screen, but also review it
[03:36] in Vision Pro. That's true for any issue that you see,
[03:40] it's got to be assessed in Vision Pro.
[03:43] Anything that would distract from the reality of the experience
[03:46] we're trying to craft and the feeling
[03:47] of really being there gets noted early on.
[03:51] So once we move into editorial and immersive,
[03:53] there are lots of special considerations.
[03:56] But one of the most unique ones that really shifts the way you
[03:59] think about things is that unlike film or television,
[04:02] the audience never sees the whole frame at once.
[04:04] They have the agency to look where they want. So
[04:07] because the experience is more like being present
[04:10] in the moment than watching something on a screen. So that means
[04:14] editorially every cut is really like transporting the viewer
[04:17] rather than just cutting to a new shot.
[04:20] People will want to know where they are and why they're there.
[04:24] When you're taking in these complex environments that we're taking into,
[04:27] character actions, adding narration on top,
[04:31] you can definitely overload your viewer with information
[04:33] and they will essentially decide what to ignore.
[04:36] If you're not careful with your timing and pacing of how you reveal information
[04:40] and take people into new shots, it might be a key story point that they miss.
[04:45] Really, you got to avoid that information overload and assess that
[04:48] for how the viewer is going to take it in when it's their first
[04:50] time being in these shots.
[04:53] So really, you're creating the illusion of freedom.
[04:56] The audience can look anywhere,
[04:58] but you're directing their attention and making them feel
[05:01] like they've discovered something on their own. But you're really
[05:04] guiding them where to look for maximum effect.
[05:08] That's creatively, but also we consider the viewer's comfort
[05:12] when we're directing their attention.
[05:16] Our editors are thinking about in z-space, when they're cutting,
[05:21] how far into the shot are you looking in each shot?
[05:25] You might be looking off in the jungle and then all
[05:27] of a sudden there's an orangutan right in your face.
[05:30] A hard cut between those two shots.
[05:32] can be disorienting at best, and at worst, you'll go cross-eyed.
[05:36] So lots of ways to contend with this issue, but ultimately,
[05:39] one of the simple ones we use is a dip to black.
[05:42] Commonly used in video, but usually means something specific,
[05:45] but in immersive, it can be more like a blink. where you close
[05:48] your eyes and you're opening them again. It resets people's depth cues.
[05:52] It also leads people back towards the center.
[05:54] If you had them looking off to the side
[05:56] and you need them looking in the center, it can be useful for that.
[05:58] So a lot of these techniques we've learned over the years are really
[06:02] to take film techniques that we know and
[06:05] realize that they apply differently in this format
[06:08] and really think through what the audience's experience is going to be
[06:10] when they feel present.
[06:12] So another huge aspect that you heard a bit from Alex Weiss earlier
[06:16] on our team that's building a convincing sense of presence is the approach
[06:20] to spatial audio. So in life,
[06:23] everything around us is making sounds all the time,
[06:26] whether it's important or not.
[06:27] And in reality, our brain does the job of emphasizing
[06:30] or raising the level of what's important to us and ignoring
[06:33] the things that are less important. But it's all making sounds. In immersive,
[06:37] that's our mixer's job.
[06:39] So our sound team works very hard to ensure that everything you expect to hear
[06:44] in a complex scene like this is audible.
[06:48] It has to be heard, even if it's not the focus.
[06:51] It sounds obvious, but you'd be shocked how different this feels when compared
[06:55] to film or television
[06:56] and how much you can get away with not making a sound in a film like those.
[07:00] And in immersive, it really improves your sense of presence in that moment
[07:04] when you get it right and everything you expect to hear, you hear.
[07:08] So in a scene like this, the elephant splashing around in a mud,
[07:12] ambisonic capture will get you most of the way there.
[07:15] But as Alex mentioned, it often needs augmenting with Foley
[07:17] and sound design. If any visual draws your eye,
[07:20] your audience will expect to hear it the way they expect to hear it,
[07:24] not necessarily the way it sounded. So just like if you were there,
[07:27] you want to assess what the audience's experience should be.
[07:31] Another big difference sound-wise is that B-roll, a cutaway,
[07:35] someone's talking about surfing
[07:36] and what it was like to be out there. In traditional,
[07:39] you wouldn't necessarily hear that B-roll
[07:41] because someone's talking over it. But now,
[07:44] it's a place you brought your viewer to.
[07:45] They're present in that scene. If they don't hear what's
[07:48] happening, even in that cutaway, they're going to feel that that feels odd.
[07:52] It almost feels like somebody covered your ears when you're in this shot
[07:56] and you can't hear what's happening.
[07:58] So the absence of that sound can be really distracting and take
[08:01] people out of it. Also, in a shot like this,
[08:04] the accuracy of where you track your objects to really matters. A mismatch
[08:08] of a speaker's voice to their mouth or the crashing waves
[08:11] and the movement of the character moving across the frame,
[08:14] if that mismatch happens, it can really throw people off.
[08:17] Even folks that aren't technical will just know something's
[08:20] not right. So it takes away from that sense of presence and reality.
[08:24] Visual effects is another area where special attention must be paid to build
[08:29] on our audience's sense of reality.
[08:31] Really, in immersive, anything's possible with time and budget.
[08:35] But you're either trying to remove things that were there,
[08:38] cleaning up issues from production, or adding things that weren't
[08:41] actually there, like title graphics or CG elements.
[08:44] In the latter case, it's really important
[08:47] to consider that even things that aren't real need to adhere to the sense
[08:51] of presence created by the immersive format.
[08:53] So what do I mean by that? So if you have a title graphic,
[08:57] it still exists in this 3D space.
[08:59] There's no such thing really as an overlay because everything occupies a place
[09:03] in the world. So when you shoot a shot like this,
[09:07] you actually have to place the titles in an open spot in the canyon.
[09:09] You can't overlay it in the middle of the rock
[09:12] because people will go cross-eyed
[09:13] or just feel that that doesn't look right. So you need to plan
[09:16] for it in production or find an open spot for it in post.
[09:20] Also, in something like a title graphic,
[09:23] tricks that are used in design that would work on a flat screen like 2D bevels
[09:28] or drop shadows or texture that would normally create fake
[09:31] depth will be really noticeable once you're in a real 3D space
[09:35] because you ultimately will see that it's a flat texture that's made
[09:38] to look like it has depth.
[09:40] And so you really need to design thinking for either creating the real depth
[09:44] of that object, which you can do, or avoiding a trick like that altogether
[09:48] and letting it be flat because people will see that it is flat.
[09:51] Additionally, the light of a scene really matters for this.
[09:54] You can decide, is the title going to take on the light of an environment
[09:57] and feel like it's really there?
[09:59] That's an option. Or you can ignore that
[10:01] and you can just make it feel like an overlay, which can work as well.
[10:04] But both need to be planned for in the visual effects process.
[10:08] Also, with full-scale 3D CG like our Prehistoric Planet Immersive series,
[10:14] the level of scrutiny for realism is higher than ever because
[10:16] the user feels like they're really there.
[10:19] So the light, the movement of the characters, and the environments
[10:21] around, the physics of objects,
[10:23] and your camera movements all need to feel real to maintain that sense
[10:27] of presence. So anything that would seem odd if you were
[10:31] really standing there will stand out
[10:32] to the viewer, even to folks that aren't technical.
[10:35] That viewer scrutiny will carry over into the finishing process.
[10:40] So online color and final finishing touches really make sure the last mile
[10:45] to a seamless sense of presence for your viewer isn't distracted
[10:48] by image noise, compression artifacts,
[10:50] or other technical imperfections we wouldn't expect
[10:52] to see if we were where the camera was.
[10:56] As I mentioned earlier, any production can have issues
[10:58] somewhere along the way, and the finishing process is our last
[11:01] chance to kind of address anything that's still distracting
[11:04] from that sense of presence. So even well-shot images
[11:08] in this format need a denoise pass.
[11:12] This is really important because the noise is, number one,
[11:14] different in each eye. So it causes issues with the viewer's sense of depth,
[11:19] but also really helps
[11:20] for compression quality down the line when you're optimizing
[11:23] for what the viewer is really going to see when it's released.
[11:26] Additionally, the compression artifacts that you can see here,
[11:31] that's a result of either not denoising enough
[11:35] or not paying special attention
[11:36] to other elements that can make the scene more complex to compress.
[11:40] You need to address those because those compression artifacts,
[11:43] you've never seen anything like that in real life.
[11:45] It's going to really stand out to you. Also, because they can be different
[11:48] in both eyes, that can cause discomfort and distraction. You really need
[11:51] to assess that effect in Vision Pro.
[11:55] When moving on to creative color, one
[11:58] of the principles that we use is that idealized reality is a really
[12:01] good starting point for us.
[12:03] Not just what it was like really being there, but actually
[12:06] what's the best version
[12:08] of what it could have been. And that's what you could bring
[12:10] to people in this format.
[12:12] So you start with a realistic image
[12:15] as it was on the day you shot it.
[12:17] And of course, you want to improve that experience for people. Now,
[12:21] you can still do stylized looks. There's lots you can do in the color
[12:24] room, just like you could in a traditional film.
[12:27] But really, there's a power to pushing things right to the limit
[12:31] of where they maintain that sense of authenticity.
[12:34] If the sunlight hitting the grass crosses that line from the warmest
[12:39] light you can remember into a color you've actually never
[12:42] really seen in real life, it can break the magical illusion
[12:45] that you're experiencing things just as they really happened,
[12:47] which is the power of this format.
[12:50] So as I said at the beginning,
[12:51] don't forget also that no audience will ever experience the color
[12:55] of your full scene at once.
[12:56] They'll see the color and composition of wherever they're looking,
[13:00] which is what makes that live preview and resolve
[13:02] so critical to getting the feeling just right for people.
[13:05] Anyone in a traditional color suite knows you've got to color
[13:07] match your monitor, but And you do use that monitor in our workflow,
[13:12] but it will never actually match,
[13:13] even when the colors match, it'll never match the feeling
[13:15] of being inside the image.
[13:17] And so because of that, you need to grade for that experience
[13:20] of being inside the image, inside the experience,
[13:23] and that's a whole part of our color process.
[13:26] So these are really just a few examples
[13:29] of the places our post team pays special attention to how
[13:32] to maintain that sense of presence.
[13:34] And that's one of the superpowers of Apple Immersive Video.
[13:37] But if I could leave you with just one takeaway
[13:40] after many years working in immersive, it sounds obvious,
[13:43] you've heard it before, but it's that important.
[13:45] It is to make sure everyone making decisions creatively
[13:49] and technically are doing it in Vision Pro.
[13:52] The tools are easier than ever, and it's the only way
[13:54] to assess that sense of presence. And any one element that distracts
[13:57] or feels fake that you might not catch on a monitor will distract
[14:00] from that illusion. If director Edward Berger can review in Vision Pro
[14:05] while in a submarine, your directors and producers and posts can do it too.
[14:09] So a little plug for later.
[14:11] We'll go into some more detail on some of the concepts I
[14:14] touched on here in our post-focus seminars later.
[14:17] But really, I wanted to say for myself, I'm so excited that
[14:20] with this new camera and pipeline and format available to more
[14:23] than just our internal team, I'm incredibly excited to see what you all do
[14:28] with the superpower of presence in your immersive projects.
[14:30] Thank you.

## Code

Not available on page
