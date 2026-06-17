---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/208/"
video_id: "meet-with-apple-208"
title: "Showcase: Learn how apps are integrating the new design and Liquid Glass"
year: 2025
fetched_at: "2026-06-17T14:41:20+00:00"
---

# Showcase: Learn how apps are integrating the new design and Liquid Glass

## Title

Showcase: Learn how apps are integrating the new design and Liquid Glass

## Description

Learn directly from developers about how they implemented the new design and Liquid Glass across Apple platforms. In this series of online presentations by third-party teams, you'll find out how developers of all sizes are embracing native design, expressing their brand identities, and quickly and successfully adopting the latest features. This activity also includes a panel discussion with Apple designers. Conducted in English.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/208/1/b3fa3082-7819-4f41-b832-cee515695595/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00:00 | Introduction | 0 | 626 | [Open](https://developer.apple.com/videos/play/meet-with-apple/208/?time=0) |
| 0:10:26 | Designing LTK for iOS 26 | 626 | 1209 | [Open](https://developer.apple.com/videos/play/meet-with-apple/208/?time=626) |
| 0:20:09 | Designing Slack for iOS 26 | 1209 | 1974 | [Open](https://developer.apple.com/videos/play/meet-with-apple/208/?time=1209) |
| 0:32:54 | Building CNN for iOS 26 | 1974 | 2554 | [Open](https://developer.apple.com/videos/play/meet-with-apple/208/?time=1974) |
| 0:42:34 | Building Tide Guide for Apple Platforms | 2554 | 3211 | [Open](https://developer.apple.com/videos/play/meet-with-apple/208/?time=2554) |
| 0:53:31 | Fireside chat with Lowe’s, American Airlines, and Sky Guide | 3211 | 5130 | [Open](https://developer.apple.com/videos/play/meet-with-apple/208/?time=3211) |
| 1:25:30 | Fireside chat with the Apple Design team | 5130 | 6977 | [Open](https://developer.apple.com/videos/play/meet-with-apple/208/?time=5130) |

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/208/1/b3fa3082-7819-4f41-b832-cee515695595/downloads/meet-with-apple-208_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/208/1/b3fa3082-7819-4f41-b832-cee515695595/downloads/meet-with-apple-208_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

Not available on page

## Transcript

[00:10] Good morning everyone.
[00:12] Welcome to the Apple Developer Center in Cupertino.
[00:15] And hello to those of you joining us online.
[00:17] I'm Sarah McClanahan and I'm a design evangelist.
[00:21] We recently announced a significant new step in the evolution of the look
[00:26] and feel of Apple software.
[00:28] Here today, we have teams who have adopted the new design
[00:31] and Liquid Glass in their apps.
[00:34] You'll be learning from leaders in design, engineering,
[00:37] and product as they speak to their process,
[00:40] success and the challenges they've overcome.
[00:43] Before we begin, I want to take a step back and set the stage.
[00:48] Apple's last major redesign was iOS seven.
[00:51] This was back in 2013,
[00:54] when retina displays were revolutionary
[00:56] and iPhones had the A6 Six silicone iOS seven was centered around simplicity,
[01:03] clarity, and efficiency.
[01:05] It had distinct colors, refined typography, and layers that provided depth.
[01:12] But a lot can happen in a decade,
[01:14] and Apple silicone is dramatically different and capable of so much more.
[01:19] It's the interplay between hardware
[01:21] and software that makes our experiences with apps and technology so rewarding,
[01:27] powerful, and enjoyable.
[01:30] Back in June at WWDC,
[01:32] the new design updates were announced across our platforms,
[01:36] and in the time since,
[01:37] we've been so inspired to see how teams are integrating it in their apps.
[01:42] I'll share a brief overview for anyone who needs a refresher.
[01:46] A part of the new design is an expressive,
[01:49] revolutionary material called Liquid Glass.
[01:52] This new set of materials dynamically bends shapes
[01:56] and concentrates light in real time.
[01:59] Liquid Glass is now part of the foundational elements of Apple's design system.
[02:04] It's applied to controls and components and responds fluidly to the content
[02:10] and even context. Liquid Glass is complex.
[02:14] It refracts content from below, it refracts, reflects light from around it,
[02:20] and dynamically reacts with responsive lensing.
[02:23] Simultaneously, the material behaves
[02:26] and moves organically in a manner that feels more like a lightweight liquid.
[02:31] Responding fluidly to touch.
[02:34] Liquid Glass is beautiful, but it's more than visual craft.
[02:38] Interactivity is at the core of the new design
[02:42] and represents a massive leap in software and graphics technology.
[02:47] It's also designed to bring more cohesion
[02:49] and consistency as apps adapt to different platforms and screen sizes.
[02:56] The new design aims to create software elements that are more joyful,
[02:59] expressive, dynamic and modern.
[03:04] Apps provide value to people's lives, whether they help track health metrics,
[03:09] connect us with friends and family,
[03:11] or serve as useful tools to accomplish great work.
[03:15] So one of the new, one of the goals of the new design was to put an emphasis
[03:20] on what people care about the most, the content of an app.
[03:25] And to do this by establishing better hierarchy UI like core navigation
[03:31] and controls, should be in service of the experience.
[03:35] UI should be easily accessible when needed
[03:38] and elegantly recede to the background when not making users experiences
[03:42] of reading, creating,
[03:44] and watching content as engaging and impactful as possible.
[03:49] So there's been a subtle shift
[03:51] in the way that we think about interface elements.
[03:54] The new design aims to create a more distinct
[03:57] and functional layer between the UI elements in an app
[04:01] and the content that sits beneath them.
[04:04] The functional UI layer often consists of controls like the tab bar,
[04:08] which sit at the bottom of a screen and give people easy access
[04:11] to the most important content.
[04:14] It also includes top toolbars,
[04:16] which allow people to take action on controls that affect the entire screen,
[04:21] or to drill backward through an app's hierarchy.
[04:24] We refer to these UI elements as native controls,
[04:28] and our hope is that you take advantage of these components that Apple provides
[04:32] for you and the UI layer of your app.
[04:35] Native controls belong to the platform.
[04:38] They were built meticulously to support various screen sizes.
[04:42] Tap targets accessibility features like dynamic type, localization,
[04:47] and animation, and this all comes built in for free with native components.
[04:54] Now the content layer sits beneath the UI layer,
[04:57] which means this is the best place to reflect your brand's identity.
[05:02] Liquid Glass controls can then pick up
[05:04] and reflect this content without distracting from the core functionality
[05:09] of your app. So apps who have beautiful,
[05:12] high quality brand content like the crumble app can now show off their assets.
[05:17] Edge to edge, while still providing familiar controls that iOS
[05:21] users know and expect.
[05:24] Or utility apps like Lucid Motors,
[05:27] who use a standard tab bar for their app's navigation.
[05:29] But their content area has its own brand identity with custom icons, color,
[05:36] and rich interactions.
[05:38] One one question that I hear from companies often is how
[05:42] can our teams move faster?
[05:44] Time is a precious resource for all of us.
[05:47] If your app was built with SwiftUI and use native components in iOS 18.
[05:52] And then you recompiled against the iOS 26 SDK your app would adopt
[05:57] the new design automatically.
[06:00] So if your app uses native controls in all of the areas where it's possible
[06:03] to like tab bars, sheets, and toolbars,
[06:07] then you've immediately reduced overhead in some aspects of your app.
[06:13] There will always be custom views
[06:14] and components that Apple's design system can't solve for,
[06:18] and you'll inevitably need to update those yourself.
[06:21] But using native controls everywhere you can helps you focus
[06:25] on the things that differentiate your app's experience, like your features,
[06:30] performance, reliability, and usefulness.
[06:34] Like this stunning interactive app Lumy,
[06:37] which tracks daylight in addition to their standard buttons.
[06:40] I see you
[06:42] like their top toolbars.
[06:43] Lumy uses a Liquid Glass control to scrub through the time of day and discover
[06:48] when the sun rises and sets.
[06:50] It's a really delightful experience that feels at home on the platform.
[06:54] Or take training apps.
[06:57] Take this training app, The Outsiders.
[06:59] I love that their hierarchy is a straightforward three tab navigation with
[07:04] with standard top toolbar actions,
[07:06] but their content layer has data rich insights that are easy
[07:10] to scan and interact with.
[07:12] It's a really well crafted app with its own personality,
[07:15] so that's a brief overview of the new design.
[07:19] When we announced when we announced new updates, technologies or platforms,
[07:24] our job as evangelism is to help anyone, whether you're a designer or engineer,
[07:29] make great experiences for Apple platforms,
[07:33] and we have a lot of resources to help you get started.
[07:36] Our team helps produce Apple's Human Interface Guidelines
[07:40] to give you all the latest best practices
[07:42] and principles for building awesome apps and games.
[07:46] We also produce videos where you can learn how to design and code fluid layouts
[07:51] and animations, or discover some of the new updates
[07:55] and where you can get a peek behind the curtain from Apple's
[07:57] design and engineering teams.
[08:00] But we also work directly with teams to share techniques
[08:04] and guidance for anyone building on Apple platforms.
[08:07] This past summer, we supported tons of teams in Cupertino
[08:11] and New York through workshops
[08:13] who were eager to have their apps adopted on day one for iOS 26,
[08:18] when it was available to everyone.
[08:20] Workshops are an opportunity for teams to spend dedicated,
[08:24] focused time on the implementation of key technologies
[08:28] or updates with the help from Apple.
[08:30] Actually, many of the folks that are here today were in workshops themselves.
[08:36] We're excited to share that there'll be new design appointments, workshops
[08:40] and coming soon Group labs to help you all get connect with Apple designers
[08:45] and get technical advice.
[08:47] Check or meet with Apple schedule to learn more.
[08:50] All right, that's enough for me.
[08:53] I want to hand this over to our wonderful presenters. Here's
[08:55] a brief overview of what you'll be hearing today.
[08:59] First, Jessica from the shopping app LTK will talk about how
[09:03] her design team incorporated the new design system.
[09:06] Next, Jamie and Akshay from Slack will share the many product
[09:10] areas they updated, including their search experience.
[09:14] Kevin will answer why teams at CNN use SwiftUI
[09:18] and what they learned along the way.
[09:21] And Tucker will share how implementation works cross-platform
[09:24] with his stunning app.
[09:25] Tide Guide. We'll take a quick break and then come back for two fireside chats.
[09:31] The first will be with three companies Lowe’s, American Airlines,
[09:35] and Sky Guide, where you'll hear from companies of different sizes
[09:39] with different users and solutions
[09:41] and how they were quick to update their their new design.
[09:45] And then we'll wrap up with a discussion with leaders from
[09:47] the Apple design team.
[09:50] For those of you in person, will have a mixer in the lobby after the event.
[09:54] So come meet Apple team members from App Store editorial, PR, marketing,
[09:59] engineering and Design.
[10:01] Should we get started?
[10:04] Nice.
[10:08] First up is LTK, a video shopping app with
[10:11] whose content really shines on the new design.
[10:14] Please help me welcome Jessica to the stage.
[10:23] Thank you. Sarah.
[10:26] Hello, I'm Jessica Hahn, VP of product design at LTK.
[10:34] You know that moment when a creator shares something and you think to yourself,
[10:38] I need that? Well that's LTK.
[10:42] It's a social community for recommendations across everything you're into.
[10:48] And millions of people trust LTK creators purchasing $6 billion
[10:54] in recommendations every single year.
[11:00] Today, I'll share three lessons we learned
[11:03] when we made one bold decision to rebuild our app
[11:08] with SwiftUI from the ground up, using Apple's native design at the core.
[11:15] Start small, work smarter, not harder, and build trust.
[11:22] And I know these are easier said than done, so we'll get into it in a second.
[11:26] Okay, so change starts small.
[11:29] Imagine for a moment the situation that we were in
[11:34] in 2020 for social media platforms were shifting constantly.
[11:40] Algorithms were changing and AI was multiplying the noise for our creators
[11:46] whose livelihoods depend on being seen.
[11:49] This chaos was hitting close to home,
[11:53] and the reality was we couldn't move fast enough to help our creators.
[11:59] Years of layering onto an aging framework had made our app too heavy, too slow,
[12:06] and too expensive to evolve.
[12:09] We had to rebuild, and we had to rethink how we worked.
[12:16] We needed a true design system, which we didn't have at the time,
[12:20] one where design and code work in harmony.
[12:26] We needed to build with Apple's native OS for faster iteration and scalability.
[12:33] And we really needed a team, Leadership included willing to trust the process.
[12:42] Believe it or not, we only gave ourselves four months to do this,
[12:47] and we had to because we had to keep up with the industry changes.
[12:50] And you're probably thinking what could go wrong? Well,
[12:53] let me tell you what went right.
[12:56] To set ourselves up for success.
[12:58] We started small with a single humble button and it helped both our design
[13:05] and development move faster.
[13:09] It then grew into patterns and screens and a shared language
[13:14] and into a design system we named runway.
[13:21] At LTK. We have a phrase for how we make hard tradeoffs, brutal prioritization,
[13:28] and let's just say the name fits.
[13:31] Armed with our design system, we started to reevaluate our app.
[13:38] We audited the information architecture.
[13:41] We questioned every flow, every pattern to see what truly added value.
[13:47] And what we found was we were solving the same problem in multiple ways,
[13:52] even for something as simple as a product card.
[13:55] And hey, I know this happens to the best of us, right?
[13:58] There's no shame here.
[13:59] We've all been in this place where we're testing and iterating
[14:02] and adding to our apps,
[14:03] and I know we don't always get the chance to come back and clean
[14:06] up and remove things,
[14:09] but we had no choice.
[14:12] We had to move faster.
[14:14] And so we used our design system and we started cutting.
[14:19] And let's just say this wasn't easy.
[14:21] The debates, they got lively, right?
[14:25] Yeah. The prioritization, it got brutal.
[14:31] But this process showed us that saying no to more could help us focus
[14:36] on what really matters.
[14:40] Simplifying gave us the speed to move faster.
[14:45] Teams had greater confidence because they weren't second guessing the details,
[14:51] and since debates got calmer and collaboration got stronger,
[14:56] we gained the space to think bigger.
[15:01] Which set us up to work smarter, not harder.
[15:06] Rewriting the app in SwiftUI.
[15:08] It felt bold. However, we knew it was the smarter long term decision.
[15:15] But first, we had to convince our founders that it was worth hitting pause
[15:19] on current work. And we all know this isn't easy, right?
[15:22] Like, how do you tell your founders hold off on all of those requests
[15:25] while we rebuild this, right?
[15:29] So what really made a difference.
[15:31] Was that one of our principal engineers built a side by side demo,
[15:36] showing how long it took to build a page with our design system
[15:40] in SwiftUI versus without.
[15:45] And now I would love to finish this demo,
[15:48] but like I'm on the clock here. So as you can see, without a design system,
[15:52] this just keeps going and going and going and going.
[15:55] And honestly, once our leaders and founders saw this, the debate ended.
[16:03] Brutal prioritization wasn't just about cutting features.
[16:08] We also learned it meant slowing down to rebuild the right way.
[16:16] Runway now expresses the LTK brand, and by embracing native components,
[16:22] we elevated our brand in a powerful way.
[16:26] And we realized something.
[16:27] Our identity should not compete with creator content.
[16:31] It should complement it.
[16:35] We could now move quickly to ship long requested features like dark mode
[16:42] and widgets with ease.
[16:44] Now innovation came naturally and with every new iOS release.
[16:52] These were design, engineering and leadership wins and proof that
[16:57] when teams align, they move faster and they move together.
[17:02] And that's where trust begins.
[17:04] First, trust in a system, then trust in each other.
[17:09] And finally we got trust from our users.
[17:14] Before iOS 26, we were spending weeks trying to fine tune the layout,
[17:19] working to make creator content shine.
[17:22] But with Liquid Glass,
[17:23] the controls blended in seamlessly
[17:26] and creators content finally took center stage.
[17:31] Our creators noticed too.
[17:33] They celebrated and told us they felt heard.
[17:38] And since we rebuilt our foundation with our new design system in SwiftUI,
[17:44] adopting iOS 26 wasn't just another rebuild, it became an upgrade.
[17:50] And that foundation helped us to move faster.
[17:54] We then simplified our navigation and brought new innovations to life,
[17:58] like a new dedicated search tab.
[18:03] We also adopted visual intelligence.
[18:06] Now, creators can snap a photo and instantly find creators content on LTK.
[18:14] This was a breakthrough.
[18:16] Our creators literally cheered for this at this year's LTK Creator conference,
[18:21] because it gave them more ways to be discovered.
[18:27] So instead of telling you how all these efforts paid off, let me show you.
[18:33] Compile time was cut by almost 70%.
[18:38] Faster builds led to less time waiting and more time innovating.
[18:44] App size dropped by almost half.
[18:48] And since our initial relaunch in February, time spent in the app went up 138%.
[18:57] Yay!
[18:59] Yeah! Thank you.
[19:03] And since the iOS 26 launch, search usage doubled overnight.
[19:09] These aren't just performance metrics.
[19:11] They're proof of all the lessons that we learned
[19:15] while we started with a button.
[19:17] We ended up building a movement.
[19:20] And today, creators, Consumers and brands share a stronger home in LTK.
[19:27] It's now more seamless, more human and trusted.
[19:32] LTK is real people with real communities.
[19:37] And as our co-founder Amber Venz Box likes to say, we're just getting started.
[19:43] Thank you.
[19:48] Back to Sarah.
[19:50] Thank you. Jessica. Next up is Slack.
[19:53] And I have to say, I am really impressed of their broad integration
[19:57] of the new design from top toolbars to search.
[20:00] They've been quick to explore it all.
[20:02] Let's welcome Jamie to the stage.
[20:09] Hi everyone. Good morning.
[20:12] I am Jaime DeLanghe and I lead product for the Slack experience at Salesforce.
[20:19] So I couldn't be more excited to talk to you guys about the big
[20:22] redesign we did with Liquid Glass.
[20:25] As all of you know, big redesigns are every product leader's dream, right?
[20:30] It's so easy. Everyone agrees on the design.
[20:35] Everything goes seamlessly.
[20:36] There's never any engineering snags.
[20:39] We didn't have anything else we were going to do, right? Right.
[20:42] Well, actually it's Slack it kind
[20:44] of was a no brainer in this case. And I'm going to tell you
[20:46] why. I'm going to talk through our product philosophy to start.
[20:50] And then Akshay on my team is going to come up
[20:52] and he's going to talk about the announcement and how the team felt about it.
[20:57] He's also going to walk you guys through Slack's opportunity,
[21:00] and eventually we'll get to some revelations we had along the way.
[21:04] So I wasn't joking when I said that.
[21:06] This really was a bit of a no brainer for us.
[21:08] And that's because Slack's mission is to make people's working lives simpler,
[21:13] more pleasant, and more productive.
[21:16] And when we talk about this, we're not just talking about
[21:18] shipping the best features.
[21:19] We're talking about shipping features that both fit with function and form.
[21:25] We really want things that are going to work in your life,
[21:28] but that are also going to feel great to use.
[21:30] Things like ketchup, where we've taken the the task of catching up
[21:35] on your unread messages, something nobody wants to do,
[21:38] and turned it into a delightful experience that feels as good
[21:41] as using a consumer app.
[21:44] This is because at the core of Slack is customer love.
[21:48] Now we started off as sort of a skunkworks shadow IT brand,
[21:53] and we grew because people just love to use us.
[21:56] And we've always said that this is going to be our most
[21:59] durable, long term advantage.
[22:01] As long as people love to use Slack, we have a place in the market.
[22:06] And how do we make that happen? Right. So it's nice to think about love.
[22:10] It's kind of a fuzzy thing, right?
[22:12] It's not very measurable.
[22:14] We do this by changing how we build things.
[22:17] Everything in Slack is touched by our product principles,
[22:21] and I'm going to walk you guys through them.
[22:24] So first take bigger, bolder bets.
[22:26] This is kind of obvious.
[22:27] You can see how it fits with the redesign.
[22:29] A redesign is a big bold bet.
[22:32] But this really means that we we don't limit ourselves to thinking small.
[22:36] We think about the big picture, but we also want to hedge a little.
[22:40] We want to figure out how to get there in a way that feels safe.
[22:43] So how do we do that?
[22:44] Well, we seek the steepest part of the utility curve.
[22:47] Now this is kind of cryptic.
[22:49] And it goes back to our founder, Stewart Butterfield,
[22:51] who really loved this metaphor.
[22:54] But the idea is when you invest in something,
[22:57] you get a little bit of return when you invest a little bit
[22:59] and then you invest a little more, you get a little bit more return.
[23:02] At some point, your investment starts to have compounding interest,
[23:06] and you find a place where the thing isn't just good, it feels really great.
[23:13] Think about, you know, a woodworker, sort of like chipping away with a planer.
[23:18] You know, at some point you find the beauty in the thing
[23:21] and that's the place we want to stop at.
[23:24] We also prototype the path.
[23:26] I've been talking a lot with people about how we build it Slack
[23:29] here because we have all these different companies and Slack
[23:32] really does work together hand in hand product design, engineering.
[23:37] We build new builds every day of our app.
[23:39] We try it in our hands.
[23:41] We're not afraid to do things and then have them not work and throw them out.
[23:46] So we have a strong culture of using the app that we're building.
[23:50] We also want to be a great host.
[23:51] Now, that same Stewart,
[23:53] he used to talk about putting the towels on the bed when people came over,
[23:58] the idea that we would anticipate our users needs
[24:01] and put things in the places where they might not even think to find them.
[24:04] We want to be there before they even want, you know,
[24:09] for a towel or for something like that.
[24:11] And then finally, don't make me think if the whole OS is shifting
[24:16] to Liquid Glass, why should Slack be different?
[24:18] Why should Slack be extra slacky?
[24:22] I always tell my team like our job is not to teach people how
[24:25] to use our super cool software.
[24:27] Our job is to help people get their job done,
[24:30] and the less that they have to think about it, the better.
[24:33] All right, so this is the background. This is how Slack thinks
[24:35] about product. And now she is going to come up to talk about the team
[24:39] and the iOS announcement.
[24:46] Thank you Jimmy. Hi I'm Akshay, I'm the product director for mobile at Slack.
[24:51] When iOS 26 was announced, it got our wheels spinning immediately.
[24:56] You know that WWDC 2025 channel spun up.
[25:00] We are ready with Reactjs reacting live to the announcement,
[25:04] and we knew that the bar for feeling would be raised
[25:07] for a billion devices this fall when everyone updated their iPhones and iPads.
[25:12] And we wanted to stay at the forefront of this. And immediately, you know,
[25:16] we are live in channel.
[25:19] Our team is watching,
[25:20] reacting how far and wide and deep should we go with this redesign?
[25:27] Do we? The good news was that our mobile design language
[25:31] had already been evolving in this direction.
[25:34] You can see the create menu animation and also the channel header menus.
[25:39] We already had this morphing style coming into Slack,
[25:42] and with iOS 26 we could do these animations everywhere and feel right at home.
[25:49] And if we wanted to stay best in class,
[25:52] it was time to make a big bold bet and redesign the whole app.
[25:58] So
[25:59] well, that was Slack's opportunity, right?
[26:02] Could we embrace Liquid Glass and uplevel functionality at the same time?
[26:08] But wouldn't going more native affect our products brand?
[26:14] Well, not really, because in Slack our products brand shines through
[26:19] in the voice and tone of our copy.
[26:21] The user customization and theming and of course, our emojis.
[26:25] The expressivity there. Let me show you an example.
[26:29] So look at the header.
[26:34] It shows up in every single workspace. And we tried a few different ideas.
[26:38] We prototyped and actually built out a few different ideas.
[26:41] Tried them on device in our hand.
[26:43] We tried this concentric version that fit great into the device's shape.
[26:47] But that bottom edge didn't resolve quite well.
[26:51] We tried a capsule version where the capsule kind of shrunk
[26:54] into the front camera housing, and it felt really nice.
[26:57] But when you're going back and forth between the conversation,
[27:00] that's kind of all light or all dark, and coming into this,
[27:03] it sometimes felt like a primary button.
[27:05] And that wasn't great either. And then we tried a gradient
[27:08] version that looks a lot like some
[27:10] of the Apple apps that you might have tried, like first Party,
[27:13] but with the variability of the content in our scroll views.
[27:17] It didn't work quite well with them either. So we landed
[27:21] on something that was closer to what we had previously,
[27:24] but could still accentuate Liquid Glass containers really nicely.
[27:29] And it wasn't just Liquid Glass the new design.
[27:32] The new header had to accommodate theming as well, because theming
[27:36] in Slack is not just about esthetics.
[27:39] It's how users differentiate between their personal and professional workspaces
[27:42] when you're switching across them super, super quickly.
[27:46] So cool. Liquid Glass would keep us at the forefront of delight.
[27:50] But what other product problems are we solving?
[27:52] Like, how else are we convincing leadership that this is a great idea?
[27:56] Well, Slack stands for the searchable log of all Communication and Knowledge.
[28:02] And we weren't doing so well on that first part, right?
[28:07] We weren't doing so well on
[28:10] the search part of it.
[28:12] Well, because search in Slack felt a little bit limited.
[28:16] Imagine you're typing out an urgent reply
[28:19] and you want to look up some information.
[28:22] You're in a thread, but you've got to go all the way back to home.
[28:25] You need to tap search.
[28:27] You need to find that DM.
[28:28] Find that channel. Find that canvas where the information is,
[28:31] and then go all the way back to where you were typing that reply
[28:34] originally. This isn't being a great host.
[28:36] We could do much better here.
[28:38] And this basic navigation needed to be easier.
[28:41] Well, we wanted to move search to the tab bar for this
[28:44] and have it be globally available.
[28:46] Users can jump around easily
[28:49] and iOS 26 kind of convinced us that we wanted to do this earlier,
[28:53] and we moved up our roadmap.
[28:55] And this made a ton of sense to leadership as well, because it
[28:58] just decreased the user learning curve. Every single Apple
[29:01] app would be getting updated in the fall, and users could learn
[29:04] this with all the other apps.
[29:07] And as we add conversational search here next year,
[29:10] having that available from every single screen of the app.
[29:13] The power of AI available just like one tap away.
[29:15] That would make this feel even more powerful.
[29:19] So we're locked in on the feeling and functionality upgrades,
[29:23] but we also had a few revelations along the way as we actually built
[29:26] and shipped all of this, right?
[29:28] This was the version of the iPad redesign we wanted to ship,
[29:33] but a few years ago we had taken the path of custom controls for the sidebar
[29:37] and navigation patterns.
[29:39] That kind of slowed us down on the engineering front.
[29:42] So we scoped this down
[29:44] in September. On day one,
[29:46] we made sure that users could utilize the windowing capabilities of iPadOS 26,
[29:52] but also the menu bar would be improved and users could really use that well
[29:58] on iPhone. We made sure that the most used elements were updated.
[30:03] When you're in the home tab every single day
[30:05] when you're inside a conversation. We want
[30:07] to make sure that that looked great. So the create menu the tab bar.
[30:11] Think of the conversation headers at the top of every single screen.
[30:15] The composer. All of those should look and feel great.
[30:18] So we really prioritized that the most important elements
[30:21] that people will be interacting with every single day. For the day one release
[30:26] in October, we rolled out the bigger and riskier changes,
[30:30] the things that we knew would be a rewiring of muscle memory for our users.
[30:34] Right. So the glass header came out then,
[30:36] but also moving search to the tab bar.
[30:39] We really took our time to polish this
[30:41] and make sure it was a good experience. And we used the opportunity
[30:44] to keep updating around the app so the huddle,
[30:47] navigation and controls also got updated on October
[30:51] and we just keep shipping and polishing incrementally, right?
[30:55] So in November we'll be updating the media player Chrome and the controls.
[31:01] And of course, if you use canvases in Slack, those controls
[31:04] will also get updated. And that's kind of the idea that you don't have to start
[31:08] on day one and have the entire app updated.
[31:10] You can prioritize and think of the flows that your users are really going
[31:13] to spend their time in, and update it over time.
[31:16] You learn a lot because people will react to these changes,
[31:19] and you can optimize your roadmap based on that.
[31:22] And I'm happy to announce, well, here,
[31:24] landscape support is coming in December because when we use native controls,
[31:30] it really felt like we were swimming with the OS
[31:32] and the OS was propelling us forward. The tab bar in iOS 26 uses less space,
[31:37] and it makes landscape feel a little bit better every time you use it.
[31:41] And it also future proofs us like using native controls,
[31:44] future proofs us for as the platform evolves
[31:47] and new orientations are supported.
[31:49] Your app is dynamic across all of them, and I think that's what I want to land,
[31:54] that you could spend your time really Optimizing the things that are unique
[32:00] to your app and the things that only your app can do,
[32:03] and use the OS as kind of an accelerant
[32:05] on the journey that you're taking your users on.
[32:09] I really want to thank the slack team who made all of this possible.
[32:13] Some of them are sitting in the audience today. We're really
[32:16] quite proud of this update,
[32:18] and I hope you enjoyed this peek at how big redesigns happen at slack.
[32:22] Thank you.
[32:27] Doctor Sarah.
[32:30] Thank you, Akshay and Jamie.
[32:31] Next up is Kevin from CNN, an app that I'm sure needs no introduction to most,
[32:37] but I have to say how impressed I am
[32:39] to see companies prioritize platform investment and innovation.
[32:43] It's really exciting to see.
[32:45] Please help me welcome Kevin to the stage.
[32:54] Hi everyone! I'm Kevin Long, director of Apps at CNN.
[32:58] I've been with CNN for four years,
[33:00] leading our efforts to deliver world class news experiences on iOS and Android.
[33:06] Mobile is at the forefront of CNN's digital strategy.
[33:09] It's where our most engaged users are, whether they're watching live videos,
[33:13] reading breaking news, or getting alerts in real time.
[33:17] Our goal is to deliver fast,
[33:19] seamless and native experiences that feel right at home on Apple devices.
[33:25] Our motivation to adopt Apple technologies early stems from three key drivers.
[33:30] First, our users expect the best and most modern experiences.
[33:36] Second, our internal culture values innovation and creativity.
[33:42] And third, we see early adoption as a competitive advantage.
[33:46] It allows us to move quickly, learn fast,
[33:48] and stay ahead of rising user expectations, evolving design standards,
[33:53] and the performance benchmarks of other premium apps.
[33:57] Today, I'll walk through how we've embraced SwiftUI and Liquid Glass
[34:01] in our iOS app,
[34:03] share what we've learned through the design and engineering process.
[34:10] And highlight how we're continuing to iterate and evolve the experience.
[34:15] Three years ago, CNN began a major transition
[34:18] to a modern content management system.
[34:20] This shift required us to rewrite our client code,
[34:23] and we use this opportunity to modernize our iOS client architecture
[34:27] and adopt SwiftUI.
[34:31] As CNN, our cross-functional squads include engineers, product managers,
[34:35] designers, and QA.
[34:38] Each platform has its own dedicated competencies,
[34:42] and we collaborate closely to ensure a consistent user experience.
[34:45] And we share learnings across teams
[34:48] while our solutions are tailored to each platform.
[34:51] Each design principle remains unified.
[34:56] Before the migration, our code base was a mix of Objective-C, Swift, UIKit,
[35:01] and React Native. Swift offered SwiftUI offered a unified,
[35:05] modern approach to building views,
[35:07] a simplified layout made views easier to reuse and improved state management.
[35:14] A great example of this is our article rendering each element
[35:17] in an article title, byline,
[35:20] image paragraph was previously represented by separate views,
[35:24] each with its own nib view, logic and ViewModel.
[35:28] With SwiftUI, we were able to consolidate all of this
[35:31] into a single file per element.
[35:33] This significantly reduced the number of files and made the code
[35:36] base easier to navigate and maintain.
[35:40] With SwiftUI in place,
[35:42] we were well positioned to adopt the new Liquid Glass introduced at WWDC.
[35:46] It's a natural next step.
[35:48] SwiftUI gave us the flexibility to move quickly
[35:51] and Liquid Glass aligned perfectly with our design goals.
[35:56] To kick things off, we recompile the app in Xcode 26 to see how it looked.
[36:00] This gave us a baseline to start designing for Liquid Glass.
[36:04] Some components, like the tab bar and navigation bar,
[36:07] transitioned automatically and looked great out of the box.
[36:12] Our design and engineering teams work closely together throughout this process.
[36:16] One of our designers attended a three day workshop with Apple
[36:19] in July. This helped us understand what comes built in with Liquid Glass
[36:24] and what needs to be custom built.
[36:26] We focus on getting the basics right, especially top level navigation,
[36:30] and built quickly from there. Liquid Glass helped us create a more
[36:34] immersive experience,
[36:35] where the UI fades into the background and the content takes center stage.
[36:41] Beyond the design benefits,
[36:43] building natively with SwiftUI has improved our developer experience.
[36:47] We've seen a notable increase in development speed, especially
[36:50] on iterating on existing designs.
[36:52] For example, when we received internal feedback about spacing
[36:55] and contrast in our article layout,
[36:57] we were able to make and preview changes
[36:59] in minutes using SwiftUI rather than hours of manual testing
[37:03] and layout adjustments.
[37:07] Adopting Liquid Glass and SwiftUI has brought some unique challenges and wins.
[37:12] I'd like to share a few insights from our journey.
[37:16] One of the biggest wins was how much of Liquid Glass worked out of the box.
[37:20] The glass modifier is well designed.
[37:23] In most cases, no additional configuration was needed. It adapts beautifully
[37:27] to both light and dark backgrounds,
[37:29] and we saw automatic transitions
[37:32] to Liquid Glass components that made the app feel instantly more modern.
[37:39] From an engineering perspective, Liquid Glass was easy to integrate,
[37:43] but it did surface a few subtle challenges that required some thoughtful
[37:46] iteration to give our team control over where the effect was applied,
[37:51] we implemented a custom view modifier.
[37:54] It conditionally applies the glass effect only on iOS 26. This allows us
[37:58] to selectively enhance UI elements like the button overlays
[38:02] on our video player, without affecting the broader layout.
[38:06] This approach worked well, but it also surfaced a few key lessons.
[38:10] Avoid nested glass effect modifiers.
[38:13] Applying the glass effect
[38:14] to both a parent and child views led to visual redundancy.
[38:18] Double translucency, layered blur, and unpredictable rendering.
[38:22] We resolved this by applying the modifier only at the highest level,
[38:26] where the effect was needed, and it created internal guidelines
[38:29] to prevent accidental nesting.
[38:33] Next, we learned about padding and layout behavior for use with glass effect.
[38:37] Didn't always respect padding as expected.
[38:39] Sometimes stretching or clipping content.
[38:42] We found that wrapping the effect in background or overlay
[38:45] methods help restore some predictable layout behavior,
[38:48] and we adjusted the padding to sit outside of the modifier scope.
[38:53] Think about performance considerations.
[38:55] The effect is GPU intensive,
[38:57] especially in scrollable or frequently updated views.
[39:00] We limit its use in high frequency UI areas like list and animations,
[39:05] reserving it for static or top level components like the tab bar and toolbars.
[39:12] These lessons help us refine our implementation and build reusable components.
[39:17] These components balance both visual polish and accessibility with performance.
[39:23] The result is a cleaner, more immersive experience,
[39:25] one that feels modern and native without compromising usability.
[39:32] From a user experience standpoint.
[39:34] Liquid Glass helps the interface get out of the way and lets the content shine.
[39:39] Our team has been genuinely impressed by how immersive and clean
[39:42] the new design feels.
[39:44] it's a natural evolution of our design language.
[39:47] Edge to edge layouts, minimal chrome and a focus on storytelling.
[39:53] We're watching adoption closely,
[39:55] and we expect feedback to ramp up as more users upgrade.
[39:58] So far, the internal response has been positive.
[40:01] SwiftUI simplifies development and improves velocity.
[40:04] Liquid Glass adds a modern,
[40:06] immersive feel that aligns beautifully with Apple's design direction.
[40:10] Just to make sure your team has enough time to test thoroughly,
[40:13] especially around layout and performance.
[40:17] Looking ahead, we're excited to continue evolving CNN's iOS experience.
[40:23] This is just the beginning of how Liquid Glass can transform the experience.
[40:28] We're actively exploring and iterating on ideas to see what works best.
[40:33] We're planning to migrate the tvOS app to share the iOS codebase.
[40:37] This will streamline development and allow us to take full
[40:40] advantage of platform specific features like Liquid Glass,
[40:44] while maintaining a consistent user experience across devices.
[40:49] And to accelerate our ability to adopt new platform features,
[40:52] we're adding a squad dedicated to platform specific innovation.
[40:56] This was a strategic leadership decision,
[40:58] one that reflects our commitment to staying ahead of investing
[41:01] in deep platform expertise.
[41:04] It builds on the collaborative model I mentioned earlier,
[41:07] giving us the ability to move faster
[41:09] while maintaining tight alignment across disciplines.
[41:14] Thank you to the Apple team.
[41:15] Your work continues to inspire us.
[41:17] The tools and framework you build empower teams like ours
[41:20] to develop world class experience to millions of users every day.
[41:26] I also want to take a moment to thank the incredible CNN team,
[41:30] our product managers, designers, engineers and QA partners.
[41:34] Their dedication, creativity,
[41:35] and collaboration made this transformation possible
[41:39] in an incredibly short time.
[41:41] It's been inspiring to see what we can accomplish together.
[41:46] At CNN. Our mission is to inform
[41:48] and empower people through our trusted journalism.
[41:52] With Apple's continued innovation.
[41:54] We've been able to bring this mission to life in ways that feel more personal,
[41:58] immersive, and native than ever before.
[42:01] We're proud to be part of this journey with you.
[42:04] Thank you.
[42:06] Back to Sarah.
[42:12] Thanks, Kevin. Our last app is an Apple Design Award finalist,
[42:16] and my favorite place to get information about coastal conditions and tides
[42:21] and a beautiful fit for for Liquid Glass the size of this team just won.
[42:26] Here's Tucker with Tide Guide.
[42:31] Thank you Sarah.
[42:34] Good morning everyone. My name is Tucker McDonald
[42:37] and I'm the founder of Condor Digital, an app design and development studio.
[42:42] I'm thrilled to be here today to talk about my app, Tide Guide.
[42:46] I certainly realize that Tide Guide doesn't have the same
[42:50] household name recognition as some of my previous presenters.
[42:53] So let me tell you a little bit about the app.
[42:57] Tide Guide is my ocean tides
[42:58] and marine weather app that I've been publishing since 2018.
[43:03] The app has grown from my experiences growing up by the ocean,
[43:07] fishing with my grandfather,
[43:09] monitoring the evening weather forecast to go for a boat ride
[43:14] or track the full harvest moonrise over the ocean.
[43:18] The app itself has evolved over the years alongside annual system updates.
[43:24] I've always admired apps that adopt the latest design patterns
[43:29] and system features, so this is something that I try to do
[43:32] with Tide Guide every year across all platforms, Including iPad, Watch and Mac.
[43:39] I've always strived to have the app feel purpose built for each platform.
[43:45] From being super simple
[43:46] and glanceable on Apple Watch to having more informationally dense layouts
[43:51] on iPad and Mac.
[43:54] One aspect of the app that I'm really proud of is the interactivity throughout.
[43:59] I've always wanted it to feel tactile and fluid.
[44:02] Be delightful to use.
[44:04] For me, this is what Liquid Glass is in service of creating new ways
[44:09] to interact with apps without getting in the way.
[44:12] It lets interfaces feel alive without being overweight,
[44:17] expressive and functional without being distracting.
[44:21] So this morning, I'm excited
[44:23] to share a little bit about how I've been adopting Liquid Glass
[44:27] in an app that's all about water.
[44:31] There are the big and default changes to nav
[44:34] and toolbar buttons added margins around sheets and containers.
[44:40] But my favorite parts are a variety
[44:42] of subtle ways that you can use glass effects within the interface
[44:47] to enhance interaction and add clarity to the design.
[44:51] What surprised me most with these effects is how subtle many
[44:55] of the improvements can be,
[44:57] yet how dramatically they can refine the feel of the interface.
[45:01] A little concentricity here, a little shimmer there,
[45:04] and all of a sudden the interface feels more intentional, alive,
[45:08] and functional.
[45:10] So today I'll go over some of these effects and show how
[45:13] and where I've used them in Tide Guide
[45:15] and highlight a couple aspects of the design more broadly
[45:18] that don't require any glass effects at all that I've enjoyed adopting.
[45:23] So one of my favorite aspects of liquid design
[45:26] as a whole is the interactive effect.
[45:29] And this is most obvious on buttons.
[45:32] This wouldn't be a design talk without going over a little minutia of a button.
[45:37] Buttons are obviously essential to all apps,
[45:40] and I'm a fan of buttons that feel like buttons in all of their placements.
[45:44] Proper touch down states, animations to handle loading,
[45:47] etc. and in Liquid Glass buttons have this beautiful new style.
[45:53] This is what gives them the great behavior when they expand
[45:55] and morph under your finger.
[45:57] It's a small thing, but for me it creates this subconscious sense of delight.
[46:02] I found this effect to be particularly useful on smaller buttons,
[46:08] ones that are normally covered by your finger when you tap them.
[46:11] Here's an example where it's not immediately obvious that you're
[46:15] in the tap target until you lift up your finger
[46:18] with a Liquid Glass button style applied.
[46:21] You get an immediate reaction when touching it,
[46:23] and it makes the interface feel much more responsive.
[46:28] It's not only useful in smaller buttons though.
[46:30] still here in my hourly chart sheet,
[46:32] I've added it to the day of the week buttons and it causes them to expand
[46:36] and morph with within the container.
[46:38] The effect is snappy and with a little haptic feedback it makes
[46:42] for a really nice moment.
[46:44] Individually, these effects are small,
[46:47] but they start to establish a new expectation of interaction.
[46:51] They make buttons feel intentional and immediate.
[46:56] Building on these interactive effects,
[46:58] I've found the identity variant to be one of the most delightful
[47:02] and one of the most flexible.
[47:04] This effect doesn't change the appearance of a view until you interact with it.
[47:10] I've applied this effect here to the main tidal wave.
[47:14] On first glance, it's not obvious there's anything glassy about it,
[47:19] but as you start sliding it,
[47:22] the interactive effect adds a soft, subtle highlight beneath the wave.
[47:27] It's a small detail, but I think it's really delightful.
[47:31] I've added it here in the tide charts as well.
[47:34] Previously I had a small scale animation on each card,
[47:37] but adding the glass effect makes the cards feel more cohesive within the rest
[47:41] of the app and the platform as a whole.
[47:44] And here in the hourly chart containers,
[47:47] the same effect is applied to the background. So when you
[47:49] scrub through the hourly conditions,
[47:51] the container scales and feels very tactile.
[47:56] Next, I'd like to show some examples of using glass
[48:00] and some kind of custom ways, similar to other system materials and colors.
[48:06] This is effective to draw attention to small details
[48:09] or spruce up an animated component or empty state.
[48:13] I've added it here again to the tide chart as a little highlight,
[48:16] showing the selected water level as you slide your finger along the wave.
[48:20] And here in the station empty view.
[48:23] When a new user is setting up the app for the first time,
[48:26] the glass material gives the rings
[48:28] of the radar animation a beautiful refraction effect.
[48:33] These effects have shown me how flexible Liquid Glass can be beyond
[48:37] buttons and toolbars.
[48:38] It can bring a bit of delight to moments that might otherwise feel flat
[48:42] or overlooked.
[48:45] Next, I'd like to walk through an example of using some system components
[48:48] in a slightly custom way to design experiences that feel at home.
[48:53] In the new design, I recently introduced a new charts tab to the app,
[48:58] and one of the things that I think is really great is how
[49:00] users can set things up to suit their own preferences.
[49:04] You can change the time line of the charts, the order, the height, and more.
[49:09] I first shipped all of these options in a context menu.
[49:13] I love this pattern and context menus are great in so many places,
[49:18] but after using a bit I noticed some friction
[49:21] and some paper cuts with my implementation. You open the menu,
[49:25] navigate to a submenu,
[49:26] make your selection and the whole menu deconstructs every time very quickly.
[49:31] It can lead to many, many taps to figure out how you'd like
[49:34] to get things set up.
[49:36] Removing the hierarchy
[49:38] and putting everything in one menu I didn't think was that big
[49:40] of an improvement. I find a list like this to be very hard
[49:44] to read at first glance.
[49:46] I've ended up using a glass popover instead,
[49:50] using the same components from inside the menu.
[49:53] I think this helps with the initial understanding of what's available,
[49:57] and you can change fiddle and find the options without the menu dismissing.
[50:03] You can even tap in and get a full sheet of controls.
[50:07] Reorder things how you'd like,
[50:10] and when you're done, everything collapses back into the ellipsis menu,
[50:14] giving a sense of origin to all of these settings.
[50:19] I've used the same pattern here in the tide tables as well,
[50:22] with a custom component for various presets.
[50:25] The popover allows for just a little more customization than, say,
[50:29] using a control group in a menu.
[50:32] So, beyond interaction effects and materials and updated components,
[50:37] there are a few aspects from the new design that I've really enjoyed adopting.
[50:42] The increased concentricity that Apple keeps talking about.
[50:46] I really do love the soft corners throughout interfaces.
[50:49] It makes screens feel much more welcoming and makes them feel at home,
[50:54] no matter the device or screen space available.
[50:58] The consistent leading alignment and spacing.
[51:01] This is something I didn't think I'd appreciate as much as I
[51:03] have, but it really helps increase familiarity across apps and screens.
[51:08] Being able to quickly,
[51:10] quickly scan the leading edge of every row and know action
[51:14] and content based on color and iconography helps reduce the cognitive load
[51:19] when looking at settings or functions.
[51:23] And finally, the new keyboard
[51:25] and search bar placement text text entry is one of those things that is
[51:31] so frustrating when something unexpected happens.
[51:34] So I love being able to support the new keyboard design,
[51:37] and when I encounter an app that still has the old one, it's becoming
[51:40] more and more apparent every week.
[51:45] So these are some of the ways that I've been building Tide Guide to feel modern
[51:49] and delightful on the latest platforms.
[51:52] Liquid Glass and the new design system have helped me bring new levels
[51:56] of interactivity and delight to the app.
[52:00] There's rightfully a lot of attention on the actual glass material part
[52:04] of the design, but the new design system is full
[52:07] of fantastic usability improvements,
[52:10] so much so that many of the changes that I've made to padding and hierarchy,
[52:14] I haven't cordoned off to just the latest OS version.
[52:19] Going through this process,
[52:21] one of the things I realized was that a redesign is certainly not required
[52:25] to adopt the new design.
[52:27] In fact, my process was more adopt and then redesign.
[52:31] Many of the best aspects come from just using the latest version
[52:34] of system components.
[52:37] I've had a wonderful time exploring what's possible with Liquid Glass.
[52:42] For me, it feels like the start of a new era of interaction with software.
[52:47] Everything is more fluid and recedes to highlight the content of an app.
[52:51] I've been thrilled with the response from Tide Guide users.
[52:55] I'd love for you to check out some of what I've shared today
[52:57] in Tide Guide. It's available on all the platforms in the App Store.
[53:01] And shout out to my family watching live
[53:04] who have been my beta testers from day one.
[53:07] Thank you. Have a great day!
[53:09] Back to Sarah.
[53:15] Well done. Thanks, Tucker.
[53:17] With that, we'll take a really quick break as we reset the stage
[53:21] for our fireside chat with Lowe’s, American Airlines, and Sky Guide.
[53:25] So we'll see you back here at 11 a.m..
[53:29] Welcome back folks.
[53:32] Come on in. Take a seat.
[53:36] Navigate back to where you were.
[53:38] Thanks for bearing with us on the quick break.
[53:42] Awesome. We're really excited to kick off this next segment with a couple
[53:46] of fireside chats. Please help me welcome our panelists to the stage.
[54:09] I am really looking forward to this segment.
[54:12] I have had the opportunity of working with all of you,
[54:15] either in the past or in workshops this summer with you and your teams.
[54:20] And that's been incredibly fun to get to know all of you.
[54:24] I think at face value, your products and solutions all seem very different,
[54:28] but you may be surprised at how much you have in common,
[54:32] one being platform prioritization and updating your apps quickly,
[54:36] and that being a core value of something internally that you've prioritized
[54:40] and care about, and another being collaboration and how you work internally.
[54:46] So I'm excited to get into everything from first impressions to implementation
[54:51] and some of your learnings.
[54:53] Let's kick this off with a brief introduction.
[54:56] I'm still Sarah.
[55:01] I'm Chris Laurel. I'm a developer and co-founder of Fifth Star Labs,
[55:05] and we're a tiny company that does one product,
[55:09] and that's the astronomy app Sky Guide,
[55:11] which you can use to Identify stars and constellations and satellites
[55:16] and planets in the night sky, and also to do things like plan
[55:19] a night of telescope observation.
[55:22] Anything related to astronomy?
[55:25] Some fans in the audience.
[55:29] Hi, I'm Moonhee Kwak, principal product designer at American Airlines.
[55:34] Our app supports entire travel journey from booking to managing trips to day
[55:41] of departure tools. I lead our digital design quality initiatives
[55:46] and recently I guided our app's iOS 26 adoption.
[55:56] And hi everyone here and everyone watching online. My name is Steve Lindgren.
[55:59] I'm a Senior Director of Product at Lowe’s. For those watching
[56:02] online that may not know, Lowe’s Lowe’s is a fortune 100 home
[56:05] improvement retailer and we operate about 1700 stores around
[56:09] the around the nation.
[56:16] And I'm Curt Clifton.
[56:17] I'm a technology evangelist
[56:18] on the Worldwide Developer Relations team here at Apple.
[56:25] All right. I want to get started by asking, rewinding the clock,
[56:29] asking about initial impressions.
[56:32] So, Steve, maybe I'll focus on you first
[56:35] and thinking about Lowe’s as like a major retailer.
[56:39] What were some of your motivations early on?
[56:41] Can you speak to your first impressions and what you thought as the design
[56:44] came out? Yeah, of course.
[56:46] So obviously first seeing it very modernized design,
[56:50] we're really excited about the Liquid Glass material brings a lot
[56:54] of interactivity and motion to the experience that we were
[56:56] really excited about integrating into our app.
[56:59] In addition to that, it really made this separation of the content layer
[57:03] and the functional layer very obvious
[57:05] and apparent to make the content really stand out. And then
[57:08] obviously as an e-commerce Experience.
[57:10] The change to search placement was really interesting to us.
[57:14] That's a core feature
[57:15] and function that our customers use inside of our app every day.
[57:18] Something that we've kind of tiptoed around,
[57:21] but seeing this new experience with search kind of pulled out from the tab bar,
[57:24] was something we were really excited about.
[57:29] Chris, maybe ask you for a follow up on what were your initial impressions?
[57:34] What did you see as the opportunity for Sky Guide,
[57:37] and maybe what worried you when you saw what we introduced at dove?
[57:41] Yeah, well, our our initial impression was, oh yeah, we're going to do this.
[57:46] This is this is cool.
[57:49] The the main focus of Sky Guide is this big animated sky view.
[57:55] And
[57:57] we could see that Liquid Glass would really bring that.
[58:03] Even more to focus. Like it would get out of the way.
[58:06] You'd have this unobstructed window to Space.
[58:10] I'd say our main concern initially was performance.
[58:15] We have this very, you know, the sky view is very needs to be smoothly
[58:18] animated. We can't have dropped frames or any stuttering.
[58:21] And we were worried that
[58:24] the Liquid Glass controls looked beautiful, but they use a lot
[58:26] of GPU, so we were worried that
[58:30] maybe that would compete for resources
[58:32] and that we wouldn't be able to get the smooth animations
[58:34] that users expect from Sky Guide.
[58:37] So we just dealt with that by prototyping right away quickly.
[58:41] Within a couple of days, we had a prototype Liquid Glass UI inside
[58:44] of Sky Guide, and we were able to verify that the animations were fine
[58:48] and the performance was going to be okay.
[58:52] And then, hey, what about you thinking about this from.
[58:55] A design perspective, specifically at American Airlines?
[58:58] What did you see as the opportunity?
[59:00] What were you excited about?
[59:01] Oh yes. The first time I saw Liquid Glass,
[59:05] it honestly felt like a whole new design language.
[59:08] It had this beautiful transparency, depth and motion.
[59:13] It made everything feel alive.
[59:16] So I was very excited to bring this new materials
[59:21] into American Airlines application.
[59:24] And from a design perspective, it opened up a new,
[59:27] fresh way to look at content,
[59:28] hierarchy and emotion in design through the depth and new materials,
[59:33] not just through colors or shapes.
[59:35] So I was very excited.
[59:38] Nice.
[59:40] So, Chris, I know we'd we talked that
[59:44] you'd been thinking about a major redesign for the navigation prior
[59:48] to the release of Liquid Glass,
[59:51] and I was wondering what you saw as the opportunity with the new
[59:53] design regarding that?
[59:56] Yeah, we had been contemplating redesign for a long time.
[01:00:01] We had this queue full of UI prototypes of of new ways to lay out our controls,
[01:00:08] and we just kept kicking it down the road.
[01:00:11] It never seemed like there was time.
[01:00:12] There was always something higher priority.
[01:00:15] But when we saw Liquid Glass, we knew we really wanted to adopt
[01:00:18] it. And that we'd have to do a lot of redesign anyway.
[01:00:22] So it was a good opportunity to to finally take that on to, you know,
[01:00:27] as long as we're doing a redesign for Liquid Glass, let's
[01:00:29] take care of all these other
[01:00:31] things that we've been wanting to take care of for a while.
[01:00:36] So I know another thing we talked about, and this is sort of a story for,
[01:00:40] for lots of apps, is having to support previous versions of the OS.
[01:00:44] And I know that's been a concern for folks with iOS 26
[01:00:48] and the Liquid Glass design system being quite a bit different.
[01:00:52] How did how did you go about tackling that implementation challenge?
[01:00:57] So our approach was actually pretty similar to what you saw
[01:01:01] in the CNN presentation, we just
[01:01:05] created a set of SwiftUI view modifiers and wrappers that would, on iOS 26,
[01:01:12] use Liquid Glass, and then on iOS 18
[01:01:15] and earlier use kind of the standard materials.
[01:01:21] I had on the post WWC task list,
[01:01:25] I had a week and a half blocked off for that porting work
[01:01:30] to support Liquid Glass
[01:01:31] or to Safari to support iOS 18. It ended up taking only a day and a half.
[01:01:36] So
[01:01:37] it was the, I don't know, the one time this year, I think,
[01:01:41] where I came in that far ahead of schedule on a development task.
[01:01:46] I. I love that observation.
[01:01:48] I predict out in the mixer,
[01:01:50] a lot of folks are going to ask how you did that in more detail.
[01:01:53] Yeah, it's not bad.
[01:01:55] Great to hear Moonhee Kwak.
[01:01:58] And I know American Airlines went through a major redesign well
[01:02:01] before Liquid Glass and iOS 26 was released.
[01:02:05] You had moved. Your primary navigation in the app was a draw from the bottom,
[01:02:10] and they had moved their app architecture to be a tab bar at the bottom.
[01:02:13] Could you tell us a little bit about the decision making
[01:02:15] there and the thinking around the new design?
[01:02:20] Sure. It
[01:02:23] it positioned us really well.
[01:02:25] We went through a major redesign from Q3 last year into early this year,
[01:02:30] and we focused heavily on transitioning from from custom components
[01:02:34] to native ones, using SwiftUI
[01:02:38] that that wasn't just a technical upgrade.
[01:02:41] It became the perfect foundation for this Liquid Glass adoption.
[01:02:47] We already unified our design system and component architecture.
[01:02:51] We could quickly explore this iOS 26 new materials.
[01:02:56] So that groundwork really sped up our process
[01:02:59] and the adoption. Yeah. Great timing.
[01:03:03] I love that idea of of being set up to prototype.
[01:03:06] Like let's play with the tools a little bit. Let's see what
[01:03:08] we've got to build with.
[01:03:10] So I know in the Lowe’s app, Steve,
[01:03:13] one of the architectural sort of structural changes you made was moving search
[01:03:17] to the bottom of the screen.
[01:03:19] And that's a challenging thing to convince leadership of a change
[01:03:23] of that magnitude. Can you talk a little bit about how you
[01:03:25] how you made that change in the Lowe’s app?
[01:03:26] Yeah. Of course. So it was definitely a big departure for us.
[01:03:30] Search placement has been in the same spot forever in the Lowe’s app.
[01:03:34] It's consistent with what we have on Lowes.com and mobile,
[01:03:37] web and desktop. So kind of introducing that change was definitely jarring
[01:03:41] for our leadership. What we did first was just start with education.
[01:03:46] It's one thing to assume that everyone knows of all the changes coming
[01:03:48] in iOS 26, but we want to make sure that they were able to see
[01:03:51] and feel what that looked like in the betas,
[01:03:53] and then also show them that this is the experience that customers
[01:03:56] will see across Photos and App Store as they start to use their device.
[01:03:59] So just a common pattern that we wanted to also kind of bring into our app.
[01:04:04] We also started to frame the opportunity that this brought.
[01:04:06] Like I said before, search is a critical component of our app.
[01:04:10] That is where most of our customers are going to find products,
[01:04:13] and this just makes search more prominent and visible across
[01:04:15] every view of the app.
[01:04:17] So whether on a different tab or a different child view,
[01:04:19] search is always in the same placement. And like LTK mentioned,
[01:04:23] we're seeing really positive results there so far.
[01:04:27] And then just really kind of easing the minds of our leaders
[01:04:30] with just having a roll like a rollback plan.
[01:04:34] We were very clear on Do No Harm.
[01:04:37] We didn't want to obviously impact people being able to search inside
[01:04:40] of our app
[01:04:42] and just being able to kind
[01:04:44] of transition back to our original search placement. Should we see any issues
[01:04:48] with the the change in search.
[01:04:51] You kind of alluded to this, but how have the initial results been?
[01:04:54] Yeah, yeah. So far so good.
[01:04:56] So I'm happy that we have I'm happy that we haven't had
[01:04:59] to use that rollback plan, which is great.
[01:05:01] We have definitely done no harm.
[01:05:03] So far. We've seen millions of our customers start
[01:05:06] to use the new experience obviously still early in the adoption curve
[01:05:10] but directionally positive.
[01:05:12] So we're really excited about that.
[01:05:14] Excellent. I'm glad to hear that. So Chris,
[01:05:16] I know Sky Guide also moved search to the bottom.
[01:05:20] Can you talk a little bit about about that decision and how
[01:05:22] that sort of aligned with the rest of the app?
[01:05:25] Yeah, the the fact that Apple was moving the default position of search
[01:05:29] to the bottom was, was a triggered a fairly big redesign.
[01:05:34] I mean, we'd kind of known that we wanted to move more of our user interface.
[01:05:40] To the bottom of the screen, we had a couple buttons at the top, and
[01:05:45] they're a little hard to reach with one hand.
[01:05:48] People are often using Sky Guide with their hand outstretched, trying
[01:05:52] to Like identify stuff in the sky.
[01:05:54] And so that second hand is often not available.
[01:05:58] So if we can move everything to the bottom
[01:06:00] and you can drive it one handed with your thumb.
[01:06:04] That's that's just a big usability improvement.
[01:06:07] And having search down there was was one part of that.
[01:06:13] Moving
[01:06:15] from panels with a close button in the top nav bar position,
[01:06:21] we moved from that to sheets for our settings and stuff
[01:06:24] so that you can just swipe down anywhere to dismiss those.
[01:06:27] That was another part of the move
[01:06:30] to a
[01:06:32] putting UI on the bottom.
[01:06:34] And then we took some of the buttons that were at the top of the screen,
[01:06:36] our time controls and our AR toggle.
[01:06:41] And we moved those from the top to the bottom, which makes
[01:06:43] them more accessible and also just makes the app feel a little better.
[01:06:47] The skies wide open, there's no UI getting in the way.
[01:06:51] It's all down at the bottom, concentrated.
[01:06:53] I love that aspect of it.
[01:06:54] The control. Anchor the app and then the universe is out there.
[01:06:58] Yeah. And ergonomically, as you mentioned, it's just much
[01:07:00] more comfortable and feels really cohesive.
[01:07:02] Definitely encourage folks to check it out because the those controls
[01:07:05] that you've designed at the bottom, the Liquid Glass interaction,
[01:07:08] it just feels really smooth and it's really nice.
[01:07:11] So definitely worth trying after this discussion if you can.
[01:07:16] And this brings us to talk about a topic that has come up
[01:07:19] quite a bit, which is branding.
[01:07:21] I mentioned it briefly in the intro presentation how we think
[01:07:23] about branding moving into the content area.
[01:07:26] But a few interesting things with you all have come up that I
[01:07:28] want to dive into. Moonhee Kwak American Airlines specifically,
[01:07:32] one thing we see we saw in your iOS 14 app was, you know,
[01:07:36] your American Airlines logo in the top toolbar
[01:07:40] and how you've shifted the decision for iOS 26. Could you
[01:07:43] walk us through that thinking?
[01:07:45] Sure. Originally, our header had a background and it held the logo,
[01:07:50] but with updating to iOS 26 toolbar,
[01:07:53] it has transparent background and has scroll edge effect.
[01:07:57] So as you scroll, the logo started to overlap with the content
[01:08:01] and it was causing the legibility issue.
[01:08:05] So that's when we asked ourselves does the logo really need to be front
[01:08:10] and center all the time?
[01:08:11] And we decided it didn't.
[01:08:14] We wanted the experience itself to feel like the brand,
[01:08:17] so letting the logo scroll away was intentional.
[01:08:20] It starts, users focus from the brand
[01:08:23] and as user scrolls it naturally shifts to the content and their journey.
[01:08:29] Yeah, it's a really nice. It's such a subtle thing, but it's really
[01:08:32] nice. We, in working with teams,
[01:08:34] always say people know what app they're in. They don't need
[01:08:36] to be constantly reminded with logos all over the place.
[01:08:38] So it's a really nice and refreshing to see that it's there on the first tab,
[01:08:43] and then it scrolls away with the content area.
[01:08:46] Another thing that you had reconsidered from a design
[01:08:49] perspective was your app icon, which was fun.
[01:08:51] Could you tell us a little bit about the differences and the thinking
[01:08:54] through the design process there?
[01:08:56] Sure. I was fortunate to be invited to Apple's Liquid Glass workshop,
[01:09:01] and during the session I started experimenting with our American Airlines logo.
[01:09:07] If you're familiar with it's an abstract eagle shape.
[01:09:10] It has two wings, one on top and one below.
[01:09:13] And I extended the bottom wing slightly so it could overlap with the beak.
[01:09:18] And it created very interesting see through effect.
[01:09:23] But when I got back and checked with our brand and legal teams,
[01:09:27] of course it didn't get approved.
[01:09:30] Relatable
[01:09:32] because I've distorted our original logo.
[01:09:36] So I went back to the drawing board
[01:09:38] and started to think about how this glass layer
[01:09:41] and light could reinterpret American Airlines logo
[01:09:44] in more Modern and elevated way.
[01:09:48] So I dissected our logo into four groups and played around with lighting
[01:09:54] and different shadow options in Icon Composer.
[01:09:58] So the result was subtle,
[01:09:59] but it reflected both Apple's new design language
[01:10:03] and American Airlines the brand's identity of air and motion.
[01:10:08] It's really nice. It's subtle.
[01:10:10] We have them pulled up here just for for reference, to see at a larger scale,
[01:10:14] but I think it was a really nice redesign.
[01:10:16] Lots of thoughtful considerations as you played around in Icon Composer,
[01:10:19] which is really fun to see.
[01:10:21] Steve, for Lowe’s thinking about branding.
[01:10:25] When I think of the Lowe’s app, I think of that solid blue top
[01:10:28] toolbar that's such a, you know,
[01:10:31] reminiscent of the brand that it's a really nice high contrast blue.
[01:10:35] It looks great, but it's now moved into the content area.
[01:10:37] Could you tell us about that decision?
[01:10:39] Yeah, so we were really intentional about how we approached that.
[01:10:42] Our blue is very recognizable.
[01:10:44] Our logo is very recognizable.
[01:10:46] And just with the change we're making with search, we wanted
[01:10:49] to make sure that the front door to the app felt consistent
[01:10:52] and intentional as it was in iOS 18. So yeah, similar to American Airlines,
[01:10:56] we made a decision to move it into the content layer.
[01:10:59] You still have that very, you know,
[01:11:01] familiar look when you launch the app of seeing the blue bar
[01:11:04] there. But as you scroll, it disappears and the content becomes center stage.
[01:11:10] And this is something that we kind of made an intentional
[01:11:12] decision across all of our root tab views.
[01:11:15] So every tab that you go to, you'll see the blue bar that you've seen
[01:11:18] across our app for for a long time now.
[01:11:21] But on the child views we've made an intentional decision to remove it.
[01:11:26] So as I get into these experiences where I'm going into more
[01:11:29] of a browse and discover sort of experience on our product list,
[01:11:32] Pages and our product detail pages, we've completely removed the blue bar.
[01:11:36] We are deferring all of the screen real estate to the content to kind
[01:11:40] of stay aligned with what iOS 26 has brought forward
[01:11:44] with the new design language, and it was really a good balance
[01:11:46] of familiarity with also introducing some of the modern elements
[01:11:49] of the new design system.
[01:11:52] Especially in those detail views. I imagine you get quite a bit
[01:11:54] of room back, not letterboxing the content on the top
[01:11:57] and the bottom with these solid bars, but instead giving back some
[01:12:01] of that scrollable view to your content.
[01:12:04] So I think that's a really nice decision.
[01:12:10] I'm so on the on Sky Guide.
[01:12:13] Chris, I'm wondering.
[01:12:17] How you think about branding.
[01:12:19] I suspect it's different than American Airlines or Lowe’s,
[01:12:23] where the apps are part of a larger corporation.
[01:12:26] So so what is your approach to branding in Sky Guide?
[01:12:30] Well, I want to start out, I want to steal something that Mike
[01:12:33] stern was saying. I overheard him say yesterday, which was that for Sky Guide,
[01:12:39] the brand is the app itself, right?
[01:12:41] Because there is no other product. So we don't have a lot of overt
[01:12:45] branding within the app.
[01:12:48] So
[01:12:50] my co-founder, Nick and I have kind
[01:12:51] of a shared esthetic about like what Sky Guide looks like, and then
[01:12:57] we just sort of have an understanding about that.
[01:13:00] And then
[01:13:01] I guess the brand of Sky Guide would be the user experience
[01:13:06] delivering a good user experience.
[01:13:07] So that's things like smooth animations,
[01:13:12] responsive controls, really attractive images,
[01:13:16] and just an overall attention to all the small details.
[01:13:20] There's actually a callback to a question earlier when we were
[01:13:22] talking about performance.
[01:13:24] Like that's a piece of your experience as people expect your app
[01:13:26] to run smoothly, to be able to pan across the night sky and not drop frames,
[01:13:31] but be able to be really immersed in the experience. And that's
[01:13:34] something that is an extension of the app and your identity.
[01:13:37] What I love about that is that it broadens the topic of branding beyond just,
[01:13:42] you know, color or typography,
[01:13:44] but it also is the experience and the quality that you're getting.
[01:13:49] So I want to talk a little bit about custom controls,
[01:13:54] and maybe we'll start with you, Mohini in American Airlines.
[01:13:58] You have a custom segmented control for your trips tab.
[01:14:02] And I'm wondering how and why you decided to use a custom control there.
[01:14:07] Sure. We needed two stacked segmented controls,
[01:14:11] one for navigation and one for task specific action.
[01:14:15] So we wanted to create a clear hierarchy.
[01:14:18] We use the native control for the task
[01:14:21] and created custom component for the navigation.
[01:14:25] I found great reference in Apple's Photos app, but that API wasn't available
[01:14:32] and we also needed a notification badge,
[01:14:35] so we mimicked mimic the size and behavior
[01:14:38] and created custom components that gave you user familiar
[01:14:42] and intuitive experience right away,
[01:14:44] while staying flexible for the future enhancements.
[01:14:48] Great. And Chris, I know Sky Guide
[01:14:52] also has some custom components,
[01:14:54] and in particular you're deploying that across iOS and iPadOS.
[01:14:59] So I wonder what your development process is like doing custom controls
[01:15:03] and supporting both platforms.
[01:15:05] So we
[01:15:07] our primary target is is iPhone.
[01:15:09] So we kind of start there.
[01:15:12] But we care about iPad a lot too.
[01:15:14] And we always have that in mind when we're doing our design.
[01:15:17] And what we try to do is.
[01:15:22] Always
[01:15:24] come up with a design that we is iPhone first,
[01:15:27] but we know Will will work
[01:15:28] on the iPad without just delivering a scaled up phone app on the tablet.
[01:15:35] So what we landed on is
[01:15:39] something very similar to what Apple Maps does, which is we have portrait mode,
[01:15:44] iPhone UI kind of embedded in a sheet on the left side of the screen,
[01:15:49] and then the sky view is visible simultaneously all the time,
[01:15:53] so that when you're adjusting settings, you can see
[01:15:57] the effect right away on that sky view.
[01:16:01] The one I'm going to make another feature request to, which is that.
[01:16:09] The side sheet is is not a native control in iPadOS right now.
[01:16:15] So I love that maps uses it and it's a great paradigm.
[01:16:19] We'd love to see that become supported out of the box.
[01:16:23] As the technology evangelist representing SwiftUI I have,
[01:16:26] I have some points to take back to my colleagues
[01:16:28] in engineering, some of whom might be in the room.
[01:16:33] Excellent. So you mentioned, Chris,
[01:16:36] that the Sky Guide team is is is you and Nick,
[01:16:40] how do you prioritize design and development to work together?
[01:16:45] Well,
[01:16:46] we actually have a we have a third person. So that's Jenny,
[01:16:49] who is an astronomer who lives in Wales and writes our astronomy articles,
[01:16:55] and that also contributes some design and feature ideas.
[01:16:59] And then Nick and I,
[01:17:02] we both live in Seattle and we have a co-working space with two adjacent desks.
[01:17:06] So,
[01:17:09] you know, we're in the same room and we can just bounce ideas
[01:17:11] off each other really easily.
[01:17:14] So and we go out to lunch and have coffee
[01:17:16] and we fiddle with the priorities on our task board.
[01:17:21] So, you know, because we're such a small team
[01:17:25] and Nick and I are in the same physical space, we're pretty nimble.
[01:17:30] I enjoyed in the in the workshop,
[01:17:32] seeing that working space transferred into our lab for three days
[01:17:36] and you can see how well you work together.
[01:17:39] Yeah, it's fun to see that
[01:17:40] and kind of the dream, although I imagine it's different at big companies.
[01:17:44] Not that I would know. Steve, what has that been like at Lowe’s?
[01:17:48] Curious about decision making,
[01:17:50] how you all were able to move so quickly and have Lowe’s available on day one?
[01:17:55] How did you make that happen? Very different than.
[01:17:57] Than Chris with three people.
[01:17:59] Lowe’s has 300,000 associates, so a bit different.
[01:18:02] We try to emulate that actually like kind
[01:18:04] of how Chris and Team run that with a small team. That's
[01:18:07] exactly how we stood this up as well.
[01:18:09] So we had a small empowered product team of really three core members
[01:18:13] on product, UX and engineering,
[01:18:16] and we just empowered them to kind of drive forward. We gave loose directions.
[01:18:20] So you'll see in our app that we put really our primary focus
[01:18:22] on the functional layer to start,
[01:18:26] but weren't overly prescriptive with the team.
[01:18:28] This is the direction to go and kind of go and solve those problems.
[01:18:33] So yeah, just kind of trying to replicate that small startup
[01:18:35] mentality inside of a large enterprise was something that was really
[01:18:38] great. And then that team kind of continued onward to kind
[01:18:42] of evangelize across the rest of our product team.
[01:18:45] So they took the lead
[01:18:46] on making the definition of these broader global changes, went out to all
[01:18:49] of our other digital product and business partners
[01:18:52] and evangelize that out to them,
[01:18:54] showed them they really deferred to writing code
[01:18:57] and showing them what it looked and felt like on device.
[01:19:01] So again, yeah, trying to copy what Chris and team are doing
[01:19:03] over at Sky Guide. Over at Lowe’s.
[01:19:06] Excellent. American Airlines also a big company.
[01:19:11] How did how did you get alignment
[01:19:12] on decision making across all the teams working on different areas of the app?
[01:19:17] Yeah, that's a great question.
[01:19:20] The alignment came from the shared experience, literally.
[01:19:23] We recreated a setup from the Liquid Glass workshop that I joined.
[01:19:28] Developers and designers were sitting next to each other side by side,
[01:19:31] and we were building and experimenting together.
[01:19:36] And instead of debating for abstract ideas,
[01:19:40] we tested in real time
[01:19:42] so that hands on collaboration really helped us making faster decisions.
[01:19:47] And to support the rollout of iOS 26,
[01:19:50] we spent some time educating teams on new features,
[01:19:55] Liquid Glass and human interface guidelines.
[01:19:59] So that actually helped everyone understand not just what changed,
[01:20:03] but why it mattered. And also we tackled updating our digital global.
[01:20:13] Actually, we updated the system level components first in our app design system
[01:20:17] and then zoomed out to make sure the changes were aligning
[01:20:21] with our global digital design system.
[01:20:24] Then.
[01:20:26] So pivoting to sort of impressions and now that that it's out there.
[01:20:32] Right. We've shipped maybe I'll start with you, Chris.
[01:20:37] What's initial feedback been like on your new controls?
[01:20:41] Have you had to make changes as as it's rolled out?
[01:20:44] And how do you go about prioritizing the feedback that has to come
[01:20:47] with any change? That's a lot.
[01:20:49] Okay.
[01:20:52] Yeah. So the feedback has been
[01:20:56] has been primarily positive.
[01:20:58] And we get people calling out the new Liquid Glass design specifically
[01:21:02] as something that they they enjoy.
[01:21:06] But, you know, we've been developing Sky Guide for 12 years.
[01:21:09] And so we know that every time there's a big redesign,
[01:21:13] you're going to get people that are upset and some of them are upset just
[01:21:17] because something changed. Right?
[01:21:19] So.
[01:21:22] We just,
[01:21:24] you know, respect that. Like, we understand that people
[01:21:29] they like the familiar. You know, the app has been working
[01:21:31] one way for a long time and, and we've and we've changed it.
[01:21:35] We've put the controls in a different place.
[01:21:39] So we just try to keep a thick skin.
[01:21:41] We go through our support mail and, you know,
[01:21:43] look at those negative bits of feedback
[01:21:46] and try to understand what the users are asking for.
[01:21:52] And there's an art to it.
[01:21:54] There's.
[01:21:57] We don't just
[01:21:59] implement whatever change the user is requesting.
[01:22:03] We'll try to understand what what the what that request is really about.
[01:22:07] What is what is the task that the user wants to accomplish.
[01:22:11] And.
[01:22:14] What can we do to make that task simpler?
[01:22:17] And and the solution, the approach to that task?
[01:22:20] How can we make it more discoverable as well?
[01:22:24] What was the last part of the question?
[01:22:27] Okay.
[01:22:29] Yeah, I think that's that's so interesting because
[01:22:33] any change is going to provoke feedback.
[01:22:35] And and that's really an opportunity
[01:22:37] to hear through that feedback what folks are doing.
[01:22:40] And I just love your your thinking of that as an art.
[01:22:43] I think that's a great way to think of it. So, Steve,
[01:22:46] I'm turning to you next from your initial impressions attending the workshop,
[01:22:52] what are some of the organizational lessons that you've learned
[01:22:55] adopting the new design,
[01:22:57] and is there anything you can take forward to subsequent releases?
[01:23:00] Yeah, no, for sure. Like I mentioned,
[01:23:03] the small small team is is really important
[01:23:05] and kind of having them serve as being accountable
[01:23:08] but also as evangelists for what we're trying to build.
[01:23:12] We deferred to action.
[01:23:14] So it can be overwhelming when you're,
[01:23:16] you know, you see this massive change that Apple is introducing.
[01:23:18] Like I said, we started with the functional layer.
[01:23:20] There's still a lot of work to do in the content layer,
[01:23:22] but starting somewhere was kind of how we moved forward
[01:23:25] and writing code as much as possible and showing that to people, right?
[01:23:28] So instead of just using static screenshots or things like that,
[01:23:32] here is the latest builds.
[01:23:34] Go and use and test that. Like you said with the workshop as well,
[01:23:38] we started early with building and integrating the iOS 26 SDK
[01:23:42] so that we were able to get feedback from Apple.
[01:23:45] Designers and engineers use that momentum internally to continue
[01:23:49] to drive it forward. And yeah,
[01:23:51] just just just really defer to getting things started.
[01:23:55] Yeah, yeah. Putting prototypes in people's hands.
[01:23:59] Super super powerful.
[01:24:00] Yeah.
[01:24:02] Moonhee if you were to give anyone in this audience
[01:24:05] who maybe had some is a designer and would benefit from some advice
[01:24:10] or some of the lessons that you've learned redesigning American Airlines
[01:24:14] design system to work with iOS 26. What would that be?
[01:24:17] Anything you'd like to share?
[01:24:19] Sure. If you're integrating the new design in your app,
[01:24:23] I'd say start by understanding the why behind the Liquid Glass.
[01:24:28] It's not just a visual trend, it's about creating the depth, focus,
[01:24:33] and emotional connection.
[01:24:35] Don't use it just because it's new.
[01:24:37] Use it where it actually has meaning.
[01:24:40] And also when design and engineering explore together,
[01:24:45] that's where the magic happens.
[01:24:47] And that's how we move beyond design,
[01:24:49] trend and build experiences that truly resonate.
[01:24:55] That's really great feedback.
[01:24:57] That is where the magic happens. Great advice.
[01:25:00] Well thank you all. We will wrap up this fireside chat.
[01:25:03] Appreciate your time. We appreciate all of the hard work that you've put
[01:25:05] into your apps. And and thank you for the feedback too.
[01:25:08] It's heard from Curt and I,
[01:25:11] so can we please get a round of applause for these amazing panelists?
[01:25:21] And next up, we'll have leaders from the Apple design team.
[01:25:29] Thank you. It's great to be.
[01:25:31] With you today. That was fantastic.
[01:25:33] And it's going to be a tough act to follow, but we're going
[01:25:35] to try our hardest. So I on the design evangelism team
[01:25:40] and it's my pleasure to bring on stage our Apple design team.
[01:25:45] And we're going to talk a little bit about some of the work
[01:25:47] that went into designing Liquid Glass in the new design system.
[01:25:50] So if you're welcome, my colleagues, to the stage.
[01:26:00] All right. So let's start with a couple of introductions here.
[01:26:04] Sitting to my left is Lance Wilson and we have Caroline Cranfill
[01:26:08] and Bobby Martin, all three of whom are design leads on the design team.
[01:26:12] And we're deeply involved in this, this big redesign.
[01:26:16] So I thought where we would start is really from the beginning,
[01:26:20] the most basic thing.
[01:26:21] This was a big undertaking to redesign all of our platforms at once.
[01:26:26] A significant change,
[01:26:27] and doing something like that was required a lot of energy,
[01:26:30] I think a lot of time.
[01:26:32] And so, you know, it had to be motivated by something quite important, I think.
[01:26:37] And so I was wondering if you all could talk to some of the aspirations
[01:26:42] and the opportunities that we were trying to realize with this effort.
[01:26:46] Sure. Well, good to see everyone.
[01:26:48] Thank you. The this year we created a unified design language.
[01:26:54] And as we look at how all of Apple's products are being used
[01:27:00] and users are really seamlessly moving between phone and pad and Mac and back
[01:27:06] and forth, we felt like it was
[01:27:07] so important to actually bring the visual language even closer together
[01:27:12] and making it more consistent across the board.
[01:27:15] And so as we started to look at that, we we thought about things like fluidity.
[01:27:21] We with Dynamic Island,
[01:27:23] when we introduced that and the way that that dynamic dynamic quality is back
[01:27:27] and forth and the way that moves, as well as the immersive experience
[01:27:31] with Vision Pro, I think these were all really key elements
[01:27:35] that inspired this holistic language that we introduced being Liquid Glass.
[01:27:41] And just as it is in the name,
[01:27:44] there's a clarity that is allowing for users to get straight to the content
[01:27:50] in ways that they haven't before.
[01:27:52] And so this unified design language across Apple products
[01:27:55] hopefully makes everything a lot easier and quicker
[01:27:58] and more ergonomic and easier to use.
[01:28:02] Yeah.
[01:28:03] Yeah. Another motivation was responding to the way in
[01:28:07] which our hardware has evolved over the last decade,
[01:28:11] our phones have gotten a lot larger,
[01:28:13] the bezels of the displays have gotten thinner,
[01:28:16] and if you look at the previous material of the interface,
[01:28:21] it was continuing to expand.
[01:28:23] And with the increase in size in the products,
[01:28:26] and that expansion was occluding more and more of the content beneath it.
[01:28:31] And so we wanted to create that much more immersive experience
[01:28:35] and really reduce the footprint of the interface
[01:28:38] so that the content could be much more immersive.
[01:28:42] Cool.
[01:28:45] Switching gears a little bit, one
[01:28:46] of the things that I love about design is that it's it's really
[01:28:50] about experimentation, right?
[01:28:51] It affords the space for us to try out new things, try out new ideas.
[01:28:55] Sometimes those ideas are great and sometimes they don't pan out so well.
[01:29:00] We realize that through the process.
[01:29:02] And I'm wondering, maybe, Lance,
[01:29:05] if you wanted to speak to a little bit of some of the early concepts that
[01:29:09] in execution were abandoned.
[01:29:12] Yeah. So our process involves a lot of meticulous iteration,
[01:29:19] and we challenge ourselves to explore the limits of an idea
[01:29:23] and the limits of what's familiar and comfortable.
[01:29:27] And
[01:29:29] for everything that we do ship,
[01:29:31] there are dozens of sketches and prototypes that we don't.
[01:29:36] And but through that that process,
[01:29:39] we identify it's the it's the learnings from that
[01:29:43] and the conversations from that, that fuel the creative process.
[01:29:48] One example of something that we explored naturally was
[01:29:52] in unifying the design language of the platforms,
[01:29:57] bringing elements of one platform to another.
[01:30:00] And sometimes that worked quite well.
[01:30:03] But one of the things we tried was bringing the colored
[01:30:06] toolbar elements from iOS to Mac OS.
[01:30:10] And what we found is that due to the number of controls present on screen
[01:30:14] at once, the density of Mac OS, the multi-window environments,
[01:30:19] that the color became a little too prominent on the Mac.
[01:30:23] And then we actually discovered that bringing the more
[01:30:26] monochromatic controls from Mac OS back to iOS provided
[01:30:30] for a more immersive experience there,
[01:30:32] and was more compatible with Liquid Glass.
[01:30:35] And also exploring more ergonomic designs.
[01:30:39] We. We also tried alerts to be bottom aligned on the on the screen,
[01:30:44] and in practice we're like, well,
[01:30:47] maybe actually alerts are supposed to be used
[01:30:49] for something that's important and we want you to pause.
[01:30:51] And maybe that should stay centered.
[01:30:54] So we kept them.
[01:30:58] There's a there's a sort of corollary to this
[01:31:01] of the things that you tried that didn't work out. And then
[01:31:03] sometimes these things,
[01:31:04] when you start at the beginning, you have no concept that you'll
[01:31:07] discover along the way.
[01:31:09] Were there any happy surprises throughout the process of doing this work?
[01:31:15] I think one might have been because the material is so dynamic and complex
[01:31:21] and across so many platforms.
[01:31:23] We actually had a lot of teams make the conscious decision
[01:31:26] to go away from a lot of custom UI and adopting more frameworks.
[01:31:31] And so I know I enjoy that being a frameworks designer.
[01:31:35] And Mike, I think you do too, because I think that is going
[01:31:37] to mean our frameworks are going to be more tested
[01:31:41] and will help us
[01:31:43] be get more things for free as our products continue to evolve.
[01:31:48] But I also, I think just the teams really enjoyed the time
[01:31:50] back and being able to spend their time on what I call their special sauce.
[01:31:55] Like, what is the thing that's going to make your app special
[01:31:58] and spending your time
[01:31:59] and energy there versus recreating the frameworks in our custom.
[01:32:03] I mean, our native controls.
[01:32:05] Yeah.
[01:32:08] With designing across multiple platforms,
[01:32:12] we have there's clearly with this redesign,
[01:32:15] a big intention of unifying as best we could.
[01:32:18] We just talked about that a little bit a second ago.
[01:32:21] But yet there are differences that remain
[01:32:24] and we have different types of devices.
[01:32:26] Watch is different than an iPad, different than a mac. And
[01:32:29] so how does the team think through where
[01:32:32] to strike that balance between having that degree of familiarity
[01:32:35] and consistency, where versus making some really like device
[01:32:40] specific optimizations?
[01:32:45] I don't know,
[01:32:47] Lance, if you want to take that one.
[01:32:48] Sure. So we we want to create experiences that are familiar
[01:32:53] as you move between our products.
[01:32:56] And
[01:32:58] one of the ways in which we did that this past year was bringing
[01:33:03] the window controls from Mac OS to iPad.
[01:33:09] And while the shape of controls may be shared between multiple products,
[01:33:16] and the relative placement may have things in common,
[01:33:19] the precise the nuances
[01:33:21] and the precise metrics of those controls are tailored
[01:33:25] to the individual devices based on the screen size, the density,
[01:33:32] and the primary input method.
[01:33:34] So on iPad, which is touch first,
[01:33:37] we optimize the size and the behavior of the controls
[01:33:40] for a touch first experience.
[01:33:46] This is going to be rapid fire. I'm realizing like time is flying
[01:33:49] by here. So just like let's switch topics a little bit.
[01:33:52] One of the things that I think I know
[01:33:54] to have been quite challenging is Apple's a big company.
[01:33:58] There's a lot of different teams
[01:34:00] and we were moving pretty quickly throughout this process. And Caroline,
[01:34:04] this might be for you because, you know,
[01:34:06] as the design systems that that focus that you have,
[01:34:10] what were some of the challenges of working across the company to to sort
[01:34:14] of educate and and deploy this design system in all the different platforms
[01:34:20] and apps that we have?
[01:34:21] Yeah, collaboration challenges were significant where I like
[01:34:27] to say building a plane and flying it at the same time.
[01:34:31] So lots of moving parts
[01:34:32] and needing to collaborate with a couple hundred designers
[01:34:37] and a few thousand engineers seems like a lot of people,
[01:34:40] but also it's not a lot for the amount of change that we were doing.
[01:34:46] And so like the work quickly became a lot.
[01:34:48] There's a lot of moving parts
[01:34:50] and dependencies on teams that was outside of your control of
[01:34:54] when they were going to be able to have their part done.
[01:34:58] And so it really
[01:35:00] it required a lot of coordination and constant communication.
[01:35:04] And you know, quickly with a like a a size of a change like this,
[01:35:09] like it could have become very chaotic and or stalled.
[01:35:13] But I actually think it was a good mess
[01:35:16] because it helped us find new ways of working to stay in sync.
[01:35:23] And like some of the apps we're talking about today,
[01:35:25] like we had some new processes that we're still continuing today with,
[01:35:30] like alignment meetings where we actually had the the frameworks designers
[01:35:35] and the frameworks engineers and the app designers
[01:35:38] and the app engineers all sit down together and really go through the designs.
[01:35:44] And we were very clear, like,
[01:35:46] what will frameworks be able to support and what will they not?
[01:35:49] What will you get for free? What will you not? What questions might you have
[01:35:53] on how to implement it or what request might you have?
[01:35:58] And so coming out of those meetings,
[01:36:00] we were able to be able to do be heads down in the development weeks,
[01:36:06] being able to be focused.
[01:36:07] Everything was actionable to really make the most of that time.
[01:36:12] And then also like Co-locating
[01:36:14] with something that we did a lot physically through the development, designers
[01:36:19] and engineers were sitting next to each other really looking at it in the build
[01:36:24] before or before it was submitted to the build, because
[01:36:27] actually the materials were kind of hard to replicate in our design tools.
[01:36:30] And so our designs were like, this is what it will look like,
[01:36:35] but let's look at it in the build and see how it looks and feels.
[01:36:41] Yeah.
[01:36:43] Yeah. So I just one more thing is like, I think what was really
[01:36:47] powerful was having such a large group of people aligned on a common vision.
[01:36:54] It actually felt like the even if it was fast paced and a little messy,
[01:36:59] that it had a very positive momentum.
[01:37:03] That really helped us solve a lot of hard problems.
[01:37:06] There was a lot of late nights, a lot of friendships, a lot of trust built.
[01:37:10] And so it was really that mess was something to harness.
[01:37:13] It felt so important and everybody was really aligned to this greater vision.
[01:37:18] So it was great to be able to collaborate in that way.
[01:37:20] Yeah. And I mean, it was intense.
[01:37:22] You know, there's shout out to Slack, by the way.
[01:37:25] There's like that was indispensable.
[01:37:29] There was a couple channels with a couple thousand people in it.
[01:37:32] A lot of questions, a lot of answers.
[01:37:34] A lot of answers. And very helpful.
[01:37:36] Also, just for the human interface guidelines,
[01:37:39] like actually to sort of observe the initial set of questions and thoughts
[01:37:44] and perhaps maybe misconceptions and, and desires,
[01:37:47] so that that really translated very well into that.
[01:37:51] So when people think about Liquid Glass,
[01:37:54] and I think this was in some of the sessions before, like there was a focus
[01:37:57] on the kind of kinetic aspect of it too.
[01:38:00] I mean, I think, I think often people see the glass and it's more
[01:38:02] about the visuals, but so much of it is actually about how it behaves
[01:38:06] and responds to touch.
[01:38:08] And Bobby, I wonder if you want to talk a little bit about
[01:38:10] how you think about that.
[01:38:12] Maybe as as folks here are in the process of or maybe haven't yet started,
[01:38:17] but will start to think about implementing Liquid Glass.
[01:38:20] Sure. What should people keep in mind?
[01:38:22] Well, I'm glad you mentioned touch because that was
[01:38:25] so important to the design language.
[01:38:28] You can see how the the
[01:38:31] the circles, the concentricity, how that aligns with the hardware itself.
[01:38:35] But it's also very much delivered,
[01:38:38] made to be able to make it very easy for people to engage with.
[01:38:42] And so as we look at movement, there's a real seamlessness designing the,
[01:38:49] UI and the Motion and the animation of that UI together was really key.
[01:38:55] So there's this lovely quality of the in the, in the narrative of,
[01:39:00] of of liquid and glass when you touch a thing
[01:39:04] and how it easily will pop up a menu very seamlessly.
[01:39:08] So that fluidity that we've had at the core of Apple UI for, for many,
[01:39:13] many years has now really come to life in this more, even more dynamic way.
[01:39:18] In some ways, a there's a there's a wittiness to it as well as a soulfulness.
[01:39:25] And so I think that warmth and vitality is, is really key to both the UI.
[01:39:31] But as you are creating the work that you're doing,
[01:39:34] as you're creating the products that you have,
[01:39:36] really keeping in mind how seamless the user's experience would be from touch
[01:39:43] to to selecting, to inputting As well as the precision that you would get
[01:39:49] when you are even working with with sliders and other types of controls,
[01:39:53] because now we have this new clarity.
[01:39:55] So there's a great opportunity to be able to really lean into that and,
[01:40:00] and not just thinking about something as,
[01:40:03] as the way that it looks or the way that it, it, it stands when it's static,
[01:40:07] but how that, that movement can,
[01:40:10] can really move from the users across the screen.
[01:40:13] And the way that is, is really helpful.
[01:40:16] We also had a a refresher from biology class.
[01:40:20] It's called mitosis and meiosis.
[01:40:23] When these things are coming together or materialization and dematerialization
[01:40:28] and morphing. So it was kind of fun.
[01:40:30] I think I think that goes back.
[01:40:31] There's just a liveliness right.
[01:40:33] So, so kind of going back to biology
[01:40:36] and we had to we had to open these dusty textbooks and,
[01:40:40] but going back to biology and seeing how at the core
[01:40:45] how that works and how we can bring that to this interface that feels alive.
[01:40:49] I think that was really fun.
[01:40:50] Yeah. One of the things that the glass Liquid Glass enabled is for a button
[01:40:55] to morph directly into a menu, right?
[01:40:58] And we're always interested in making the products even easier to use.
[01:41:03] And
[01:41:05] in part that's with regard for the phone ergonomics.
[01:41:08] And so rather than having to adjust your grip up to the top of the phone,
[01:41:14] tap a button, then readjust your grip again to relocate down to the bottom
[01:41:18] of the display to complete a follow up action associated with that button.
[01:41:23] Having Liquid Glass be able to morph those controls
[01:41:27] into those menus just made the interface much more ergonomic and easier to use.
[01:41:32] Yeah, which is key. Yeah, it's all about ergonomics, human factors.
[01:41:36] In the context. Like puts context into the menus.
[01:41:39] Yeah. Sorry.
[01:41:43] I you know, aspect. How's this for a segue aspect of animation
[01:41:47] and morphing is size.
[01:41:49] And I wanted to talk a little bit about there's sort of a rationalization
[01:41:53] and a refactoring and some adjustments to the size of components,
[01:41:57] sort of across the board.
[01:41:58] And I was curious, you know,
[01:42:00] what informs our thinking about the ultimate choices
[01:42:04] to say this should be 44 points or this should be 48 or 52
[01:42:07] or whatever the number may be.
[01:42:10] You know, some of the changes that happened this year,
[01:42:11] where did that come from?
[01:42:13] What was the thinking there?
[01:42:15] Yeah. So we took a very critical eye at some of the most foundational metrics
[01:42:21] of our platforms. And that was in part also the result of looking
[01:42:27] at the interfaces we have today on the hardware of today.
[01:42:30] And so some of these foundational metrics were established
[01:42:34] when devices were a lot smaller.
[01:42:36] And so we kind of asked ourselves like what would we do today You know,
[01:42:41] as a fresh, a blank canvas.
[01:42:44] And it was a matter of finding a good balance of what's comfortable
[01:42:49] and what provides adequate density and information.
[01:42:54] And so we we test metrics a lot across many different contexts.
[01:43:00] And we also audit our own interfaces
[01:43:03] and look at emerging patterns in different apps
[01:43:06] and then identify good candidates to try across many
[01:43:11] and then ultimately come to a conclusion through just a lot of testing.
[01:43:14] Cool.
[01:43:16] Lance, I think I'll stick with you for a second. I'm going to again,
[01:43:19] switch gears significantly here.
[01:43:21] But one of the things that I think
[01:43:24] when you design software, it's easy
[01:43:26] or relatively easy to think about designing it
[01:43:29] for the language that you natively speak and are most comfortable with.
[01:43:33] And sometimes I kind of step back and I think, yeah, well, we have, you know,
[01:43:37] a couple billion users across the world.
[01:43:39] It's a quite a global thing, which can feel quite daunting.
[01:43:43] And and you've worked on the with the fonts team and the SF symbols team for,
[01:43:48] for many years now had a big role in that.
[01:43:50] And I'm wondering if you wanted to speak a little bit to the role
[01:43:54] of designing apps for,
[01:43:56] for worldwide audience
[01:43:57] and some of the things that people can take advantage of through
[01:44:00] native components?
[01:44:02] Sure. Yeah. Well, I always encourage folks to take advantage
[01:44:08] of a really great tool that we provide for creating experiences
[01:44:12] on our platforms, which is our system font, San Francisco.
[01:44:17] It supports well over 150 languages, many different scripts.
[01:44:22] And so if you want your apps to work
[01:44:25] and work well across a wide range of languages,
[01:44:28] having a typeface that supports that diverse range
[01:44:33] of languages is really important.
[01:44:35] And we put a lot of craft into the typeface
[01:44:38] so that it's got features that adapt the geometry based on the size of the text
[01:44:43] and automatically spaces the text based on on the text size.
[01:44:49] And then with regards to symbols,
[01:44:51] we adapt our symbol library based on a user's reading direction.
[01:44:58] And so that you as a developer can specify a particular symbol.
[01:45:03] And if needed, that symbol will automatically flip between left
[01:45:08] to right and right to left.
[01:45:09] Languages.
[01:45:11] Exactly. And it mirrors what the interface does as well.
[01:45:14] So sidebars move from the left to the right.
[01:45:17] Then the symbol will do the same thing.
[01:45:20] And then that extends to symbols that contain typographic elements
[01:45:26] or numbers as well, which we try to minimize the degree to
[01:45:31] which we rely upon letters and numbers and symbols.
[01:45:35] However, there are certain concepts like text formatting
[01:45:38] or skipping ahead a certain number
[01:45:41] of seconds that just rely upon these characters.
[01:45:45] And so we adapt those symbols across, I think, up to 20 different languages,
[01:45:51] so that again, you can implement a single symbol
[01:45:54] and that will update automatically based on the user's device language.
[01:45:59] So if you're creating custom symbols,
[01:46:01] that's something to to keep in mind with your interfaces.
[01:46:04] And then also like our components will adjust for the system.
[01:46:06] Fine. If you're a tall script,
[01:46:08] our list views will grow taller to accommodate for the taller text.
[01:46:12] So it's even more than just the label, it's the elements around them.
[01:46:16] Yeah.
[01:46:19] Sort of. Speaking of typography,
[01:46:21] element of that is oftentimes custom fonts are used for the purpose of branding
[01:46:26] to give an app and just sort of more broadly, I think there's maybe two,
[01:46:31] two sort of independent Imperatives that exist
[01:46:35] and sometimes can be difficult to balance or reconcile,
[01:46:38] which is, on the one hand, wanting to create an app that has personality.
[01:46:41] It's unique, it stands apart.
[01:46:43] It's, you know, clearly identifiable with the company's brand.
[01:46:47] And then, on the other hand, wanting to design software that is intuitive
[01:46:51] and feels like it belongs in the platform.
[01:46:53] And when someone comes to it, they're able to leverage the experience
[01:46:56] they've had using other software on the platform.
[01:46:59] And I wonder how you all think about this from the vantage point of people
[01:47:03] who are designing the platform itself
[01:47:06] with some of our apps are quite unique and identifiable.
[01:47:09] And yeah, so maybe we expand on sort of how you all think about this.
[01:47:16] Well. Yeah.
[01:47:19] I can I can start on that.
[01:47:20] So I think color obviously is a very important element
[01:47:25] as we think about the brand and
[01:47:30] what we've introduced this year with with Liquid Glass.
[01:47:33] Is we going to change how color is used?
[01:47:36] And so the, the idea of the Liquid Glass being on a layer above the content.
[01:47:44] And so we've reduced the amount of color oftentimes in the,
[01:47:48] in the buttons to be able to make sure that the content is coming
[01:47:51] through really clearly.
[01:47:53] So that's an opportunity for color to come through in
[01:47:56] in the content layer itself as well as as you mentioned, Mike,
[01:48:00] the custom type and other kind of key components for the brand that are going
[01:48:06] to differentiate you from from others
[01:48:09] or help the user be able to know what they are experiencing.
[01:48:12] I think you there was a quote earlier that the the brand is the product
[01:48:18] in a lot of cases with apps.
[01:48:19] And so how do you lean into that.
[01:48:23] And it's looking at what your key components are that make your brand
[01:48:28] and your product really sing.
[01:48:30] and really highlight and lean into those and then allow for that.
[01:48:34] The unified design language that we have to help the user to get there
[01:48:39] and look at the, the hierarchy
[01:48:42] and the the clarity of how people are going to be using the,
[01:48:47] the elements on the page.
[01:48:49] So really allow that to stand out in a really key way.
[01:48:53] Yeah.
[01:48:56] Realizing we're short on time to skip a couple questions, Caroline or Lance,
[01:49:00] perhaps with the move to bring search down to the tab bar
[01:49:06] and a lot of instances, and to separate it out from the other tabs,
[01:49:11] which we saw some of our other presenters earlier today
[01:49:14] talking actually about that.
[01:49:16] But I'm curious just to hear from from you all,
[01:49:19] what was the motivation for that?
[01:49:21] What were some of the reasoning that went into that that decision?
[01:49:25] Yeah. So we brought search down from the top of iPhone to the bottom
[01:49:29] of iPhone across the system to make it more reachable.
[01:49:33] And that's true in both tabbed apps and non tabbed apps.
[01:49:37] And part of the reason it's broken out
[01:49:39] into its own standalone control is that allowed it to more seamlessly animate
[01:49:44] into an input input field when you tap the search control,
[01:49:49] and then by compressing the remaining tab bar items into a single control,
[01:49:54] we were left with a very compact row of controls.
[01:49:58] Instead of having to add another secondary row of controls above that.
[01:50:02] Again, maximizing space for your content
[01:50:06] and also search is just a very important function to many apps.
[01:50:11] And so we found that extra prominence
[01:50:14] and distinctive appearance just made it that much easier
[01:50:16] to recognize between apps.
[01:50:18] And we've also gotten feedback over the years about if search was at the top
[01:50:22] of the list view and tucked under naturally,
[01:50:24] like it's not discoverable for everyone,
[01:50:27] and so bringing it down to the bottom toolbar can really
[01:50:29] help give that priority.
[01:50:31] Yeah. Yeah.
[01:50:34] So the other thing that reminded me of with tab bars is that this collapsing
[01:50:40] of the tab bar, which you can get by going to search,
[01:50:43] but also from scrolling and have it sort of expand
[01:50:46] and collapse as you're as you're scrolling,
[01:50:50] it's an optional thing for people to do,
[01:50:53] and which means that there needs to be some,
[01:50:55] some thought and deliberation that goes into whether or not
[01:50:57] it's appropriate for one's experience.
[01:51:00] I'm wondering if you could share some, maybe general guideline about
[01:51:04] when is it the right thing to do in an app?
[01:51:06] And actually, when is it maybe not.
[01:51:09] Yeah. Well, with with scroll the opportunity again to really place the focus
[01:51:16] on the content and move all of these competing elements out of the way.
[01:51:21] And so
[01:51:23] with the opportunity to be able to introduce that it.
[01:51:28] It continues to allow the the user to be able to get
[01:51:31] to what they need really quickly and clearly
[01:51:34] and move everything else out of of the focus.
[01:51:37] There are times when you'll need it to be more clear.
[01:51:41] So then you can you can bring in something that's a little bit more present for
[01:51:45] for legibility. But oftentimes it's really deferring
[01:51:49] to the content as much as possible.
[01:51:51] And so that's why that's a I think a really key feature.
[01:51:54] And you might say for browsing you want to expose
[01:51:57] because it might give you the different level different ways of browsing
[01:52:01] in the app. But maybe you're reading an article like we collapse
[01:52:04] it in our news articles.
[01:52:05] So you're like reading an article and it's just really getting
[01:52:07] all the UI out of the way.
[01:52:09] Yeah.
[01:52:11] So the last question, we haven't really talked about app icons yet.
[01:52:16] App icons are quite important.
[01:52:18] I would say I'd like to say it's sort of the face of the app.
[01:52:22] And it's often really it's like informing one's impressions
[01:52:25] about the experience of an app.
[01:52:26] It's literally one of the first things you're going to see.
[01:52:30] And our change to bring the Liquid Glass design vernacular,
[01:52:34] that esthetic to app icons, you know,
[01:52:37] it's a pretty significant change to the appearance of the home screen.
[01:52:40] And Lance, this is something you worked very closely on.
[01:52:44] I'm wondering if there's some ideas you can share
[01:52:47] or recommendations as people think about their app icon
[01:52:50] and how to really take advantage of the capability of making it look great.
[01:52:55] Yeah. So we wanted to take advantage of this new material
[01:52:59] in a way that was really integral to each individual app icon,
[01:53:04] while creating a consistent
[01:53:08] and very distinctive visual language that could be shared across all app icons.
[01:53:14] We also wanted to ensure that on day one,
[01:53:20] before anyone had had a chance to redesign your app icons,
[01:53:24] that there was a cohesive experience for customers on their home screen.
[01:53:30] And in order to do that,
[01:53:32] we automatically up converted legacy app icons to be rendered out
[01:53:38] of Liquid Glass. And I think, to our pleasant surprise, the results of that,
[01:53:46] thanks to our intelligent segmentation logic and
[01:53:50] identifying certain traits about individual app icons,
[01:53:53] we were able to replicate a lot of the decisions that we made
[01:53:57] for our own app icons on app icons that hadn't been updated at all.
[01:54:03] Now, we recognize that it's very important for all of you
[01:54:08] to have very precise control over your identities, over your app icons.
[01:54:15] And so we knew it was essential to give you tools
[01:54:18] to let you control how Liquid Glass was applied to your icon.
[01:54:23] And so with Icon Composer,
[01:54:25] you can specify precisely which layers receive Liquid Glass
[01:54:30] and configure the individual properties of those layers.
[01:54:33] To take advantage of translucency, shadows, specular highlights,
[01:54:38] and really craft something that's tailored to your identity, but also optimized
[01:54:44] and integrated with Apple Apple platforms.
[01:54:46] Yeah, it's super fun to play around with, I think.
[01:54:51] And you could change the light source and put on different
[01:54:53] backgrounds, and obviously seeing it in different appearance modes for tinted
[01:54:58] and clear is pretty important.
[01:55:00] I wanted to we're going to wrap up here.
[01:55:03] I wanted to just thank folks who are joining online.
[01:55:07] Thank you for tuning in and making the time.
[01:55:09] Hopefully we'll be able to see you at some point here in person
[01:55:12] at Developer Center here in Cupertino,
[01:55:14] or one of our locations around the world.
[01:55:16] For those of you here with us in person,
[01:55:19] thank you for making the time to come down here to spend time with us.
[01:55:23] I just wanted to give another shout out to some
[01:55:26] of the things we talked about before.
[01:55:27] We got plenty of videos online going into greater detail about a lot
[01:55:31] of the design changes, the human interface guidelines.
[01:55:34] Big shout out for that.
[01:55:35] It's a good resource and our design Apple design resources as well.
[01:55:38] Our Figma and Sketch kits is a really great way to get started
[01:55:43] with designing and and starting to.
[01:55:46] Yeah, get on your way to building for Liquid Glass.
[01:55:50] And we're going to convene in the the lobby over here.
[01:55:54] We've got some food and beverages. So I'm really excited to chat
[01:55:57] with folks in person.
[01:55:58] So hopefully you can stick around for that. And thank you for coming.

## Code

Not available on page
