---
source_url: "https://developer.apple.com/videos/play/wwdc2024/10074/"
video_id: "wwdc2024-10074"
title: "Get started with Dynamic Type"
year: 2024
fetched_at: "2026-06-17T14:49:40+00:00"
---

# Get started with Dynamic Type

## Title

Get started with Dynamic Type

## Description

Dynamic Type lets people choose their preferred text size across the system and all of their apps. To help you get started supporting Dynamic Type, we'll cover the fundamentals: How it works, how to find issues with scaling text in your app, and how to take practical steps using SwiftUI and UIKit to create a great Dynamic Type experience. We'll also show how you can best use the Large Content Viewer to make navigation controls accessible to everyone.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2024/10074/4/3CB84B8B-3CC6-4EAB-AA46-E9FD7D160048/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 191 | [Open](https://developer.apple.com/videos/play/wwdc2024/10074/?time=0) |
| 3:11 | Scaled text | 191 | 360 | [Open](https://developer.apple.com/videos/play/wwdc2024/10074/?time=191) |
| 6:00 | Dynamic layouts | 360 | 536 | [Open](https://developer.apple.com/videos/play/wwdc2024/10074/?time=360) |
| 8:56 | Images and symbols | 536 | 718 | [Open](https://developer.apple.com/videos/play/wwdc2024/10074/?time=536) |
| 11:58 | Large content viewer | 718 | 930 | [Open](https://developer.apple.com/videos/play/wwdc2024/10074/?time=718) |

## Resources

- [Forum: Accessibility & Inclusion](https://developer.apple.com/forums/topics/accessibility-and-inclusion?cid=vf-a-0010)
- [accessibilityShowsLargeContentViewer()](https://developer.apple.com/documentation/SwiftUI/View/accessibilityShowsLargeContentViewer())
- [UILargeContentViewerInteraction](https://developer.apple.com/documentation/UIKit/UILargeContentViewerInteraction)
- [Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Human Interface Guidelines: Typography](https://developer.apple.com/design/human-interface-guidelines/typography)
- [Enhancing the accessibility of your SwiftUI app](https://developer.apple.com/documentation/Accessibility/enhancing-the-accessibility-of-your-swiftui-app)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10074/4/3CB84B8B-3CC6-4EAB-AA46-E9FD7D160048/downloads/wwdc2024-10074_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10074/4/3CB84B8B-3CC6-4EAB-AA46-E9FD7D160048/downloads/wwdc2024-10074_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

Not available on page

## Transcript

[00:07] Hi, my name is Gaeth,
[00:09] and I’m an engineer on the Accessibility team.
[00:12] At Apple, we care about all kinds of accessibility needs,
[00:16] and as most content is conveyed using text, I’m excited to talk about
[00:21] an important quality of visual accessibility:
[00:24] how people read and navigate text in your app, and how Dynamic Type can help
[00:29] make this a great experience for everyone.
[00:33] Dynamic Type lets people choose the size of text as it appears
[00:36] across the system and in apps.
[00:39] Many people using your apps will customize this setting,
[00:43] and it’s essential to support this feature so that they
[00:46] take advantage of everything your app has to offer.
[00:51] If you’ve never considered how your app might work with larger text sizes,
[00:55] you’re in the right place!
[00:57] Creating a dynamic UI also lets you build interfaces that work across
[01:01] any screen size, orientation, and platform.
[01:06] This is very important because different people
[01:08] prefer or need different text sizes.
[01:11] Dynamic type improves readability at all text sizes.
[01:16] People can change the text size to the option that suits their needs.
[01:20] If you haven’t tried your app with these larger sizes,
[01:23] head over to Accessibility Settings and test it out!
[01:26] People customize text size by navigating to Accessibility Settings,
[01:31] Display & Text size and Larger Text.
[01:34] By default, there are 7 available text sizes to chose from.
[01:39] If larger accessibility sizes is enabled, 5 more text sizes become available.
[01:45] It’s also possible to add the text size control
[01:47] to Control Center to change the preferred size on the fly.
[01:53] By default, text appears at a large size.
[01:57] When the text size changes, it takes effect right away.
[02:01] In this example, in the Settings app, moving to a larger text size
[02:06] automatically increases the size for each of the text views that appear,
[02:11] including the title, body, and labels in each cell.
[02:16] The layout in this table view also grows the size of each subview
[02:21] to fit the size of the larger content.
[02:24] In this example, an accessibility text size is selected,
[02:28] the content grows beyond the bounds of the display,
[02:31] allowing someone to read all of the text with just a scroll.
[02:36] In this video, I’ll cover some of the techniques you can use to ensure
[02:40] your app scales content with Dynamic Type
[02:43] and adapts in ways that provide the best experience.
[02:47] I’ll start by exploring how to use Dynamic Type.
[02:51] Then, I’ll discuss how to adjust the flow of layout for larger sizes.
[02:57] I’ll examine options for inline images and symbols,
[03:01] and finally, I’ll talk about how to make use of the large content viewer,
[03:06] for controls that might not be able to scale with the rest of the content.
[03:11] First, let’s explore how to scale text.
[03:15] A great experience with Dynamic Type in your app
[03:18] starts with making use of built-in text styles.
[03:22] Instead of providing a fixed font,
[03:25] your app selects one of the system-provided text styles.
[03:28] For example, the body text style creates a comfortable reading experience
[03:33] over multiple lines of text.
[03:36] The headline style helps distinguish a heading from surrounding content.
[03:41] By using these styles, your app’s text can automatically adjust
[03:45] to different sizes that someone may select on their device,
[03:49] but retain the visual hierarchy of your content.
[03:55] To use a built-in text style with SwiftUI, you can use the font modifier.
[04:00] For example, by passing the title parameter to select the title style.
[04:06] To use a text style with UIKit, set the adjustsFontForContentSizeCategory
[04:11] property on a UILabel to true, so that the label automatically updates
[04:16] its font when the system text size changes.
[04:20] Then, set the font by using preferredFont for textStyle
[04:24] with your desired style.
[04:27] Consider setting number of lines on the label to zero in order to allow
[04:32] the text to take as many lines as it needs and avoid truncations.
[04:36] When examining your app with Dynamic Type,
[04:39] there are a few types of issues to identify.
[04:43] For example, large text may become truncated,
[04:46] if it is unable to display on enough lines of text.
[04:50] Text may also appear clipped, because its container has a fixed frame.
[04:55] Fortunately, it’s easy to detect these issues when you get started.
[04:59] To do this, one of the best tools is Xcode previews.
[05:04] If you’re using SwiftUI, in Xcode, navigate to the Preview canvas,
[05:09] and click the Variants button.
[05:11] Then, select Dynamic Type Variants.
[05:16] Xcode will generate a preview for every variant of the text sizes available,
[05:21] so you can quickly locate issues for a particular view.
[05:26] Or click on the settings button in the Xcode canvas
[05:29] to select a specific text size.
[05:32] Another way to test text sizes is by using the Xcode debugger.
[05:37] You can click the settings icon to override Dynamic Type
[05:40] and other accessibility settings.
[05:43] You can also perform an audit of your app for accessibility issues.
[05:48] An audit examines the app’s view hierarchy
[05:51] and identifies a variety of accessibility issues,
[05:54] like clipped text, missing labels, or low contrast ratios.
[06:00] Using text styles with the system font is a great way to get started
[06:05] with Dynamic Type.
[06:06] As you refine your app’s experience with larger text, you may also
[06:11] consider adapting the layout of content for the best experience.
[06:16] For example, when creating a new contact poster
[06:19] in the contacts app, the poster options appear in a horizontal stack.
[06:25] When the text size increases, the layout dynamically switches to a vertical stack
[06:30] allowing each cell to take the entire width of the display.
[06:35] In cases like this, you may instead want to change
[06:38] the layout in response to larger text, but preserve
[06:42] the layout with default or smaller sizes.
[06:46] Consider this app, which displays four figures aligned in a horizontal stack.
[06:52] Each of these figures has a label below it,
[06:55] like standing figure and rolling figure.
[06:58] While this might be readable with the default large text size,
[07:02] it is not ideal when using the larger accessibility sizes.
[07:06] The width of each figure does not provide enough space for any of the labels.
[07:12] Let's start with the individual cells.
[07:15] FigureCell is a VStack that contains an image and title under it.
[07:21] To achieve a dynamic layout in SwiftUI,
[07:23] I’ll use the dynamicTypeSize environment key path.
[07:28] Then, I’ll define a property of type AnyLayout,
[07:31] called dynamicLayout.
[07:34] This will resolve to an HStackLayout if an accessibility size is selected,
[07:39] and VStackLayout for any other text size.
[07:43] Then, I’ll update the layout in the body from VStack to dynamicLayout.
[07:48] Now, I just have to layout the cells vertically!
[07:52] In the containing view, I’ll follow the same steps to make
[07:55] the main content view switch to a VStackLayout
[07:59] for accessibility text sizes, and HStackLayout otherwise.
[08:05] Great.
[08:06] Now, when the text size changes to an accessibility size,
[08:09] the layout dynamically changes to provide more width to the text
[08:13] which makes it easy to read while avoiding truncations.
[08:18] To do this with UIKit, consider using UIStackView.
[08:22] A stack view provides all of the logic you need to lay out subviews
[08:26] vertically or horizontally, just by updating the axis property.
[08:32] To determine the axis, use the property isAccessibilityCategory
[08:37] on the preferred content size category
[08:40] in the traitCollection of the view controller.
[08:44] To respond to changes in text size while the app is running,
[08:48] subscribe to the UI content size category didChangeNotification
[08:53] and update the stack view to the best axis.
[08:57] Along with layout, images and symbols that appear with text content may need
[09:02] specific adjustments when using larger text.
[09:06] When working with images and icons in large text,
[09:09] you'll want to achieve a balance between scaling an icon for larger text
[09:14] while keeping it from taking too much space from the text.
[09:19] For example, consider the Settings app on iPhone.
[09:23] Each item in the table view contains a text label and a decorative image.
[09:28] With larger text sizes, the decorative image does not grow in size,
[09:33] even though the text label gets larger.
[09:37] This is because apps should prioritize scaling essential content
[09:41] over decorative views.
[09:44] When images don’t scale, ensure that text wraps under the unscaled image,
[09:49] to use the most available space.
[09:52] In rare cases, you may consider removing purely decorative views
[09:57] with the largest text size.
[09:59] However, you should ensure that functionality and essential content
[10:04] are not lost by doing this.
[10:07] Let’s explore how you can achieve something similar in SwiftUI and UIKit.
[10:12] In SwiftUI, it’s easy to wrap text under icons.
[10:17] Including views in a list will wrap the text under the icons without
[10:21] any additional work!
[10:24] Outside of a list view, you can also interpolate
[10:27] the image directly in the text.
[10:30] In UIKit, you can achieve this behavior by using NSAttributedString.
[10:36] Create an attributed string with an image as an NSTextAttachment
[10:41] and append that to an attributed string.
[10:45] There are some cases where you might want the image to adjust its size as well,
[10:50] in particular if the image has text or key iconography
[10:55] that is relevant to the rest of the content.
[10:59] If the image is an SF Symbol, the SF Symbol will resize automatically!
[11:05] However, If you have an image or a PDF in your assets,
[11:09] you can use the ScaledMetric API to let the image resize based
[11:14] on the selected text size.
[11:16] Simply, add ScaledMetric and specify the width or the height of the image,
[11:23] this value will be automatically scaled at runtime when text size changes.
[11:30] Awesome! When I increased the text size, the image and the text
[11:35] scales automatically!
[11:38] In UIKit, you can achieve this behavior by using UIImage SymbolConfiguration.
[11:44] For instance, you can create a configuration with a specific text style
[11:50] using SymbolConfiguration with textStyle.
[11:53] Then create your UIImage with that symbol configuration.
[11:59] Finally, let’s explore the Large Content Viewer.
[12:02] The Large Content Viewer allows you to explore controls that may not be able
[12:07] to grow with larger text sizes.
[12:10] Let me show you how that works!
[12:13] The Clock app on iPhone has four tabs along the bottom of the display.
[12:18] When you tap and hold on these tabs,
[12:20] the Large Content Viewer appears in the center,
[12:23] with a large view of the label and icon for the tab you are inspecting.
[12:28] You can swipe over to other tabs, and lift your finger
[12:32] to navigate to that tab.
[12:35] In this case the tab bar is taking less than 10% of the height of the screen.
[12:41] If the tab bar height were to increase when large text is enabled,
[12:46] it would occupy almost a quarter of the screen.
[12:50] The bar is shown at all times, and it's important to make sure that
[12:54] the content of your app remains the main focus.
[12:58] If you’re using default control bars provided by the system,
[13:01] there is nothing you need to do!
[13:03] This is already supported.
[13:05] However, if you choose to implement custom bars or views,
[13:09] consider adopting the large content viewer when necessary.
[13:15] For example, a custom tab bar in SwiftUI might be constructed like this.
[13:21] In this code, an HStack contains a button for each tab displayed.
[13:26] A binding allows the tab bar to keep track of the selected item.
[13:31] To add support for the Large Content Viewer,
[13:34] use the accessibilityShowsLargeContentViewer modifier and provide a label which
[13:39] should display in the viewer, such as the button’s name and symbol.
[13:45] To support the large content viewer in UIKit,
[13:48] conform the view to the protocol UILargeContentViewerItem,
[13:54] and implement the required properties to provide a title, image,
[13:59] and property that indicates when to show it.
[14:02] Then, create an instance of UILargeContentViewerInteraction
[14:07] and add it to the view.
[14:09] If your control uses its own gesture recognizer,
[14:13] you’ll need to perform additional work to allow the Large Content Viewer
[14:17] to process the gesture first.
[14:20] Check out the gestureRecognizerForExclusionRelationship
[14:24] on the large content viewer interaction to set up recognition
[14:29] or failure relationships with other gesture recognizers.
[14:34] Now that you know how to get started with Dynamic Type,
[14:37] test out your app with larger sizes!
[14:40] Discover where you can make refinements by using the system defined text styles,
[14:46] and tailoring layout to prioritize text readability.
[14:50] Remember, people prefer or need different text sizes,
[14:55] and making your app dynamic helps everyone get
[14:58] a great readability experience in your app!
[15:01] Go even further by building accessibility audits into your UI tests to catch issues
[15:07] with Dynamic Type with every iteration of your app.
[15:11] Also check out the video, “Catch up on accessibility in SwiftUI”
[15:15] to learn more about assistive technologies with SwiftUI.
[15:20] Thanks for watching!

## Code

### 3:53 - Built-in text styles with SwiftUI

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10074/?time=233)

```swift
// Use built-in text styles with SwiftUI

import SwiftUI

struct ContentView: View {

    var body: some View {
        Text("Hello, World!")
            .font(.title)
    }

}
```

### 4:06 - Built-in text styles in UIKit

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10074/?time=246)

```swift
// Built-in text styles in UIKit

import UIKit

class ViewController: UIViewController {
    
    override func viewDidLoad() {
        super.viewDidLoad()
        
        let label = UILabel(frame: .zero)
        setupConstraints()
        label.text = "Hello, World!"
        label.adjustsFontForContentSizeCategory = true
        label.font = .preferredFont(forTextStyle: .title1)
        label.numberOfLines = 0
        
        self.view.addSubview(label)
    }
}
```

### 7:20 - Dynamic layout in SwiftUI

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10074/?time=440)

```swift
// Dynamic layout in SwiftUI

import SwiftUI

struct FigureCell: View {
    @Environment(\.dynamicTypeSize) 
    private var dynamicTypeSize: DynamicTypeSize
    
    var dynamicLayout: AnyLayout { 
        dynamicTypeSize.isAccessibilitySize ?
        AnyLayout(HStackLayout()) : AnyLayout(VStackLayout())
    }
    
    let systemImageName: String
    let imageTitle: String
    
    var body: some View {
        dynamicLayout {
            FigureImage(systemImageName: systemImageName)
            FigureTitle(imageTitle: imageTitle)
        }
    }
}
```

### 7:52 - Dynamic layout in SwiftUI

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10074/?time=472)

```swift
// Dynamic layout in SwiftUI

import SwiftUI

struct FigureContentView: View {
    @Environment(\.dynamicTypeSize) 
    private var dynamicTypeSize: DynamicTypeSize
    
    var dynamicLayout: AnyLayout {
        dynamicTypeSize.isAccessibilitySize ?
        AnyLayout(VStackLayout(alignment: .leading)) : AnyLayout(HStackLayout(alignment: .top))
    }
    
    var body: some View {
        dynamicLayout {
            FigureCell(systemImageName: "figure.stand", imageTitle: "Standing Figure")
            FigureCell(systemImageName: "figure.wave", imageTitle: "Waving Figure")
            FigureCell(systemImageName: "figure.walk", imageTitle: "Walking Figure")
            FigureCell(systemImageName: "figure.roll", imageTitle: "Rolling Figure")
        }
    }
}
```

### 8:20 - Dynamic layout in UIKit

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10074/?time=500)

```swift
// Dynamic layout in UIKit

import UIKit

class ViewController: UIViewController {
    private var mainStackView: UIStackView = UIStackView()
    
    required init?(coder: NSCoder) {
        super.init(coder: coder)
        NotificationCenter.default.addObserver(self, selector: #selector(textSizeDidChange(_:)), name: UIContentSizeCategory.didChangeNotification, object: nil)
    }
    
    override func viewDidLoad() {
        super.viewDidLoad()
        setupStackView()
    }

    @objc private func textSizeDidChange(_ notification: Notification?) {
        let isAccessibilityCategory = self.traitCollection.preferredContentSizeCategory.isAccessibilityCategory
        mainStackView.axis = isAccessibilityCategory ? .vertical : .horizontal
        setupConstraints()
    }
}
```

### 10:12 - Scale inline images with SwiftUI

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10074/?time=612)

```swift
// Inline images in SwiftUI

import SwiftUI

struct ContentView: View {

    var body: some View {
        List {
            FigureListCell(figureName: "Standing Figure",
                systemImage: "figure.stand")
            FigureListCell(figureName: "Rolling Figure",
                  systemImage: "figure.roll")
            FigureListCell(figureName: "Waving Figure",
                systemImage: "figure.wave")
            FigureListCell(figureName: "Walking Figure",
                systemImage: "figure.walk")
        }
    }

}
```

### 10:30 - Scale inline images with UIKit

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10074/?time=630)

```swift
// Inline images in UIKit

func attributedStringWithImage(systemImageName: String, imageTitle: String) ->       NSAttributedString {
    let attachment = NSTextAttachment()
    attachment.image = UIImage(systemName: systemImageName)
    
    let attachmentAttributedString = NSMutableAttributedString(attachment: attachment)
    attachmentAttributedString.append(NSAttributedString(string: imageTitle))
    
    return attachmentAttributedString
}
```

### 11:05 - Scale images in SwiftUI

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10074/?time=665)

```swift
// Scaling images in SwiftUI

import SwiftUI

struct ContentView: View {
    @ScaledMetric var imageWidth = 125.0
    var body: some View {
        VStack {
            Image("Spatula")
                .resizable()
                .aspectRatio(contentMode: .fit)
                .frame(width: imageWidth)
            Text("Grill Party!")
                .frame(alignment: .center)
        }
    }
}
```

### 11:38 - Scale symbols with UIKit

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10074/?time=698)

```swift
// Symbol configuration in UIKit

import UIKit

func imageWithBodyConfiguration(systemImageName: String) -> UIImage? {
  let imageConfiguration = UIImage.SymbolConfiguration(textStyle: .body)
  let configuredImage = UIImage(systemName: systemImageName, withConfiguration: imageConfiguration)
  return configuredImage
}
```

### 13:15 - Add large content viewer support with SwiftUI

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10074/?time=795)

```swift
// Large content viewer support in SwiftUI

import SwiftUI

struct FigureBar: View {
    @Binding var selectedFigure: Figure
    
    var body: some View {
       HStack {
            ForEach(Figure.allCases) { figure in
                FigureButton(figure: figure, isSelected: selectedFigure == figure)
                    .onTapGesture {
                        selectedFigure = figure
                    }
                    .accessibilityShowsLargeContentViewer {
                        Label(figure.imageTitle, systemImage: figure.systemImage)
                    }
            }
        }
    }
}
```

### 13:45 - Add large content viewer support with UIKit

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10074/?time=825)

```swift
// Large content viewer support in UIKit

import UIKit

class FigureCell: UIStackView {
    var systemImageName: String!
    var imageTitle: String!
    var imageLabel: UILabel!
    var titleImageView: UIImageView!
    
    required init(coder: NSCoder) {
        super.init(coder: coder)
        setupFigureCell()
    }
    
    init(systemImageName: String, imageTitle: String) {
        super.init(frame: .zero)
        
        self.systemImageName = systemImageName
        self.imageTitle = imageTitle
        
        setupFigureCell()

        self.addInteraction(UILargeContentViewerInteraction())
        self.showsLargeContentViewer = true
        self.largeContentImage = UIImage(systemName: systemImageName)
        self.scalesLargeContentImage = true
        self.largeContentTitle = imageTitle
    }
}
```
