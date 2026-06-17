---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/219/"
video_id: "meet-with-apple-219"
title: "Design immersive and interactive experiences"
year: 2025
fetched_at: "2026-06-17T14:41:16+00:00"
---

# Design immersive and interactive experiences

## Title

Design immersive and interactive experiences

## Description

Discover design fundamentals and best practices for making immersive and interactive media apps, games, and experiences in visionOS. Find out how to use immersion and interaction within your experiences, build spatial interfaces that support your storytelling, and enrich your content with immersive soundscapes. This session was originally presented as part of the Meet with Apple activity “Create immersive media experiences for visionOS - Day 1.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/219/2/f7b7e9a1-d726-478c-9f7a-1540a0898b48/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/219/2/f7b7e9a1-d726-478c-9f7a-1540a0898b48/downloads/meet-with-apple-219_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/219/2/f7b7e9a1-d726-478c-9f7a-1540a0898b48/downloads/meet-with-apple-219_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 1](https://developer.apple.com/videos/play/meet-with-apple/209)
- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:06] And we're back to talk about one of my personal favorite topics,
[00:10] which is designing immersive and interactive experiences.
[00:14] The excitement about the story.
[00:15] It's a new medium, right?
[00:17] And that means you've got new opportunities to impact your audience. Now,
[00:21] speaking of new mediums and impacts,
[00:23] one of my favorite and kind
[00:25] of apocryphal stories comes from the early days of filmmaking.
[00:29] You might have heard of these folks, the Lumiere brothers,
[00:31] right? There were some of the first to experiment with making
[00:33] movies. And one of their first films was this one,
[00:36] arrival of a Train at La Ciotat.
[00:40] It's about 50s long.
[00:41] And so the story goes.
[00:43] When it premiered, audiences were
[00:45] so frightened by the train coming towards them that they ran
[00:48] out of the theater in droves.
[00:50] If you're in the media, you probably know this story,
[00:53] and you also probably know it's not quite accurate.
[00:57] Well, it's a fun idea that a piece
[00:59] so moved people that they fled their seats for fear of a runaway train.
[01:03] I actually like the real reports from those early viewers even more.
[01:07] Listen to this.
[01:09] The locomotive appears small at first, then immense,
[01:13] as if it were going to crush the audience.
[01:15] One has the impression of depth and relief,
[01:17] even though it is a single image that unfolds before our eyes.
[01:22] You'd think you were there.
[01:25] Now, this is a quote from Phyllis Reynolds,
[01:28] one of the first viewers of this piece, and it's clear he wasn't scared.
[01:32] Some wordplay about crushing the audience aside, he was captivated.
[01:36] And I think that's what we're all chasing as storytellers,
[01:39] that moment where the audience dives in.
[01:43] Now, earlier, Elliott spoke about how you can create immersive
[01:46] video that captivates your audience,
[01:48] but keeping them connected if your story goes beyond this frame.
[01:52] Well, that's what we're here to talk about today. So I'm going
[01:55] to share some best practices and some design fundamentals for
[01:58] when you're making media apps, games and experiences for visionOS.
[02:03] We'll start with talking about immersion, then explore how
[02:06] you can add interaction to your stories.
[02:08] And I'm excited to share that we'll have a special guest
[02:11] speaking about their studio
[02:12] and how they're using immersion and interaction, so stay
[02:14] tuned for that. Then we'll take a look at how
[02:17] to craft great spatial interfaces that enhance your content,
[02:20] rather than distracting from it, and find out how to make our environments
[02:24] and experiences come alive with sound.
[02:28] For all of these, I'm going to have some examples of some of the great
[02:30] apps already available and on this platform to help get you started.
[02:35] All right, let's dive in.
[02:38] So immersion, as I mentioned this morning,
[02:40] creators can make experiences
[02:41] for this platform that start at any level of immersion.
[02:45] And they can also change that immersion for their experiences
[02:47] throughout. And this means that immersion is not just a setting.
[02:52] Immersion is a tool.
[02:54] Now, we're no stranger to storytelling tools if we're filmmakers or artists
[02:59] or designers. If I'm shooting content on iPhone with an app like Keynote,
[03:02] for example, I can frame my subjects, zoom in for emphasis,
[03:06] and I can even change focus if I want to help tell a story.
[03:10] But these tools aren't designed for making apps,
[03:13] especially on a spatial platform, because when you're designing for visionOS,
[03:17] your content's frame is potentially your viewers entire field of view.
[03:21] They see the world in front of them by default, and also they get
[03:25] to control what they look at.
[03:27] That's fundamentally different because it would feel wrong
[03:29] to a viewer if a visionOS suddenly zoomed in on something, right?
[03:33] Or worse, change the viewer's pass through to emphasize something in your app.
[03:38] We take away our audience's agency if we did this and alienate them.
[03:43] And that's the opposite of what we want to do on a platform
[03:45] like this. Instead, we want to keep people in control of their experience
[03:48] because we want to bring them into the story.
[03:51] And for that, we can turn to new tools like immersion.
[03:55] How we choose to immerse people in our content is a core part
[03:58] of any visionOS experience, and we can change immersion at any time.
[04:03] Like I said, to help tell our stories.
[04:05] So I want to share three of the most common patterns I've seen for using
[04:09] and changing immersion.
[04:11] Let's start with a media app like Vimeo and visionOS. This opens
[04:15] in a large window, and it's pretty familiar
[04:17] and comfortable to most of us who've used computers for the last
[04:20] 20 or 30 odd years. And in this window,
[04:22] people can browse content like filmmaker Jake Olafsson's currents
[04:26] while staying connected to their surroundings.
[04:28] It's pretty standard stuff, but let's watch what happens once
[04:33] someone selects a piece of content. Immersion changes, the room goes dim,
[04:37] and our eyes immediately go to the video.
[04:40] This is a small change.
[04:41] All the app's really done is dim the pass through feed,
[04:44] but it immediately draws the audience's eye and helps them focus.
[04:48] Focus is a great reason to change immersion in an app.
[04:53] It brings attention to a specific piece of content.
[04:55] Or if you have content that's more immersive, like a 180
[04:58] video. You can even hide the outside world completely
[05:01] to bring people into your story.
[05:03] And this pattern can also apply really well to immersive and interactive work.
[05:08] Let's take a look at Tiago's immersive World War Two documentary, D-Day.
[05:12] During the experience,
[05:14] if you haven't tried it already, we follow a woman learning
[05:17] about her father's time as a camera soldier in World War Two.
[05:20] We'll check out a clip from the experience. The documentary starts
[05:24] with stereoscopic video played back in a window.
[05:27] But when the woman discovers a box of her father's World War Two
[05:29] artifacts, the audience gets to explore these too.
[05:34] The scene transitions into a fully immersive darkroom with the objects
[05:38] in front of the audience.
[05:40] And here people can examine the artifacts
[05:43] of the past without the present coming back in.
[05:46] And they get to learn more about the man behind them.
[05:49] And when this moment finishes,
[05:51] the app seamlessly returns the audience
[05:53] to the documentary footage and their surroundings.
[05:56] This is a great example of using immersion to help someone focus on a moment
[06:00] and further bring them into your story at the same time.
[06:04] Now, you might also want to change immersion to transport somebody.
[06:08] This can bring your world to the audience
[06:11] and really immerse them in your content.
[06:14] Rewild and interactive documentary from Foria does this really well.
[06:18] Like D-Day, rewild starts simple video playback above a model of Earth
[06:23] to help people learn about our changing ecology.
[06:26] But as the documentary progresses
[06:28] and the viewer dives into this underwater world.
[06:34] The world starts to come in to us.
[06:38] What I love about this example is how well it brings the world to the audience.
[06:43] And it's subtle. The audience never leaves their own room,
[06:47] and Fourier doesn't try and turn the entire room into an ocean, right?
[06:51] Instead, they bring in immersive content only for key elements in the story,
[06:56] providing those wow moments that really pull someone in.
[06:59] You can use any level of immersion to provide this sort of transportation,
[07:03] but I particularly love that Fauria chose
[07:05] to blend their content with the audience's surroundings.
[07:08] And that's because the message of this documentary, it's about
[07:10] our stewardship of the planet.
[07:12] So it makes sense that the audience is living in the audience's,
[07:15] or the content's living in the audience's room. It's making them part
[07:19] of the bigger picture.
[07:22] Now, experiences can also use higher levels
[07:24] of immersion to fully transport people where appropriate.
[07:27] For instance, an Apple Inc. explore POV uses 180 video
[07:30] and also Apple Immersive Video to bring people to entirely new places.
[07:35] And you've also got apps like Disney+,
[07:37] which use full immersion to put audiences in the worlds of their stories
[07:40] while they watch content like the Containment Room from fxx's Alien Earth.
[07:45] Focus and transportation there.
[07:48] The most common reasons for media apps to change. Immersion
[07:50] levels. But there's one more.
[07:53] It's the trickiest, but it can be incredibly effective
[07:56] when it's used appropriately. And that's narrative.
[08:01] Now immersing someone for narrative reasons.
[08:03] It's going to look very different depending on the experience
[08:06] and the app that you're making. But there are a few patterns
[08:09] I've seen in apps that do this well. Let's look at a few examples,
[08:12] starting with encounter dinosaurs.
[08:15] Here the audience comes face to face with prehistoric creatures.
[08:20] Once we press start, they encounter their first one, a small butterfly.
[08:25] This is a creature that doesn't feel terribly out of place
[08:27] in a real room. As it eases people into the interaction and the experience.
[08:33] And when the butterfly leaves,
[08:34] it creates a portal or a doorway for people to meet some
[08:38] of the other creatures of that period.
[08:41] And the audience, they're now ready for that next prehistoric encounter.
[08:46] The pacing here is really great and it helps bring people into the story.
[08:51] It starts in someone's surroundings to set the stage, then
[08:54] slowly builds up to bigger moments.
[08:57] And while you can change emotion more abruptly if you want
[09:00] to provide shock value,
[09:02] an app that starts with you meeting a giant carnivore is going
[09:05] to provide a very different and
[09:08] visceral opening experience.
[09:10] You might lose people right off the bat if you're Rajasaurus is not
[09:13] an idea of a warm welcome.
[09:16] So the more you can build trust with your audience early on in the experience
[09:20] and build up to big moments, the more you can do with immersion in your story.
[09:25] To show you what I mean, let's return to D-Day, the World War Two
[09:28] documentary I mentioned earlier.
[09:30] I love that this experience increases immersion
[09:34] for the audience whenever the protagonist immerses herself
[09:37] in her father's history.
[09:38] We already saw this at work earlier when exploring those artifacts,
[09:42] but it happens at other moments in the story, too. When she travels
[09:45] to Normandy, the film frame changes to an immersive 180 degree video.
[09:50] And when the audience sees her father's footage from Normandy
[09:53] for the first time, they're placed behind the lens.
[09:56] But it's this next moment that really gets me.
[09:59] The audience sees photographs from the battle site. The frame briefly blinks,
[10:05] and then the scene is suddenly real in 3D around them.
[10:11] Now, on paper, this is a huge jump in immersion, right?
[10:14] But because the documentary has been building to this,
[10:17] it earns that crucial moment.
[10:20] We have the context. The audience understands where we are,
[10:24] where where we're going to be, what's what's we're going, what we're doing,
[10:28] all of these things we understand.
[10:30] And it's a perfect example of what you can do with the power of immersion
[10:33] and narrative.
[10:36] Now, as you start to think about how you can use immersion in your experiences,
[10:39] whether it's to help audiences focus on content, transport them,
[10:44] or bring people into your narrative,
[10:46] there are a few best practices that you should keep in mind.
[10:50] No matter where you plan
[10:51] to go in your media experience, it's really helpful to start
[10:54] with the familiar. In media apps,
[10:56] people like to navigate content libraries and windows,
[10:59] and they also like to stay connected to their surroundings whenever possible.
[11:02] It's worth starting there, even if you plan to move to a more
[11:05] immersive viewing area later.
[11:08] In interactive experiences. This is even more important
[11:10] because this is still a newer medium for storytelling.
[11:13] Familiar UI helps ground people.
[11:16] Before you take them into the unknown, now with someone's entire field of view
[11:20] at your disposal, it is tempting to try and design the entire frame,
[11:24] but try and keep your experiences focused.
[11:27] Too many bells and whistles can distract people from the core
[11:30] of your content. The story.
[11:32] Here are a few examples of how to do that well. Media apps,
[11:36] when switching between browsing and playback,
[11:39] will hide the browser window when playback starts to help people focus.
[11:43] Experiences with more immersive content like rewild here.
[11:45] Place. Audience. Place all these things in front of the audience
[11:48] so they're not searching for the story and environments that sit alongside.
[11:52] Content like FX's Containment Room from Alien Earth have different animations,
[11:57] sounds, and lighting depending on whether you're browsing media or watching it.
[12:02] When you decide to change immersion,
[12:04] smooth transitions make all the difference in keeping people connected
[12:07] to your content.
[12:09] In a media experience,
[12:10] you might use a slow fade
[12:12] when you're dimming or tinting, pass through to match content,
[12:15] or combine movement and a portal opening.
[12:17] When you want to take someone into a fully immersive viewing
[12:19] environment, and you can get a little bit more experimental
[12:23] with interactive experiences like the butterfly
[12:25] and encounter dinosaurs flying back to open a portal.
[12:28] You can even add animations like this sample we made from a few years ago.
[12:32] Botanist. This little robot companion literally leaps from the tabletop
[12:37] into someone's surroundings to tend their virtual garden.
[12:40] Now, I do want to close this section with a few words of advice
[12:43] on bigger looking animations like this.
[12:45] If you're going to use them, make sure you ground your virtual
[12:48] content in reality in some way so it feels real.
[12:51] Let's watch this robot again as he lands on the real floor.
[12:54] See how he reacts from the landing.
[12:56] We see physics at work and he instantly feels more real to us.
[13:01] It's also helpful to keep the majority of the room or environment
[13:04] visible and unmoving during the animation for Motion comfort.
[13:08] To show you what I mean, let's isolate the animation in this scene.
[13:12] So here's our little robot, despite how big this looked in the previous
[13:15] clip. If we as we play it,
[13:17] you can actually see that it takes up a very small part of someone's field
[13:20] of view while they can move, and they can have big actions to follow the scene.
[13:25] The animation itself is small and compact,
[13:28] and everything else in the virtual scene remains stationary
[13:30] so people can stay comfortable and connected to their surroundings.
[13:35] You can do bigger immersion changes like we saw with D-Day.
[13:38] And this is where prototyping, testing and testing again becomes crucial.
[13:43] Let's look at an example from the spatial puzzle game Black Box.
[13:48] There are lots of moments where black box plays with immersion,
[13:50] but my favorite one asks players to physically lift their hands up
[13:55] and rip the existing world apart.
[13:58] If you haven't tried this game yet, I can confirm this works and it feels wild.
[14:03] But it works honestly because it's driven by a gesture.
[14:07] Even though this changes someone's entire field of view
[14:10] because they're driving the action, they feel in control.
[14:14] Let's imagine this same moment without that gesture. You're sitting
[14:17] in your surroundings.
[14:19] You're playing a game
[14:20] when suddenly a rip in space sucks you into a new environment without warning.
[14:26] This action is technically immersing you in content fully
[14:28] yet, but it actually breaks the feeling of immersion entirely.
[14:32] Just like we talked about at the beginning of this section.
[14:34] If you take away your audience's agency,
[14:37] they get yanked out of your story just
[14:39] when you're trying to draw them in. And as cool
[14:41] as something like this might sound in your head, you have
[14:45] to think about how you can take care of your audience.
[14:48] Immersion is a powerful tool for media experiences,
[14:52] but we have a responsibility as storytellers to consider the audience
[14:55] experience whenever we use it.
[14:57] And remember, this is still a new platform.
[15:00] Your app might be the first thing someone sees on visionOS
[15:04] and the first thing they try.
[15:05] So it's important to make sure that that experience is a great one.
[15:10] Of course, immersion is not the only tool at our disposal.
[15:15] Your visionOS experiences can add interaction
[15:17] and give audiences the chance to be part of the story
[15:21] in a way that they just can't with traditional media.
[15:24] And that's because even minor interactions on a spatial platform, they matter.
[15:29] Let's take Haleakala.
[15:31] I want you all to go ahead
[15:32] and look at this. This is an environment built into visionOS
[15:35] that people can view on its own, or pair with background content.
[15:39] Now it's a beautiful vista.
[15:42] It's really nice. Good to sound, good to just like, listen to it.
[15:46] But I got a question for folks in the room. Would you call this interactive?
[15:51] No I would. Now, it's not a big interaction.
[15:55] It's passive for sure.
[15:56] And it's more of what I'd call a lean back experience. There's not a lot to do,
[16:00] but because a spatial platform like visionOS can target the audience's
[16:04] field of view, it's always interactive for them in some way.
[16:08] The viewer has agency to look around, listen to the world,
[16:11] and enter or exit the experience.
[16:14] These are all verbs that the audience is doing. We're interacting here.
[16:18] Now, this kind of interaction, it's not going to change
[16:19] the world of the story, right?
[16:20] If I stare at this rock,
[16:22] it's not going to suddenly sprout eyes and run away from me.
[16:25] But this world still might affect me.
[16:27] It might make me calmer or transport me.
[16:30] and even passive interaction like this can be a compelling experience
[16:34] for people, especially if you already have great content like
[16:37] this virtual environment.
[16:39] That said, there's so much more you can do with visionOS. We already
[16:43] saw how D-Day offers limited
[16:44] but meaningful pieces of interaction taking place at key moments in the story.
[16:49] And while these interactions only temporarily affect the world
[16:51] in the story, they definitely impact the audience.
[16:55] There are lots of different Vision experience visionOS
[16:58] experiences that take advantage
[16:59] of limited interaction like meditation experiences, guided stories like D-Day.
[17:03] You'll even find limited interaction in another one of our system environments,
[17:06] Jupiter, which offers controls to change the time of day.
[17:10] Essentially, almost any experience where the audience can be momentarily part
[17:14] of your world would fall into this category. Now,
[17:17] there is a special type of limited interaction that I personally love,
[17:20] and that's hidden interactions.
[17:23] These tend to not be crucial to an audience or an experience,
[17:27] but they add so much delight.
[17:29] Now to show you what I mean, let's return to the mountains and Haleakala.
[17:34] Now, I lied a little bit.
[17:35] I told you this was a passive experience. And it is.
[17:39] But if you're willing to explore and say, shout to the mountaintop.
[17:43] Echo,
[17:45] echo.
[17:48] Cool, right? The environment can use sound from my mic
[17:52] and play it back with a custom reverb,
[17:54] making it feel like my voice is really echoing back from those distant cliffs.
[17:59] This is such a tiny little thing,
[18:01] but it's the kind of interaction that visionOS does so well.
[18:05] It feels natural, and it makes such a big difference to how present I feel
[18:09] in this environment. And I really encourage all of you with visionOS
[18:12] and Vision Pro yourself to go try this.
[18:14] It's very fun. There are a couple of environments where you'll
[18:16] get different reverbs depending on how large, how loud you yell,
[18:20] and when you're trying
[18:22] to make spatial experiences feel like you can live in them.
[18:25] Interactions make all the difference.
[18:27] Like this. Especially if you're doing experiences that offer more active,
[18:32] in-depth moments of interaction of all the apps you can build
[18:36] and the stories you can tell. These kinds are the most game
[18:40] like stories like encounter dinosaurs.
[18:42] Invite the audience to talk and interact at multiple points,
[18:46] and these interactions often affect the world, the story, the characters,
[18:50] as well as how the audience experiences it.
[18:53] I mean, for those of you who haven't played this, how the audience
[18:56] interacts in an encounter dinosaurs literally changes the ending of the story.
[19:00] And while this is really cool,
[19:02] you also have to take a step back and say not every experience
[19:05] for visionOS needs to be this active right?
[19:09] In their interaction. They may not even need limited interaction. So
[19:12] when you're thinking about your stories, the first question
[19:14] you should always ask yourself is when and why you should add interactions.
[19:20] When I meet with people about their visionOS projects and we talk design,
[19:24] sign. I have a few questions about their interactions I'd
[19:26] like to ask to help dig into this. First,
[19:29] is this interactive moment meaningful
[19:31] or is it more of a distraction to your audience?
[19:34] Is it helping make them part of the experience?
[19:38] Does interacting reveal a hidden element of the story?
[19:41] Something I wouldn't be able to learn just from looking
[19:43] around, watching a video, or reading a page.
[19:47] And lastly, does this moment progress your story or does it distract from it?
[19:53] I want to look back one more time
[19:54] at that artifacts from D-Day because I want I think it has some really,
[19:58] really great answers to all of these questions.
[20:02] First, is this moment meaningful?
[20:04] 3D objects on their own aren't incredibly meaningful,
[20:07] but here it's all about context.
[20:11] In that moment, the narrator has just described the feeling
[20:14] of opening these boxes,
[20:16] and when the audience transitions from that video to interaction,
[20:19] they take the narrator's place.
[20:22] They're now physically handling the objects she's just described,
[20:25] and they become more connected to the content as a result.
[20:29] When they get to examine these objects, they can turn them
[20:31] around or read an inscription,
[20:34] and that gives them information they wouldn't otherwise get
[20:36] from the video. And this adds to the story by giving the audience space
[20:41] to process the emotional weight of what it feels like
[20:44] to go through a parent's belongings and perhaps see them in a new light.
[20:49] All in all, it's a really impactful moment of interaction.
[20:53] Now, while D-Day has great answers for all of these,
[20:56] your interactive moments don't have to check off every box
[20:58] here. But if you're thinking about something
[21:00] and you can't answer a single one of these questions,
[21:03] it might be a good gut check to go back to the drawing board.
[21:08] Now, if you are planning for more interaction in your experience,
[21:10] how can you do it really well on this platform?
[21:14] The first thing you need to do is identify the actions that you want
[21:18] to help your audience do in your story.
[21:21] These will help you define the inputs and interactions you'll
[21:23] need to design. For example, if you're making a media experience,
[21:27] you'll likely want your audience to select or watch content,
[21:31] and these verbs tie really well to indirect actions like looking and tapping.
[21:36] If you're building an experience where people should examine
[21:38] objects up close, you might want to use direct manipulation.
[21:42] Should people be able to speak in your experience, like the Haleakala
[21:45] environment, or use their bodies in some way?
[21:48] In that case, you may want to use voice or take custom head
[21:51] and hand movements into consideration.
[21:54] And if you're building a game where your audience needs to do a lot
[21:56] of things in quick succession like run, jump, bounce, fall,
[22:01] you might want to design custom gestures for that, or even
[22:03] think about building in controller support because you're asking
[22:07] more from your audience when they interact.
[22:09] It's important to make these moments comfortable for people.
[22:13] Most people are going to use Vision Pro while seated, and they expect content
[22:17] to be positioned at the right height in front of them, centered
[22:19] in their field of view. You also have
[22:22] to think about the proximity of this content.
[22:25] If you place content beyond your viewers reach,
[22:27] their initial instinct will be to interact indirectly by looking
[22:31] and tapping their fingers with their arms at their side or in their lap.
[22:34] This is great, and it's a super comfortable way to interact
[22:37] for most window based experiences.
[22:39] But if you're building a moment where you want people to physically interact,
[22:42] you should consider placing that content within arm's reach
[22:45] so they can pick it up without strain.
[22:46] And they're not trying to, like, reach over to grab your thing.
[22:49] This is also really important if you're doing repetitive
[22:51] actions, right. If you're asking someone to press a button over and over again,
[22:55] you don't want to push this button all the way out in front of them 50 times,
[22:59] because I can guarantee you, after about the fifth time, you're like, nope.
[23:03] Goodbye. Let's try something else.
[23:06] So you can see some direct manipulation right here.
[23:10] And sometimes experiences like this, they aren't so
[23:12] straightforward. Maybe you need somebody to stand
[23:15] so that they can comfortably interact or you're switching
[23:17] between immersive lean back moments or interactive lean forward moments.
[23:22] This is where inviting interaction with cues
[23:24] for your audience is incredibly important.
[23:27] They need to know when something's interactive and when it's not.
[23:30] And if they're not sure what to do, this can break their connection
[23:33] to your story. You can do this in a few ways,
[23:37] like with clear signposting at the beginning of your experience
[23:40] here, encounter dinosaurs tells people that they can interact
[23:42] naturally with any creature, so they're not constantly looking for UI.
[23:47] And you can also bring up hints during interactive moments
[23:49] like D-Day does here.
[23:51] But you can also do this in-world,
[23:53] directing the audience's attention with patterns like sound, light, and motion.
[23:57] One great example I want to show is from the interactive
[24:00] experience Auto's Planet.
[24:01] When the audience needs to interact, the experience cues
[24:04] those moments with subtle glows,
[24:06] similar to system hover effects
[24:08] to indicate that the audience should look or tap on items to help
[24:11] its tiny protagonist.
[24:13] And when the interaction is complete, the glow will disappear.
[24:17] Lastly, if you offer the audience interactions in your experience,
[24:20] it's important to remember that you're giving your audience agency,
[24:23] and that means you kind of have to respect the choices they make.
[24:27] Taking counter dinosaurs.
[24:29] If you tell the audience that they can interact naturally,
[24:33] I'm really sorry to say that some people are going to try and fight a dinosaur.
[24:38] I mean, I wouldn't, but as designers, we have to step outside our own desires,
[24:43] our own desires, and our own intentions and expect the unexpected.
[24:48] Because if someone tries to smack Raja over here and he doesn't react,
[24:54] that immediately breaks immersion for that person
[24:56] and their belief that their choices matter in your story.
[24:59] So instead, you can find creative ways to incorporate their choices.
[25:03] For instance, the first time that the audience does something
[25:06] that Raja doesn't like encounter dinosaurs.
[25:08] He shakes his head like a horse.
[25:10] And if the viewer decides to keep tormenting him.
[25:13] Well, sometimes you have to design characters
[25:16] who have firm personal boundaries.
[25:19] One last thing on audience agency.
[25:22] No choice. Still a choice if the audience decides to lean back
[25:27] and not interact. Your experience should acknowledge that.
[25:31] Let's go back to encounter dinosaurs one last time and I'll
[25:34] show you what they did.
[25:36] This is a high interaction experience, right? Creatures want to meet you.
[25:40] But what happens if people aren't so thrilled to meet them?
[25:44] If the audience stays wary and doesn't interact with the butterfly
[25:48] or the small first dinosaur,
[25:50] the app actually recognizes this lack of interaction, and the story falls back
[25:54] to a more traditional cinematic experience.
[25:57] The app still delivers an end to end story,
[25:59] just one that doesn't involve the audience.
[26:02] Now, you don't have to make it a 0% interaction or 100% interaction thing.
[26:07] You can always split the difference. Kung Fu Panda School
[26:10] of Qi does this really, really well in the experience.
[26:13] Po the Panda helps the audience learn a series of tai chi moves
[26:17] for inner peace, of course.
[26:20] And when people follow along and the experience senses their hand motions,
[26:24] Po will make encouraging facial expressions.
[26:27] His eyes light up. He smiles.
[26:29] He nods. He's really excited.
[26:33] But if they do the wrong thing, or if they stand back and do nothing at all,
[26:38] he starts to become more and more exasperated.
[26:42] And if people repeatedly dismiss or skip the move,
[26:44] then the experience offers on screen UI with hints to emphasize how
[26:48] to get people back to the story.
[26:51] And this progression is great.
[26:53] People can choose not to interact,
[26:54] but they also get space to see how that impacts the story.
[26:58] And it doesn't stop them from being able to interact in the future.
[27:01] The experience doesn't just shut down because you stop interacting.
[27:05] Now, I could probably spend the rest of this hour and maybe
[27:08] even the day talking about interaction design for this platform,
[27:11] but instead I'm going
[27:12] to take a break for a second, because I actually want to invite
[27:15] a very special guest speaker up on stage
[27:17] to share their experience designing stories for visionOS now.
[27:22] Spoiler you have seen some
[27:23] of this person's work on stage already. He's the co-founder
[27:26] of the immersive studio Targo,
[27:28] and most recently produced one of my personal favorite pieces
[27:30] for visionOS D-Day The Camera Soldier.
[27:33] So I'm very excited. And please,
[27:34] all of you, give a warm welcome to Victor on the stage.
[27:44] Hello everyone. First of all, thank you serenity.
[27:48] Thank you Elliot, and thank you everyone at Apple for holding this event.
[27:52] It's truly incredible to see the entire community,
[27:55] the immersive community here,
[27:57] and I'm thrilled to be presenting. So my name is Victor
[28:00] and I'm the co-founder of Targo.
[28:03] Today I'm here to talk about crafting interactive
[28:06] and immersive stories for Vision Pro. But before,
[28:09] I'd like to start with a quick word of introduction on what we do at Tago.
[28:13] At Tago, we believe in the power
[28:15] of immersive technologies to connect with the real world.
[28:18] From the very beginning, we fell in love with the sensation of presence.
[28:23] We love the feeling of being there, of meeting real people,
[28:26] of exploring real places, of being inside real stories.
[28:31] Tago. With an immersive documentary studio, we create original,
[28:34] immersive experiences for mainstream audiences.
[28:38] I co-founded this company eight years ago with the immersive director
[28:42] of our films.
[28:44] Our team handles everything in-house from concept to post-production,
[28:48] and we're constantly pushing the boundaries of immersive
[28:50] storytelling, both narratively and technically.
[28:54] Over the last eight years, we have published dozens of documentaries,
[28:58] a series on women chefs in gastronomy, true crime investigations,
[29:02] historical experiences that take you back in time.
[29:05] And we leverage all technologies.
[29:07] Immersive video 3D video, 3D modeling, 3D real time environments.
[29:12] We always start with the story.
[29:14] And then we choose the right technology. But today I'm here
[29:18] to share learnings about an experience that we created and designed
[29:20] specifically for Vision Pro called D-Day The Camera Soldier.
[29:24] It is a 20 minute documentary that we produced in collaboration
[29:27] with Time Studios. We released it last May
[29:30] and is now available on the App Store.
[29:34] The documentary tells the story of Jennifer Taylor. She is the daughter
[29:37] of the World War II soldier Richard Taylor.
[29:39] For most of her life,
[29:41] she knew very little about whether her father had done in the war.
[29:44] She knew that he'd been a soldier. She knew that he'd been a photographer,
[29:47] but he never spoke about what he'd seen.
[29:50] Until one day she received a message from a historian,
[29:53] and he shares photos and films that her father took on D-Day
[29:58] when she discovered the footage.
[29:59] Everything completely changes for her.
[30:02] For the first time, she understands what he went through. He was
[30:06] in the very first waves.
[30:07] He filmed everything, but he never spoke about it.
[30:11] His footage turns out to be the only existing film of the D-Day landings, and
[30:15] for Jennifer, it became the great way to connect with her father.
[30:19] And this documentary follows her on this journey to reconnect with him.
[30:24] Over the past years, we've really been shaping our own
[30:26] philosophy for immersive storytelling, and today I want to share three
[30:30] of its core ideas applied to Vision Pro,
[30:32] starting with the most important one for us being intentional about immersion.
[30:37] For every project, we always ask ourselves this very simple
[30:40] question that you've heard before why does this story need
[30:43] to be immersive? What can we achieve here that we couldn't possibly achieve
[30:47] with any other medium?
[30:50] With this documentary,
[30:51] we use the immersion to transform time into a place that you can explore.
[30:55] More than showing you the past, you can literally move through it.
[31:00] In the documentary, the audience will find themselves
[31:02] in the exact same location 80 years apart,
[31:05] and it creates a sense of wonder that I've only ever experienced in immersive.
[31:10] The second concept was the idea that immersion should mirror the story.
[31:14] The whole documentary is built around this idea. The more Jennifer dives
[31:18] into her father's story, the more she's immersed in it,
[31:20] the more the viewer is immersed alongside her.
[31:23] So let's see what it means. The documentary begins
[31:26] with the 16 by nine 3D video.
[31:28] At this stage of the story, Jennifer doesn't have the full
[31:31] picture yet, so visually she is literally boxed in
[31:35] to capture this moment in 3D and in 8-K,
[31:37] we built our own custom Blackmagic 3D camera system.
[31:40] It creates this beautiful magic window effect,
[31:43] and it gives the feeling that the audience is looking right into her world.
[31:48] The turning point in the documentary is
[31:50] when she learns about her father's role on D-Day. That's
[31:53] when the experience becomes fully immersive.
[31:56] She returns back to Normandy to immerse herself into his memories.
[31:59] The frame expands and the audience is immersed alongside her.
[32:03] They are now part of the story with this beautiful, crisp, immersive video.
[32:09] For us, immersive video is the most powerful way
[32:11] to capture the authenticity of a moment.
[32:13] It's the closest you'll ever get to meeting a person in real
[32:16] life, especially with a new black magic assassin.
[32:18] Immersive camera. But crafting meaning through a One 80 lens is a real art.
[32:24] Finding the right, framing the geometry, the perspective, the distance.
[32:29] It's all very subtle.
[32:31] For us, the craft of immersive video is about mastering that feeling
[32:34] of belonging to a moment.
[32:38] The final step of immersion in the documentary is about
[32:40] bringing the audience back in time.
[32:43] At one point, she returns exactly
[32:45] to the spot where her father landed on Omaha Beach.
[32:47] She closes her eyes to remember the D-Day, and the audience
[32:50] will be transported back to 1944, on the day of the landings.
[32:54] They see the photos and suddenly they're inside the frame.
[32:58] They're in the exact moment the photo was taken with incredibly
[33:01] immersive sound design.
[33:03] You really have to picture an immersive and interactive 3D bullet time
[33:07] of iconic moments. And this actually builds on top
[33:11] of our immersive video capture,
[33:12] because the scenes here are fully built in 3D from the ground up.
[33:17] The audience can literally move inside of them.
[33:20] This this is a crop that we've developed at TOG over the years
[33:23] that truly brings the past back to life for us.
[33:26] It is the ultimate immersion.
[33:29] And this is how by being intentional with immersion,
[33:32] we can truly serve the story.
[33:34] But immersion in the documentary or in any immersive experience
[33:37] doesn't come only from expanding your field of view. It also
[33:40] comes from bringing people closer to the story physically by
[33:43] letting them interact with it.
[33:46] For these experiments,
[33:47] there are two rules that guided our interactive design.
[33:50] First of all, it's the belief that someone's action is more
[33:54] important than someone's attention is more important than their actions.
[33:58] Interactions should only enhance your experience. They should never
[34:01] take anything away from it. Even if you don't interact,
[34:05] you won't miss a crucial element of the story.
[34:07] There is no sense of winning.
[34:09] There is no sense of losing when interactions are simple.
[34:13] They also let your story be the focus. Interactions
[34:16] in the experience make you connect with Jennifer. They're your little
[34:19] touchpoint in the story.
[34:21] And this is why in the documentary, we give you the sensation
[34:24] of being alongside her here.
[34:26] As serenity showed, you can see she's looking at her father's
[34:28] letters and a few seconds later you're going to be in front
[34:31] of the exact same thing in 3D.
[34:34] It's your turn to grab them, to hold them, to look at them.
[34:37] You look at what she's doing, and naturally you want to do the same.
[34:41] You truly feel like you're her guest.
[34:44] Later, she opens a box of historical objects to look at them.
[34:48] When it's your turn to hold them, you can literally touch history.
[34:52] And during all these interactions,
[34:54] the narration always continue as sets after
[34:56] and ends after a set duration of time.
[35:00] It ensures that the story keeps on moving forward, but
[35:03] interactions don't always require the viewer's input.
[35:07] In the documentary, we wanted to convey the idea that we all
[35:10] live in a world that's been shaped by D-Day, that the legacy of the event
[35:13] still lives around all of us.
[35:15] We wanted to create a very personal experience with the events. So we decided
[35:19] to use a viewer's room as our canvas.
[35:23] We use Vision Pro to scan automatically the surroundings of the users,
[35:26] which gives us a 3D map of the room on which we could apply our effects.
[35:31] At the start of the experiment, the viewer's surroundings
[35:33] slowly become covered with photos and films of the dead ending,
[35:36] bringing that legacy to life all around you.
[35:40] For us, it's a great example of how you can create a very personal experience
[35:43] for each viewer without their inputs.
[35:47] So now let's take a step back and recall how we use the field
[35:50] of view to increase immersion with interactivity.
[35:53] We can now engage viewers even more
[35:56] and you can see why. Featuring such a wide diversity of media, video,
[36:00] 3D models, interactions all with such,
[36:02] this high fidelity was absolutely essential.
[36:05] This truly is the core reason
[36:07] of why we built this experience for Vision Pro, because it
[36:09] allowed us to unleash our creativity across all technologies
[36:13] without any trade off.
[36:16] To bring together so many technologies into one single experience.
[36:20] We also created our custom system behind the scenes.
[36:23] We created the experience in the game engine UDC using Unity Poly Spatial
[36:27] to build for visionOS,
[36:29] we customized the timeline to create a next generation editing
[36:32] tool for interactive experiences.
[36:35] This is truly what enabled us
[36:36] to bring this life to life, this concept of growing immersion.
[36:41] So now that we've seen how we can create highly differentiated
[36:43] experiences with interactions,
[36:45] I want to talk about how we can bridge the gap with what
[36:47] people already know and watch at a high level.
[36:51] It doesn't matter how complex your technology is,
[36:54] it should always feel natural to viewers.
[36:57] And this is why, for this documentary, we decided to lean
[36:59] heavily into the film and TV language. It creates a sense of familiarity.
[37:05] The app design was inspired by the TV experience in visionOS.
[37:08] The main screen that you see when you open the app looks like a streaming
[37:11] service, and we give you information that you would find in One.
[37:14] The duration of description.
[37:16] We use words that people are familiar with. Watch play starts.
[37:19] People have to know what they're signing up for.
[37:23] The UI is also inspired from streaming services.
[37:25] It shows a timeline, a countdown that lets you know where you are in the film.
[37:29] It allows people to skip, to go to chapters, to play,
[37:32] pause all the things you will do when you're watching a film.
[37:35] And in case people wanted to show it to their friends, we also
[37:38] included a quick tutorial at the beginning to bring users up to speed on how
[37:42] to pinch and recenter their view.
[37:45] Finally, this logic is also baked into the content itself.
[37:49] In this presentation, I've shown you a lot of frame content.
[37:53] It follows the exact same logic.
[37:55] It's about creating an environment that users are familiar with.
[37:59] It's how we guide people gently toward immersive.
[38:02] It also creates moments of contrast that means the immersion truly shines
[38:08] for us. This is how we make immersive content more accessible
[38:11] and more mainstream.
[38:13] Before I wrap up, I want to share one final note with you. Since the release,
[38:17] we've been truly blessed by the reception of the experience.
[38:20] The film has gotten thousands of downloads on the App Store.
[38:23] It's been finalist at the Emmy Awards.
[38:24] It was selected at the Venice Film Festival.
[38:26] It only has five star ratings on the visionOS App Store.
[38:29] But this. This would have never been possible without the support
[38:32] of this immersive community.
[38:34] When we started the project,
[38:36] the immersive community truly is our most precious asset and I really mean it.
[38:41] In June 2024, we launched a prototype on private beta on Testflight.
[38:46] We had hundreds of Vision Pro users signing up and sharing
[38:49] their feedback with us.
[38:50] We learned a lot in the process.
[38:53] So today I want to thank everyone who contributed for your time, your ideas,
[38:57] your conversations with us because it truly changed the game. And finally,
[39:02] I want to say a special thanks to the incredible team at Tago.
[39:05] Because you're brilliant, you're talented. It's just a pleasure
[39:07] and I'm so proud of what we are building together. And I want
[39:10] to thank everyone here for your time today and online and serenity back to you.
[39:21] Amen.
[39:23] I get a little touch listening to Victor talk about this.
[39:25] This community is really special.
[39:28] I love seeing the support that everybody's been giving to each
[39:30] other over the last year or so that this platform has been active,
[39:34] especially the immersive media creators.
[39:36] And I really, really love seeing the work that some of you have already put out
[39:40] and what's what else has come out so far.
[39:43] And I'm looking forward to hearing what else you folks have a cooking
[39:47] up now immersion and interaction on this platform.
[39:50] They get a lot of glory, and rightfully so.
[39:53] It's really, really cool what you can do, but great interfaces
[39:56] and laying out your content well in 3D space.
[39:59] This can also make all the difference between your audience diving
[40:03] into the details of your story, or being yanked right out to the surface.
[40:07] So we're going to talk a little bit about those two areas now interfaces.
[40:12] They are the backbone of your apps and experiences on this platform.
[40:16] They're used for navigation and hierarchy
[40:18] and to easily read about or find content.
[40:20] And on a spatial platform like visionOS,
[40:22] your interfaces will move off screens and live in the audience's world.
[40:27] They might be used in a small space, like a train car
[40:30] or a wide open living room.
[40:33] And whether you've designed interfaces for years or you're learning
[40:35] design to support your immersive media content, there are some unique
[40:39] considerations for this platform.
[40:41] I'm going to highlight two areas today that I think are particularly
[40:45] relevant for media apps and experiences.
[40:48] Best best practices for spatial placement of your content,
[40:52] as well as how to make your interfaces easy to use.
[40:56] Let's start with placement now, because visionOS is a spatial platform,
[41:00] you can take advantage of depth
[41:02] and people surroundings in laying out your content.
[41:06] If your experience starts in a window or a volume,
[41:09] it's placed automatically in front of the viewer on launch,
[41:12] centered in their field of view. This applies even if they're laying back
[41:16] at an angle, like on a couch,
[41:18] and this way your audience can immediately start enjoying
[41:21] content no matter where they are.
[41:23] When you're placing virtual objects, however,
[41:25] by default they're placed a little bit differently. They're relative
[41:28] to a coordinate space on the floor in front of the viewer.
[41:32] Now, this does mean that
[41:34] because content is placed relative to the floor in front
[41:36] of the viewer, if they're angled in some way or standing,
[41:40] they might not quite get the scene that you originally planned.
[41:44] So there are a few different ways to solve for this in your apps. One way is
[41:49] to start in a window,
[41:50] then have your audience place content themselves. I want
[41:53] to check out How Paradise,
[41:54] an educational experience that you saw a little bit earlier,
[41:57] does this now lets people explore a fantastic vintage car collection.
[42:03] It begins the experience in a browsing window,
[42:05] which appears right in front of the viewer, and when they select a car,
[42:08] you've got this small 3D model appears that appears
[42:10] and it's attached to the window.
[42:12] So when people move the window, the car comes with.
[42:14] But that's not where this experience ends.
[42:17] The viewer can tap and drag on the model
[42:19] to physically place it wherever they'd like.
[42:22] And if they want to make that a little bit bigger, they can pinch
[42:24] or they can double tap and it becomes life size in their room.
[42:29] This is a great example of a progressive and scaffolded flow for your audience.
[42:33] They still get an awesome experience, even if they just want
[42:36] to browse from a window. And if they have some free space,
[42:39] they can pinch and size the 3D model to where they'd like it.
[42:42] But if they want that full vintage garage experience,
[42:46] they can opt in. This is helpful if you're starting in a window,
[42:50] but you might be asking like,
[42:51] what if your environment has 3D content from the start?
[42:55] What if you have an environment?
[42:57] Well, there are a few things you can keep in mind as a designer
[42:59] to ensure that your content gets laid out well for your audience.
[43:03] Vision Pro and visionOS.
[43:05] They let you request the current head position of your viewer.
[43:09] So instead of just placing content in front of them at your origin,
[43:12] you can also observe their head to make sure they get the right picture.
[43:17] This is also really useful in experiences where you're building
[43:19] a fully immersive environment, and you're not quite sure if
[43:21] someone's sitting or standing.
[43:24] Now, one last tip in this vein.
[43:26] Did you know that there's a way for people wearing Vision Pro
[43:29] to quickly recenter every piece of content in their space in front of them? No.
[43:34] Some half. Yeah, I can see people making hardware button.
[43:36] It's the Digital Crown. So if you press and hold on the Digital Crown,
[43:40] all of the content will snap in front of the viewer. And remember,
[43:42] the audience always has agency in visionOS experiences, this is really crucial.
[43:47] And that means that yes,
[43:48] they're going to have content or control over where
[43:50] content is placed relative to them.
[43:52] So at any time your viewer can press
[43:55] and hold it on Vision Pro to recenter all content, windows volumes,
[43:59] and even 3D elements in front of them.
[44:01] So if they start sitting or they later decide to lay back,
[44:05] they can press and hold the crown and they move their content
[44:08] without ever having to physically pick it up and reposition it.
[44:11] Now this works for Windows and volumes, right?
[44:14] They automatically reappear in front of the viewer, while 3D
[44:17] content will recenter relative to the floor. Environments will not recenter,
[44:21] right? You're not going to recenter, and all of a sudden the floor
[44:23] shifts up to to meet you.
[44:25] That would feel a little bit disorienting to people.
[44:28] But if you want your 3D content to be positioned in other ways,
[44:32] you can observe this button press in your experience
[44:35] to let your experience know that a recenter is happening.
[44:39] I want to show you our Mount Hood environment, which does
[44:41] this. So if I'm watching media in Mount Hood
[44:43] and I decide to go from a sitting position to laying down
[44:47] when I press the recenter,
[44:48] as I said, this environment's not going to change.
[44:51] Environment will stay at that position,
[44:53] but the screen itself will recenter to match my relative eyeline.
[44:58] This is a small thing,
[45:00] but these sorts of actions make all the difference to your audience
[45:03] as they experience your content.
[45:06] Now, there are a few specific considerations if you're designing
[45:09] for the viewer's real world surroundings.
[45:11] When we're talking about placement. The first is considering
[45:15] someone's physical free space.
[45:17] For example, if you're designing a portal based experience
[45:20] and you're like, oh, I want to put this up against a wall,
[45:23] that docking might look great in a large living room,
[45:26] but what happens if someone has a bunch of paintings on the wall,
[45:28] or they want to use it in a much smaller space?
[45:31] I want to show you how encounter Dinosaurs approaches this because
[45:34] I think it's really smart in the background.
[45:36] As it launches, it makes a scan of the room,
[45:39] both to understand the space available to it and
[45:41] to find an appropriate surface to place that portal.
[45:44] But if there's not enough space to just stick the Cretaceous period on the back
[45:48] of a wall, the experience automatically adapts in tight spaces,
[45:53] the portal turns into more of this wraparound style experience
[45:56] and an even smaller areas like, say,
[45:58] you want to watch encounter dinosaurs on a train.
[46:01] The portal will shrink and float in front of the viewer like that.
[46:05] Maybe you want to make content that feels like part of your audience's
[46:08] room, not just using a wall.
[46:10] Well, visionOS has a ton of tools to help here.
[46:13] It can recognize floors and walls,
[46:14] but it can also recognize angled planes and certain objects like tables.
[46:19] Victor just showed us how D-Day and the documentary is mapping the walls
[46:22] and the furniture and to to really bring people into that narrative.
[46:26] But you can also use these sorts of tools to make content feel real in a scene,
[46:31] like building a tabletop story that snaps to an actual surface,
[46:35] or an experience where items have physics in your world and bounce
[46:38] off furniture and even get occluded.
[46:41] Finally, you'll want to consider whether you need movement
[46:44] in your experience and place content accordingly.
[46:48] For example, here the game blackbox has a puzzle that requires the viewer
[46:51] to stand up and spin.
[46:54] Now it needs to hint them in the right direction, so it
[46:56] actually provides a visual cue where when the puzzle launches,
[47:00] it's placed high above the viewer's head position if they're sitting.
[47:03] This encourages them to stand to see over the content,
[47:06] and if they shift at all, they might inadvertently begin the puzzle
[47:09] and realize what they have to do.
[47:12] These are just a couple of different ways that you can start
[47:14] to think about placement in your experiences.
[47:17] And once you're happy with that, it's important to understand
[47:20] how people are going to interact with it to get to the story.
[47:23] That's where your experience is. Interface comes in
[47:26] and the good news is in visionOS you get
[47:28] so much for free if you design with our system components,
[47:31] windows and volume styles, materials, buttons and presentations,
[47:36] perfectly sized elements, hover effects,
[47:39] and even support for platform accessibility features.
[47:41] There's a lot here. And for some of you in the room
[47:45] who are newer to visionOS development or even development in general,
[47:48] if you're a filmmaker or a creative technologist who wants
[47:51] to start building apps, this is a great place to get you
[47:53] started without you having to think about designing everything from scratch.
[47:57] For example, if you're building a media player,
[48:00] you get the player controller UI for free as well as controls not only
[48:04] in mixed immersion, but also in more immersive playback.
[48:07] You also automatically get access
[48:09] to system environment playback for media experiences
[48:12] and the option to invest in your own custom environment.
[48:15] And there are lots of resources on the developer website
[48:18] for building beautiful browsing experiences.
[48:21] So if you're new at this,
[48:23] you don't have to reinvent the wheel or the button when you're making an app.
[48:27] And yes, this is true even if you're a creative technologist who uses unity.
[48:32] Our user interface framework actually interoperates
[48:34] with unity poly spatial experiences,
[48:36] and it's a great starting point to check out if unity is your preferred system
[48:40] of choice.
[48:42] But if you're going beyond the window and designing more
[48:44] immersive moments, you'll still need navigation.
[48:47] And fun fact you can use system UI components here too.
[48:50] You don't have to reinvent buttons just because you're going
[48:53] fully immersive. Whether you're making primarily an app with 3D content,
[48:58] if it's in a volume or an immersive environment,
[49:01] you can always think about creating custom window sizes
[49:04] for your content or attach something like an ornament if you
[49:06] want to create great utility controls.
[49:09] This would be useful if you needed a panel close to the viewer
[49:12] or separate from the content.
[49:13] And I'll give you an experience of something,
[49:16] or an example of something we already have on the platform that's doing that.
[49:18] And that's the Jupyter environment.
[49:20] This offers a control panel to adjust the time of day
[49:23] and watch the planet's rotation.
[49:25] And the audience can reposition it using the window bar
[49:31] if they want it out of the way, and they can even press done
[49:33] when they're finished with it to continue enjoying
[49:35] the environment without closing it.
[49:39] Now, your 3D content can also support our system presentations.
[49:43] And those are things like menus, tooltips, popovers, alerts, and confirmations.
[49:49] These can be useful in a narrative experience like this little
[49:52] asteroids speech bubble right here.
[49:54] But it's also a great way to offer controls tied
[49:56] to a specific piece of content.
[49:59] And of course, you can design custom experiences where needed.
[50:03] But it's important to make any custom components you're building
[50:06] feel familiar. D-Day is a great example
[50:08] of an experience that needed a custom solution, as Victor was saying,
[50:11] for their for their story.
[50:13] But what Targo did is they designed their media player to feel very similar
[50:17] to the system player, like tapping to click or show UI,
[50:23] as well as building in chapter support or easy play pause controls.
[50:27] All of these things can help even custom components feel
[50:30] familiar to your audience.
[50:33] Lastly, in fully immersive experiences that also have interactive content,
[50:37] you might want to keep the viewer largely focused on the content,
[50:40] but still offer them a way to easily enter or exit.
[50:43] Now, if your experience is highly interactive,
[50:46] you may already be using the tap gesture for something.
[50:49] So a tap to show and hide controls might conflict
[50:51] with something you're already doing. Instead,
[50:55] you can consider reserving the bottom
[50:56] of someone's field of view for persistent UI,
[50:59] like the way that the photos app does when showing a panorama.
[51:01] You've got that exit view button at the very bottom, and you can also consider,
[51:05] again, building components on 3D content.
[51:09] If I can leave you with one piece of advice on usability
[51:11] for interfaces whenever possible, keep it simple.
[51:16] Simplicity will help power your storytelling
[51:19] and help people focus on your story, not trying to navigate it.
[51:24] Now, we've covered a lot about the look and feel of your content and visionOS.
[51:29] But there's one more feature you can incorporate to elevate
[51:32] your audience's experiences.
[51:33] Sound.
[51:36] Now, if you're a filmmaker, you know the power of visuals
[51:38] paired with a great soundscape.
[51:40] Whether you're setting the scene of the world, giving life to characters,
[51:45] or even building tension without sound, you lose a part of the story.
[51:50] And that's true for experiences in visionOS, too,
[51:53] where other Apple platforms are often used, muted sound is
[51:57] on by default in visionOS.
[51:59] And that means it can be just as important as the visuals
[52:02] in helping people explore sound is also spatial on this platform.
[52:07] That means that someone wearing Vision Pro hears audio from
[52:09] an app or experience just the same way that you hear my voice.
[52:13] Audio reflects off of surfaces, objects, and materials.
[52:17] It feels real to someone wearing Vision Pro and externalized.
[52:20] And you can make some pretty cool experiences as a result of that.
[52:24] Today, I want to share three examples of experiences
[52:29] on the platform that are doing sound really, really well.
[52:32] We'll look at them and we'll listen to them too.
[52:35] First, we're going to explore how to build a peaceful soundscape
[52:39] for an immersive environment like Mount Hood.
[52:43] Then we'll discover how apps like Disney+ are building
[52:45] environments that sound real, although
[52:50] maybe a little bit too real.
[52:55] It's a little too real too.
[52:57] We also are going to consider.
[52:59] How sound can help define characters in an interactive experience,
[53:02] like encounter dinosaurs.
[53:05] So let's go away from the scary creatures
[53:07] for a second and start our journey in the forests of Mount Hood.
[53:11] I'm going to ask you all to close your eyes for a moment and just
[53:13] listen to the soundscape.
[53:19] What do you hear here?
[53:21] Light ripples on the water.
[53:25] The drip of a stream.
[53:27] A slight wind in the air.
[53:30] Even without seeing this environment,
[53:33] this soundscape helps you start to get a sense
[53:35] of the space you're in. The world around you and what you can expect.
[53:41] Go ahead and open your eyes.
[53:43] Now this environment,
[53:45] Mount Hood is a fully immersive experience for visionOS users,
[53:49] and it has a light and a dark version,
[53:51] as well as a realistic spatial soundscape to match both of those daytime
[53:55] and nighttime experiences.
[53:57] Now it doesn't demand the audience's attention.
[54:00] It's here to add subtle emotion to the scene,
[54:03] and that's perfect because this environment is designed to live
[54:06] in the background as people use other apps.
[54:09] Now, I want to talk a little bit about how this environment was designed
[54:13] from a sound perspective.
[54:15] Our design team first took a trip to the actual Mount Hood,
[54:19] and they sampled some of the naturally occurring sounds there. As designers,
[54:23] this is a great starting point, but as our team found,
[54:26] you can't just expect to replicate the sounds of a place one on one.
[54:30] There are always surprises.
[54:32] For example, here's a clip from right next to that picture
[54:35] of the lake that we just saw that Daniel Price, one of our sound
[54:38] designers, got on location.
[54:40] I'm going to go ahead and play this.
[54:44] Hear that loud gurgling noise?
[54:47] That's a large water drainage system right off screen.
[54:51] Yeah. The noise is so loud you can't actually hear any
[54:54] of that pretty nature. We were listening to 3 or 4 slides
[54:56] ago. In fact, without context, it kind of sounds a lot like.
[55:01] Yeah, not really the vibe we're going for.
[55:05] So when you're designing soundscapes for your experience,
[55:08] reality can be a good place to start.
[55:11] But remember, you can also curate it if you want
[55:13] to make something more pleasant or weird or fun.
[55:17] You have the power to make your sounds complement their visuals
[55:20] in the best way possible.
[55:23] There are two main categories of sounds our designers use
[55:26] when they're curating a soundscape, and the first one is spatial audio sources.
[55:30] These are like sound elements that occupy a point in space,
[55:34] like birds, crickets, and frogs.
[55:37] And we also like to think about ambient background audio.
[55:39] This is the overall ambiance of a place.
[55:42] This audio is usually a surround mix,
[55:44] anchored to play all around the viewer
[55:46] and loop continuously without being noticeable.
[55:50] In 2023, at our Worldwide Developers Conference,
[55:52] we actually had a few members of our sound design team share
[55:55] how they use these categories to build the realistic soundscape of Mount Hood.
[55:59] And I'd like to play that excerpt for you today, because I
[56:01] think it's a really great example
[56:03] of how you can put all these pieces together. So without further ado,
[56:07] I'm going to introduce Danielle from three from three two years ago.
[56:11] Take it away, Danielle.
[56:17] Maybe. Let's see. There we go.
[56:19] First, let's try placing the sounds of the crickets and frogs on the left
[56:23] and the right.
[56:27] Now let's adjust this.
[56:29] It's way too loud and feels too close.
[56:31] So we need to do two things first.
[56:34] Turn down the volume of each a few decibels,
[56:37] and then push the location of the sound into the distance
[56:40] so it can sound further away.
[56:42] Let's listen again.
[56:48] Starting to feel more natural. Now let's add a couple frogs
[56:52] in the foreground on the shoreline.
[56:58] That sounds really great,
[57:00] but we don't want to hear the same frog over and over again from the same spot.
[57:04] So if we use randomization, we can create a more natural soundscape.
[57:09] We could achieve that by alternating between a collection
[57:12] of different frog recordings, as well as the location they are playing from.
[57:16] From there we can randomize the timing of when they are played.
[57:20] Now let's listen to everything together.
[57:27] There's still one more thing we need to add. The overall ambiance of a place.
[57:31] These sounds are played and surround softly,
[57:33] adding ambiance to the space around you.
[57:41] Now let's listen to all the sounds together as it's experienced in the mix.
[57:55] That's pretty cool, right?
[57:58] This all comes back together in a really, really nice way.
[58:00] And if you haven't checked out that session before, I really encourage it.
[58:04] Danielle goes into some really, really great detail about how to build
[58:07] spatial soundscapes for visionOS.
[58:10] Now, not every environment is designed to be subtle, like Mount Hood.
[58:14] The environments of Disney+ are incredible standalone experiences
[58:17] for fans of shows and films.
[58:20] They're great for watching content in, but they're also rewarding to explore.
[58:25] And FX's Containment Room, which places us inside the world of alien Earth,
[58:30] is one of the absolute best examples of this.
[58:33] Let's watch and listen.
[58:36] Inside the containment room, we hear the sounds of the room,
[58:40] the crackle of electricity.
[58:45] Some clanking of chains.
[58:47] Some dripping water.
[58:54] And then we hear the hiss.
[58:59] Cool. Anybody have a flamethrower?
[59:02] So the goal for any environment here is to use sound
[59:06] and visuals to place you in the scene.
[59:09] And the containment room nails this on both fronts.
[59:13] The ambient background, it makes us feel right at home in the sci fi universe.
[59:17] And if you know alien or any of the alien properties,
[59:20] you also know what's lurking the second you hear that hiss.
[59:24] I want to look at this scene again, though, and I'm going
[59:27] to take the soundscape away.
[59:30] So here we are. We still have strong visuals and FX's containment room.
[59:34] Flashing lights, creepy containers.
[59:37] Dripping water. But there's less build up here.
[59:42] The tension is just not the same.
[59:44] And when I finally look around, if I see that Xenomorph,
[59:48] it feels more like a jump scare than a wary search.
[59:52] Listening to my environment without the cues that the sound brings,
[59:57] we lose out on some of the story.
[59:58] FX is trying to tell here.
[01:00:01] Sound can help direct people's attention,
[01:00:04] and that's really important for an experience like this one.
[01:00:08] And I kind of want to share something even cooler or more terrifying,
[01:00:11] depending on your feelings about xenomorphs that FX did here
[01:00:15] to direct attention the aliens not just hiding behind that pillar watching you,
[01:00:20] it actually stalks you around the environment.
[01:00:23] Let's go ahead back and return to where we left it behind this pillar
[01:00:27] so you can start to hear the xenomorphs clicks and hisses,
[01:00:30] and in Spatial Audio it feels right above you.
[01:00:35] But in addition, as you hear that, you hear it move around the environment.
[01:00:39] You hear him crawling around.
[01:00:41] You can tell exactly where it might be lurking, including, yes,
[01:00:45] it climbs over you. And this sound not only directs attention
[01:00:50] when you're wearing Vision Pro, but it also helps set
[01:00:53] expectations as the viewer.
[01:00:55] Now, for me personally,
[01:00:57] I love the alien films and I also am terrified of horror and thrillers.
[01:01:03] It's a weird dichotomy here, I know, but this environment,
[01:01:06] I actually feel really good and it hits that exact right balance for me
[01:01:11] because I can hear the Xenomorph, I can hear the hisses and growls,
[01:01:15] but in hearing those sounds, because it's Spatial Audio,
[01:01:18] it's positioned in such a way,
[01:01:20] and it's far enough from me that I know that it's very unlikely
[01:01:24] that the Xenomorph is going to jump in my face and try and eat me.
[01:01:27] I know exactly where it is in the room, and exactly how scared
[01:01:31] or how wary I should be.
[01:01:33] And especially if you're building something that's thriller in nature
[01:01:37] or horror sound can just add that extra beat to really help ground your viewer
[01:01:43] and make them feel comfortable in their environment, or at least as comfortable
[01:01:47] as they can be if there's an alien stalking them.
[01:01:50] Let's leave our immersive environments for now. I think we've talked
[01:01:53] enough about Xenomorphs
[01:01:54] and head back in time to the Cretaceous period specifically,
[01:01:58] and take a listen to the interactive world of encounter dinosaurs
[01:02:02] as a narrative experience that lives partially in the real world.
[01:02:06] Encounter dinosaurs has a really interesting balance to strike,
[01:02:09] even though it's interactive. It's still a very cinematic experience.
[01:02:13] It's a narrative story first and foremost,
[01:02:16] and it's important that sound reflect these cinematic environments.
[01:02:20] And the experience also has a job to do, though it needs
[01:02:23] to make viewers feel transported millions of years into the past,
[01:02:27] and to make characters from that past world feel real in someone's space.
[01:02:32] So I want to look at how Encounter Dinosaurs approached each
[01:02:35] of these three BeatsX.
[01:02:38] Now, while the entire experience isn't scored
[01:02:40] with music that might feel a little bit heavy, there is a brief
[01:02:43] musical introduction to help set the tone of the narrative.
[01:02:47] Let's go ahead and listen.
[01:02:53] Now, this plays around in sort
[01:02:54] of that surround ambient background mix that we talked about earlier.
[01:02:58] While you have this interaction with the butterfly
[01:03:01] and the score continues while you're interacting with the butterfly.
[01:03:04] But the second that that butterfly leaves you to return
[01:03:08] to the Cretaceous period, as that portal's opening,
[01:03:12] the sound fades away.
[01:03:14] We transition to the sounds of prehistoric volcanic life, and we get thunder
[01:03:21] instantly. We have been moved inside this environment,
[01:03:26] and one of the reasons that we're doing this, this sound is reverberating
[01:03:29] inside the environment of the portal,
[01:03:31] but that sound is also bleeding out into the viewer's space.
[01:03:34] This causes a boundary that's been breached between the inside
[01:03:37] and the outside. And it sounds really, really cool.
[01:03:41] And now that the scene's set encounter,
[01:03:43] dinosaurs can use specific sound sources with its characters
[01:03:46] to make them feel real.
[01:03:50] So you'll see, as characters enter the scene,
[01:03:53] there are audiometers on their feet, their mouths,
[01:03:56] their tails to ensure that every stomp on the ground
[01:04:00] or guttural growl feels like it's coming from that point in space.
[01:04:04] When something sounds real, it can feel that much more real.
[01:04:10] These sounds can help give weight and dimension to the characters,
[01:04:14] and they're also used to direct attention
[01:04:16] in the scene, just like Alien Earth does. Before the first dinosaur arrives,
[01:04:20] for example, the audience will hear a small chirp erupt from the fissure.
[01:04:26] It's really cute
[01:04:28] when the larger rajasaurus is first introduced, the experience plays loud,
[01:04:33] booming steps coming from the left
[01:04:36] before you ever see the rajasaurus.
[01:04:41] By the time the experience ends,
[01:04:43] the audience knows these dinosaurs by sound almost as well as by the visuals.
[01:04:49] And I don't have the sounds of this,
[01:04:51] because I don't want to spoil how cute this moment is for you in real life.
[01:04:55] If you haven't gotten this ending yet,
[01:04:56] I encourage you to go back and check it out because they're very sweet.
[01:05:01] Now, no matter what experience you're looking to make in visionOS,
[01:05:04] I hope you're starting to get an idea that sound is a crucial part
[01:05:08] to help you bring your story to life and make it feel real.
[01:05:13] We've covered a lot of ground today,
[01:05:16] and no matter your experience,
[01:05:18] I do hope you've learned at least one new thing about
[01:05:21] designing for this platform.
[01:05:22] And if you want to learn more,
[01:05:24] we've got a ton of incredible resources on the developer website
[01:05:28] to help you get started. For those of you in the room,
[01:05:31] we'll also be hosting design consultations
[01:05:33] on Wednesday evening and all day Thursday.
[01:05:35] So if you want to talk in more detail about how you can apply
[01:05:37] these design principles and many more to your own experiences,
[01:05:41] I'd love to chat with you.
[01:05:42] In part, I just love nerding out with this group. It's really fun.
[01:05:46] Now, if I can leave you with one final piece of guidance,
[01:05:50] start with what you know. Well, there's a lot of room to experiment here.
[01:05:54] Many of you already have great ideas you've produced
[01:05:56] for other mediums or platforms,
[01:05:58] and it's worth starting your explorations or continuing your explorations
[01:06:01] if you're already on Vision Pro right there.
[01:06:03] And as you're starting to think about making something new
[01:06:06] or going beyond that,
[01:06:09] ask yourself what excites you about making work for this platform?
[01:06:12] What elements have we talked about today that can help your storytelling?
[01:06:16] How do you want to use the spectrum of immersion to better tell your story?
[01:06:20] How are audiences going to interact in your story,
[01:06:23] and how can you use sound
[01:06:25] and other tools to really enrich your content for Vision Pro?
[01:06:30] I'm hopefully looking forward to speaking more with everybody
[01:06:32] about this this evening at the mixer, but for now,
[01:06:35] we're going to take a quick break and then we'll return as Nathaniel
[01:06:38] shows us how to build some of the things that I've just been talking
[01:06:41] about, and to take us behind the scenes of creating an experience
[01:06:45] for Vision Pro and Reality Composer Pro.
[01:06:47] Enjoy, folks, and thank you so much.

## Code

Not available on page
