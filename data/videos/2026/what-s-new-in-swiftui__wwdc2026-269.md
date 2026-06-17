---
source_url: "https://developer.apple.com/videos/play/wwdc2026/269/"
video_id: "wwdc2026-269"
title: "What’s new in SwiftUI"
year: 2026
fetched_at: "2026-06-17T14:33:52+00:00"
---

# What’s new in SwiftUI

## Title

What’s new in SwiftUI

## Description

Explore the latest additions to SwiftUI and discover how they can improve your apps. We'll introduce a new Document protocol with direct disk access and snapshot-based diffing for building high-performance apps; new APIs for reordering content in lists, grids, and sections; and toolbar enhancements including visibility priority and auto-minimizing behavior. We'll also cover expanded presentation APIs — including swipe actions on any view — plus AsyncImage caching improvements and lazy state initialization for Observable types.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/269/4/9215cf93-1308-4706-91e8-34d4e40939d1/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 132 | [Open](https://developer.apple.com/videos/play/wwdc2026/269/?time=0) |
| 2:12 | Refreshed look and feel | 132 | 486 | [Open](https://developer.apple.com/videos/play/wwdc2026/269/?time=132) |
| 8:06 | Document-based apps | 486 | 918 | [Open](https://developer.apple.com/videos/play/wwdc2026/269/?time=486) |
| 15:18 | Presentation and interaction | 918 | 1198 | [Open](https://developer.apple.com/videos/play/wwdc2026/269/?time=918) |
| 19:58 | Data flow and performance | 1198 | 1645 | [Open](https://developer.apple.com/videos/play/wwdc2026/269/?time=1198) |
| 27:25 | Next steps | 1645 | 1695 | [Open](https://developer.apple.com/videos/play/wwdc2026/269/?time=1645) |

## Resources

- [TN3211: Resolving SwiftUI source incompatibilities for State and ContentBuilder](https://developer.apple.com/documentation/Technotes/tn3211-resolving-swiftUI-source-incompatibilities-for-state-and-contentbuilder)
- [State()](https://developer.apple.com/documentation/SwiftUI/State())
- [ContentBuilder](https://developer.apple.com/documentation/SwiftUI/ContentBuilder)
- [Swift Collections on GitHub](https://github.com/apple/swift-collections)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/269/4/9215cf93-1308-4706-91e8-34d4e40939d1/downloads/wwdc2026-269_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/269/4/9215cf93-1308-4706-91e8-34d4e40939d1/downloads/wwdc2026-269_sd.mp4?dl=1)

## Related Video Links

- **WWDC26**: [Code-along: Build powerful drag and drop in SwiftUI](https://developer.apple.com/videos/play/wwdc2026/271)
- **WWDC26**: [Modernize your UIKit app](https://developer.apple.com/videos/play/wwdc2026/278)

## Summary

### 0:00 - Introduction

This video covers the refreshed Liquid Glass look and feel, new document-based app APIs, presentation and interaction improvements, and data flow and performance enhancements.

### 2:12 - Refreshed look and feel

Apps automatically adopt the updated Liquid Glass appearance on 2027 OS releases without code changes. Covers interactive Liquid Glass elements, the inactive window appearance on iPadOS, toolbar customization with overflow menus and pinned placements, minimize-on-scroll behavior, and guidance for building resizable apps using size classes.

### 8:06 - Document-based apps

Expanded document APIs for SwiftUI apps, including the new DocumentCreationSource API for custom new-document flows, performance improvements for reading and writing large documents, and first-class support for direct document URL access via the FileDocument and ReferenceFileDocument protocols.

### 15:18 - Presentation and interaction

New reorderable container APIs let users drag to reorder items in any container — List, LazyVGrid, and on watchOS for the first time. Also covers swipe actions on arbitrary views beyond List, and item binding-driven confirmation dialogs.

### 19:58 - Data flow and performance

AsyncImage now supports standard HTTP caching by default, with new APIs for custom URLRequest and URLSession configurations. The @State property wrapper is converted to a macro, making class initialization lazy to prevent redundant allocations — back-ported to iOS 17, macOS 14, and aligned releases.

### 27:25 - Next steps

Key takeaways and recommended next steps: build in Xcode 27 to see the updated Liquid Glass look in your app, adopt the new Document APIs for document-based apps, and explore the SwiftUI agent skills.

## Transcript

[00:07] Hi, I'm Steven, and I work on UI Frameworks!
[00:10] My name is Julia, and I'm also a UI Frameworks engineer.
[00:14] We're excited to talk to you about what's new in SwiftUI!
[00:18] SwiftUI has gained some major upgrades.
[00:21] From a refined look and feel, to performance improvements,
[00:24] new ways to interact with your apps,
[00:26] and a powerful new document API,
[00:29] we have a lot of great new things to share.
[00:32] But first… I love stickers.
[00:36] I have my laptop covered with them.
[00:39] I love stickers too!
[00:41] But there are only so many places in the real world
[00:43] where we're allowed to stick them.
[00:45] So we came up with a way to unlock unlimited sticker potential:
[00:49] an app!
[00:51] Meet our sticker app!
[00:54] I'll start by picking a photo…
[00:56] I really like this photo of Steven and me at Apple Park!
[01:00] Now… I wish we could bring our pets to work.
[01:04] They would absolutely love it here!
[01:07] So I'm gonna drag this sticker of my dog Pretzel into the scene...
[01:12] and resize her to match the size of her personality.
[01:16] And I'll add my cat, Kishka!
[01:19] She's got an even bigger personality!
[01:23] Now this is what I call an ideal workday!
[01:27] I wish we could do this all day, but there's a lot to cover,
[01:31] so it's important we stick… to the script!
[01:34] Our app takes advantage of lots of new enhancements to SwiftUI that have helped us
[01:39] build a first class user experience that looks great and also has great performance.
[01:45] I'll start by taking you through the beautiful new look apps gain
[01:48] on the 2027 releases, along with ways to optimize toolbar content for resizability.
[01:55] Julia will tell you about new APIs
[01:57] that unlock powerful document features in your apps
[02:01] along with improvements to presentation and interaction.
[02:05] And finally, I'll talk about how to keep your apps running smoothly
[02:08] with enhancements to performance, and data flow.
[02:12] Let's get started with the refreshed look and feel for apps on the 2027 releases.
[02:17] When I build and run our app, the Liquid Glass design
[02:20] automatically takes on its updated appearance.
[02:24] Apps gain this look without having to change a single line of code!
[02:28] Liquid Glass has a refined look
[02:30] and automatically responds to the new Liquid Glass slider to adjust its tint.
[02:35] On macOS, like on iOS, you can mark Liquid Glass custom elements
[02:40] as "interactive" so they respond more fluidly to user's clicks.
[02:44] And this is optimized to work great with the mouse pointer,
[02:47] so it feels right at home on the Mac.
[02:51] And just like Mac, our iPad app automatically takes on a distinct
[02:55] appearance when inactive, with the icons and text dimming to reinforce which window
[03:00] is active;
[03:01] like here, when I tap to switch between our app and the Files app.
[03:06] I love how these improvements look in our app.
[03:09] And even more so since the app's look was refreshed
[03:12] without having to make any code changes!
[03:14] But there are also ways to fine tune our app's appearance
[03:17] to get things… just right.
[03:19] Our custom account button in the sidebar dims along with the rest of the tab labels,
[03:24] using the appearsActive environment value to conditionally reduce
[03:28] the button's opacity when the window isn't active.
[03:32] iPad and Mac Menu Bars now have a minimal set of icons by default,
[03:37] reserving them for key actions.
[03:39] However, I can apply the labelStyle titleAndIcon modifier to our Store menu item
[03:46] to show its icon, so that one will stand out.
[03:49] As I accumulate more stickers, I really appreciate the resizability
[03:53] of our app on Mac and iPad.
[03:56] And on iOS 27, our iPhone app becomes resizable too.
[04:01] In Xcode 27, Live Previews now have resize handles that allow you to test
[04:06] how your app responds to being interactively resized!
[04:10] This allows you to instantly preview
[04:11] how an app will behave when using iPhone Mirroring,
[04:15] or when running it as an iPhone app on iPad.
[04:18] This is already working great, especially since we made sure
[04:21] our app resizes well on iPad and Mac.
[04:24] Apps built with SwiftUI gain a lot of this functionality automatically,
[04:29] but if your app uses both UIKit and SwiftUI,
[04:32] there may be some additional things to consider.
[04:35] Things like how to correctly determine screen geometry,
[04:38] using size classes instead of idiom for sizing your views,
[04:42] and responding to interface orientation changes.
[04:46] To learn more about getting ready for resizability for apps
[04:49] that use both UIKit and SwiftUI,
[04:52] check out "Modernize your UIKit app".
[04:56] Our app also has a full store experience
[04:58] that allows people to download new sticker packs!
[05:01] My personal favorite is the WWDC26 sticker pack!
[05:07] The store view has a few tabs, including one for the shopping cart.
[05:12] The shopping cart tab is displayed on the bottom trailing edge of the screen,
[05:16] distinguishing it from the other tabs, which contain store content.
[05:20] To enable this special tab placement,
[05:22] I'm using the new prominent tab role to make it stand out.
[05:27] With all of the features our app has, the toolbar is a great way to provide
[05:31] quick access to the most important actions.
[05:34] As I add more features to the app, the list of toolbar items
[05:37] will probably grow even bigger!
[05:40] And this becomes especially important when resizing the app.
[05:43] When I resize the app window, the toolbar items are automatically adjusted
[05:48] by the system.
[05:49] And some of the items that don't fit, end up becoming hidden!
[05:53] On iPhone, where there's even less horizontal space to work with,
[05:57] there isn't enough room for all my toolbar buttons.
[06:00] Important actions like Undo, Redo, and Share are hidden in the overflow menu!
[06:06] And that's where the new toolbar APIs come in!
[06:09] They allow me to specify which buttons stay visible
[06:12] when toolbar space is limited.
[06:15] The most important ToolbarItemGroup
[06:17] contains buttons for editing: Undo and Redo.
[06:20] But they're currently hidden!
[06:22] I want the system to know that it's important to keep them visible.
[06:25] I can do this by adding the new visibilityPriority modifier,
[06:30] and setting the priority to high.
[06:32] Now, the Undo and Redo buttons become visible!
[06:37] Some of the actions I'd prefer to keep in the overflow menu,
[06:40] since they aren't used as often, like the buttons for swapping out the photo,
[06:44] exporting the page as an image, and clearing the stickers.
[06:48] I choose to always place these buttons in the overflow menu
[06:52] by grouping them in the new ToolbarOverflowMenu container.
[06:56] And there they are in the menu, if I need them!
[06:59] Lastly, for my Share button, I want to make sure it's never hidden,
[07:04] so I don't forget to send these sticker pages to everyone I know.
[07:08] I can use the new topBarPinnedTrailing placement to make the Share button
[07:13] always visible in the trailing position.
[07:17] And now, the toolbar is set up perfectly, to access all the app's important features,
[07:22] no matter the window or screen size.
[07:26] There's one more toolbar enhancement I want to show you.
[07:29] I have lots of stickers in my collection, and when I'm scrolling through them,
[07:33] I want to have as much space as possible for all of them.
[07:36] So I add the new toolbarMinimizeBehavior modifier, and set it to "onScrollDown"
[07:41] for the navigationBar placement.
[07:44] Now, the system automatically moves the navigation bar
[07:47] out of the way when I scroll.
[07:50] I think the app looks and feels great,
[07:52] but there's a lot more going on under the surface.
[07:55] Our app can open and save sticker pages,
[07:58] and even has support for exporting the pages as images.
[08:02] This is all thanks to some powerful new features Julia will tell you about.
[08:06] The app has all these capabilities, and even more,
[08:09] thanks to the new SwiftUI Document API.
[08:12] I'll start by giving an overview of the new Document APIs,
[08:16] and how they serve as a base for building an app.
[08:20] For quite some time now, SwiftUI has had support for document-based apps
[08:24] via the FILE_DOCUMENT and REFERENCE_FILE_DOCUMENT protocols.
[08:29] In the 2027 releases, I'm happy to share expanded APIs that build on that foundation.
[08:36] You might be familiar with document-based apps like PixelMator PRO,
[08:42] or Pages, or the one we spend our days in: Xcode.
[08:47] They get a lot of functionality out of the box,
[08:51] including things like keyboard shortcuts, Command+N for new documents,
[08:57] and Command-O for opening documents,
[09:00] the edited indicator that tells you when a document has changes,
[09:04] a smart autosaving mechanism, and much more.
[09:08] And the Document API unlocks a number of improvements an app can make both
[09:13] under-the-hood, and in the UI.
[09:17] I'll cover three of these,
[09:18] including the document creation context,
[09:21] disk reading and writing performance improvements,
[09:24] and first-class support for direct document URL access.
[09:29] Here's how people create documents in our app.
[09:33] By default, the app lets you start with a blank sticker page.
[09:37] But I want to help people get going more quickly.
[09:41] So there's also a button to create a page from a photo!
[09:46] I use the new DocumentCreationSource API to declare two sources, blank and photo,
[09:53] and add a NewDocumentButton for each one to the launch scene.
[09:57] When choosing one of these buttons, SwiftUI passes the source to my document
[10:02] creation closure via the context parameter.
[10:06] I check the context in my initializer, and if the source is "photo",
[10:11] the document opens with the photo picker already presented!
[10:16] Now, I'm only one tap away from putting stickers on my photo.
[10:23] Document-based apps read and write a lot of data.
[10:27] They can also have complex UI that needs to update frequently.
[10:32] The new API provides great ways to optimize these operations
[10:36] and keep your app running smoothly.
[10:39] I opt our app into the document architecture by declaring a DocumentGroup
[10:45] as the first Scene in the app's body.
[10:48] My StickerDocument class describes the document type.
[10:51] It provides data to the views and describes how to read data from disk
[10:57] and write it back.
[10:58] The Document API works in conjunction with the modern Observation framework,
[11:03] so I am using the Observable macro.
[11:05] This alone gives me a performance boost: the views will update
[11:10] only when a property they depend on changes.
[11:14] My goal is to make reading and writing as fast and efficient as possible.
[11:21] Let me take you through the optimization points in the new API.
[11:25] For writing, I conform the document to the writable document protocol.
[11:31] It has three requirements.
[11:34] First, a list of formats the app can write.
[11:38] Our application supports a custom package format with a photo, and stickers inside.
[11:44] Second, the snapshot method that returns the current document content for writing.
[11:50] To represent the content, I use a custom PageSnapshot struct.
[11:56] It contains everything I need for writing
[11:59] — the background image,
[12:01] coordinates for the stickers,
[12:03] and the stickers themselves.
[12:05] It acts as a snapshot of the document at a single point in time.
[12:11] To satisfy the third requirement, I provide a Writer.
[12:15] The Writer conforms to the DocumentWriter protocol
[12:20] and knows how to write a document to disk in a specified format.
[12:25] I give it the requested content type, which for my app is "stickerDocument".
[12:31] The DocumentWriter protocol has a notion of Snapshot.
[12:35] And the PageSnapshot type fits perfectly here!
[12:39] DocumentWriter's only requirement is a method for writing.
[12:43] It offers multiple opportunities to optimize performance.
[12:48] First, the write method is nonisolated and asynchronous.
[12:53] This lets me perform expensive disk writing operations in the background,
[12:58] so the app stays responsive.
[13:02] I write only the parts of the package that actually need updating,
[13:06] by comparing the current and the previous snapshots.
[13:11] Even with all the optimizations, disk operations can take noticeable time,
[13:16] so SwiftUI provides a progress parameter that lets me report writing progress
[13:23] using the Foundation Subprogress API.
[13:26] To teach our document type how to read from disk,
[13:30] I conform the StickerDocument class to the ReadableDocument protocol.
[13:35] ReadableDocument is a twin to WritableDocument.
[13:38] Here's how they compare.
[13:41] Each protocol requires a list of supported content types.
[13:45] WritableDocument provides a snapshot
[13:49] and ReadableDocument knows how to apply it.
[13:53] WritableDocument has a friend protocol: DocumentWriter.
[13:58] And ReadableDocument's friend is DocumentReader,
[14:01] which does all the disk-related heavy lifting.
[14:04] Now, the Sticker app is ready to read and write files, like this page!
[14:11] I think I make a pretty good pirate!
[14:15] There's one more feature to add:
[14:17] saving pages as images,
[14:19] so I can share them with people who don't have the app.
[14:23] The Document API makes it possible to extend my writer
[14:27] to save pages in another format,
[14:29] like PNG, using Core Graphics.
[14:33] I return to the writable content types definition and add .PNG to the list.
[14:39] Now, to support an additional format,
[14:41] I revisit the write method I implemented earlier.
[14:45] Since the app can now handle multiple formats, I am adding content type checks
[14:50] for each type the app supports.
[14:54] For PNG, I use Core Graphics to flatten the stickers and background photo
[15:00] into a single image and write it to the URL.
[15:04] To add even more types, I could write the document in any format,
[15:09] using any framework, just by adding another content type!
[15:14] That's how our app is set up to save documents.
[15:18] Now, it's time to get to my sticker collection,
[15:21] where there are some great enhancements to presentation and interaction.
[15:26] Sometimes, our massive collection of stickers can feel a little chaotic.
[15:32] And that's where the reorderable container APIs come in!
[15:36] There are two different ways to browse
[15:39] the sticker collection in the app's inspector.
[15:41] The first is a "List" that displays each sticker along with its name.
[15:47] I'd like to keep these stickers organized by dragging them to rearrange their order.
[15:53] So I use the Reorderable API.
[15:58] I add the Reorderable modifier to ForEach
[16:02] and add a reorderContainer modifier to the List.
[16:07] Then, in the closure, I call this helper function I wrote, difference.apply,
[16:13] to update my array of stickers!
[16:16] Under the hood, my apply function uses the open source swift-collections package
[16:22] to commit the ordering changes.
[16:24] Visit swift.org for more details.
[16:29] SwiftUI automatically handles the drag interaction and animation for me!
[16:36] I can also organize my stickers in a grid,
[16:40] which makes it easier to browse more at a time.
[16:43] And the reorderable API works with any container, not just List!
[16:48] This means I can take the code
[16:50] from my list and repurpose it
[16:53] to use a Lazy_V_Grid!
[16:55] The code for reordering stays exactly the same.
[17:00] I get the same interactive reordering behavior
[17:04] on a completely different container,
[17:06] using the same code!
[17:09] And now these APIs also bring reordering capabilities to watchOS for the first time!
[17:17] When it comes to reordering, that's just the beginning!
[17:20] For a deep dive into all of the features of reorderable containers,
[17:25] check out the code-along session: "Build powerful drag and drop in SwiftUI".
[17:31] When I'm on the go, I love to customize my sticker pages on my iPhone!
[17:37] The sheet at the bottom of the UI keeps all my stickers right where I need them.
[17:44] I've even set up swipe actions for removing stickers from the list,
[17:48] by adding the swipeActions modifier to my list item, along with this Delete button.
[17:56] But I want some more flexibility to customize my list,
[18:00] so I've decided to switch to using a Lazy V Stack.
[18:04] And now, SwiftUI supports swipe actions on any view, not just List!
[18:10] I move my ForEach out of the List into a Lazy V Stack with my updated item style
[18:18] and add the swipeActionsContainer modifier,
[18:22] which coordinates the swipe actions across the items in this scroll view.
[18:29] Well, as I said before, I love stickers!
[18:35] So, it's no surprise that when I start decorating a photo,
[18:40] I'll admit it, I can get a little carried away.
[18:45] And sometimes that means I need to make space by deleting some stickers,
[18:50] even if I love them all.
[18:54] I've added a context menu to each sticker placed on the photo,
[18:59] giving me quick access to delete it with this Delete button.
[19:05] Tapping the button sets the stickerToDelete State variable
[19:09] to the current sticker.
[19:11] I've also added a confirmationDialog modifier.
[19:15] Now, confirmation dialogs support the same item-binding pattern that sheets use.
[19:21] I pass a stickerToDelete binding to the modifier.
[19:25] When I set stickerToDelete to a value by tapping the Delete button,
[19:30] the confirmation dialog appears.
[19:34] And this also works with alert!
[19:37] I've taken you through some great improvements to presentation
[19:40] and interaction, but that's not all!
[19:44] There are even more improvements in SwiftUI in the 2027 releases.
[19:50] Many of these improvements make the APIs you're already using better
[19:55] without any changes to your apps.
[19:58] Great performance is important for making an app feel responsive and polished.
[20:04] Being thoughtful about the way data flows through your app is one of the best ways
[20:09] to keep your app's performance in top shape.
[20:12] Steven is going to tell you about some big improvements to data flow and performance.
[20:17] Thanks, Julia!
[20:18] The sticker store you added to the app is really cool.
[20:21] I love how the sticker packs are downloadable, because that allows me to
[20:24] take advantage of improvements to AsyncImage!
[20:28] AsyncImage is a great way to load image assets from the Internet
[20:32] as they appear on screen.
[20:35] This works great when scrolling to reveal
[20:37] more of these adorable stickers of Kishka and Pretzel!
[20:41] But up until now, AsyncImage hasn't kept images in memory.
[20:45] When scrolling back up, they would reload when reappearing on screen.
[20:50] I'd prefer that these images show immediately
[20:52] when scrolling back to the top.
[20:54] And in the 2027 releases, they do!
[20:57] AsyncImage now supports standard HTTP caching, so images are cached by default,
[21:03] respecting the server's cache headers, without any changes to your code.
[21:07] This is enabled automatically for every app.
[21:10] And apps built with Xcode 27 can take advantage of new APIs to customize
[21:16] how downloads happen.
[21:17] For more control over how an image is downloaded I can construct
[21:21] my own URLRequest and pass it to AsyncImage.
[21:25] This allows a wide variety of per-request customizations,
[21:29] like specifying a cache policy, for instance.
[21:33] And if I need a longer-lived configuration, like a bigger cache, let's say,
[21:38] I can instantiate my own custom URLSession
[21:41] and configure a URLCache with whatever capacity I need
[21:46] and then use my session by passing it to the asyncImageURLSession modifier.
[21:53] Now, when I scroll back to the top, the images are automatically loaded
[21:57] from the cache!
[22:00] SwiftUI provides a variety of ways for apps to model and store their data,
[22:04] and to pass that data to views.
[22:07] One great way to store an app's data is using Observable classes,
[22:11] like I do here with the StickerStore class!
[22:14] When StickerStoreView is initialized, a new instance of my StickerStore class
[22:19] is created and assigned to the state variable.
[22:22] This instance stays around for the lifetime of the view.
[22:25] But what happens when the parent view updates,
[22:28] causing StickerStoreView to be initialized again?
[22:32] In prior releases,
[22:33] a new instance of StickerStore would be created on every initialization.
[22:38] But the original instance is still the one being stored in the State variable.
[22:43] And so the new one was just discarded.
[22:46] This would happen again for every reinitialization of the view
[22:52] even though the main stored instance of the class remained stable.
[22:57] In the 2027 releases, for the first time,
[23:01] classes initialized and stored using State properties
[23:04] are now lazy, which means they will only be initialized once.
[23:08] This is thanks to the conversion of State
[23:11] from a Dynamic Property
[23:14] to a macro!
[23:16] Now, when StickerStoreView is initialized for the first time,
[23:20] a new instance of my StickerStore class is created like before,
[23:25] but on future initializations, no new class instances are created.
[23:30] And this behavior has been back ported to the releases
[23:33] where @Observable was first introduced,
[23:36] starting with iOS 17, macOS 14, and aligned releases.
[23:42] In some cases, the introduction of the state macro
[23:45] can be a source-breaking change.
[23:48] For example, if you specify a default value for your @State variable,
[23:52] and then you assign a value to the same @State variable inside your init,
[23:57] Xcode will show an error about use before initialization.
[24:01] To resolve this error, remove the unnecessary default value assignment.
[24:06] For additional details about how the State macro may impact your code,
[24:10] check out the documentation.
[24:13] Maintaining good runtime performance is critical for keeping your app
[24:16] working smoothly.
[24:18] But there's another type of performance
[24:20] that can have a significant impact on your app development experience.
[24:24] If your app has complex, deeply nested views,
[24:27] you may have encountered this error:
[24:31] "The compiler is unable to type-check this expression in reasonable time".
[24:36] But why does this happen?
[24:38] This view has a Section, a Group, and a ForEach wrapping its content.
[24:43] To type check this expression,
[24:45] first the compiler has to select which overload of Section to use.
[24:50] Section can be initialized with a builder that produces either a View,
[24:54] or TableRowContent.
[24:56] To know which one to use, the compiler has to try both options.
[25:01] In my code, the Section builder returns a Group.
[25:04] The compiler can't know what type of content section produces
[25:08] until it figures out the type of the nested group's content.
[25:12] This time, there are even more options,
[25:15] and for the nested ForEach the compiler will have to try each one.
[25:20] And then, ForEach's builder has its own set of options
[25:23] that will also need to be checked.
[25:26] And we haven't even gotten to the content yet!
[25:29] Trying each of these paths makes type checking increasingly expensive.
[25:34] But I already know that Section, Group, and ForEach in my code are building views,
[25:39] so there's really only one valid path through this decision tree.
[25:44] Instead of this complex set of choices, what if these builders weren't constrained
[25:48] by the types they produce,
[25:50] and instead just assembled their content?
[25:53] In the 2027 releases, that's exactly what SwiftUI starts doing.
[25:59] The most common set of builders now share a single initializer,
[26:03] leaving just one, straightforward path.
[26:06] This is possible because multiple different builder types have been unified
[26:11] under a single builder: ContentBuilder!
[26:14] This is a step towards enabling unified builders across all of SwiftUI's APIs.
[26:19] And ContentBuilder can be used with any minimum deployment target,
[26:23] because under the hood, it's an evolution of the existing ViewBuilder.
[26:28] ContentBuilder provides a substantial improvement in type checking performance
[26:31] in SwiftUI when building using Xcode 27;
[26:35] whether you're targeting the 2027 releases, or previous releases as well.
[26:40] We're also excited to introduce new agent skills included with Xcode 27 to help you
[26:46] adopt the new features from the 2027 releases in your apps,
[26:50] and improve your app's performance and code correctness.
[26:54] The SwiftUI Specialist Skill can help you follow SwiftUI best practices in your apps.
[27:00] The What's New In SwiftUI Skill can guide you through adopting new APIs
[27:05] from the 2027 releases.
[27:07] Both of these skills can be accessed in the Coding Assistant in Xcode 27.
[27:12] And to use these skills with other tools, you can export them
[27:16] with the "xcrun agent skills export" command.
[27:20] This will create markdown files you can import in your workflows.
[27:25] We've covered some exciting new enhancements to SwiftUI.
[27:28] Now, it's your turn!
[27:30] Start by building your project in Xcode 27 for the 2027 releases
[27:36] and then check out your app's updated look and feel!
[27:39] If you have a document-based app, investigate how the new Document APIs
[27:43] can make it even better.
[27:45] And try out the SwiftUI agent skills in Xcode 27
[27:48] to adopt new APIs and best practices.
[27:52] Well… as sad as we are to peel ourselves away, we have to adhere to the schedule.
[27:59] We hope you have as much fun adopting these improvements in your apps
[28:03] as we had with ours!
[28:04] Thanks for sticking with us!

## Code

### 3:20 - appearsActive environment value

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=200)

```swift
struct SidebarFooterView: View {
    @Environment(\.appearsActive) private var appearsActive

    var body: some View {
        MyAccountView()
            .opacity(appearsActive ? 1 : 0.5)
    }
}
```

### 3:34 - Menu icon visibility

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=214)

```swift
CommandMenu("Stickers") {
    Button { openStore() } label: {
        Label("Store", systemImage: "bag.fill")
            .labelStyle(.titleAndIcon)
        }
    }
    // Other menu items
}
```

### 5:12 - Prominent tab role

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=312)

```swift
TabView {
    Tab { EventsTab() }
    Tab { HolidaysTab() }
    Tab { FunTab() }

    Tab(role: .prominent) {
        CartTab()
    }
}
```

### 6:15 - Toolbar item visibility and overflow menu

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=375)

```swift
// Toolbar item visibility priority

StickerPageView()
    .toolbar {
        ToolbarItemGroup {
            UndoButton()
            RedoButton()
        }
        .visibilityPriority(.high)
        ToolbarOverflowMenu {
            ChoosePhotoButton()
            ExportAsImageButton()
            ClearAllStickersButton()
        }
        ToolbarItem(placement: .topBarPinnedTrailing) {
            ShareButton()
        }
    }
```

### 7:37 - Minimize toolbar on scroll with toolbarMinimizeBehavior

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=457)

```swift
// Minimize toolbar when scrolling

ScrollView {
    StickerListView()
}
.toolbarMinimizeBehavior(.onScrollDown, for: .navigationBar)
```

### 9:47 - Document creation sources with context parameter

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=587)

```swift
// Use the context to create a document

@main
struct Stickers: App {
    var body: some Scene {
        DocumentGroupLaunchScene("Create a Sticker Page") {
            NewDocumentButton("New Sticker Page", source: .blank)
            NewDocumentButton("Sticker Page from Photo…", source: .photo)
        }
       
        DocumentGroup { /* ... */ }
    }
}
  
extension DocumentCreationSource {
    static let blank = Self(id: "blank")
    static let photo = Self(id: "photo")
}
```

### 10:01 - Use the context to create a document

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=601)

```swift
@main
struct Stickers: App {
    var body: some Scene {
        DocumentGroupLaunchScene("Create a Sticker Page") {
            NewDocumentButton("New Sticker Page", source: .blank)
            NewDocumentButton("Sticker Page from Photo…", source: .photo)
        }
       
        DocumentGroup { document in
            StickerPageDocumentView(document)
        } { configuration, context in
            StickerPageDocument(configuration: configuration, context: context)
        }
    }
}
```

### 10:43 - Document app declaration

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=643)

```swift
@main
struct Stickers: App {
    var body: some Scene {
        DocumentGroup { /* ... */ }
        WindowGroup { /* ... */ }
    }
}
```

### 11:25 - Implement document writing

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=685)

```swift
@Observable
final class StickerDocument {
    // ...
}
```

### 11:34 - Implement document writing: list writable formats

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=694)

```swift
@Observable
final class StickerDocument {
    
    static let writableDocumentTypes: [UTType] = [.stickerDocument]
  
    // ...
}

import UniformTypeIdentifiers

extension UTType {
    static let stickerDocument = UTType(exportedAs: "stickerdocument")
}
```

### 11:45 - Implement document writing: provide snapshot

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=705)

```swift
@Observable
final class StickerDocument {
    
    static let writableDocumentTypes: [UTType] = [.stickerDocument]
  
    @MainActor
    func snapshot(contentType: UTType) async throws -> sending PageSnapshot { /* ... */ }
      
    // ...
}
```

### 11:54 - Implement document writing: represent the snapshot

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=714)

```swift
struct PageSnapshot {
    var background: Image
    var metadata: StickerPlacements
    var stickers: [Image]
}

struct StickerPlacements { /* ... */ }
```

### 12:13 - Implement document writing: provide a DocumentWriter

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=733)

```swift
@Observable
final class StickerDocument {
    
    static let writableDocumentTypes: [UTType] = [.stickerDocument]
  
    @MainActor
    func snapshot(contentType: UTType) async throws -> sending PageSnapshot {
        makeSnapshot()
    }
      
    func writer(configuration: sending WriteConfiguration) -> sending Writer {
        Writer(contentType: configuration.contentType)
    }
}
```

### 12:33 - DocumentWriter: Snapshot

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=753)

```swift
struct Writer<Snapshot>: DocumentWriter {
    typealias Snapshot = PageSnapshot
    
    // ...
}
```

### 12:36 - DocumentWriter: PageSnapshot as Snapshot

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=756)

```swift
struct Writer<Snapshot>: DocumentWriter {
    typealias Snapshot = PageSnapshot
  
    let contentType: UTType
    
    // ...
}
```

### 12:42 - DocumentWriter protocol implementation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=762)

```swift
struct Writer<Snapshot>: DocumentWriter {
    typealias Snapshot = PageSnapshot
  
    let contentType: UTType
    
    nonisolated func write(
        snapshot: sending PageSnapshot, to destination: URL,
        previous: sending PageSnapshot?, progress: consuming Subprogress
    ) async throws {
        // write .stickerDocument
    }
}
```

### 13:18 - Progress reporting during writing

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=798)

```swift
struct Writer<Snapshot>: DocumentWriter {
    typealias Snapshot = PageSnapshot
  
    let contentType: UTType
    
    nonisolated func write(
        snapshot: sending PageSnapshot, to destination: URL,
        previous: sending PageSnapshot?, progress: consuming Subprogress
    ) async throws {
        // report progress…
        // write .stickerDocument
    }
}
```

### 13:27 - Implement document reading with ReadableDocument protocol

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=807)

```swift
extension StickerDocument: ReadableDocument {
  
}
```

### 14:35 - Add PNG to supported formats list

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=875)

```swift
@Observable
final class StickerDocument: WritableDocument {
  
    static let writableContentTypes: [UTType] = [.stickerDocument, .png]
}
```

### 14:48 - Add content type checks

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=888)

```swift
struct Writer<Snapshot>: DocumentWriter {
    typealias Snapshot = PageSnapshot
  
    let contentType: UTType
    
    nonisolated func write(
        snapshot: sending PageSnapshot, to destination: URL,
        previous: sending PageSnapshot?, progress: consuming Subprogress
    ) async throws {
        if contentType.conforms(to: .stickerDocument) {
            // write .stickerDocument
        } else if contentType.conforms(to: .png)
        
    }
}
```

### 14:56 - Writing multiple formats including PNG

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=896)

```swift
struct Writer<Snapshot>: DocumentWriter {
    typealias Snapshot = PageSnapshot

    let contentType: UTType

    nonisolated func write(
        snapshot: sending PageSnapshot, to destination: URL, 
        previous: sending PageSnapshot?, progress: consuming Subprogress
    ) async throws {
        if contentType.conforms(to: .stickerDocument) {  
            // write .stickerDocument
        } else if contentType.conforms(to: .png) {
            let context = CGContext(/* ... */) 
            context.draw(/* ... */)
        }
    }
}
```

### 15:58 - Reorderable list with reorderContainer

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=958)

```swift
List {
    ForEach(stickers) { sticker in
        StickerListItemView(sticker: sticker)
    }
    .reorderable()
}
.reorderContainer(for: Sticker.self) { difference in
    difference.apply(to: &stickers)
}
```

### 16:14 - Apply changes to a reorderable list's data source

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=974)

```swift
import OrderedCollections // from https://github.com/apple/swift-collections

extension ReorderDifference where CollectionID == ReorderableSingleCollectionIdentifier {
    func apply(to values: inout [some Identifiable<ItemID>]) {
        var dictionary = OrderedDictionary(uniqueKeys: values.map { $0.id }, values: values)
        let destinationOffset: Int? = switch destination.position {
        case .before(let destination):
            dictionary.keys.firstIndex(of: destination)
        case .end:
            nil
        }
        dictionary.move(keys: sources, to: destinationOffset ?? values.endIndex)
        values = dictionary.values.elements
    }
}
```

### 16:48 - Reorderable grid with LazyVGrid

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=1008)

```swift
LazyVGrid {
    ForEach(stickers) { sticker in
        StickerListItemView(sticker: sticker)
    }
    .reorderable()
}
.reorderContainer(for: Sticker.self) { difference in
    difference.apply(to: &stickers)
}
```

### 18:12 - Swipe actions on List

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=1092)

```swift
List {
    ForEach(stickers) { sticker in
        StickerListItemView(sticker: sticker)
            .swipeActions {
                DeleteButton(sticker: sticker)
            }
    }
}
```

### 18:15 - Swipe actions on any view

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=1095)

```swift
ScrollView {
    LazyVStack {
        ForEach(stickers) { sticker in
            StickerListItemView(sticker: sticker)
                .swipeActions {
                    DeleteButton(sticker: sticker)
                }
        }
    }
}
.swipeActionsContainer()
```

### 18:54 - Confirmation dialog with item binding

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=1134)

```swift
struct StickerCanvasView: View {
    var stickers: [Sticker]
    @State private var stickerToDelete: Sticker?

    var body: some View {
        ZStack {
            ForEach(stickers) { sticker in
                PlacedStickerView(sticker: sticker)
                    .contextMenu {
                        // ...
                    }
            }
        }
        .confirmationDialog(
            "Delete?", item: $stickerToDelete
        ) { sticker in
            DeleteStickerButton(sticker)
        }   
    }
}
```

### 19:35 - Alert with item binding

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=1175)

```swift
struct StickerCanvasView: View {
    var stickers: [Sticker]
    @State private var stickerToDelete: Sticker?

    var body: some View {
        ZStack {
            ForEach(stickers) { sticker in
                PlacedStickerView(sticker: sticker)
                    .contextMenu {
                        // ...
                    }
            }
        }
        .alert(
            "Delete?", item: $stickerToDelete
        ) { sticker in
            DeleteStickerButton(sticker)
        }   
    }
}
```

### 21:18 - AsyncImage with URLRequest and custom URLSession

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=1278)

```swift
@Observable class StickerStore {
    static let imageSession: URLSession = {
        let config = URLSessionConfiguration.default
        config.urlCache = URLCache(
            memoryCapacity: 64 * 1024 * 1024,
            diskCapacity: 256 * 1024 * 1024)
        return URLSession(configuration: config)
    }()
}

ForEach(pets) { pet in
    AsyncImage(request: URLRequest(
        url: pet.imageURL,
        cachePolicy: .returnCacheDataElseLoad)
    )
}
.asyncImageURLSession(StickerStore.imageSession)
```

### 23:08 - @State converted to macro for lazy initialization

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=1388)

```swift
@Observable class StickerStore { }

struct StickerStoreView: View {
    // store is now lazily initialized, only
    // created once for the lifetime of the view
    @State private var store = StickerStore()

    var body: some View {
        // ...
    }
}
```

### 23:48 - @State macro init assignment error

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=1428)

```swift
struct StickerPageView: View {
    @State private var page = StickerPage()
    let title: String
    
    init(title: String) {
        self.page = StickerPage(title: title) // Variable 'self.title' used before being initialized
        self.title = title
    }
    
    var body: some View {
        // ...
    }
}
```

### 24:02 - Fixed @State macro init assignment error

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=1442)

```swift
struct StickerPageView: View {
    @State private var page: StickerPage // Removed default value to fix error
    let title: String
    
    init(title: String) {
        self.page = StickerPage(title: title)
        self.title = title
    }
    
    var body: some View {
        // ...
    }
}
```

### 26:07 - @ContentBuilder

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/269/?time=1567)

```swift
@ContentBuilder
func stickerLibraryView() -> some View {
  // ...
}
```
