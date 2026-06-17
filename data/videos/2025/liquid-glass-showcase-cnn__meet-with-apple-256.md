---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/256/"
video_id: "meet-with-apple-256"
title: "Liquid Glass showcase: CNN"
year: 2025
fetched_at: "2026-06-17T14:40:51+00:00"
---

# Liquid Glass showcase: CNN

## Title

Liquid Glass showcase: CNN

## Description

CNN's investment in SwiftUI has enabled their engineering teams to quickly adopt the new design and Liquid Glass. In this video, Kevin Long, Director of Mobile Apps at CNN, shares the benefits of building native experiences while highlighting his team's key engineering learnings. This session was originally presented as part of the Meet with Apple activity “Showcase: Learn how apps are integrating the new design and Liquid Glass” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/256/2/f3a49cd4-5348-4e00-82e2-23c11f8df883/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/256/2/f3a49cd4-5348-4e00-82e2-23c11f8df883/downloads/meet-with-apple-256_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/256/2/f3a49cd4-5348-4e00-82e2-23c11f8df883/downloads/meet-with-apple-256_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

Not available on page

## Transcript

[00:04] Hi everyone, I'm Kevin Long, director of Apps at CNN.
[00:08] I've been with CNN for four years,
[00:10] leading our efforts to deliver world class News experiences on iOS and Android.
[00:15] Mobile is at the forefront of CNN's digital strategy.
[00:19] It's where our most engaged users are, whether they're watching live videos,
[00:23] reading breaking news, or getting alerts in real time.
[00:27] Our goal is to deliver fast,
[00:29] seamless and native experiences that feel right at home on Apple devices.
[00:35] Our motivation to adopt Apple technologies early stems from three key drivers.
[00:40] First, our users expect the best and most modern experiences.
[00:46] Second, our internal culture values innovation and creativity.
[00:52] And third, we see early adoption as a competitive advantage.
[00:55] It allows us to move quickly, learn fast, and stay ahead of rising user expectations,
[01:01] evolving design standards, and the performance benchmarks of other premium apps.
[01:07] Today, I'll walk through how we've embraced SwiftUI and Liquid Glass in our iOS app,
[01:13] share what we've learned through the design and engineering process.
[01:19] And highlight how we're continuing to iterate and evolve the experience.
[01:25] Three years ago, CNN began a major transition to a modern content management system.
[01:30] This shift required us to rewrite our client code,
[01:32] and we use this opportunity to modernize our iOS client
[01:35] architecture and adopt SwiftUI.
[01:40] At CNN. Our cross-functional squads include engineers, product managers, designers,
[01:46] and QA.
[01:48] Each platform has its own dedicated competencies,
[01:51] and we collaborate closely to ensure a consistent user experience.
[01:55] And we share learnings across teams
[01:58] while our solutions are tailored to each platform.
[02:01] Each design principle remains unified.
[02:05] Before the migration. Our code base was a mix of Objective-C, Swift, UIKit,
[02:10] and React Native. Swift offered.
[02:13] SwiftUI offered a unified, modern approach to building views.
[02:17] It simplified layout, made views easier to reuse, and improved state management.
[02:24] A great example of this is our article rendering.
[02:27] Each element in an article title, byline, image,
[02:30] paragraph was previously represented by separate views, each with its own nib view,
[02:36] logic and ViewModel. With SwiftUI,
[02:39] we were able to consolidate all of this into a single file per element.
[02:43] This significantly reduced the number of files and made the code
[02:46] base easier to navigate and maintain.
[02:50] With SwiftUI in place, we were well positioned
[02:52] to adopt the new Liquid Glass introduced at WWDC.
[02:56] It's a natural next step.
[02:58] SwiftUI gave us the flexibility to move quickly
[03:01] and Liquid Glass aligned perfectly with our design goals.
[03:06] To kick things off, we recompile the app in Xcode 26 to see how it looked.
[03:10] This gave us a baseline to start designing for Liquid Glass.
[03:14] Some components, like the tab bar and navigation bar,
[03:17] transitioned automatically and looked great out of the box.
[03:21] Our design and engineering teams work closely together throughout this process.
[03:26] One of our designers attended a three day workshop with Apple in July.
[03:30] This helped us understand what comes built in with Liquid Glass
[03:33] and what needs to be custom built.
[03:35] We focus on getting the basics right, especially top level navigation,
[03:39] and built quickly from there.
[03:42] Liquid Glass helped us create a more immersive experience,
[03:45] where the UI fades into the background and the content takes center stage.
[03:51] Beyond the design benefits,
[03:53] building natively with SwiftUI has improved our developer experience.
[03:56] We've seen a notable increase in development speed,
[03:59] especially on iterating on existing designs.
[04:02] For example, when we received internal feedback about spacing
[04:05] and contrast in our article layout,
[04:07] we were able to make and preview changes in minutes using SwiftUI rather than hours
[04:12] of manual testing and layout adjustments.
[04:16] Adopting Liquid Glass and SwiftUI has brought some unique challenges and wins.
[04:21] I'd like to share a few insights from our journey.
[04:26] One of the biggest wins was how much of Liquid Glass worked out of the box.
[04:30] The glass modifier is well designed.
[04:32] In most cases, no additional configuration was needed.
[04:36] It adapts beautifully to both light and dark backgrounds,
[04:39] and we saw automatic transmission transitions
[04:42] to Liquid Glass components that made the app feel instantly more modern.
[04:49] From an engineering perspective, Liquid Glass was easy to integrate,
[04:52] but it did surface a few subtle challenges that required some thoughtful iteration
[04:58] to give our team control over where the effect was applied.
[05:01] We implemented a custom view modifier.
[05:03] It conditionally applies the glass effect only on iOS 26. This allows us
[05:08] to selectively enhance UI elements like the button overlays on our video player,
[05:13] without affecting the broader layout.
[05:16] This approach worked well, but it also surfaced a few key lessons.
[05:20] Avoid nested glass effect modifiers.
[05:23] Applying the glass effect to both a parent and child views led to visual redundancy.
[05:27] Double translucency, layered blur, and unpredictable rendering.
[05:32] We resolved this by applying the modifier only at the highest level,
[05:35] where the effect was needed,
[05:37] and it created internal guidelines to prevent accidental nesting.
[05:43] Next, we learned about padding and layout behavior for use with glass effect.
[05:47] Didn't always respect padding as expected.
[05:49] Sometimes stretching or clipping content.
[05:52] We found that wrapping the effect in background
[05:54] or overlay methods helped restore some predictable layout behavior,
[05:58] and we adjusted the padding to sit outside of the modifier scope.
[06:03] Think about performance considerations.
[06:05] The effect is GPU intensive, especially in scrollable or frequently updated views.
[06:10] We limit its use in high frequency UI areas like list and animations,
[06:15] reserving it for static or top level components like the tab bar and toolbars.
[06:22] These lessons help us refine our implementation and build reusable components.
[06:27] These components balance both visual polish and accessibility with performance.
[06:32] The result is a cleaner, more immersive experience,
[06:35] one that feels modern and native without compromising usability.
[06:41] From a user experience standpoint,
[06:44] Liquid Glass helps the interface get out of the way and lets the content shine.
[06:49] Our team has been genuinely impressed by how immersive and clean
[06:52] the new design feels. It's a natural evolution of our design language.
[06:57] Edge to edge layouts. Minimal chrome and a focus on storytelling.
[07:03] We're watching adoption closely,
[07:04] and we expect feedback to ramp up as more users upgrade.
[07:08] So far, the internal response has been positive.
[07:10] SwiftUI simplifies development and improves velocity.
[07:14] Liquid Glass adds a modern,
[07:16] immersive feel that aligns beautifully with Apple's design direction.
[07:20] Just make sure your team has enough time to test thoroughly,
[07:23] especially around layout and performance.
[07:27] Looking ahead. We're excited to continue evolving CNN's iOS experience.
[07:33] This is just the beginning of how Liquid Glass can transform the experience.
[07:37] We're actively exploring and iterating on ideas to see what works best.
[07:43] We're planning to migrate the tvOS app to share the iOS code base.
[07:47] This will streamline development and allow us to take full advantage
[07:50] of platform specific features like Liquid Glass,
[07:53] while maintaining a consistent user experience across devices.
[07:59] And to accelerate our ability to adopt new platform features,
[08:01] we're adding a squad dedicated to platform specific innovation.
[08:05] This was a strategic leadership decision,
[08:08] one that reflects our commitment to staying ahead of investing
[08:11] in deep platform expertise.
[08:13] It builds on the collaborative model I mentioned earlier,
[08:16] giving us the ability to move faster
[08:18] while maintaining tight alignment across disciplines.
[08:24] Thank you to the Apple team.
[08:25] Your work continues to inspire us.
[08:27] The tools and framework you build empower teams like ours
[08:30] to develop world class experience to millions of users every day.
[08:36] I also want to take a moment to thank the incredible CNN team, our product managers,
[08:40] designers, engineers and QA partners.
[08:44] Their dedication, creativity,
[08:45] and collaboration made this transformation possible in an incredibly short time.
[08:50] It's been inspiring to see what we can accomplish together.
[08:55] At CNN. Our mission is to inform and empower people through our trusted journalism.
[09:01] With Apple's continued innovation,
[09:04] we've been able to bring this mission to life in ways that feel more personal,
[09:08] immersive, and native than ever before.
[09:10] We're proud to be part of this journey with you. Thank you.

## Code

Not available on page
