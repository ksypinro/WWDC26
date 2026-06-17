---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/257/"
video_id: "meet-with-apple-257"
title: "Liquid Glass showcase: Tide Guide"
year: 2025
fetched_at: "2026-06-17T14:40:53+00:00"
---

# Liquid Glass showcase: Tide Guide

## Title

Liquid Glass showcase: Tide Guide

## Description

In this session, you'll learn how indie developer Tucker MacDonald updated his tide and marine weather app for the new design system and extended his designs and custom elements across iOS, iPadOS, watchOS, and macOS. This session was originally presented as part of the Meet with Apple activity “Showcase: Learn how apps are integrating the new design and Liquid Glass” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/257/2/818a9ed2-8061-447f-bd8b-945da553a045/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/257/2/818a9ed2-8061-447f-bd8b-945da553a045/downloads/meet-with-apple-257_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/257/2/818a9ed2-8061-447f-bd8b-945da553a045/downloads/meet-with-apple-257_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

Not available on page

## Transcript

[00:05] Good morning everyone. My name is Tucker MacDonald
[00:08] and I'm the founder of Condor Digital, an app design and development studio.
[00:13] I'm thrilled to be here today to talk about my app, Tide Guide.
[00:17] I certainly realize that Tide Guide doesn't have the same household name recognition
[00:22] as some of my previous presenters.
[00:24] So let me tell you a little bit about the app.
[00:28] Tide Guide is my ocean tides
[00:29] and marine weather app that I've been publishing since 2018.
[00:34] The app has grown from my experiences growing up by the ocean,
[00:38] fishing with my grandfather,
[00:40] monitoring the evening weather forecast to go for a boat ride
[00:45] or track the full harvest moonrise over the ocean.
[00:49] The app itself has evolved over the years alongside annual system updates.
[00:55] I've always admired apps that adopt the latest design patterns and system features.
[01:01] So this is something that I try to do
[01:03] with Tide Guide every year across all platforms, including iPad, Watch and Mac.
[01:10] I've always strived to have the app feel purpose built for each platform.
[01:16] From being super simple
[01:17] and glanceable on Apple Watch to having more informationally dense layouts on iPad
[01:23] and Mac.
[01:25] One aspect of the app that I'm really proud of is the interactivity throughout.
[01:30] I've always wanted it to feel tactile and fluid.
[01:33] Be delightful to use.
[01:35] For me, this is what Liquid Glass is in service of creating new ways to interact
[01:40] with apps without getting in the way.
[01:43] It lets interfaces feel alive without being overweight,
[01:48] expressive and functional without being distracting.
[01:52] So this morning, I'm excited
[01:54] to share a little bit about how I've been adopting Liquid Glass
[01:58] in an app that's all about water.
[02:02] There are the big and default changes to nav
[02:05] and toolbar buttons added margins around sheets and containers.
[02:11] But my favorite parts are a variety
[02:13] of subtle ways that you can use glass effects within the interface
[02:18] to enhance interaction and add clarity to the design.
[02:22] What surprised me most with these effects is how subtle many
[02:26] of the improvements can be,
[02:28] yet how dramatically they can refine the feel of the interface.
[02:32] A little concentricity here, a little shimmer there,
[02:35] and all of a sudden the interface feels more intentional, alive, and functional.
[02:41] So today I'll go over some of these effects and show how
[02:44] and where I've used them in Tide Guide
[02:46] and highlight a couple aspects
[02:48] of the design more broadly that don't require any glass effects
[02:51] at all that I've enjoyed adopting.
[02:54] So one of my favorite aspects of liquid design as a whole is the interactive effect,
[03:00] and this is most obvious on buttons.
[03:03] This wouldn't be a design talk without going over a little minutia of a button.
[03:08] Buttons are obviously essential to all apps,
[03:11] and I'm a fan of buttons that feel like buttons in all of their placements.
[03:15] Proper touch down states, animations to handle loading,
[03:18] etc. and in Liquid Glass buttons have this beautiful new style.
[03:24] This is what gives them the great behavior when they expand
[03:26] and morph under your finger.
[03:28] It's a small thing, but for me it creates this subconscious sense of delight.
[03:34] I found this effect to be particularly useful on smaller buttons,
[03:39] ones that are normally covered by your finger when you tap them.
[03:42] Here's an example where it's not immediately obvious that you're
[03:46] in the tap target until you lift up your finger
[03:49] with a Liquid Glass button style applied.
[03:52] You get an immediate reaction when touching it,
[03:54] and it makes the interface feel much more Responsive.
[03:59] It's not only useful in smaller buttons though.
[04:01] Here in my hourly charts sheet,
[04:03] I've added it to the day of the week buttons and it causes them to expand
[04:07] and morph within the container.
[04:09] The effect is snappy and with a little haptic feedback it makes
[04:13] for a really nice moment.
[04:15] Individually, these effects are small,
[04:18] but they start to establish a new expectation of interaction.
[04:22] They make buttons feel intentional and immediate.
[04:27] Building on these interactive effects,
[04:29] I've found the identity variant to be one of the most delightful
[04:33] and one of the most flexible.
[04:35] This effect doesn't change the appearance of a view until you interact with it.
[04:41] I've applied this effect here to the main tidal wave.
[04:45] On first glance, it's not obvious there's anything glassy about it,
[04:50] but as you start sliding it,
[04:53] the interactive effect adds a soft, subtle highlight beneath the wave.
[04:58] It's a small detail, but I think it's really delightful.
[05:02] I've added it here in the tide charts as well.
[05:05] Previously, I had a small scale animation on each card,
[05:08] but adding the glass effect makes the cards feel more cohesive within the rest
[05:12] of the app and the platform as a whole.
[05:15] And here in the hourly chart containers,
[05:18] the same effect is applied to the background.
[05:20] So when you scrub through the hourly conditions,
[05:22] the container scales and feels very tactile.
[05:27] Next, I'd like to show some examples of using glass and some kind of custom ways,
[05:33] similar to other system materials and colors.
[05:37] This is effective to draw attention to small details
[05:40] or spruce up an animated component or empty state.
[05:44] I've added it here again to the tide chart as a little highlight,
[05:47] showing the selected water level as you slide your finger along the wave.
[05:51] And here in the station empty view.
[05:54] When a new user is setting up the app for the first time,
[05:57] the glass material gives the rings
[05:59] of the radar animation a beautiful refraction effect.
[06:04] These effects have shown me how flexible Liquid Glass
[06:06] can be beyond buttons and toolbars.
[06:09] It can bring a bit of delight to moments that might otherwise feel flat
[06:13] or overlooked.
[06:16] Next, I'd like to walk through an example of using some system components
[06:19] in a slightly custom way to design experiences that feel at home.
[06:24] In the new design, I recently introduced a new charts tab to the app in. One
[06:29] of the things that I think is really great is how users can set
[06:32] things up to suit their own preferences.
[06:35] You can change the time line of the charts, the order, the height, and more.
[06:40] I first shipped all of these options in a context menu.
[06:44] I love this pattern and context menus are great in so many places,
[06:49] but after using a bit, I noticed some friction
[06:52] and some paper cuts with my implementation.
[06:55] you open the menu, navigate to a submenu.
[06:57] Make your selection and the whole menu deconstructs every time.
[07:01] Very quickly. It can lead to many,
[07:03] many taps to figure out how you'd like to get things set up.
[07:07] Removing the hierarchy and putting everything
[07:09] in one menu I didn't think was that big of an improvement.
[07:12] I find a list like this to be very hard to read at first glance.
[07:17] I've ended up using a glass popover instead,
[07:21] using the same components from inside the menu.
[07:24] I think this helps with the initial understanding of what's available,
[07:28] and you can change fiddle and find the options without the menu dismissing.
[07:34] You can even tap in and get a full sheet of controls.
[07:38] Reorder things how you'd like,
[07:41] and when you're done, everything collapses back into the ellipsis menu,
[07:45] giving a sense of origin to all of these settings.
[07:50] I've used the same pattern here in the tide tables as well,
[07:53] with a custom component for various presets.
[07:56] The popover allows for just a little more customization than, say,
[08:00] using a control group in a menu.
[08:03] So, beyond interaction effects and materials and updated components,
[08:08] there are a few aspects from the new design that I've really enjoyed adopting.
[08:13] The increased concentricity that Apple keeps talking about.
[08:17] I really do love the soft corners throughout interfaces.
[08:20] It makes screens feel much more welcoming and makes them feel at home,
[08:25] no matter the device or screen space available.
[08:29] The consistent leading alignment and spacing.
[08:32] This is something I didn't think I'd appreciate as much as I have,
[08:35] but it really helps increase familiarity across apps and screens.
[08:39] Being able to quickly scan the leading edge of every row and know action
[08:45] and content based on color and iconography helps reduce the cognitive load
[08:50] when looking at settings or functions.
[08:54] And finally, the new keyboard
[08:56] and search bar placement text text entry is one of those things that is
[09:02] so frustrating when something unexpected happens.
[09:05] So I love being able to support the new keyboard design,
[09:08] and when I encounter an app that still has the old one,
[09:10] it's becoming more and more apparent every week.
[09:16] So these are some of the ways that I've been building Tide Guide to feel modern
[09:20] and delightful on the latest platforms.
[09:23] Liquid Glass and the new design system have helped me bring new levels
[09:27] of interactivity and delight to the app.
[09:31] There's rightfully a lot of attention on the actual glass material part
[09:35] of the design, but the new design system is full of fantastic usability improvements,
[09:41] so much so that many of the changes that I've made to padding and hierarchy,
[09:45] I haven't cordoned off to just the latest OS version.
[09:50] Going through this process,
[09:52] one of the things I realized was that a redesign is certainly not required
[09:56] to adopt the new design.
[09:58] In fact, my process was more adopt and then redesign.
[10:02] Many of the best aspects come from just using the latest
[10:05] version of system components.
[10:08] I've had a wonderful time exploring what's possible with Liquid Glass.
[10:13] For me, it feels like the start of a new era of interaction with software.
[10:18] Everything is more fluid and recedes to highlight the content of an app.
[10:22] I've been thrilled with the response from Tide Guide users.
[10:26] I'd love for you to check out some of what I've shared today in Tide Guide.
[10:29] It's available on all the platforms in the App Store.
[10:32] And shout out to my family watching live who have been my beta testers from day one.
[10:38] Thank you. Have a great day! Back to Sarah.

## Code

Not available on page
