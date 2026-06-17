---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/231/"
video_id: "meet-with-apple-231"
title: "Capturing live events for Apple Immersive Video: Learnings from \"Metallica\""
year: 2025
fetched_at: "2026-06-17T14:41:05+00:00"
---

# Capturing live events for Apple Immersive Video: Learnings from "Metallica"

## Title

Capturing live events for Apple Immersive Video: Learnings from "Metallica"

## Description

Learn how to approach large-scale live events for Apple Immersive Video. This session covers the importance of access, mapping stage layouts, placing cameras effectively, and analyzing previous performances to anticipate the show. Using the Apple Immersive title "Metallica" as an example, you'll also see how pre-vis in Apple Vision Pro and stabilized capture systems help capture dynamic performances while maintaining comfort. This session was originally presented as part of the Meet with Apple activity “Create immersive media experiences for visionOS - Day 2.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/231/1/f20e3df5-73dc-4ab8-a3b2-804f9a533067/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/231/1/f20e3df5-73dc-4ab8-a3b2-804f9a533067/downloads/meet-with-apple-231_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/231/1/f20e3df5-73dc-4ab8-a3b2-804f9a533067/downloads/meet-with-apple-231_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 1](https://developer.apple.com/videos/play/meet-with-apple/209)
- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:07] My name is Ivan Serrano.
[00:08] I'm the technical director for Apple's immersive media team. Today we're going
[00:12] to talk about all the lessons learned on capturing immersive live events
[00:16] for VOD or live to tape.
[00:19] Not to be confused with the live live, which I know everybody's excited about.
[00:25] We all love going to live events.
[00:27] There's something exciting about being in the crowd,
[00:30] whether it's watching Steph Curry dropping threes from half court
[00:34] at the All Star game or LeBron James at 40 years old,
[00:39] throwing down monster dunks.
[00:41] These moments stay with us.
[00:42] They're not just entertainment.
[00:45] They're shared experiences.
[00:48] Live sports are some of the most immersive experiences we share.
[00:52] The tension, the rhythm, the unpredictability.
[00:56] It's all unfolding in real time.
[00:58] And just as the playoffs are ramping up.
[01:00] We're so emotionally invested,
[01:03] whether we're in the stadium or watching from home. With VIP Yankees,
[01:07] we had a rare opportunity
[01:09] to shoot immersive by placing a camera inside the dugout not just
[01:13] to film the players, but to capture the pulse
[01:16] of the game from their perspective.
[01:19] Now, if sports gave us a taste of proximity,
[01:24] and what we're going to talk about today is Metallica,
[01:28] which handed us the full spectrum, proximity and immersion.
[01:33] We weren't just close to the action, we were inside it.
[01:37] We had access to the tuning room, backstage pyro cues,
[01:42] crew comms, and even fan POVs.
[01:46] It wasn't just about getting great angles,
[01:48] it was about capturing the heartbeat of the show.
[01:52] This project taught us how to film, not what just is happening,
[01:56] but what it feels like to be part of it.
[01:59] That's the essence of immersive capture.
[02:02] But what does success really mean in this format?
[02:06] Putting a camera closer than the front row.
[02:09] Being just in front of Lars and capturing presence and momentum.
[02:15] Or James walking to the stage just feet from the fans.
[02:20] Capture from within the barricade, shoulder to shoulder with security.
[02:25] Or on stage with Kirk jamming to Master of Puppets.
[02:29] You're not watching the band.
[02:31] You're with them. Every stomp, every solo.
[02:35] This is what it feels like to be on stage.
[02:39] But it all wasn't perfect in the beginning.
[02:43] This is where we started.
[02:45] I'm sure everybody knows what these are,
[02:47] and most have seen these types of cameras at every sporting event or concert.
[02:52] It's a long lens where you can be 100ft away and still get that nice close up.
[02:57] Sup. Using a 20 by or 100 by lens, or this one.
[03:02] Almost any time you walk into a theater,
[03:05] this is where they place you in the camera pit, out of the way again,
[03:09] hoping you have that super long lens.
[03:12] When we first started filming immersive events and after multiple shoots,
[03:16] most of the event management just simply put us next to those cameras.
[03:21] And of course, we learn that it just doesn't work.
[03:26] But really, what are the most important things we learn to deliver?
[03:30] An incredible immersive experience
[03:33] is the access. And that's where the real challenge begins.
[03:38] Getting cameras as close to the action as physically possible.
[03:42] And regardless of its sports or concert, prime locations are tough to get.
[03:48] You're negotiating with broadcast crews, navigating through security zones,
[03:53] and working around legacy workflows like Metallica's.
[03:57] So how do you break through it?
[04:00] And that's the groundwork.
[04:03] And it started with Apple's creative team traveling to meet the band face
[04:07] to face, sharing demos,
[04:10] concepts and ideas for how they could deliver a whole new
[04:14] experience to their fans.
[04:17] And after watching some of Apple's immersive videos,
[04:20] the immediately saw the potential
[04:24] this band has been innovating for decades.
[04:27] That shared drive to collapse the wall between artist and fan,
[04:31] becoming the foundation for this ambitious, immersive film.
[04:36] Their access shaped how we designed coverage.
[04:39] Every camera placed within with intent, every angle mapped to their movement.
[04:46] But before we talk camera placement, we had to discover the stage layout.
[04:52] This wasn't just a stage.
[04:54] It was a circular blueprint for immersion.
[04:58] The snake pit at the center.
[04:59] Fans wrapped around the band.
[05:01] Energy moving in every direction
[05:04] as we scouted through their concert in Minnesota.
[05:08] Their team walked us through their entire stage design,
[05:12] provided us drawings of the stage,
[05:14] and even walked us through where they placed cameras for their 2D capture.
[05:19] We weren't just looking for good angles,
[05:22] we were learning the architecture of the experience.
[05:25] With that level of access,
[05:27] we could place cameras in zones that are usually off limits,
[05:32] but to make those placements count, we had to understand how the band moves.
[05:37] The team watched over 30 performances from the tour
[05:40] to map the band's movement show after show.
[05:45] They even gave us ISO feeds of cameras like the Spidercam to understand
[05:49] to best position our aerial camera.
[05:52] This increased our chances of knowing exactly where the magic would happen.
[05:58] We then brought these models into Vision Pro,
[06:00] allowing us to preview every camera angle in immersive,
[06:04] where we could test everything from camera speed
[06:07] and positioning to feeling the physical effects of movement.
[06:15] And here is the camera plot.
[06:17] This layout shows 14 cameras positioned around the stage.
[06:22] Each one was chosen for a reason.
[06:24] Proximity to key band members, fan energy zones, and movement paths.
[06:31] We mapped the stage very strategically, anticipating solos, crowd surges,
[06:37] and moments of intimacy.
[06:39] Some cameras were fixed, one flying and others in remote dollies.
[06:47] And with all the access and Intel we got from this band,
[06:50] this is what it looks like sitting next to the director, Mark Ritchie.
[06:55] Even though the the 14 camera shoot was VOD,
[06:59] it was live directed in real time as the show unfolded.
[07:03] This was the largest multicam concert setup the team has ever done.
[07:09] And to bring this experience to life.
[07:12] Not only did we need access,
[07:14] we needed the right equipment that could move with the moment.
[07:19] Knowing the nature of rock and roll, all of our cameras were stabilized,
[07:24] including this new Steadicam by Tiffin using the volt three system.
[07:30] This is also the camera that followed James
[07:32] as he entered the stage right through the heart of 60,000 fans in Mexico City,
[07:38] giving the viewers the feeling of walking with him.
[07:42] And this rig right here that put us above and beyond the stage,
[07:47] the spidercam giving us unique perspectives like this.
[07:53] Sweeping aerials, dynamic transitions
[07:56] and angles that traditional rigs simply can't reach.
[08:00] This wasn't just coverage, it was choreography between gear and performance.
[08:06] Every tool was chosen to match the energy of the environment
[08:09] and the emotion of the moment.
[08:15] So to summarize, to deliver a truly immersive capture, it starts with access,
[08:21] because without it, you're just guessing.
[08:24] From there, map the stage, study the choreography, and if possible,
[08:29] build your previs in 3D to lock in your camera plan
[08:34] and finally match your gear to the environment.
[08:37] Because the right equipment lets you focus on the moment and not
[08:41] worry whether your footage will survive.
[08:43] Post.
[08:46] As a result, immersive mediums don't just tell a story, they let you live it.
[08:53] And that's louder than words.
[08:55] And for those who haven't seen the film yet, here's a sneak peek.
[09:15] Are you alive?
[09:19] Take my hand. Who walks in?
[09:23] Never, never land. Ha ha!
[09:33] Thank you everybody.
[09:36] And now to speak about unscripted storytelling and less controlled environments
[09:41] and more unpredictable productions.
[09:43] It is my pleasure to introduce to our creative director, Franz.

## Code

Not available on page
