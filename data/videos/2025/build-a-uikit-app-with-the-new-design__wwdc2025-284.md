---
source_url: "https://developer.apple.com/videos/play/wwdc2025/284/"
video_id: "wwdc2025-284"
title: "Build a UIKit app with the new design"
year: 2025
fetched_at: "2026-06-17T14:42:17+00:00"
---

# Build a UIKit app with the new design

## Title

Build a UIKit app with the new design

## Description

Update your UIKit app to take full advantage of the new design system. We'll dive into key changes to tab views, split views, bars, presentations, search, and controls, and show you how to use Liquid Glass in your custom UI. To get the most out of this video, we recommend first watching “Get to know the new design system” for general design guidance.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/284/4/afb20876-65b2-4aeb-bd50-66e4df1b2281/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 115 | [Open](https://developer.apple.com/videos/play/wwdc2025/284/?time=0) |
| 1:55 | Tab views and split views | 115 | 439 | [Open](https://developer.apple.com/videos/play/wwdc2025/284/?time=115) |
| 7:19 | Navigation and toolbars | 439 | 811 | [Open](https://developer.apple.com/videos/play/wwdc2025/284/?time=439) |
| 13:31 | Presentations | 811 | 918 | [Open](https://developer.apple.com/videos/play/wwdc2025/284/?time=811) |
| 15:18 | Search | 918 | 1044 | [Open](https://developer.apple.com/videos/play/wwdc2025/284/?time=918) |
| 17:24 | Controls | 1044 | 1155 | [Open](https://developer.apple.com/videos/play/wwdc2025/284/?time=1044) |
| 19:15 | Custom elements | 1155 | 1501 | [Open](https://developer.apple.com/videos/play/wwdc2025/284/?time=1155) |
| 25:01 | Next steps | 1501 | 1552 | [Open](https://developer.apple.com/videos/play/wwdc2025/284/?time=1501) |

## Resources

- [Adopting Liquid Glass](https://developer.apple.com/documentation/TechnologyOverviews/adopting-liquid-glass)
- [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/284/4/afb20876-65b2-4aeb-bd50-66e4df1b2281/downloads/wwdc2025-284_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/284/4/afb20876-65b2-4aeb-bd50-66e4df1b2281/downloads/wwdc2025-284_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [Get to know the new design system](https://developer.apple.com/videos/play/wwdc2025/356)
- **WWDC25**: [Make your UIKit app more flexible](https://developer.apple.com/videos/play/wwdc2025/282)
- **WWDC25**: [Meet Liquid Glass](https://developer.apple.com/videos/play/wwdc2025/219)
- **WWDC25**: [What’s new in UIKit](https://developer.apple.com/videos/play/wwdc2025/243)
- **WWDC24**: [Elevate your tab and sidebar experience in iPadOS](https://developer.apple.com/videos/play/wwdc2024/10147)
- **WWDC24**: [Enhance your UI animations and transitions](https://developer.apple.com/videos/play/wwdc2024/10145)

## Summary

### 0:00 - Introduction

Learn how you can incorporate the new design language of iOS 26 into your apps. The new design, centered around the dynamic and translucent material called Liquid Glass, automatically updates the appearance of apps recompiled with the latest SDK. This video covers various aspects of the new design, including the updated look and behavior of tab views, split views, navigation bars, toolbars, and more, which now feature Liquid Glass elements. There is also guidance on bringing the Liquid Glass to custom UI elements.

### 1:55 - Tab views and split views

'UITabBarController' and 'UISplitViewController' now have a modern Liquid Glass appearance. Tab bars on iPhone now float above content and can minimize on scroll, enhancing focus. You can customize this behavior and add an accessory view above the tab bar, which animates down when minimized. On iPad, tab bars and sidebars also float in Liquid Glass. Apps adopting 'UITab' and 'UITabGroup' automatically adapt between tab bar and sidebar views. Sidebars look best with vibrant content extending underneath, achieved using the new 'UIBackgroundExtensionView', which creates a seamless visual effect.

### 7:19 - Navigation and toolbars

In iOS 26, navigation and toolbars feature a new glass-like appearance, floating above content with automatic grouping of bar button items into visual groups sharing glass backgrounds. Text buttons, system "Done" and "Close" buttons, and prominent style buttons have separate backgrounds. You can customize button groups, tint colors, and backgrounds. 'UINavigationItem' gives more control over title and large title areas, and also allows to set subtitles. Scroll views underneath navigation bars or toolbars apply an edge effect for legibility.

### 13:31 - Presentations

The design of presentations, menus, popovers, sheets, and action sheets is now updated to enhance visual continuity. Glass buttons morph into overlays for menus and popovers, and sheets now adapt their appearance from smaller to larger heights. Action sheets on both iPhone and iPad are anchored to their source views, appearing directly over them. Remove custom backgrounds from sheets, and specify source views for action sheets and alert controllers to apply the new transitions and behaviors. Inline action sheets on iPhone no longer have a cancel button because tapping anywhere else dismisses them.

### 15:18 - Search

The search experience across iPhone and iPad is enhanced in iOS 26. On iPhone, the search bar now sits in the toolbar, appearing as an expanded field or button based on space. On iPad, search is at the trailing edge of the navigation bar for split views, or as a dedicated tab in a 'UITabBarController', which expands into a search field when tapped. You can also customize search placement in sidebars, tab bars, and navigation bars, and enable automatic search field activation upon tab selection.

### 17:24 - Controls

iOS controls have undergone a subtle redesign, maintaining their familiarity while incorporating new Liquid Glass effects. Sliders have enhanced features such as momentum preservation, stretching, and the option to display tick marks, neutral values, and a thumbless style resembling a progress bar. Two new Liquid Glass appearances are available for buttons. Make sure that your layouts accommodate the updated control sizes.

### 19:15 - Custom elements

UIKit provides APIs for you to bring Liquid Glass to your custom UI. Use Liquid Glass sparingly for the most important elements. Apply the effect to custom views using a 'UIVisualEffectView' and 'UIGlassEffect', and customize shape, appearance, and tint color. You can animate Liquid Glass elements to materialize, dematerialize, and merge seamlessly like water droplets when overlapping. The 'UIGlassContainerEffect' ensures uniform adaptation and consistency across different backgrounds. Interactive elements can scale and bounce upon user interaction, enhancing the experience.

### 25:01 - Next steps

Liquid Glass introduces new UIKit components and materials that you can easily integrate into apps. Build your apps with Xcode 26, audit each screen, and consider replacing custom controls with standard UIKit ones. Leverage Liquid Glass to enhance your app's design while making special use cases stand out.

## Transcript

[00:07] Hi, welcome to “Build a UIKit app with the new design”.
[00:11] I’m Sanaa, an engineer on the UIKit team.
[00:15] In this video, I will show you how to adopt the new design,
[00:18] and bring Liquid Glass to your apps!
[00:21] iOS 26 introduces a beautiful new design,
[00:25] updating the look and feel
[00:27] of materials and controls across the system.
[00:30] Central to this design is a new material called Liquid Glass.
[00:35] It is translucent, dynamic and alive.
[00:39] Throughout the system, UIKit’s components and materials
[00:43] have been updated with Liquid Glass.
[00:46] Your apps get this new appearance
[00:48] as soon as you recompile with the new SDK.
[00:52] If you haven’t already, I highly recommend watching
[00:55] the design videos “Meet Liquid Glass”
[00:58] and “Design with the Liquid Glass design system”
[01:01] to gain an overview,
[01:03] and learn the best practices of the new design system.
[01:07] I will start with how tab views and split views
[01:09] adopt the new design system, and float above the content.
[01:14] Then, I will cover the new look and behavior
[01:16] of navigation bars and toolbars,
[01:19] which are now transparent, contain liquid glass buttons,
[01:22] and give more space to your content.
[01:26] After that, I will go over the new updates to presentations,
[01:30] including an updated zoom transition,
[01:33] and new behavior for alerts and action sheets.
[01:38] Then, I will describe
[01:39] how the Search experience has been updated,
[01:41] with more options for the search bar positioning.
[01:45] I will go over Controls, like buttons, switches, and sliders,
[01:49] and finish with how to adopt
[01:51] the Liquid Glass look and feel in your custom UI elements.
[01:57] I will start with Tab views and split views.
[02:01] UITabBarController and UISplitViewController
[02:04] have been updated with the new liquid glass appearance.
[02:09] Tab bars provide persistent, top-level navigation within your app.
[02:13] They provide an overview of your app at a glance,
[02:16] and help people quickly switch from section to section.
[02:20] With the new design, the tab bar on iPhone
[02:23] floats above the content,
[02:25] and can be configured to minimize on scroll,
[02:28] keeping the focus on your content.
[02:31] To allow the tab bar to minimize on scroll
[02:34] set tabBarMinimizeBehavior to the desired direction.
[02:38] Here, the TV app is setting it to .onScrollDown.
[02:43] The tab bar re-expands when scrolling in the opposite direction.
[02:49] Above the tab bar, you can have an accessory view
[02:51] like the mini player in the Music app.
[02:54] UITabBarController displays the accessoryView above the tab bar,
[02:59] matching its appearance.
[03:01] When the tab bar is minimized, the accessory view animates down
[03:04] to display inline with the tab bar.
[03:08] To set a bottom accessory,
[03:10] create a UITabAccessory with your contentView.
[03:15] Then, set the bottomAccessory property
[03:18] on UITabBarController.
[03:21] When the accessory is inline with the tab bar,
[03:24] there is less space available to display it.
[03:27] Here, the Music app is accommodating
[03:29] the reduced space by hiding
[03:31] some of the media controls in the Mini player.
[03:36] To adjust the accessory view,
[03:38] register to observe changes to the tabAccessoryEnvironment trait.
[03:43] Check if the accessory view is inline with the tab bar,
[03:47] and update the view if needed.
[03:50] You can also use updateProperties
[03:53] to update your accessory view
[03:55] with the automatic trait tracking behavior.
[03:58] To learn more about automatic trait tracking
[04:01] and the new updateProperties method, check out “What’s new in UIKit”.
[04:06] On iPad, the tab bar and sidebar are also lifted into Liquid Glass.
[04:11] They float above your app’s content when using UITabBarController.
[04:16] By adopting UITab and UITabGroup,
[04:19] you get automatic adaptivity for your app,
[04:22] allowing people to switch between tab bar and sidebar on iPad.
[04:26] To learn more, check out the videos
[04:29] “Elevate your tab and sidebar experience in iPadOS”
[04:32] from WWDC24,
[04:34] and "Make your UIKit app more flexible”
[04:36] from WWDC25.
[04:39] With the new design, Sidebars look best
[04:42] when there is vibrant content underneath
[04:44] matching the main scroll view.
[04:46] The TV app on iOS 26 is a great example of this.
[04:50] The artwork appears to extend across the entire screen
[04:54] and underneath the sidebar.
[04:56] It remains centered, and fully visible.
[04:59] This effect is used across many apps in iOS 26,
[05:02] and your app will also look great using the new UIBackgroundExtensionView!
[05:08] The ExtensionView should cover the entire width,
[05:10] including the leading safe area inset for the sidebar.
[05:14] The input of the effect is a content view you provide.
[05:18] For example, an image view.
[05:20] It is placed in the view hierarchy
[05:23] and seamlessly extended to fill the empty space.
[05:28] This is a special effect that should be used with purpose.
[05:32] Sections like the list of episodes at the bottom
[05:34] naturally scroll underneath the sidebar and don't need to be extended.
[05:39] Elements on top of the artwork,
[05:41] like the show name and description,
[05:44] also shouldn't be extended.
[05:46] Make sure to add these as siblings
[05:48] of the extension view, not as subviews.
[05:52] The show view controller
[05:54] already has an image view for the poster artwork.
[05:57] To add the effect, create a BackgroundExtensionView,
[06:02] and assign the image view to its contentView property.
[06:05] Add the extensionView to your hierarchy.
[06:08] And finally, add the detailsView as a sibling of the extensionView.
[06:13] By default, the content view fills the safe area of the extension view.
[06:18] All edges with a positive safe area inset
[06:21] get extended to fill the empty space.
[06:24] In this example, these are the top edge for the navigation and status bar,
[06:29] and the leading edge for the sidebar.
[06:32] Because the TV app has very little content
[06:34] in the navigation bar that could cover the artwork,
[06:37] it doesn't need the extension effect at the top.
[06:40] Instead, the content view is manually positioned
[06:43] outside the safe area at the top.
[06:46] I will go back to the code example to manually adjust the effect layout.
[06:52] First, set automaticallyPlacesContentView to false on the extensionView.
[06:58] Use AutoLayout constraints
[06:59] to position the image view at the top of the screen.
[07:03] And to extend the image view underneath the sidebar,
[07:06] add a constraint for the leadingAnchor
[07:08] equal to the extensionView's safeAreaLayoutGuide.
[07:13] And don't forget to add constraints
[07:15] for the trailing and bottom anchors as well.
[07:19] Now I’ll go over how navigation bars
[07:21] and toolbars look and behave in the new design.
[07:25] In iOS 26, navigation bars and toolbars
[07:28] also adopt the new glass appearance and float above the content.
[07:33] When you specify toolbar or navigation barButton items,
[07:36] the system automatically separates them into visual groups of items.
[07:41] Each group shares a glass background.
[07:44] By default, bar button items using images
[07:48] share the background with other image buttons.
[07:51] Button groups with multiple items, also share their backgrounds.
[07:57] Text buttons, the system “Done” and “Close” buttons,
[08:00] and prominent style buttons have separate glass backgrounds .
[08:04] This example shows these rules in action,
[08:07] where the “Select” button at the beginning,
[08:10] and the “Done” button at the end
[08:11] don’t share the glass background with the 4 image buttons in the middle.
[08:16] To set up the navigationBar,
[08:18] assign all BarButtonItems directly
[08:20] to the navigationItem’s rightBarButtonItems.
[08:24] This gets the default system behavior that I described previously.
[08:29] To further break items into separate groups,
[08:32] use a fixedSpace item.
[08:34] In this example, I want to separate the “Share” button,
[08:37] so I insert a fixedSpace between the share and info buttons.
[08:43] Bar buttons use labelColor by default
[08:45] to improve legibility.
[08:47] If color is needed to communicate information
[08:49] about the action,
[08:50] you can specify a different tint color.
[08:54] For example, here I’m going to update the flag button
[08:57] to use systemOrange as the tintColor.
[09:01] Only the Flag symbol will get colored.
[09:04] To tint the button background,
[09:06] set the style to prominent.
[09:10] Previously, you might have used flexible spaces
[09:13] to evenly distribute the items in your toolbar.
[09:16] With Liquid Glass, by default, each flexibleSpace item
[09:20] separates the background between items.
[09:24] To evenly distribute the items,
[09:26] and group them in a single background
[09:29] use flexible spaces with hidesSharedBackground set to false.
[09:35] In iOS 26, UINavigationItem
[09:38] provides more control over the title
[09:40] and large title areas in the navigationBar.
[09:43] This includes the addition of a new subtitle
[09:46] that is rendered below the title.
[09:49] Use attributed strings for fine grained adjustments
[09:53] to both the title and subtitle.
[09:56] Specify custom views to add interactive elements
[10:01] Large titles are now placed at the top of the content scroll view,
[10:05] and scroll with the content underneath the bar.
[10:09] To keep the large title visible,
[10:11] extend the scroll view fully under the navigationBar.
[10:16] In this example, Mail places the search field in the toolbar,
[10:20] and shows the number of unread emails
[10:22] in the navigation bar using the new subtitle API.
[10:27] When filtering emails, Mail shows the current filter
[10:30] in a button below the large title.
[10:32] The button is set as the largeSubtitleView
[10:35] on the navigationItem,
[10:37] appearing below the large title in the navigationBar.
[10:41] As part of the new design system in iOS 26,
[10:44] the bar background is now transparent by default.
[10:48] Remove any background customization from your navigation and toolbars.
[10:53] Using UIBarAppearance or backgroundColor
[10:55] interferes with the glass appearance.
[10:59] Bar buttons use a glass background.
[11:01] Lay out your customView contents using the layout margins
[11:04] to get the correct spacing.
[11:07] All scroll views underneath navigation or toolbars
[11:10] automatically apply a visual treatment.
[11:12] This ensures legibility of overlapping content in the bars.
[11:17] This is called an edge effect.
[11:20] This new edge effect isn’t just for system bars.
[11:23] You can also use it with custom containers of views
[11:26] that overlay an edge of a scroll view!
[11:29] This example shows two buttons overlaying the bottom edge of the scroll view.
[11:34] To insert an edge effect behind this stack of buttons,
[11:37] create a ScrollEdgeElementContainerInteraction,
[11:41] assign the contentScrollView and the edge,
[11:45] then add it to the buttonsContainerView.
[11:48] For denser UIs with a lot of floating elements,
[11:50] opt in to a hard edge style on any edge of a scroll view.
[11:55] This has a similar appearance to the standard bar backgrounds in iOS 18.
[11:59] Enable it by setting the style of the edge effect to .hard
[12:04] iOS 18 introduced an always-interactive, interruptible zoom transition.
[12:09] iOS 26 brings the same fluidity to the standard navigation slide transition.
[12:15] Here, I’m using the Notes app.
[12:17] I can open a note and the app
[12:19] stays responsive during the transition.
[12:23] I can immediately swipe back if I selected the wrong note,
[12:28] or start scrolling while the transition is still settling.
[12:32] Similarly, I can immediately tap the back button multiple times
[12:36] to go even further back quickly.
[12:40] This is great because people can interact with your app at any time.
[12:44] But of course, that also means
[12:46] that your app needs to be ready to interact at any time.
[12:49] To learn how to correctly handle interruptible transitions,
[12:53] check out the video
[12:54] “Enhance your UI animations and transitions”.
[12:58] I can now also swipe back anywhere within the content area,
[13:02] not just the leading edge.
[13:04] The new content backswipe gesture
[13:06] automatically checks for other competing interactions.
[13:11] For example, Swipe actions prevent content backswipe.
[13:15] However, non-interactive areas
[13:18] would allow it.
[13:21] To gain priority over content backswipe,
[13:23] custom gestures need to set failure requirements
[13:27] on interactiveContentPopGestureRecognizer.
[13:32] The new design extends to presentations as well,
[13:35] including the new dynamic zoom transition.
[13:39] When a presentation, like a menu or a popover is originated
[13:43] from a glass button, the button morphs into the overlay.
[13:48] This maintains visual continuity
[13:50] between the source and the presentation
[13:52] throughout the animation.
[13:55] Menus get this behavior automatically.
[13:59] Popovers also get this new animation when their source is a barButtonItem.
[14:05] Sheets can adopt this effect by using the updated Zoom Transition
[14:09] Set the preferred transition
[14:11] on the presented viewController to .zoom
[14:15] and return the source barButtonItem in the closure.
[14:20] Sheets have an updated design in iOS 26.
[14:24] They adapt their appearance from smaller to larger heights.
[14:28] To take advantage of their new glass appearance,
[14:30] remove any custom backgrounds.
[14:33] ActionSheets on iPad are anchored to their source views.
[14:37] Starting in iOS 26, they behave the same on iPhone,
[14:41] appearing directly over the originating view.
[14:46] On the alertController, make sure to set the sourceItem
[14:49] or the sourceView on popoverPresentationController,
[14:53] regardless of which device it’s displayed on.
[14:56] Assigning the source view automatically applies
[14:59] the new transitions to action sheets as well!
[15:03] Action sheets presented inline
[15:05] don’t have a cancel button
[15:07] because the cancel action is implicit
[15:09] by tapping anywhere else.
[15:11] If you don’t specify a source, the action sheet will be centered,
[15:15] and you will have a cancel button.
[15:18] iOS 26 provides a new, more integrated search experience,
[15:22] letting you position the search field
[15:24] where it best suits the needs of your app.
[15:28] On iPhone, the search bar moves automatically to the toolbar,
[15:32] this keeps the search field easily accessible.
[15:36] If you already have a toolbar,
[15:38] include a searchBarPlacementBarButtonItem
[15:41] along with other bar buttons.
[15:43] This will position search exactly where you want.
[15:48] It will appear either as an expanded field
[15:50] or a toolbar button, depending on available space.
[15:55] On iPad, for universally accessible search,
[15:58] follow the macOS toolbar pattern.
[16:01] Place search at the trailing edge of the navigationBar.
[16:05] This is ideal for split views.
[16:08] To enable this behavior, set
[16:10] searchBarPlacementAllowsExternalIntegration
[16:14] on the navigation item to true.
[16:17] To have search available while switching between views,
[16:21] use a UITabBarController.
[16:23] It can now include a distinct tab for Search on the trailing side.
[16:27] When tapped, the search button expands
[16:30] into a search field, and the other buttons collapse.
[16:34] This search tabView is a great place for placing search suggestions.
[16:39] By default, one of these suggestions
[16:42] can be selected, or the search field
[16:44] can be tapped to start searching.
[16:48] To have the search field activate automatically
[16:50] when the search tab is tapped,
[16:52] set automaticallyActivateSearch to true on that tab.
[16:57] For dedicated search views,
[16:59] consider including search as a section in the sidebar or tab bar.
[17:03] The search bar can be integrated in the trailing edge
[17:06] of the navigation bar, stacked,
[17:08] or placed centered in the regular width on iPad.
[17:12] To center the searchBar, use integratedCentered
[17:15] as the preferredSearchBarPlacement.
[17:18] When the tab bar is visible, the search bar is placed below it
[17:24] Now I’ll talk about the updated look of controls.
[17:28] Controls on iOS are redesigned with a new look and feel,
[17:32] while remaining completely familiar.
[17:35] Sizes are updated slightly for controls like UISwitch.
[17:39] Check that your layouts are set up to accommodate size updates.
[17:43] Control thumbs, like those on switch and segmentedControl,
[17:47] automatically have a new liquid glass appearance for interactions.
[17:52] In addition to the existing button styles,
[17:55] two new glass appearances
[17:57] are available with UIButtonConfiguration.
[18:00] Use the .glass() configuration to get standard glass.
[18:03] And .prominentGlass() to get glass tinted with your app’s tint color.
[18:07] And with sliders, in addition to the liquid glass effects
[18:10] on the thumb, they now preserve
[18:12] momentum and stretch when they are moved.
[18:15] On iOS 26, sliders now support tick marks with a TrackConfiguration.
[18:21] This configuration is used to set up the look and behavior for the slider.
[18:26] For example, to limit this speed slider to only 5 values,
[18:30] set a track configuration with allowsTickValuesOnly
[18:34] and 5 tick marks.
[18:38] Sliders can also be configured to use a neutral value,
[18:41] to anchor the slider fill at any location along the track,
[18:45] instead of just the minimum end.
[18:47] This lets the slider fill show the difference
[18:50] between the selected value and the neutral value.
[18:53] In this example, the slider fill shows
[18:55] a higher speed selected than the default one.
[18:59] Sliders can also take a thumbless style
[19:01] to look like a progress bar when not interactive.
[19:05] This is great for media playback,
[19:07] to not distract with a large thumb
[19:08] while the media is playing.
[19:10] Those are places where system controls have adopted liquid glass.
[19:15] For your special use cases, UIKit also offers APIs
[19:18] to adopt the new Liquid Glass look and feel.
[19:22] When using Liquid Glass in your UI,
[19:24] it is crucial to keep the design intent of liquid glass in mind.
[19:28] Liquid Glass is distinct from other visual effects,
[19:31] like UIBlurEffect.
[19:33] As such, it has specific places where it is appropriate to use.
[19:38] Liquid Glass is designed to be an interactive layer.
[19:41] It floats above your content, right below your fingertips,
[19:45] and provides the main controls that the user touches.
[19:50] For that reason, limit Liquid Glass
[19:52] to the most important elements of your app.
[19:56] Where possible, use the system views
[19:58] and controls for the best experience.
[20:02] Maps uses Liquid Glass for custom buttons
[20:04] that are floating above the map.
[20:07] They feel natural as a distinct control layer.
[20:10] This makes them a great candidate,
[20:12] to use the glass effect for a floating illusion.
[20:16] And when the sheet expands,
[20:17] Maps removes the buttons.
[20:19] This prevents glass elements from overlapping other glass elements,
[20:23] and keeps the illusion of a single floating layer
[20:26] of glass intact.
[20:29] To use glass with custom views,
[20:31] create a UIVisualEffectView,
[20:34] create a new UIGlassEffect,
[20:37] in an animation block, set the effect.
[20:41] Glass appears using a special materialize animation.
[20:46] By default, the glass is in a capsule shape.
[20:50] To customize the shape,
[20:51] use the new cornerConfiguration API.
[20:55] Glass has a dark and a light appearance.
[20:58] It adapts to the selected userInterfaceStyle.
[21:02] When adding glass to an existing glass container,
[21:05] it adapts its appearance automatically.
[21:08] To have corners automatically adapt to their container,
[21:12] use .containerRelative cornerConfiguration.
[21:15] When moving the view closer to the container’s corner,
[21:19] its corner radius adapts automatically.
[21:23] When moving further away
[21:25] the corner radius decreases, to maintain concentricity automatically.
[21:30] Glass adapts the appearance based on its size.
[21:34] A larger size is more opaque.
[21:38] A smaller size is clearer,
[21:40] and switches between light and dark mode automatically,
[21:44] to increase contrast.
[21:48] To add content, like labels and images,
[21:52] use the visualEffectView’s contentView.
[21:55] The label automatically becomes vibrant, based on its textColor.
[22:00] This ensures legibility against a wide variety of backgrounds.
[22:06] Depending on the colors behind,
[22:08] the glass and its content will switch to light or dark mode automatically,
[22:12] when using dynamic colors.
[22:16] To highlight prominent views,
[22:18] set .tintColor on the glass,
[22:20] and animate it alongside any other glass properties.
[22:24] Animate changes to your content, like textColor, here at the same time.
[22:33] To use a custom tint color with glass,
[22:36] create a new UIGlassEffect,
[22:39] assign a custom tintColor,
[22:41] and animate the effect to the new UIGlassEffect.
[22:45] Tinted glass color, automatically adapts to a vibrant version.
[22:49] To remove content on top of your glass,
[22:51] animate the content’s alpha to zero.
[23:03] Interactive system elements, like buttons,
[23:06] react to user interactions.
[23:09] When tapping the button, it scales and bounces.
[23:13] To get that same kind of interactivity in your custom views,
[23:16] set isInteractive to true on the glassEffect.
[23:21] And finally, when you no longer need the glass on screen
[23:25] animate it out by setting the effect to nil.
[23:29] Always prefer setting the effect property over the alpha
[23:33] to ensure that the glass dematerializes
[23:35] or materializes with the appropriate animation.
[23:39] In these examples, there was only a single view using Liquid Glass.
[23:44] Glass has additional, built-in behavior, when multiple elements interact.
[23:49] Liquid Glass can seamlessly blend between different shapes.
[23:53] To dynamically merge glass views,
[23:55] use a UIGlassContainerEffect
[23:58] configure a UIVisualEffectView with it,
[24:01] create your glass views,
[24:03] and add them as subviews to your containers contentView.
[24:07] As long as there is space between them,
[24:09] they appear as two separate views.
[24:12] Only if they get closer, they start merging
[24:15] like small droplets of water.
[24:18] To control the distance at which they start affecting each other,
[24:22] use the spacing property on UIGlassContainerEffect.
[24:27] When animating into an overlapping frame,
[24:30] glass views combine into a single shape.
[24:34] To split glass into multiple elements,
[24:36] first, add them to the same position without animation.
[24:40] Then, animate them out together!
[24:46] UIGlassContainerEffect does more than just enabling animations.
[24:51] It enforces a uniform adaptation!
[24:54] Glass dynamically adapts to its background,
[24:57] but still gets a consistent appearance.
[25:01] I went over the UIKit components and materials updated in Liquid Glass.
[25:05] UIKit gives you all the tools you need
[25:07] to update your app to the new design.
[25:10] Going from here, start by building your app with Xcode 26.
[25:15] Much of the new design will work in your app immediately.
[25:19] Audit your app screen by screen, and identify which views stand out.
[25:25] If you have custom controls,
[25:27] decide whether standard UIKit controls
[25:29] may be a better fit.
[25:31] And lastly, determine how you can
[25:33] make your special use cases stand out with Liquid Glass.
[25:38] I am looking forward to checking out your app
[25:40] after you adopt the new design system.
[25:42] Thank you for watching!

## Code

### 2:31 - Minimize tab bar on scroll

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=151)

```swift
// Minimize tab bar on scroll

tabBarController.tabBarMinimizeBehavior = .onScrollDown
```

### 3:08 - Add a bottom accessory

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=188)

```swift
// Add a bottom accessory

let nowPlayingView = NowPlayingView()
let accessory = UITabAccessory(contentView: nowPlayingView)
tabBarController.bottomAccessory = accessory
```

### 3:35 - Update the accessory with the tabAccessoryEnvironment trait

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=215)

```swift
// Update the accessory with the trait

registerForTraitChanges([UITraitTabAccessoryEnvironment.self]) { (view: MiniPlayerView, _) in
    let isInline = view.traitCollection.tabAccessoryEnvironment == .inline
    view.updatePlayerAppearance(inline: isInline)
}

// Automatic trait tracking with updateProperties()
override func updateProperties() {
    super.updateProperties()
    let isInline = traitCollection.tabAccessoryEnvironment == .inline
    updatePlayerAppearance(inline: isInline)
}
```

### 5:51 - Extend content under the sidebar

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=351)

```swift
// Extend content underneath the sidebar

let posterImageView = UIImageView(image: ...)

let extensionView = UIBackgroundExtensionView()
extensionView.contentView = posterImageView
view.addSubview(extensionView)

let detailsView = ShowDetailsView()
view.addSubview(detailsView)
```

### 6:51 - Adjust the effect layout

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=411)

```swift
// Adjust the effect layout

let posterImageView = UIImageView(image: ...)

let extensionView = UIBackgroundExtensionView()
extensionView.contentView = posterImageView
extensionView.automaticallyPlacesContentView = false
view.addSubview(extensionView)

posterImageView.translatesAutoresizingMaskIntoConstraints = false
NSLayoutConstraint.activate([
    posterImageView.topAnchor.constraint(equalTo: extensionView.topAnchor),
    posterImageView.leadingAnchor.constraint(equalTo: extensionView.safeAreaLayoutGuide.leadingAnchor),
    posterImageView.trailingAnchor.constraint(equalTo: extensionView.safeAreaLayoutGuide.trailingAnchor),
    posterImageView.bottomAnchor.constraint(equalTo: extensionView.safeAreaLayoutGuide.bottomAnchor),
])
```

### 8:38 - Custom grouping

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=518)

```swift
// Custom grouping

navigationItem.rightBarButtonItems = [
    doneButton,
    flagButton,
    folderButton,
    infoButton,
    .fixedSpace(0),
    shareButton,
    selectButton
]
```

### 8:53 - UIBarButtonItem tint color and style

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=533)

```swift
// Tint color and style

let flagButton = UIBarButtonItem(image: UIImage(systemName: "flag.fill"))
flagButton.tintColor = .systemOrange
flagButton.style = .prominent
```

### 9:10 - Toolbar with evenly distributed items in a single background

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=550)

```swift
// Toolbar with evenly distributed items, grouped in a single background.

let flexibleSpace = UIBarButtonItem.flexibleSpace()
flexibleSpace.hidesSharedBackground = false

toolbarItems = [
   .init(image: UIImage(systemName: "location")),
   flexibleSpace,
   .init(image: UIImage(systemName: "number")),
   flexibleSpace,
   .init(image: UIImage(systemName: "camera")),
   flexibleSpace,
   .init(image: UIImage(systemName: "trash")),
]
```

### 10:15 - Titles and subtitles

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=615)

```swift
// Titles and subtitles

navigationItem.title = "Inbox"
navigationItem.subtitle = "49 Unread"
```

### 10:27 - Large subtitle view

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=627)

```swift
// Titles and subtitles

navigationItem.title = "Inbox"
navigationItem.largeSubtitleView = filterButton
```

### 11:20 - Edge effect for a custom container

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=680)

```swift
// Edge effect’s custom container

let interaction = UIScrollEdgeElementContainerInteraction()
interaction.scrollView = contentScrollView
interaction.edge = .bottom

buttonsContainerView.addInteraction(interaction)
```

### 11:48 - Hard edge effect style

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=708)

```swift
// Hard edge effect style

scrollView.topEdgeEffect.style = .hard
```

### 13:55 - Morph popover from its source button

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=835)

```swift
// Morph popover from its source button

viewController.popoverPresentationController?.sourceItem = barButtonItem
```

### 14:07 - Morph sheet from bar button

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=847)

```swift
// Morph sheet from bar button

viewController.preferredTransition = .zoom { _ in 
     folderBarButtonItem
}
```

### 14:46 - Source item for action sheets

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=886)

```swift
// Setting source item for action sheets

alertController.popoverPresentationController?.sourceItem = barButtonItem
```

### 15:36 - Placing search in the toolbar

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=936)

```swift
// Place search bar in a toolbar

toolbarItems = [
    navigationItem.searchBarPlacementBarButtonItem,
    .flexibleSpace(),
    addButton
]
```

### 16:01 - Universally accessible search on iPad

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=961)

```swift
// Place search at the trailing edge of the navigation bar

navigationItem.searchBarPlacementAllowsExternalIntegration = true
```

### 16:47 - Activate the search field when search bar is tapped

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1007)

```swift
// Activate the search field when search bar is tapped

searchTab.automaticallyActivatesSearch = true
```

### 17:03 - Search as a dedicated view

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1023)

```swift
// Search as a dedicated view

navigationItem.preferredSearchBarPlacement = .integratedCentered
```

### 17:52 - Buttons

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1072)

```swift
// Standard glass
button.configuration = .glass()

// Prominent glass
tintedButton.configuration = .prominentGlass()
```

### 18:16 - Neutral slider with 5 ticks and a neutral value

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1096)

```swift
// Neutral slider with 5 ticks and a neutral value
slider.trackConfiguration = .init(allowsTickValuesOnly: true,
                                  neutralValue: 0.2,
                                  numberOfTicks: 5)
```

### 18:59 - Thumbless slider

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1139)

```swift
// Thumbless slider
slider.sliderStyle = .thumbless
```

### 20:28 - Glass for custom views

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1228)

```swift
// Adopting glass for custom views

let effectView = UIVisualEffectView()
addSubview(effectView)

let glassEffect = UIGlassEffect()
// Animating setting the effect results in a materialize animation
UIView.animate {
    effectView.effect = glassEffect
}
```

### 20:49 - Custom corner configuration

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1249)

```swift
// Custom corner configuration

UIView.animate {
    effectView.cornerConfiguration = .fixed(8)
}
```

### 20:54 - Dark mode

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1254)

```swift
// Adapting to dark mode

UIView.animate {
    view.overrideUserInterfaceStyle = .dark
}
```

### 21:02 - Adding glass to an existing glass container

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1262)

```swift
// Adding glass to an existing glass container

let container = UIVisualEffectView()
container.effect = UIGlassEffect()

container.contentView.addSubview(effectView)
```

### 21:08 - Container relative corners

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1268)

```swift
// Container relative corners

UIView.animate {
    effectView.cornerConfiguration = .containerRelative()
    effectView.frame.origin = CGPoint(x: 10, y: 10)
}
```

### 21:23 - Container relative corners, animated

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1283)

```swift
// Container relative corners

UIView.animate {
    effectView.frame.origin = CGPoint(x: 30, y: 30)
}
```

### 21:30 - Glass adapts based on its size

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1290)

```swift
// Glass adapts based on its size

UIView.animate {
    view.overrideUserInterfaceStyle = .light
    effectView.bounds.size = CGSize(width: 250, height: 88)
}

UIView.animate {
    effectView.bounds.size = CGSize(width: 150, height: 44)
}
```

### 21:49 - Adding content to glass views

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1309)

```swift
// Adding content to glass views

let label = UILabel()
label.text = "WWDC25"
label.textColor = .secondaryLabel

effectView.contentView.addSubview(label)
```

### 22:15 - Applying tint color to glass

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1335)

```swift
// Applying tint color to glass

let glassEffect = UIGlassEffect()
glassEffect.tintColor = .systemBlue

UIView.animate {
    effectView.effect = glassEffect
    label.textColor = .label
}
```

### 22:33 - Using custom colors with glass

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1353)

```swift
// Using custom colors with glass

let glassEffect = UIGlassEffect()
glassEffect.tintColor = UIColor(displayP3Red: r,
                                green: g,
                                blue: b,
                                alpha: 1)

UIView.animate {
    effectView.effect = glassEffect
    // Animate out the label
    label.alpha = 0
}
```

### 23:03 - Enabling interactive glass behavior

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1383)

```swift
// Enabling interactive glass behavior

let glassEffect = UIGlassEffect()
glassEffect.isInteractive = true

effectView.effect = glassEffect
```

### 23:20 - Animating glass out using dematerialize animation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1400)

```swift
// Animating glass out using dematerialize animation

UIView.animate {
    effectView.effect = nil
}
```

### 23:52 - Adding glass elements to a container

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1432)

```swift
// Adding glass elements to a container

let container = UIGlassContainerEffect()
let containerView = UIVisualEffectView(effect: container)

let glassEffect = UIGlassEffect()
let view1 = UIVisualEffectView(effect: glassEffect)
let view2 = UIVisualEffectView(effect: glassEffect)

containerEffectView.contentView.addSubview(view1)
containerEffectView.contentView.addSubview(view2)
```

### 24:12 - Adjusting the container spacing

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1452)

```swift
// Adjusting the container spacing

let containerEffect = UIGlassContainerEffect()
containerEffect.spacing = 20
containerEffectView.effect = containerEffect
```

### 24:27 - Merging two glass views

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1467)

```swift
// Merging two glass views

UIView.animate {
    view1.frame = finalFrame
    view2.frame = finalFrame
}
```

### 24:33 - Dividing glass into multiple views

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/284/?time=1473)

```swift
// Dividing glass into multiple views

UIView.performWithoutAnimation {
    for view in finalViews {
        containerEffectView.contentView.addSubview(view)
        view.frame = startFrame
    }
}

UIView.animate {
    for view in finalViews {
        view.frame = finalFrame(for: view)
    }
}
```
