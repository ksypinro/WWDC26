---
source_url: "https://developer.apple.com/videos/play/wwdc2025/243/"
video_id: "wwdc2025-243"
title: "What’s new in UIKit"
year: 2025
fetched_at: "2026-06-17T14:42:56+00:00"
---

# What’s new in UIKit

## Title

What’s new in UIKit

## Description

Modernize your app with the latest APIs in UIKit, including enhanced menu bar support, automatic observation tracking, a new UI update method, and improvements to animations. We'll also cover how you can include SwiftUI scenes in your UIKit app and explore SF Symbols, HDR color pickers, and more.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/243/4/9d493d7f-4ae0-47d2-9b97-c3ad66cdf3c4/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 59 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=0) |
| 0:59 | New design system | 59 | 149 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=59) |
| 2:29 | Containers and adaptivity | 149 | 201 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=149) |
| 3:21 | The menu bar | 201 | 598 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=201) |
| 9:58 | Architectural improvements | 598 | 621 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=598) |
| 10:21 | Automatic observation tracking | 621 | 753 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=621) |
| 12:33 | New UI update method | 753 | 945 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=753) |
| 15:45 | Improvements to animations | 945 | 1065 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=945) |
| 17:45 | Scene updates | 1065 | 1135 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=1065) |
| 18:55 | HDR Color support | 1135 | 1238 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=1135) |
| 20:38 | Swift notifications | 1238 | 1280 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=1238) |
| 21:20 | Migrate to a scene-based life cycle | 1280 | 1360 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=1280) |
| 22:40 | OpenURL support for file URLs | 1360 | 1397 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=1360) |
| 23:17 | SF Symbols 7 | 1397 | 1513 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=1397) |
| 25:13 | Next steps | 1513 | 1562 | [Open](https://developer.apple.com/videos/play/wwdc2025/243/?time=1513) |

## Resources

- [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines)
- [UIKit updates](https://developer.apple.com/documentation/Updates/UIKit)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/243/4/9d493d7f-4ae0-47d2-9b97-c3ad66cdf3c4/downloads/wwdc2025-243_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/243/4/9d493d7f-4ae0-47d2-9b97-c3ad66cdf3c4/downloads/wwdc2025-243_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [Build a UIKit app with the new design](https://developer.apple.com/videos/play/wwdc2025/284)
- **WWDC25**: [Elevate the design of your iPad app](https://developer.apple.com/videos/play/wwdc2025/208)
- **WWDC25**: [Get to know the new design system](https://developer.apple.com/videos/play/wwdc2025/356)
- **WWDC25**: [Make your UIKit app more flexible](https://developer.apple.com/videos/play/wwdc2025/282)
- **WWDC25**: [What’s new in SF Symbols 7](https://developer.apple.com/videos/play/wwdc2025/337)
- **WWDC24**: [Use HDR for dynamic image experiences in your app](https://developer.apple.com/videos/play/wwdc2024/10177)
- **WWDC23**: [Animate symbols in your app](https://developer.apple.com/videos/play/wwdc2023/10258)
- **WWDC23**: [Support HDR images in your app](https://developer.apple.com/videos/play/wwdc2023/10181)
- **WWDC21**: [Take your iPad apps to the next level](https://developer.apple.com/videos/play/wwdc2021/10057)

## Summary

### 0:00 - Introduction

Learn about UIKit's enhancements across iOS, iPadOS, tvOS, visionOS, and Mac Catalyst. This video covers the new design system, containers and adaptivity, APIs for the menu bar on iPadOS and Mac Catalyst, core architectural advancements, and general framework improvements.

### 0:59 - New design system

The new design system features Liquid Glass: a translucent, dynamic material that refreshes standard UIKit components and enhances navigation transitions. UIKit also has new API for bringing Liquid Glass to your custom UI.

### 2:29 - Containers and adaptivity

iOS 26 enhances 'UISplitViewController' with inspectors for detailed content display and dynamic column resizing.

### 3:21 - The menu bar

iOS 26 improves the menu bar on iPad, which is now accessible via a swipe from the top of the screen, to provide quick access to app functionality without a hardware keyboard. The menu bar should always display all app commands, even those that are disabled or without keyboard shortcuts. Customize the menu bar using the new API for main menu configuration, and implement dynamic menus based on the focused view. Standard actions like 'Close', and 'New from Clipboard' are introduced. Actions for text alignment, sidebar toggling, and inspector toggling are now exposed for customization. Make sure that actions are available in your app without relying on the menu bar.

### 9:58 - Architectural improvements

UIKit continues to evolve with new features for modern patterns, best practices and deeper SwiftUI interoperability.

### 10:21 - Automatic observation tracking

UIKit now automatically tracks Observable objects referenced in update methods such as 'layoutSubviews', eliminating the need for manual calls to 'setNeedsLayout'. This feature is enabled by default in iOS 26 and you can back-deploy it to iOS 18 with the 'UIObservationTrackingEnabled' Info.plist key. Changes to Observable model properties that update UI elements automatically trigger view invalidation and reruns of the relevant update methods, keeping the UI in sync without additional code.

### 12:33 - New UI update method

UIKit introduces a new method, 'updateProperties', available in 'UIView' and 'UIViewController'. This method runs independently before 'layoutSubviews' and allows you to populate content, apply styling, and configure behaviors more efficiently. 'updateProperties' automatically tracks Observables and can otherwise be manually triggered by calling 'setNeedsUpdateProperties'. By using this method, you can avoid unnecessary layout passes, improving your app's performance.

### 15:45 - Improvements to animations

In iOS 26, UIKit introduces 'flushUpdates', an animation option that automatically applies pending updates before and after animations, eliminating the need for manual 'layoutIfNeeded' calls. This simplifies code, reduces errors, and works with Observable objects and auto layout constraint changes.

### 17:45 - Scene updates

You can now integrate SwiftUI scenes into UIKit apps using the new 'UIHostingSceneDelegate' protocol. Create apps that adapt to different devices — like a meditation app with a 2D zen garden on iPhone and iPad and an immersive visionOS experience — by programmatically requesting a specific SwiftUI scene.

### 18:55 - HDR Color support

In iOS 26, UIKit also enhances HDR rendering beyond images to include colors. Create HDR colors using 'UIColor' and enable HDR color selection in color pickers. Use the new 'UITraitHDRHeadroomUsage' trait to monitor when your HDR content should fall back to SDR.

### 20:38 - Swift notifications

UIKit represents each notification as a dedicated 'NotificationCenter.Message' type in iOS 26, providing strongly typed notifications for easier event handling, as seen in an example of adjusting layout when the keyboard appears.

### 21:20 - Migrate to a scene-based life cycle

'UIScene' replaces 'UIApplication' as the standard for app development, making apps more portable and flexible. You must adopt the 'UIScene' life cycle because legacy methods are deprecated and, starting with the release following iOS 26, apps that have not adopted the scene life cycle will not launch.

### 22:40 - OpenURL support for file URLs

The 'openURL' method now allows apps to hand off non-native documents to default viewers or use quick look preview controllers if no default exists.

### 23:17 - SF Symbols 7

SF Symbols 7 introduces new drawing capabilities including 'Draw Off' and 'Draw On' effects, variable draw mode for drawing arbitrary values along a path, and special draw animations with Magic Replace transitions. UIKit now has API for easy adoption of these transitions in 'UIButton', and symbols can be colored with automatically-generated gradients.

### 25:13 - Next steps

To update your app for iOS 26, compile with the new SDK, refine UIs to match the new design, utilize standard containers and new menu APIs, and adopt the 'updateProperties' method and observation tracking for improved performance.

## Transcript

[00:07] Greetings, and welcome to “What’s new in UIKit”.
[00:10] I’m Dima, an engineering manager on the UIKit team.
[00:14] From iOS and iPadOS to tvOS, visionOS and Mac Catalyst,
[00:18] UIKit continues to be the foundation of your apps
[00:21] now with even more enhancements.
[00:24] I’ll start off by giving you an overview of UIKit’s support
[00:28] for the new design system.
[00:30] Then, I’ll cover improvements for your app’s content to adapt smoothly
[00:34] across various devices and screen shapes.
[00:37] Following that, I’ll introduce new UIKit APIs for the menu bar,
[00:42] the familiar macOS element that’s come to iPadOS!
[00:46] I’ll dive into the core architectural advancements in UIKit,
[00:49] revisiting key fundamentals along the way.
[00:53] Finally, I’ll wrap up with the broader general framework enhancements we’ve made.
[00:59] The new design system introduces a vibrant look for system materials and controls.
[01:05] At its heart is the new material: Liquid Glass.
[01:09] It’s translucent, dynamic and alive
[01:12] with effects like specular highlights and refraction.
[01:16] From bars and search fields to alerts, popovers and split views,
[01:20] UIKit standard components have been refreshed with the new material.
[01:26] Navigation transitions are now fluid and interruptible,
[01:30] giving your app a more responsive feel.
[01:34] Users can start interacting with content without waiting
[01:36] for the animation to finish.
[01:41] And, to elevate your own UI to the new design,
[01:44] we introduced new tools like the background extension view,
[01:47] which allows your content to surface under the sidebar’s large glass platter,
[01:52] preserving visual continuity.
[01:56] There is also a glass material for your own custom components
[02:01] and the new scroll edge effect for your content to gracefully fade
[02:05] as it scrolls under the glass platters,
[02:07] enhancing legibility of bar buttons and other controls.
[02:12] For a comprehensive hands-on guide to updating the look of your UIKit apps,
[02:17] watch the video “Build a UIKit app with the new design”.
[02:22] And to dive into the new design itself,
[02:25] checkout “Get to know the new design system”.
[02:29] Next, an overview of improvements for your apps content to adapt smoothly
[02:33] across various devices and screen shapes.
[02:37] In iOS 26, UISplitViewController gains first class support for inspectors.
[02:43] An inspector provides additional details of the selected content.
[02:47] For example, Preview uses an inspector to display metadata alongside the photo
[02:51] in the secondary column.
[02:55] You can now also resize columns
[02:57] by dragging the split view controller’s separators.
[03:00] When using the pointer, its shape will adapt
[03:02] to indicate the directions in which a column can be resized.
[03:06] For more information on the improvements to container view controllers,
[03:10] as well as a refresher on general layout concepts
[03:13] such as layout margins and safe areas,
[03:16] check out the video “Make your UIKit app more flexible”.
[03:21] Next on the menu: iOS 26 brings the menu bar from macOS to iPad.
[03:28] Now a swipe from the top reveals your app’s full menu
[03:31] even without a hardware keyboard!
[03:34] It’s a great way to provide quick access to the functionality in your app.
[03:39] The menu bar supports
[03:41] all menu features—images, submenus, inline sections, checkmarks, and more.
[03:48] It should show all commands from your app, even those without keyboard shortcuts.
[03:53] And it keeps unavailable commands visible, but disabled,
[03:56] so users can still discover everything your app is capable of.
[04:01] Apps still use UIMenuBuilder to customize their main menus,
[04:06] and in iOS 26, UIKit is introducing
[04:09] several new APIs to build even better menu bars.
[04:13] I’ll start with the main menu system configuration.
[04:17] This API allows apps to customize which system commands are initially provided
[04:21] in the main menu.
[04:23] When you use the configuration API, your app is opted into
[04:26] additional pre-made, localized menu elements,
[04:29] like the new command to toggle inspectors.
[04:32] And it lets you declare upfront which items to include or omit.
[04:36] You can also deeply configure and style individual groups of elements;
[04:40] for instance, optimizing the Find commands for the needs of your app.
[04:45] Finally, supply a UIMenuBuilder block ahead of time to add custom items,
[04:50] letting both your app and its share extensions use the same code to define
[04:55] supported keyboard shortcuts.
[04:58] This is an example of using a main menu system configuration.
[05:02] First, I create a configuration object.
[05:06] Then, I specify which commands my app wants in the main menu by default.
[05:12] For example, I’ll declare support for the system printing commands.
[05:17] I’ll opt out of certain default commands,
[05:19] such as the new command to toggle the inspector panel.
[05:23] The configuration allows me to specify common styles for the default commands,
[05:28] like converting the system Find commands into a single Search item.
[05:32] This is great for photo or music apps, where the focus is on searching content
[05:37] rather than searching text.
[05:39] Finally, I can set the configuration on the main menu system
[05:43] to have it build with the initial set of preferred elements.
[05:47] I can also optionally provide a build handler,
[05:49] which will be called instead of buildMenuWithBuilder.
[05:54] The handler provides access to a UIMenuBuilder,
[05:57] which has been upgraded in iOS 26 with more powerful convenience methods,
[06:02] faster performance, and improved diagnostics.
[06:06] Note that setting a configuration will trigger a rebuild of the menu bar.
[06:11] Ideally, your app should set the configuration only once
[06:14] and as early as possible,
[06:16] such as in application didFinishLaunchingWithOptions.
[06:21] iOS and macOS 26 introduce additional standard actions
[06:25] and menus in the menu bar.
[06:27] Perform close is mapped to Cmd-W, and closes your window scene by default,
[06:33] but you can also have it close other things in your app,
[06:36] like tabs in a web browser.
[06:39] The menu command “New from clipboard” allows creation of documents
[06:42] from the contents of the pasteboard, without triggering a paste alert.
[06:47] The newItem menu introduced in iOS 26 is a great place to put it.
[06:53] The standard actions for text alignment, sidebar toggling, and inspector toggling
[06:58] are also now exposed for your apps to customize.
[07:03] By default, keyboard shortcuts repeat when the keys are held down
[07:07] but you can customize that behavior by setting the repeatBehavior property
[07:11] on UIKeyCommand.
[07:14] This property can also be set per-responder using validateCommand.
[07:19] This is especially important for destructive actions
[07:22] like hitting a delete key to delete an email
[07:24] so you don’t accidentally trigger them repeatedly.
[07:28] In some cases, parts of the menu bar need to display dynamic content
[07:33] based on the focused item or a window scene.
[07:37] For example, browsing apps like Safari may show history
[07:40] for the current browsing profile in the History menu.
[07:44] To support this, use the new focus-based deferred menu element, which populates
[07:49] its elements from the responder chain.
[07:53] When constructing your main menu, create a UIDeferredMenuElement using focus,
[07:58] and give it an identifier to differentiate it.
[08:02] Then, insert it into the main menu.
[08:07] When the deferred element needs to be fulfilled, UIKit walks the responder chain
[08:12] until it finds a responder that can contribute items.
[08:16] In this example, the browser view controller overrides
[08:20] providerForDeferredMenuElement to supply history items for the current profile.
[08:26] It checks the identifier of the deferred element for the browserHistory element
[08:31] and returns a Provider to load history menu items.
[08:35] Focus-based deferred elements are a great way to keep the menu bar up to date
[08:40] with keyless commands,
[08:41] without needing to perform costly rebuilds on the main menu system.
[08:46] Beyond your app’s custom items,
[08:48] the system supplies several menu entries automatically.
[08:52] Your app gets a keyboard shortcut to open its settings
[08:55] in the Settings app,
[08:56] and for document-based apps, the Open Recent menu will be populated
[09:01] with recent documents.
[09:03] The system also supplements the Window menu with tiling commands,
[09:07] including a list of all open scenes for your app.
[09:11] Populate the title of each scene to help users differentiate them.
[09:15] Finally, a few things to keep in mind as you build out your menu bar.
[09:20] For UIKit apps, menu bars defined in storyboards are no longer supported.
[09:26] Apps will not launch with menus in storyboards,
[09:28] so implementing them programmatically is required.
[09:33] You should also ensure that your app’s functionality remains accessible
[09:37] without the menu bar, since the menu bar will not always be present.
[09:42] To learn more about how to build a great menu bar for your app,
[09:46] watch “Elevate the design of your iPad app”.
[09:49] And for an overview of the UIKit main menu,
[09:53] check out “Take your iPad apps to the next level”.
[09:57] We are continuing to evolve UIKit with new features for modern patterns,
[10:02] best practices and deeper SwiftUI interoperability.
[10:07] iOS 26 is no exception, and I have exciting new architectural
[10:11] improvements to share with you.
[10:14] The first major enhancement is built-in support
[10:17] for Swift Observable objects in UIKit.
[10:21] UIKit now integrates Swift Observation at its core: in update methods
[10:26] like layoutSubviews, it automatically tracks any Observable you reference,
[10:30] wires up dependencies, and invalidates the right views
[10:34] —no manual setNeedsLayout required.
[10:38] You can back-deploy this on iOS 18 by adding the UIObservationTrackingEnabled
[10:43] key to your Info.plist.
[10:46] On iOS 26, it’s enabled by default.
[10:49] I’ll go over a couple of examples of automatic observation tracking in action.
[10:55] Here, I have a message list view controller containing a UILabel
[10:59] that indicates unread messages.
[11:03] It’s backed by an Observable model object with two properties,
[11:06] a boolean that controls whether the status is shown, and the status string.
[11:12] In viewWillLayoutSubviews, I use the observable model
[11:15] to update the label's alpha to show or hide it, and set its text.
[11:20] On first layout, UIKit populates the label,
[11:23] and—thanks to automatic observation tracking—
[11:26] records dependencies on showStatus and statusText.
[11:30] Any change to those properties invalidates the view and reruns
[11:33] viewWillLayoutSubviews, keeping the label in sync without extra code.
[11:39] Here is another example of using Observable objects with UIKit,
[11:42] which highlights the benefits of automatic observation tracking when configuring
[11:46] cells in a UICollectionView.
[11:49] I back each list cell with an observable ListItemModel
[11:53] containing an icon, title and subtitle.
[11:57] Inside of the cell provider callback, I dequeue a cell, grab its model
[12:02] and assign a configurationUpdateHandler.
[12:05] Because this handler supports observation tracking,
[12:08] UIKit automatically establishes
[12:10] dependencies on any Observable objects I use inside it.
[12:15] In the handler I populate and apply a list content configuration
[12:19] using the observable list item model.
[12:22] That’s it!
[12:23] Now any change to the model’s properties while the cell is visible causes UIKit to
[12:29] rerun the handler and update the cell for me.
[12:33] With the addition of automatic trait and observation tracking,
[12:36] UIKit now includes a general-purpose update method
[12:40] to support those features.
[12:42] We introduce a new method updateProperties
[12:46] to both UIView and UIViewController.
[12:50] It runs just before layoutSubviews, but is independent, letting you invalidate
[12:55] properties without forcing the layout,
[12:57] and vice versa, so you avoid extra passes and gain finer-grained updates.
[13:04] updateProperties complements, not replaces, layoutSubviews.
[13:08] Use it to populate content, apply styling or configure behaviors.
[13:15] It automatically tracks any Observable you read
[13:19] and you can manually trigger it by calling setNeedsUpdateProperties.
[13:23] I’ll go over a concrete example of using this new method.
[13:28] Here, I have an Observable BadgeModel object
[13:31] that stores the count displayed in a badge view.
[13:35] The view controller for the bar-button item is backed by a BadgeModel.
[13:41] Within updateProperties I use the new badging API on the bar button item
[13:46] and pull the count straight from the model.
[13:50] Now, whenever the Observable model object changes, it results in updateProperties
[13:55] running and updating the badge.
[13:59] By using updateProperties to configure the view instead of layoutSubviews,
[14:03] I avoid re-running the code on unrelated events, like resizing,
[14:08] cutting unnecessary work and improving performance.
[14:12] To better understand how updateProperties fits in with other update methods,
[14:17] I’ll go over how UIKit’s update pass works.
[14:21] Here is an illustration of how UIKit updates views
[14:24] before displaying them on screen.
[14:27] The layout pass comes first.
[14:29] UIKit traverses the view hierarchy top down,
[14:32] updates each view’s traits, then calls layoutSubviews.
[14:36] If that pass causes other views to require layout,
[14:40] the layout pass repeats until everything is laid out.
[14:46] Once the layout settles, UIKit performs the display pass,
[14:51] calling draw method on each view
[14:53] and repeating until all views no longer need display.
[14:58] Once both passes finish, the next frame can be rendered
[15:02] and displayed on the screen.
[15:05] And here is how the new updateProperties callback fits in.
[15:09] During the top-down layout pass, UIKit runs updateProperties
[15:13] right after updating traits and just before layoutSubviews.
[15:18] You can think of layoutSubviews as being split into two stages:
[15:23] property updates first, then the usual layout logic.
[15:28] Because the trait collection is updated before updateProperties runs,
[15:32] you can safely read it there.
[15:35] And since it always precedes layoutSubviews, you can invalidate layout inside it
[15:40] and the layout pass will run immediately afterward.
[15:45] To complement the new observation tracking feature and new updateProperties method,
[15:50] we’ve made an improvement to how animations work in UIKit.
[15:55] Before starting, I’ll go over how a manual update works in iOS 18 and earlier.
[16:03] In a UIView animation closure, first,
[16:05] the new values are set on Observable objects,
[16:08] then layoutIfNeeded is called on views that depend on those objects.
[16:13] Both steps are necessary, because the first step causes an invalidation,
[16:18] and the second step performs the update and creates animations.
[16:23] Manually maintaining property and view dependencies is prone to error,
[16:28] and can result in either too many or too few updates or animations.
[16:34] iOS 26 has a new animation option for UIViews called flushUpdates.
[16:40] When enabled, UIKit applies pending updates just before the animation begins,
[16:45] and again when it ends, so you no longer need to call layoutIfNeeded.
[16:50] For flushUpdates to work, only make invalidating state changes
[16:55] inside the animation closure.
[16:58] I'll go through an example of how to use flushUpdates.
[17:02] First, pass flushUpdates as an option to UIView animate,
[17:07] then make changes to the Observable object inside the closure.
[17:11] Any views using that Observable object in an update method
[17:15] will automatically perform the necessary update.
[17:19] flushUpdates isn’t limited to animations driven by Observable.
[17:24] Here's an example of using it to animate
[17:26] auto layout constraint changes automatically.
[17:30] In the flushUpdates closure, I set a new constant
[17:33] to one of the existing constraints,
[17:36] and also activate and deactivate other constraints.
[17:40] Dependent views animate to their new positions and sizes automatically.
[17:45] Now I’ll cover how we made using SwiftUI and UIKit in the same app more seamless.
[17:51] SwiftUI scenes are now supported in UIKit applications using a new delegate protocol.
[17:58] This supports incremental adoption of SwiftUI,
[18:01] and also allows UIKit apps
[18:03] to leverage immersive spaces and volumes on visionOS.
[18:07] Imagine a meditation app that presents a zen garden scene:
[18:11] in a standard 2D window on iPhone and iPad, and as an immersive space on visionOS.
[18:19] I present that immersive space by implementing
[18:22] the new UIHostingSceneDelegate protocol with a root SwiftUI scene.
[18:29] Using a hosting scene delegate is just like any other scene delegate.
[18:34] Simply set the delegate class type on the UISceneConfiguration
[18:38] when a new scene is connecting.
[18:42] You can programmatically request a particular SwiftUI scene
[18:45] from the hosting delegate by passing its identifier.
[18:50] In this example I request the immersive zen garden space.
[18:55] Lastly, I’ll guide you through some general enhancements in UIKit,
[18:59] starting with improvements to HDR rendering.
[19:03] With iOS 26 HDR isn’t just for images anymore—colors get the same treatment,
[19:09] so you can accentuate your user interface or enable new experiences.
[19:16] UIColor now lets you specify a base SDR color plus an exposure value,
[19:22] automatically adjusting its brightness to the display’s capabilities.
[19:26] Here, I create a red HDR color
[19:29] with its exposure set to two and a half times the SDR’s peak white.
[19:36] Now you can also enable HDR color selection
[19:38] in UIColorPickerViewController and UIColorWell.
[19:42] To do that, set a maximum exposure to a value
[19:46] guided by your app's rendering capabilities.
[19:50] Here I set the maximum linear exposure of the color picker to be
[19:54] twice the SDR’s peak white.
[19:59] In iOS 18, UIImageView intelligently falls back HDR to SDR,
[20:04] ensuring that key content in the UI stands out.
[20:08] In iOS 26 this behavior is expanded to video, and your own custom content
[20:13] can participate as well.
[20:16] Use the new UITraitHDRHeadroomUsage trait to monitor when your HDR content
[20:22] should fall back to SDR.
[20:26] To learn more about HDR, check out the videos
[20:29] “Use HDR for dynamic image experiences in your app”
[20:33] and “Support HDR images in your app”.
[20:38] Building on NSNotification.Name API, UIKit in iOS 26 now represents
[20:44] each notification as a dedicated NotificationCenter.Message type.
[20:48] This gives you a strongly typed value for registering observers
[20:53] and for retrieving event details.
[20:55] Here is an example of adjusting the layout when the keyboard appears:
[21:00] I register for the keyboardWillShow notification type,
[21:03] then, in the handler, I pull the animation duration
[21:07] and the keyboard frame straight from the message.
[21:11] Finally, I animate my constraints using those values—no need for userInfo lookups
[21:17] or manual casting!
[21:19] With each release, the continuous evolution of UIKit brings you modern,
[21:23] robust APIs for today’s best practices.
[21:27] And as you adopt those, we are deprecating the legacy methods.
[21:31] UIScene adoption makes your apps portable and highly flexible
[21:35] so we’re deprecating many UIApplication focused APIs.
[21:40] Legacy UIApplicationDelegate callbacks and UIApplicationLaunchOptionKeys
[21:46] no longer apply,
[21:47] and only the init windowScene initializer for UIWindow remains.
[21:53] Every other initializer is deprecated.
[21:57] In the release following iOS 26, any UIKit app built with the latest SDK
[22:02] will be required to use the UIScene life cycle, otherwise it will not launch.
[22:09] Adopt the UIScene life cycle everywhere, not just in multi-window apps!
[22:16] For details on how to do that, read the tech note:
[22:19] “Migrating to the UIKit scene-based life cycle”.
[22:24] For more information on how to maximize the flexibility of your app,
[22:28] including new APIs that will help you migrate away from UIRequiresFullScreen,
[22:34] check out the video “Make your UIKit app more flexible”.
[22:40] Apps dealing with a variety of document types
[22:43] frequently need to launch external viewers.
[22:46] In iOS 26 the existing openURL method now accepts file URLs
[22:53] so you can now hand-off documents that are not natively supported by your app.
[22:58] If a default app exists for that file type,
[23:00] the system launches it and passes along your URL.
[23:05] If not, openURL returns false, giving you an option to handle the fallback yourself,
[23:11] for example, by using a quick look preview controller.
[23:16] SF Symbols got improved in iOS 26.
[23:20] SF Symbols 7 adds the ability to draw symbols, starting with two new effects.
[23:26] Draw Off, like the Disappear effect, uses the draw animation to hide a symbol.
[23:32] Draw On, like Appear, shows a hidden symbol by drawing it.
[23:38] Symbols can now support variable draw, a new mode for variable value.
[23:44] This draws arbitrary values along a path, such as for this progress indicator.
[23:51] You can also use it with the Automatic symbol content transition
[23:54] to animate across variable values.
[23:58] Magic Replace transitions can also perform
[24:01] special draw animations between certain symbols.
[24:05] For example, this transition between the circle symbol and the filled
[24:09] checkmark symbol now fills the circle and draws the checkmark.
[24:15] The new draw animations are incredibly useful for buttons, so UIKit has new API
[24:20] to easily adopt symbol content transitions in UIButton.
[24:25] Use the new symbolContentTransition property on UIButton.Configuration
[24:29] to specify a symbol content transition, such as replace.
[24:34] When the button’s symbol changes, say when its selection state toggles,
[24:38] UIKit performs the transition.
[24:41] SF Symbols 7 introduces other capabilities, too,
[24:45] like the new color rendering mode option.
[24:49] Apps can specify Gradient to color their symbols
[24:52] using automatically-generated gradients rather than flat colors.
[24:57] To learn how to fully customize drawing and gradients,
[25:01] watch “What’s new in SF Symbols 7”.
[25:04] And for a refresher on how to use symbol effects for animation,
[25:09] check out “Animate symbols in your app”.
[25:13] What’s next?
[25:15] Compile your app using the iOS 26 SDK.
[25:19] Review how your app responds to the new design and refine your UIs and styling
[25:23] to match the new aesthetics.
[25:26] Use standard containers like UISplitViewController and UITabBarController
[25:31] to get support for flexible layouts.
[25:35] Implement your app’s menus with the new menu APIs.
[25:39] And adopt updateProperties method and observation tracking
[25:42] to streamline your code and improve performance.
[25:47] Thank you!
[25:48] I’m excited to see how you use these improvements
[25:50] to make your apps even more powerful and delightful to use!

## Code

### 4:56 - Main menu system configuration

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=296)

```swift
// Main menu system configuration

var config = UIMainMenuSystem.Configuration()

// Declare support for default commands, like printing
config.printingPreference = .included

// Opt out of default commands, like inspector
config.inspectorPreference = .removed

// Configure the Find commands to be a single "Search" element
config.findingConfiguration.style = .search
```

### 5:39 - Main menu system build configuration

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=339)

```swift
// Main menu system configuration

// Have the main menu system build using this configuration, and make custom additions.
// Call this early, e.g. in application(_:didFinishLaunchingWithOptions:), and call it once
UIMainMenuSystem.shared.setBuildConfiguration(config) { builder in
    builder.insertElements([...], afterCommand: #selector(copy(_:)))

    let deleteKeyCommand = UIKeyCommand(...)
    builder.replace(command: #selector(delete(_:)), withElements: [deleteKeyCommand])
}
```

### 7:01 - Keyboard shortcut repeatability

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=421)

```swift
// Keyboard shortcut repeatability

let keyCommand = UIKeyCommand(...)
keyCommand.repeatBehavior = .nonRepeatable
```

### 7:43 - Focus-based deferred menu elements (App Delegate)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=463)

```swift
// Focus-based deferred menu elements

extension UIDeferredMenuElement.Identifier {
    static let browserHistory: Self = .init(rawValue: "com.example.deferred-element.history")
}

// Create a focus-based deferred element that will display browser history
let historyDeferredElement = UIDeferredMenuElement.usingFocus(
    identifier: .browserHistory,
    shouldCacheItems: false
)

// Insert it into the app’s custom History menu when building the main menu
builder.insertElements([historyDeferredElement], atEndOfMenu: .history)
```

### 8:06 - Focus-based deferred menu elements (View Controller)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=486)

```swift
// Focus-based deferred menu elements

class BrowserViewController: UIViewController {

    // ...
  
    override func provider(
        for deferredElement: UIDeferredMenuElement
    ) -> UIDeferredMenuElement.Provider? {
        if deferredElement.identifier == .browserHistory {
            return UIDeferredMenuElement.Provider { completion in
                let browserHistoryMenuElements = profile.browserHistoryElements()
                completion(browserHistoryMenuElements)
            }
        }
        return nil
    }
}
```

### 10:54 - Using an Observable object and automatic observation tracking

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=654)

```swift
// Using an Observable object and automatic observation tracking

@Observable class UnreadMessagesModel {
    var showStatus: Bool
    var statusText: String
}

class MessageListViewController: UIViewController {
    var unreadMessagesModel: UnreadMessagesModel

    var statusLabel: UILabel
    
    override func viewWillLayoutSubviews() {
        super.viewWillLayoutSubviews()

        statusLabel.alpha = unreadMessagesModel.showStatus ? 1.0 : 0.0
        statusLabel.text = unreadMessagesModel.statusText
    }
}
```

### 11:48 - Configuring a UICollectionView cell with automatic observation tracking

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=708)

```swift
// Configuring a UICollectionView cell with automatic observation tracking

@Observable class ListItemModel {
    var icon: UIImage
    var title: String
    var subtitle: String
}

func collectionView(
    _ collectionView: UICollectionView, cellForItemAt indexPath: IndexPath
) -> UICollectionViewCell {
    let cell = collectionView.dequeueReusableCell(withReuseIdentifier: "Cell", for: indexPath)
    let listItemModel = listItemModel(for: indexPath)
    cell.configurationUpdateHandler = { cell, state in
        var content = UIListContentConfiguration.subtitleCell()
        content.image = listItemModel.icon
        content.text = listItemModel.title
        content.secondaryText = listItemModel.subtitle
        cell.contentConfiguration = content
    }
    return cell
}
```

### 13:27 - Using automatic observation tracking and updateProperties()

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=807)

```swift
// Using automatic observation tracking and updateProperties()

@Observable class BadgeModel {
   var badgeCount: Int?
}

class MyViewController: UIViewController {
   var model: BadgeModel
   let folderButton: UIBarButtonItem

    override func updateProperties() {
        super.updateProperties()

        if let badgeCount = model.badgeCount {
            folderButton.badge = .count(badgeCount)
        } else {
            folderButton.badge = nil
        }
   }
}
```

### 16:57 - Using the flushUpdates animation option to automatically animate updates

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=1017)

```swift
// Using the flushUpdates animation option to automatically animate updates

// Automatically animate changes with Observable objects
UIView.animate(options: .flushUpdates) {
    model.badgeColor = .red
}
```

### 17:23 - Automatically animate changes to Auto Layout constraints with flushUpdates

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=1043)

```swift
// Automatically animate changes to Auto Layout constraints
UIView.animate(options: .flushUpdates) {
    // Change the constant of a NSLayoutConstraint
    topSpacingConstraint.constant = 20
    
    // Change which constraints are active
    leadingEdgeConstraint.isActive = false
    trailingEdgeConstraint.isActive = true
}
```

### 18:07 - Setting up a UIHostingSceneDelegate

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=1087)

```swift
// Setting up a UIHostingSceneDelegate

import UIKit
import SwiftUI

class ZenGardenSceneDelegate: UIResponder, UIHostingSceneDelegate {
    static var rootScene: some Scene {
        WindowGroup(id: "zengarden") {
            ZenGardenView()
        }

        #if os(visionOS)
        ImmersiveSpace(id: "zengardenspace") {
            ZenGardenSpace()
        }
        .immersionStyle(selection: .constant(.full),
                        in: .mixed, .progressive, .full)
        #endif 
    }
}
```

### 18:28 - Using a UIHostingSceneDelegate

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=1108)

```swift
// Using a UIHostingSceneDelegate 

func application(_ application: UIApplication,
    configurationForConnecting connectingSceneSession: UISceneSession,
    options: UIScene.ConnectionOptions) -> UISceneConfiguration {

    let configuration = UISceneConfiguration(name: "Zen Garden Scene",
                                             sessionRole: connectingSceneSession.role)

    configuration.delegateClass = ZenGardenSceneDelegate.self
    return configuration
}
```

### 18:41 - Requesting a scene

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=1121)

```swift
// Requesting a scene

func openZenGardenSpace() {
    let request = UISceneSessionActivationRequest(
        hostingDelegateClass: ZenGardenSceneDelegate.self,
        id: “zengardenspace")!
  
    UIApplication.shared.activateSceneSession(for: request)
}
```

### 19:18 - HDR color support

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=1158)

```swift
// Create an HDR red relative to a 2.5x peak white
let hdrRed = UIColor(red: 1.0, green: 0.0, blue: 0.0, alpha: 1.0, linearExposure: 2.5)
```

### 19:50 - HDR color picking

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=1190)

```swift
// Support picking HDR colors relative to a 
// maximum peak white of 2x
colorPickerController.maximumLinearExposure = 2.0
```

### 20:06 - Mixing SDR and HDR content

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=1206)

```swift
// Mixing SDR and HDR content

registerForTraitChanges([UITraitHDRHeadroomUsageLimit.self]) { traitEnvironment, previousTraitCollection in
    let currentHeadroomLimit = traitEnvironment.traitCollection.hdrHeadroomUsageLimit
    // Update HDR usage based on currentHeadroomLimit’s value
}
```

### 20:54 - Adopting Swift notifications

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=1254)

```swift
// Adopting Swift notifications

override func viewDidLoad() {
    super.viewDidLoad()

    let keyboardObserver = NotificationCenter.default.addObserver(
        of: UIScreen.self
        for: .keyboardWillShow
    ) { message in
        UIView.animate(
            withDuration: message.animationDuration, delay: 0, options: .flushUpdates
        ) {
            // Use message.endFrame to animate the layout of views with the keyboard
            let keyboardOverlap = view.bounds.maxY - message.endFrame.minY
            bottomConstraint.constant = keyboardOverlap
        }
    }
}
```

### 24:26 - Using a symbol content transition to automatically animate symbol updates

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/243/?time=1466)

```swift
// Using a symbol content transition to automatically animate symbol updates

var configuration = UIButton.Configuration.plain()
configuration.symbolContentTransition = UISymbolContentTransition(.replace)
```
