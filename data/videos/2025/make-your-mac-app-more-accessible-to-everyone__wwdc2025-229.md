---
source_url: "https://developer.apple.com/videos/play/wwdc2025/229/"
video_id: "wwdc2025-229"
title: "Make your Mac app more accessible to everyone"
year: 2025
fetched_at: "2026-06-17T14:41:32+00:00"
---

# Make your Mac app more accessible to everyone

## Title

Make your Mac app more accessible to everyone

## Description

Learn how to integrate accessibility features that take full advantage of the power and flexibility of macOS. Go beyond the basics to learn how to support VoiceOver and Voice Control, improve the layout of your views, explore how assistive technologies navigate your content, and more.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/229/5/85268a8c-59ed-4f8c-942d-8835f8a76dd3/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Welcome | 0 | 44 | [Open](https://developer.apple.com/videos/play/wwdc2025/229/?time=0) |
| 0:44 | Layout | 44 | 468 | [Open](https://developer.apple.com/videos/play/wwdc2025/229/?time=44) |
| 7:48 | Navigation | 468 | 592 | [Open](https://developer.apple.com/videos/play/wwdc2025/229/?time=468) |
| 9:52 | Interaction | 592 | 739 | [Open](https://developer.apple.com/videos/play/wwdc2025/229/?time=592) |

## Resources

- [Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Accessibility](https://developer.apple.com/documentation/swiftui/view-accessibility)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/229/5/85268a8c-59ed-4f8c-942d-8835f8a76dd3/downloads/wwdc2025-229_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/229/5/85268a8c-59ed-4f8c-942d-8835f8a76dd3/downloads/wwdc2025-229_sd.mp4?dl=1)

## Related Video Links

- **WWDC24**: [Catch up on accessibility in SwiftUI](https://developer.apple.com/videos/play/wwdc2024/10073)
- **WWDC21**: [SwiftUI Accessibility: Beyond the basics](https://developer.apple.com/videos/play/wwdc2021/10119)

## Summary

### 0:00 - Welcome

Learn about enhancing Mac app accessibility. Discover best practices for layout representation, navigation acceleration, and interaction accessibility to ensure everyone can enjoy Mac apps.

### 0:44 - Layout

SwiftUI on macOS lets you make your apps accessible to everyone, particularly those who rely on VoiceOver. SwiftUI creates accessibility elements from views, but you should refine this structure for optimal navigation. Key aspects of macOS accessibility include grouping related elements into containers to create a tree-like structure, which speeds up navigation. You can use modifiers like 'accessibilityElement(children:)' to specify how views and their subviews are represented — as containers, combined elements, or ignored. For example, in Nicholas's text editor app, improvements in the formatting inspector are made by grouping style presets and combining title and apply buttons into single elements. Additionally, use the 'accessibilitySortPriority' modifier to reorder elements, ensuring that more important information is read first.

### 7:48 - Navigation

The example app's accessibility is enhanced with rotors, a VoiceOver feature that allows someone to quickly jump between specific content, such as bookmarked pages. This streamlines navigation, making it as efficient for people using VoiceOver. A new modifier in SwiftUI can suggest initial focus points.

### 9:52 - Interaction

In SwiftUI apps, ensure all interactions are accessible beyond pointer-based methods. Use accessibility actions and keyboard shortcuts for people using VoiceOver, Switch Control, and Voice Control.

## Transcript

[00:06] Hello, I’m Nicholas, an engineer on the Accessibility team.
[00:11] Accessibility empowers everyone to experience
[00:13] and love the apps that you create.
[00:16] Today I’m going to go beyond the basics to explore
[00:18] how you can make your Mac app more accessible.
[00:21] Mac apps are primarily designed for keyboard and mouse interactions
[00:24] with denser user interfaces and powerful multitasking.
[00:28] These Mac-specific qualities bring important accessibility considerations
[00:31] that I will go over today.
[00:34] This includes representing your app’s layout to accessibility,
[00:38] accelerating navigation in your app,
[00:41] and making interactions in your app more accessible.
[00:44] On Mac, your app has a lot of space to display controls and content.
[00:48] Just as you visually lay out your interface
[00:50] to be understandable and intuitive,
[00:52] it is important to think about the way that this is conveyed
[00:54] to accessibility technologies.
[00:57] SwiftUI conveys the individual views that make up your app
[00:59] as accessibility elements.
[01:02] Accessibility elements contain the information
[01:04] that is needed for accessibility technologies to understand
[01:07] and interact with your app.
[01:09] If you are not familiar with accessibility elements,
[01:11] I recommend checking out Catch Up on Accessibility in SwiftUI from WWDC 2024.
[01:18] I have been building a new Mac app in SwiftUI to edit text documents.
[01:23] There’s a sidebar where I can switch pages
[01:25] and mark the important ones with bookmarks.
[01:28] There’s also an inspector with controls I can use to format selected text,
[01:33] including a list of style presets that I can use
[01:35] to apply multiple formatting options at once.
[01:39] I really want this to be a great Mac app,
[01:41] and I know that means making it accessible to everyone.
[01:44] So from the beginning, I’ve been doing the accessibility basics
[01:47] and testing new features I add with VoiceOver.
[01:50] As a reminder, VoiceOver is a screen reader that enables people
[01:53] with varying levels of vision to use your app.
[01:57] VoiceOver allows the interface of your app to be heard as speech.
[02:01] VoiceOver on accessible text editor.
[02:03] Or felt as braille.
[02:05] Using VoiceOver is also a fantastic way to test the accessibility of your app
[02:10] because it makes full use of all the accessibility information
[02:12] your app provides.
[02:14] If your app works well with VoiceOver,
[02:16] you are well on the way to having a great experience
[02:18] with other accessibility technologies like Voice Control and Switch Control.
[02:23] On Mac, VoiceOver is primarily controlled by keyboard shortcuts.
[02:27] For example, there are keyboard shortcuts
[02:29] to move to the next and previous element on screen.
[02:32] Using these keyboard shortcuts,
[02:33] I can move the VoiceOver focus by one element at a time
[02:36] to hear a description of it.
[02:39] Minimize, button, full screen, button, toolbar,
[02:43] my text document, sidebar, table, vertical splitter,
[02:47] edit text, insertion at end of text, vertical splitter,
[02:51] format inspector, scroll area.
[02:54] What may take a quick mouse movement across the screen
[02:56] could take someone who uses VoiceOver many key presses.
[03:01] Behind the scenes, VoiceOver is moving to the next accessibility
[03:04] element provided by SwiftUI.
[03:09] To make navigation faster with VoiceOver, SwiftUI
[03:12] can group accessibility elements into a container accessibility elements.
[03:16] keyboard shortcuts to focus in and out of these containers.
[03:19] By default on Mac,
[03:22] VoiceOver navigates by container so that it is quicker
[03:24] to move across your app and only focus into a container when needed.
[03:29] A key difference with accessibility on Mac from other platforms
[03:32] like iPhone and iPad is that containers on Mac often contain nested containers.
[03:37] This creates a tree-like structure of accessibility elements
[03:39] representing your app’s interface.
[03:42] In your app, group related elements into containers,
[03:45] to make navigation quicker with VoiceOver.
[03:49] At the same time, be mindful of creating too many levels of nested containers.
[03:54] Sometimes this can make it harder to find elements in your app
[03:57] and adds time spent repeatedly focusing into containers.
[04:01] To refine containers in your app,
[04:03] use the accessibility element children modifier.
[04:06] When you apply the modifier to a view, the supplied behavior
[04:09] determines how the view and its subviews are represented to accessibility.
[04:13] There are three different behavior options.
[04:16] Contain will represent the view as an accessibility container
[04:20] where the subviews are the accessibility elements within it.
[04:24] Combine will represent the view and its subviews as
[04:27] one accessibility element that merges all their attributes and actions together.
[04:32] Ignore will represent the view as one accessibility element
[04:35] that completely ignores the subviews.
[04:38] When I was testing my app with VoiceOver,
[04:40] I notice a couple areas I want to revisit.
[04:43] First, I will move VoiceOver one by one
[04:45] through the formatting inspector on the right.
[04:47] In Format Inspector, scroll area,
[04:50] 22 items, heading styles.
[04:53] Title, Apply - button,
[04:56] Subtitle, Apply - button,
[04:58] Heading, Apply - button,
[05:01] Body, Apply - button,
[05:03] Bold, Toggle - button.
[05:06] I noticed I have to navigate through every single style preset
[05:09] before I get to the “Bold, Toggle - button”.
[05:13] These style presets are displayed using a VStack.
[05:16] I can use the accessibility element children modifier
[05:20] with the contain behavior on the VStack to create a container.
[05:23] I can also use the accessibility label modifier to give this container a name.
[05:29] Now I will once again try moving VoiceOver one by one
[05:32] through the formatting inspector on the right.
[05:35] In Format Inspector, Scroll Area, 15 Items, Heading Styles,
[05:40] Style Presets, Group, Bold, Toggle Button.
[05:45] This is great. I don’t need to go through every style preset
[05:48] unless that's what I'm looking for.
[05:50] I want to make sure navigating within this style presets container works.
[05:54] I will focus VoiceOver into the style presets container,
[05:56] then move VoiceOver one by one.
[05:59] In style presets, Group, eight items title, Apply, Button, Subtitle,
[06:06] Apply, Button, Heading, Apply, Button, Body, Apply, Button.
[06:13] This is working, but I notice that the VoiceOver focuses onto the title
[06:17] and the apply button of each style preset separately.
[06:21] A style preset is represented as a H stack containing a title view and a button view.
[06:26] I can use the accessibility element children modifier
[06:30] with the combined behavior on the age stack to create one accessibility element
[06:34] that merges the properties of the title view and the button view.
[06:38] Now I will once again try moving VoiceOver one by one
[06:41] within the style presets container.
[06:44] In style presets, Group.
[06:46] For items, Title, Apply - button.
[06:49] Subtitle, Apply - button.
[06:51] Heading, Apply - button.
[06:53] Body, Apply - button.
[06:55] I can now go through each style preset as one element.
[06:59] This is easier to navigate and understand.
[07:02] Another aspect of the accessibility structure you can refine
[07:04] is the ordering of elements.
[07:07] In this example, visually Book Author is before Book Title.
[07:11] But I want the Book Title to be read first by VoiceOver,
[07:14] as it is easier to quickly skim through a lot of books.
[07:17] I can change the order of accessibility elements
[07:20] using the accessibility sort priority modifier.
[07:24] If I give the book title view a higher priority, it will be sorted first.
[07:29] By default, views have a sort priority of zero.
[07:31] The views with equal priorities are then sorted
[07:33] based off their visual position.
[07:36] Now the book title will be spoken by VoiceOver
[07:38] before the author and description.
[07:41] When testing your app with VoiceOver, if the ordering doesn’t feel right,
[07:44] use the accessibility sort priority modifier.
[07:49] Now that the accessibility structure of my app has been refined,
[07:51] I want to take navigation even further with rotors.
[07:55] With the bookmarks feature in my app, someone may be able
[07:58] to quickly visually scan through the list of pages to see which are bookmarked.
[08:02] However, someone using VoiceOver would instead
[08:05] have to navigate over every page just to know if they have any bookmarks.
[08:09] Page 2 bookmarked.
[08:11] Page 3.
[08:12] Page 4.
[08:14] Page 5 bookmarked.
[08:15] Page 6.
[08:17] Page 7, Page 8 bookmarked, page 9, page 10.
[08:23] To make this as easy as the visual experience,
[08:25] someone using VoiceOver needs the ability to navigate by only bookmarked pages.
[08:30] To do this, I can use rotors.
[08:32] Rotors are an essential way to accelerate navigation for someone using VoiceOver.
[08:37] Rotors allow you to define collections of views
[08:39] or text ranges in your app that can be quickly moved between.
[08:44] To add a rotor of bookmarks to my pages list,
[08:46] I will use the accessibility rotor modifier,
[08:49] giving it the name Bookmarks.
[08:51] I can conditionally declare which of my pages
[08:53] I want included in the Bookmarks rotor.
[08:56] Now when I focus VoiceOver on the Pages list in the sidebar,
[08:58] I can open the rotor menu with a keyboard shortcut,
[09:02] where I can go through all of my bookmarks quickly
[09:04] and jump right to the bookmark page I want.
[09:06] Bookmarks menu.
[09:08] Page 2.
[09:09] Page 5.
[09:11] Page 5 bookmarked.
[09:13] Accessibility routers make what would have been time-consuming or
[09:17] complex navigation for someone using VoiceOver into a great experience.
[09:21] When I navigate around my app with VoiceOver,
[09:24] I’m moving what’s called the VoiceOver focus.
[09:27] Accessibility technologies like VoiceOver maintain their own focus state
[09:29] separate from keyboard focus.
[09:33] In macOS and iOS 26, your app can suggest an initial focus
[09:37] for accessibility technologies like VoiceOver
[09:39] using the accessibility default focus modifier.
[09:42] When a new scene appears, SwiftUI will suggest the view
[09:45] with the modifier become focused,
[09:47] while still allowing the accessibility technology
[09:49] to make the best decision based on someone’s preferences.
[09:52] Now that navigating to all the elements in my app is a breeze,
[09:55] I want to make sure that I can easily interact with them as well.
[09:59] In my app, I added the ability to bookmark a page
[10:01] with a button that appears when I hover the pointer
[10:04] over a page thumbnail.
[10:05] Visually, this is nice as the thumbnails are not obstructed
[10:08] when I don't need the button.
[10:10] However, since someone using VoiceOver isn’t moving the pointer,
[10:13] they would never be able to access the button.
[10:16] In your app, any interaction that requires hovering the pointer
[10:19] or performing a trackpad gesture may not be accessible to everyone.
[10:23] You should provide other ways of discovering
[10:25] and performing these interactions.
[10:28] Fortunately, SwiftUI provides an easy way to do this.
[10:31] You can add accessibility actions to a view
[10:34] that accessibility technologies like VoiceOver can perform
[10:37] in a way that is accessible.
[10:38] To add an accessibility action to a view, use the accessibility action modifier.
[10:43] I use this modifier to add a bookmark action to the views in my pages list.
[10:47] It's as simple as adding a button.
[10:50] Now I will use VoiceOver to focus on a page thumbnail
[10:53] and use my new bookmark accessibility action.
[10:56] Page 3.
[10:58] Actions menu.
[10:59] Two items.
[11:01] Show alternate items.
[11:02] Bookmark page 3.
[11:04] Bookmark page 3.
[11:07] I was able to open the Actions menu with a keyboard shortcut
[11:10] and easily bookmark the page.
[11:12] Other accessibility technologies like Switch Control and Voice Control
[11:16] also rely on these accessibility actions.
[11:18] Another quick way to improve interaction with your app is keyboard shortcuts.
[11:23] Adding keyboard shortcuts for common tasks in your app
[11:26] is not only a great power user feature,
[11:27] it also has a huge impact on accessibility,
[11:30] especially for anyone who may not be able to use a mouse.
[11:34] Lastly, if you create your own custom controls,
[11:37] they may not have the accessibility information
[11:39] that other controls have built in.
[11:41] To learn how to easily make controls accessible in SwiftUI,
[11:44] I recommend checking out “SwiftUI Accessibility: Beyond the basics”
[11:49] from WWDC 2021.
[11:52] Now it’s your turn to try your app with VoiceOver on Mac,
[11:55] refine the containers in your app,
[11:57] and investigate where you can add custom rotors.
[11:59] And finally, you can showcase the great accessibility of your app
[12:03] with accessibility nutrition labels.
[12:05] To learn more, check out
[12:06] “Evaluate your app for Accessibility Nutrition Labels”.
[12:09] Thank you for watching.

## Code

### 4:15 - Contain subviews within accessibility container

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/229/?time=255)

```swift
// Contain subviews within accessibility container

import SwiftUI

struct ContentView: View {
  var body: some View {
    VStack {
      FirstView()
      SecondView()
    }
    .accessibilityElement(children: .contain)
  }
}
```

### 4:23 - Combine subviews into one accessibility element

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/229/?time=263)

```swift
// Combine subviews into one accessibility element

import SwiftUI

struct ContentView: View {
  var body: some View {
    VStack {
      FirstView()
      SecondView()
    }
    .accessibilityElement(children: .combine)
  }
}
```

### 4:33 - Hide subviews from accessibility

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/229/?time=273)

```swift
// Hide subviews from accessibility

import SwiftUI

struct ContentView: View {
  var body: some View {
    VStack {
      FirstView()
      SecondView()
    }
    .accessibilityElement(children: .ignore)
  }
}
```

### 5:12 - Contain style presets in accessibility container

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/229/?time=312)

```swift
// Contain style presets in accessibility container

import SwiftUI

struct FormattingInspectorView: View {
  var body: some View {
    Form {
      VStack {
        StylePresetView(type: .title)
        StylePresetView(type: .heading)
        StylePresetView(type: .subHeading)
        StylePresetView(type: .body)
      }
      .accessibilityElement(children: .contain)
      .accessibilityLabel("Style Presets")
    }
  }
}
```

### 6:21 - Merge Title View and Button into one accessibility element

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/229/?time=381)

```swift
// Merge Title View and Button into one accessibility element

import SwiftUI

struct StylePresetView: View {
  let preset: StylePreset
  
  var body: some View {
    HStack {
      PresetTitleView(preset: preset)
      Button("Apply") { /* ... */ }
    }
    .accessibilityElement(children: .combine)
  }
}
```

### 7:01 - Set the order of accessibility elements

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/229/?time=421)

```swift
// Set the order of accessibility elements

import SwiftUI

struct BookDetailsView: View {
  let book: Book

  var body: some View {
    VStack {
      Text(book.author)
      Text(book.title)
        .accessibilitySortPriority(1)
      DescriptionView(book: book)
    }
    .accessibilityElement(children: .combine)
  }
}
```

### 8:43 - Add an accessibility rotor for bookmarked pages

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/229/?time=523)

```swift
// Add an accessibility rotor for bookmarked pages

import SwiftUI

struct PagesView: View {
  @Binding var pages: [Page]
  
  var body: some View {
    List(pages) { page in
      PageListItemView(page: page)
    }
    .accessibilityRotor("Bookmarks") {
      ForEach(pages) { page in
        if page.isBookmarked {
          AccessibilityRotorEntry(page.title, id: page.id)
        }
      }
    }
  }
}
```

### 9:33 - Set the default VoiceOver focus

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/229/?time=573)

```swift
// Set the default VoiceOver focus

struct MyView: View {
  @AccessibilityFocusState(for: .voiceOver) var focusedForVoiceOver

  var body: some View {
    FirstView()
    SecondView()
      .accessibilityDefaultFocus($focusedForVoiceOver, true)
    ThirdView()
  }
}
```

### 10:28 - Add an accessibility action to bookmark the page

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/229/?time=628)

```swift
// Add an accessibility action to bookmark the page

import SwiftUI

struct PageListItemView: View {
  var page: Page
  
  var body: some View {
    VStack() {
      ThumbnailView(page: page)
      Text(page.title)
    }
    .onHover { /* ... */ }
    .accessibilityAction(named: page.isBookmarked ? "Remove Bookmark" : "Bookmark") {
      page.isBookmarked.toggle()
    }
  }
}
```
