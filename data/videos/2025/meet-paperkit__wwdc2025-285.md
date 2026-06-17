---
source_url: "https://developer.apple.com/videos/play/wwdc2025/285/"
video_id: "wwdc2025-285"
title: "Meet PaperKit"
year: 2025
fetched_at: "2026-06-17T14:41:56+00:00"
---

# Meet PaperKit

## Title

Meet PaperKit

## Description

Discover how to bring PaperKit to your iOS, iPadOS, macOS, and visionOS apps. We'll cover how to seamlessly integrate PencilKit drawing with markup features like shapes and images, and how to customize the user interface. Learn best practices for forward compatibility, and discover advanced customization options to create truly unique markup experiences in your apps.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/285/4/338ce5dc-94ee-4f86-a122-4bd01d8b1239/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 96 | [Open](https://developer.apple.com/videos/play/wwdc2025/285/?time=0) |
| 1:36 | Getting to know PaperKit | 96 | 215 | [Open](https://developer.apple.com/videos/play/wwdc2025/285/?time=96) |
| 3:35 | Getting started with PaperKit | 215 | 517 | [Open](https://developer.apple.com/videos/play/wwdc2025/285/?time=215) |
| 8:37 | Customizing the feature set | 517 | 731 | [Open](https://developer.apple.com/videos/play/wwdc2025/285/?time=517) |

## Resources

- [PaperKit](https://developer.apple.com/documentation/PaperKit)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/285/4/338ce5dc-94ee-4f86-a122-4bd01d8b1239/downloads/wwdc2025-285_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/285/4/338ce5dc-94ee-4f86-a122-4bd01d8b1239/downloads/wwdc2025-285_sd.mp4?dl=1)

## Related Video Links

- **WWDC24**: [Squeeze the most out of Apple Pencil](https://developer.apple.com/videos/play/wwdc2024/10214)
- **WWDC20**: [What's new in PencilKit](https://developer.apple.com/videos/play/wwdc2020/10107)
- **WWDC20**: [What's new in SwiftUI](https://developer.apple.com/videos/play/wwdc2020/10041)

## Summary

### 0:00 - Introduction

With PaperKit, you can create rich markup experiences across various iOS and macOS apps, including Notes, Screenshots, QuickLook, and the Journal app. The framework provides a canvas for drawing and adding shapes, images, text input fields, and more. PaperKit simplifies the integration of markup functionality into any app, offering a seamless user experience.

### 1:36 - Getting to know PaperKit

The example app is a recipe management tool that allows people to create, update, and annotate recipes using markup. The app includes a markup controller, a data model container, and an insertion menu or toolbar (depending on the operating system) for easy annotation. The demo showcases these features by adding an image, highlighting ingredients, and rating a recipe for traditional Romanian cookies.

### 3:35 - Getting started with PaperKit

To integrate PaperKit into an iOS app, subclass 'UIViewController' and initialize a markup data model container and controller. Then you set up a PencilKit tool picker and configure an insertion menu controller to display as a popover when triggered by a button accessory item. You can also seamlessly integrate PaperKit into a SwiftUI environment. The markup controller includes a delegate for custom handling of callbacks and conforms to 'Observable' for state management. When you load data from disk, it's crucial to verify the content version for forward compatibility. PaperKit provides tools to generate thumbnails for prerendering, in case of version mismatches.

### 8:37 - Customizing the feature set

PaperKit's 'FeatureSet' defines the markup functionality available in an app. You can start with 'FeatureSet.latest' to include all the latest features. To customize the app, you can remove or insert tools and interactions using the provided functions. To enable HDR support, set the 'colorMaximumLinearExposure' property to a value greater than 1, which tone-maps down to the device's supported HDR headroom. Doing so enhances the visual quality of the markup, especially when using new tools like the calligraphy reed tool introduced in PencilKit. You can also customize the markup controller's 'contentView' to display any 'UIView', such as a template, providing a consistent background for markup and drawing.

## Transcript

[00:07] Welcome, I’m Andreea, an engineer on the Pencil & Paper team,
[00:11] and I’m delighted to introduce you to PaperKit.
[00:15] PaperKit is the framework that powers Apple’s
[00:17] unique markup experience system-wide.
[00:21] It’s used in apps like Notes, Screenshots, QuickLook, and the Journal app.
[00:28] It’s the easiest way to get rich markup in any app.
[00:33] PaperKit provides a canvas that you can both draw on
[00:36] and add a variety of markup elements to,
[00:40] including shapes, images, textboxes, and much more.
[00:46] Supporting both drawing
[00:48] and markup elements is what makes PaperKit an amazing addition
[00:52] to any app for a comprehensive markup experience.
[00:57] And new to macOS Tahoe,
[01:00] PaperKit provides the same rich markup experience,
[01:03] so drawing and markup elements on any macOS app work great as well,
[01:08] just like the new Journal app shown here.
[01:12] First, I’ll talk more about PaperKit’s key features
[01:16] and explain the core components behind it.
[01:20] Next, I’ll show how to integrate PaperKit markup to your app in a few steps.
[01:27] Finally, I’ll explain how to customize the PaperKit markup experience
[01:31] to best match your app’s requirements.
[01:36] I’ll start by highlighting the features available with a demo.
[01:41] I created an app to keep track of all my recipes
[01:44] and use markup to update them as I make changes.
[01:48] I’ve already written out a recipe
[01:49] for my favorite traditional Romanian cookies
[01:52] I’ve been making since I was 7 and rated them with some star shapes.
[01:57] To complete the recipe, I’ll add an image of the cookies.
[02:01] I can just open up the Files app
[02:06] and drag an image to my recipe.
[02:13] I'll reposition it to make sure it looks good!
[02:21] I’ll also highlight the ground walnuts since they’re the key ingredient.
[02:31] Now that I’ve gone through what PaperKit can do,
[02:34] I’ll break down its three main components.
[02:38] The first is the markup controller called PaperMarkupViewController
[02:44] that interactively creates and displays PaperKit markup and drawing.
[02:49] The second is the data model container, called PaperMarkup.
[02:55] It handles saving and loading both the PaperKit markup
[02:59] and PencilKit drawing data,
[03:02] and it handles rendering the markup.
[03:06] The third is a new insertion menu
[03:09] that allows annotation with markup elements into the canvas.
[03:13] On iOS, iPadOS and visionOS 26,
[03:17] this is called a MarkupEditViewController.
[03:22] On macOS, an alternative option is a new toolbar
[03:26] called MarkupToolbarViewController,
[03:29] complete with drawing tools and buttons for annotating.
[03:35] Getting started with PaperKit in your app is easy.
[03:39] I'll begin by going over
[03:40] how I integrated it into my recipes app on iOS,
[03:44] and then cover the steps for macOS.
[03:48] I began by subclassing UIViewController.
[03:51] Within the viewDidLoad method,
[03:53] I initialized a markup data model container,
[03:57] configuring it to match the view’s bounds
[03:59] to ensure proper layout and rendering context.
[04:03] Next, I created a markup controller
[04:06] configured with the complete set of the latest features provided by PaperKit.
[04:12] I added it to the view hierarchy
[04:14] using the standard view controller embedding process.
[04:19] To create a tool picker,
[04:20] I initialized a PencilKit tool picker
[04:23] and registered the markup controller as an observer,
[04:26] allowing it to respond dynamically to changes in the tool picker's state.
[04:32] To display the tool picker in my app,
[04:35] I assigned it to the activeToolPicker property on the PencilKit responder state.
[04:40] This is a new API available on UIResponder
[04:44] that controls the tool picker visibility for the current responder.
[04:49] By configuring the toolPickerVisibility property,
[04:52] I can keep the tool picker active
[04:54] while explicitly managing its on-screen visibility.
[04:59] This enables the tool picker to remain hidden yet fully functional —
[05:03] still responding to interactions like double-tap and squeeze gestures —
[05:08] and allows any app to support the mini tool picker experience.
[05:14] To learn more about setting up your tool picker, check out Introducing PencilKit
[05:19] from WWDC19 and Squeeze the most out of Apple Pencil
[05:24] from WWDC24.
[05:27] After setting up the tool picker,
[05:29] I configured the accessory item as a button.
[05:32] When tapped, it will trigger a function to present the insertion menu.
[05:38] Inside the method, I initialized the insertion controller
[05:42] using the same feature set as the markup controller.
[05:47] I then set the controller’s delegate to the markup view controller,
[05:51] configured it to display as a popover,
[05:54] and anchored the popover to the bar button item I added
[05:57] to the tool picker for proper placement.
[06:01] Finally, I presented the insertion menu controller modally.
[06:07] Getting things working on macOS is just as straightforward.
[06:12] Setting up the markup model and markup controller are essentially the same.
[06:18] The only difference on macOS is that a toolbar can be created
[06:22] to present the insertion UI.
[06:25] From there, set the toolbar’s delegate to the markup controller
[06:29] and add it to the view hierarchy
[06:31] using the standard NSViewController embedding process.
[06:36] With the basic setup complete,
[06:38] it's worth pausing to consider a few key factors
[06:41] that are essential when refining the app experience.
[06:46] PaperKit can be seamlessly integrated into a SwiftUI environment.
[06:50] The components are encapsulated within a UIViewControllerRepresentable,
[06:55] which is then incorporated directly into a SwiftUI view’s body.
[06:59] This allows UIKit-based components to be used
[07:02] within a SwiftUI layout, preserving compatibility across both frameworks.
[07:08] For more information on how to integrate view controllers
[07:11] into a SwiftUI environment, check out What’s New in SwiftUI from WWDC20.
[07:19] The markup controller includes a delegate
[07:21] that allows for custom handling of callbacks.
[07:25] For instance, I can implement the markup change delegate method
[07:29] to automatically save any modifications to the markup model.
[07:33] Additionally, the markup controller conforms to Observable,
[07:37] providing an alternative to using a delegate
[07:40] for managing state and updates.
[07:44] When loading data from disk,
[07:45] it is essential to always verify
[07:48] the content version for forwards compatibility.
[07:51] There are two common approaches for handling version mismatches:
[07:55] presenting an alert to inform of the need to upgrade
[07:59] or showing a pre-rendered thumbnail of the markup.
[08:03] PaperKit provides tools to make forwards compatibility extremely straightforward.
[08:09] First, create a CGContext to render the thumbnail into.
[08:15] Then, generate a thumbnail image of the model
[08:19] using the markup model’s draw function,
[08:22] and finally, save it alongside the markup.
[08:27] Displaying this thumbnail in the case of a version mismatch
[08:30] is considered the best practice,
[08:33] and it is exactly what apps like Notes are using.
[08:37] Now that I’ve covered getting started with PaperKit for both iOS and macOS,
[08:42] I’ll dive into how you can customize your app to deliver the exact markup experience
[08:48] that you envision.
[08:50] The set of all available markup functionality in PaperKit
[08:54] is called a FeatureSet.
[08:56] It defines the capabilities and tools exposed to both the markup
[09:00] and the insertion controllers.
[09:03] FeatureSet.latest gives you the full set of markup features
[09:08] supported by PaperKit.
[09:10] It’s a great starting point as it ensures you stay up to date with new features
[09:14] added to the framework.
[09:17] To customize your markup experience,
[09:20] you can use the remove and insert functions.
[09:23] This gives you full control over what tools
[09:26] and interactions are available in your app.
[09:30] HDR support can be enabled in your markup
[09:33] by setting the colorMaximumLinearExposure property on the feature set
[09:38] to a number greater than 1.
[09:41] For SDR markup, use 1.
[09:44] Set this property on the tool picker as well for HDR inks.
[09:49] For my app, 4 gave me the HDR effect I was looking for.
[09:55] The value you set for colorMaximumLinearExposure
[09:59] will tone-map down to the supported
[10:01] HDR headroom for your device’s screen.
[10:05] Or just use the screen’s supported value,
[10:08] which you can grab from UIScreen or NSScreen.
[10:13] By using the latest feature set and enabling HDR in your app,
[10:18] you’ll get all the new features and experiences.
[10:22] For example, a new tool for calligraphy,
[10:25] called the Reed tool,
[10:27] introduced in PencilKit,
[10:29] which looks great in HDR.
[10:35] Once the feature set is configured to your requirements,
[10:38] assign the customized feature set to both the markup controller
[10:42] and the insertion controller to ensure consistency
[10:46] across the app’s markup and insertion functionality.
[10:51] Another customizable property is the markup controller’s contentView,
[10:55] which can be set to any UIView.
[10:58] For example, I can use the template as a fixture in my app.
[11:03] All markup and drawing will be rendered on top of it.
[11:07] By customizing the FeatureSet,
[11:09] configuring the background view,
[11:11] and applying the refinement steps outlined earlier,
[11:14] your app can deliver the same powerful,
[11:16] system-wide markup experience, tailored in a robust and creative way.
[11:23] So what’s next?
[11:25] Adopt Apple’s powerful markup experience,
[11:29] customize your FeatureSet with your own selection of tools and inks,
[11:34] set your own content background,
[11:37] and add HDR Support to your markup.
[11:41] Whether you're whipping up a lightweight note tool
[11:44] or baking a rich creative canvas,
[11:47] PaperKit gives you the ingredients to create the perfect experience.
[11:51] I can’t wait to see what you cook up with PaperKit.
[11:59] Thanks for watching!

## Code

### 3:47 - Adopt PaperKit in iOS

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/285/?time=227)

```swift
// Adopt PaperKit in iOS

override func viewDidLoad() {
    super.viewDidLoad()
    
    let markupModel = PaperMarkup(bounds: view.bounds)
    let paperViewController = PaperMarkupViewController(markup: markupModel, supportedFeatureSet: .latest)
    view.addSubview(paperViewController.view)
    addChild(paperViewController)
    paperViewController.didMove(toParent: self)
    becomeFirstResponder()    

    let toolPicker = PKToolPicker()
    toolPicker.addObserver(paperViewController)
    
    pencilKitResponderState.activeToolPicker = toolPicker
    pencilKitResponderState.toolPickerVisibility = .visible
    
    toolPicker.accessoryItem = UIBarButtonItem(barButtonSystemItem: .add, target: self, action: #selector(plusButtonPressed(_:)))
}

@objc func plusButtonPressed(_ button: UIBarButtonItem) {
    let markupEditViewController = MarkupEditViewController(supportedFeatureSet: .latest)    
    markupEditViewController.delegate = paperViewController
    markupEditViewController.modalPresentationStyle = .popover
    markupEditViewController.popoverPresentationController?.barButtonItem = button
    present(markupEditViewController, animated: true)
}
```

### 6:11 - Adopt PaperKit in macOS

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/285/?time=371)

```swift
// Adopt PaperKit in macOS

override func viewDidLoad() {
    super.viewDidLoad()
    
    let markupModel = PaperMarkup(bounds: view.bounds)
    let paperViewController = PaperMarkupViewController(markup: markupModel, supportedFeatureSet: .latest)
    view.addSubview(paperViewController.view)
    addChild(paperViewController)

    // Create toolbar for macOS
    let toolbarViewController = MarkupToolbarViewController(supportedFeatureSet: .latest)
    toolbarViewController.delegate = paperViewController
    view.addSubview(toolbarViewController.view)
    
    // Set layout
    setupLayoutConstraints()
}
```

### 7:18 - Auto-save markup changes

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/285/?time=438)

```swift
// Auto-save markup changes
    
func paperMarkupViewControllerDidChangeMarkup(_ paperMarkupViewController: PaperMarkupViewController) {
    let markupModel = paperMarkupViewController.markup
    Task {
        // Create a data blob and save it
        let data = try await markupModel.dataRepresentation()
        try data.write(toFile: paperKitDataURL)
    }
}
```

### 8:02 - Thumbnail for forward compatibility

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/285/?time=482)

```swift
// Thumbnail for forward compatibility

func updateThumbnail(_ markupModel: PaperMarkup) async throws {
    // Set up CGContext to render thumbnail in
    let thumbnailSize = CGSize(width: 200, height: 200)
    let context = makeCGContext(size: thumbnailSize)
    context.setFillColor(gray: 1, alpha: 1)
    context.fill(renderer.format.bounds)            

    // Render the PaperKit markup
    await markupModel.draw(in: context, frame: CGRect(origin: .zero, size: thumbnailSize))
    
    thumbnail = context.makeImage()
}
```

### 9:02 - Customized markup FeatureSet

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/285/?time=542)

```swift
// Customized markup FeatureSet
    
var featureSet: FeatureSet = .latest

featureSet.remove(.text)
featureSet.insert(.stickers)

// HDR support
featureSet.colorMaximumLinearExposure = 4
toolPicker.colorMaximumLinearExposure = 4

let paperViewController = PaperMarkupViewController(supportedFeatureSet: featureSet)
let markupEditViewController = MarkupEditViewController(supportedFeatureSet: featureSet)
```

### 10:50 - Custom background on markup controller

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/285/?time=650)

```swift
// Custom background on markup controller

let template = UIImage(named: "MyTemplate.jpg")
let templateView = UIImageView(image: template)
paperViewController.contentView = templateView
```
