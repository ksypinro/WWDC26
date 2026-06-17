---
source_url: "https://developer.apple.com/videos/play/tech-talks/111433/"
video_id: "tech-talks-111433"
title: "Prepare your app for Accessibility Nutrition Labels"
year: 2026
fetched_at: "2026-06-17T14:34:50+00:00"
---

# Prepare your app for Accessibility Nutrition Labels

## Title

Prepare your app for Accessibility Nutrition Labels

## Description

Learn how to prepare your app for Accessibility Nutrition Labels by supporting essential accessibility features. Discover how you can enhance interaction methods like VoiceOver and Voice Control by properly configuring accessibility labels, traits, and values for custom controls and gestures. Find out how you can support larger text sizes using Dynamic Type, and prevent content truncation with flexible layouts. And learn how to make your app design more inclusive by adopting Dark Mode, responding to preferences like Differentiate Without Color, and ensuring sufficient contrast.

## Video Link

https://devstreaming-cdn.apple.com/videos/tech-talks/111433/5/688d4ff2-043e-49bb-9d2d-c63b385b1b6e/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:01 | Welcome | 1 | 138 | [Open](https://developer.apple.com/videos/play/tech-talks/111433/?time=1) |
| 2:18 | Interaction methods | 138 | 1084 | [Open](https://developer.apple.com/videos/play/tech-talks/111433/?time=138) |
| 18:04 | Larger text | 1084 | 1587 | [Open](https://developer.apple.com/videos/play/tech-talks/111433/?time=1084) |
| 26:27 | Color | 1587 | 1975 | [Open](https://developer.apple.com/videos/play/tech-talks/111433/?time=1587) |
| 32:55 | Next steps | 1975 | 2090 | [Open](https://developer.apple.com/videos/play/tech-talks/111433/?time=1975) |

## Resources

- [Overview of Accessibility Nutrition Labels](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels)
- [Accessibility](https://developer.apple.com/documentation/swiftui/view-accessibility)
- [Learn more about designing for accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility/overview/introduction/)
- [HD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111433/5/688d4ff2-043e-49bb-9d2d-c63b385b1b6e/downloads/tech-talks-111433_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111433/5/688d4ff2-043e-49bb-9d2d-c63b385b1b6e/downloads/tech-talks-111433_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [Evaluate your app for Accessibility Nutrition Labels](https://developer.apple.com/videos/play/wwdc2025/224)
- **WWDC24**: [Catch up on accessibility in SwiftUI](https://developer.apple.com/videos/play/wwdc2024/10073)
- **WWDC24**: [Get started with Dynamic Type](https://developer.apple.com/videos/play/wwdc2024/10074)

## Summary

Not available on page

## Transcript

[00:04] Hi everyone. My name is Ryan and I’m a software engineer on the accessibility team.
[00:10] Today I'm excited to be talking about some strategies to prepare your app
[00:14] for Accessibility Nutrition Labels. Apple products are designed with everyone
[00:19] in mind – with an extensive list of built-in features.
[00:23] These features help people customize the ways their devices work to meet their needs.
[00:28] Some of these features fundamentally change the ways that people interact
[00:32] with their device.
[00:34] And others change how color, text, and other UI appears.
[00:39] Many have APIs that allow you as developers to check these preferences,
[00:43] like text size or increase contrast with accessibility.
[00:48] Nutrition Labels In the App Store, you can indicate which features your app supports.
[00:54] This empowers people to be confident that your app will work for them
[00:58] before downloading it. There are nine accessibility features that you
[01:02] can indicate support for with Accessibility Nutrition Labels
[01:05] across a range of categories.
[01:08] You can indicate your support for VoiceOver and Voice Control.
[01:12] Two assistive technologies that offer different interaction methods within your app.
[01:18] You can also indicate whether your app supports five different visual
[01:21] accessibility features.
[01:23] Sufficient Contrast, Dark Interface,
[01:26] Larger Text, Differentiate Without Color Alone, and Reduce Motion.
[01:33] And if your app features media like audio and video,
[01:37] you can indicate support for captions and audio descriptions.
[01:41] Today, I'll go through a few of these areas
[01:44] and go over some specific APIs that you can use to make your apps more accessible
[01:49] as you extend your support for more accessibility features.
[01:53] I'll begin by discussing the different interaction methods
[01:56] and the considerations you'll need to keep in mind to allow people to interact
[02:01] with your app, even without sight or touch.
[02:04] Next, I'll explore ways you can adapt your app for larger text sizes.
[02:10] Finally, I'll talk about ways you can make sure that your app's
[02:14] use of color is accessible to everyone.
[02:18] All right, I'll start by going over a couple of the different ways that people
[02:22] with disabilities might use accessibility features to interact with your app,
[02:26] and what you can do to make your app more accessible for them.
[02:31] VoiceOver is a built in screen reader that describes what's on the screen
[02:36] with spoken audio, sound effects, and haptics, or with Braille.
[02:40] When someone using VoiceOver touches the screen,
[02:43] focus moves to the item under their finger.
[02:46] “Collections, button.”
[02:49] And swiping right and left moves the focus to the next
[02:52] or previous item on the screen.
[02:56] “Map, button. Landmarks, button.”
[03:00] Double tapping the screen activates the focused item.
[03:05] “Featured landmark, Mount Fuji, button.”
[03:09] And there is a rich set of multi-touch gestures that can be used
[03:13] to control VoiceOver, such as swiping with three fingers to scroll –
[03:18] “Page two of three, Australia slash Oceania, heading.”
[03:22] Twisting with two fingers to select a rotor
[03:25] to move between things like containers or headings –
[03:28] “Containers. Headings.”
[03:31] – and swiping vertically to move between options in the selected rotor.
[03:36] “Europe, heading. North America, heading.”
[03:41] Voice Control allows people with motor disabilities to fully navigate their devices
[03:46] with voice commands, without needing to touch the screen.
[03:50] Items on the screen can be shown with labels or with numbers,
[03:54] or they can have no annotations.
[03:58] People using Voice Control can speak commands like tap Mount Fuji, scroll down.
[04:07] And go back.
[04:12] VoiceOver and Voice Control are the two alternate interaction methods
[04:16] with Accessibility Nutrition Labels.
[04:19] But there are several other ways that people may interact with your app.
[04:24] With Switch Control, people can use a button, joystick, game controller,
[04:29] or even mouth sounds and face and hand gestures to control their devices.
[04:35] People can connect a hardware keyboard to iPhone, iPad, Apple Vision Pro,
[04:41] or Mac to fully navigate their device with full keyboard access.
[04:47] And with Head Tracking and Eye Tracking,
[04:50] people can control a cursor on their screen by moving only their head or eyes.
[04:55] These features all rely on the same underlying system
[04:58] and APIs to expose items in your apps to the assistive technologies.
[05:03] So to narrow your focus, I recommend starting with VoiceOver.
[05:07] Having good support for VoiceOver should get you most of the way there
[05:10] to providing a good experience with voice control and other interaction methods.
[05:15] A great initial check to do with VoiceOver is
[05:18] to swipe through the screens of your app
[05:20] and make sure that VoiceOver can focus on all content.
[05:24] There are three main pieces of information that VoiceOver should read where applicable:
[05:29] The label, a name for the element,
[05:32] the traits, what the element’s role is,
[05:35] and the value, what the current state of the element is.
[05:39] For example, I'm working toward another badge in the Landmarks app,
[05:44] and I'm checking the activities I've completed so far.
[05:47] When focused on this completed activity, VoiceOver says,
[05:51] “Read the landmark description, completed, button.”
[05:55] “Read the landmark description” is the label.
[05:58] “Button” is the trait and “Completed” is the current value of this item.
[06:03] I'll go over each of these in more detail later.
[06:08] Before doing that, I want to point out that if you're using default system components
[06:12] and controls for things like buttons, sliders, and toggles,
[06:16] I have great news for you.
[06:18] System frameworks will provide a strong foundation with built
[06:21] in accessibility for system controls.
[06:23] You'll just want to consider how VoiceOver reads your content in these views,
[06:27] like providing labels to describe images
[06:29] or adding heading traits to text that you add visual weighting to.
[06:33] And if you're creating custom controls,
[06:36] there will be more that you need to do yourself. To set what VoiceOver reads
[06:41] as the name of an element,
[06:43] Use the accessibilityLabel modifier
[06:46] or set the accessibilityLabel property on a UI view.
[06:50] Text views will automatically have an accessibility label matching their text.
[06:55] But for images and graphics, you may need to set a label yourself.
[07:00] A good label should include any text within the element and describe what is shown.
[07:06] For this picture of Mount Fuji from the Landmarks app,
[07:09] a good accessibility label might be,
[07:12] “Vibrant cherry blossoms frame a snow-capped mountain rising in the background.
[07:18] For buttons with images, the label should describe what the button does,
[07:22] not what the icon is. For the heart-shaped favorite button in Landmarks.
[07:27] A good label is “favorite” rather than “heart”.
[07:32] The label should also not include the role of the element like “image” or “button”,
[07:37] which will automatically be read by VoiceOver,
[07:39] if you are correctly setting accessibility traits.
[07:43] By default, people using Voice Control can refer
[07:47] to an element by its accessibilityLabel.
[07:50] If there are multiple words or phrases that someone might use to refer to an element,
[07:55] you can specify several options with accessibilityInputLabels.
[08:00] In this example, someone could say "tap favorite”, ”tap heart”, “tap like”,
[08:05] or “tap love” to activate the favorite button.
[08:11] Accessibility traits help describe what an element is or what it does.
[08:16] For example, whether it's a heading, a button, or an image.
[08:23] All of these and more can be set with the accessibilityAddTraits.
[08:27] SwiftUI modifier or by setting the UI views,
[08:32] accessibilityTraits, and VoiceOver will announce the role in a consistent way.
[08:37] For example, text that serves as a header often has visual prominence like a larger
[08:43] or bolder font, the header trait conveys that same information to people
[08:49] who rely on VoiceOver for most traits.
[08:53] All you need to do is set the accessibility traits property,
[08:57] but one trait in particular requires some extra implementation to define behaviors
[09:02] for adjusting an element's value.
[09:05] I'm adding a new feature to the Landmarks app,
[09:08] so that I can rate each landmark that I’ve visited on a scale from 0 to 5.
[09:13] The adjustable trait is implemented by SwiftUI and UIKit for slider views.
[09:19] For the slider to add my rating, VoiceOver reads,
[09:22] “Rating, four, adjustable. Swipe up or down with one finger to adjust the value.”
[09:30] If you're using a custom component,
[09:32] you'll need to define what happens when someone swipes up or down in SwiftUI.
[09:38] Add the accessibilityAdjustableAction modifier and handle increment
[09:42] and decrement cases.
[09:44] In UIKit, you can add the adjustable trait and implement the accessibilityIncrement,
[09:50] and accessibilityDecrement functions.
[09:54] An element with a value that can be changed like a slider
[09:58] or text field should use accessibilityValue for the value that’s being set,
[10:03] while keeping accessibilityLabel
[10:05] as a description of what the value or field represents.
[10:09] For example, when updating the name of a collection in the Landmarks app,
[10:14] VoiceOver reads, “Title, Towering Peaks, Text field.”
[10:19] “Title” is the accessibility label the name of the field that I’m setting.
[10:24] “Towering Peaks” is the accessibility value.
[10:27] The current value of the field and “Text field” indicates its trait.
[10:33] So far, I've covered how you can make sure all of your app's content has a label,
[10:39] value and traits,
[10:41] but you might notice as you use your app with VoiceOver,
[10:45] that some screens take a lot of swipes to get through all the content,
[10:49] or that it's difficult to understand how different elements relate to one another.
[10:55] As long as all content and functionality is available to VoiceOver.
[10:59] It's actually okay for VoiceOver to not focus on each element individually.
[11:05] In fact, sometimes you can significantly improve how easy it is to navigate
[11:10] and understand your app by hiding or combining elements.
[11:15] One case of this is decorative images.
[11:19] Images that may help add visual context
[11:22] but don't necessarily provide additional useful information when spoken by VoiceOver.
[11:28] Often, these are images accompanied by text that conveys the same meaning.
[11:33] For example, when I'm adding landmarks to a collection in the Landmarks app,
[11:37] the important thing to know is which landmarks I've added.
[11:41] The images can help sighted people to more quickly find what they're looking for.
[11:46] But for VoiceOver, the description of the image is less relevant in this screen,
[11:51] and people can already hear the full description of the image
[11:55] when they view the detail page for the landmark.
[11:59] In this case, VoiceOver should not focus on the thumbnail image
[12:03] and the text separately, which only adds extra swipes and extra verbosity.
[12:10] “Select, button. Mount Fuji.”
[12:14] “Vibrant cherry blossoms frame a snow-capped mountain rising in the background. Image.”
[12:19] “Mount Everest. A snowy mountain peak is illuminated by the rising sun. Image.”
[12:26] To prevent VoiceOver from focusing on a decorative image in SwiftUI,
[12:30] use the image decorative initializer or set accessibilityHidden to true.
[12:37] In UIKit, set isAccessibilityElement to false.
[12:42] With this change, checking
[12:43] which landmarks are in my collection is much more streamlined.
[12:48] “Select, button. Mount Fuji.”
[12:52] “Mount Everest. Rocky mountains.”
[12:56] “Kirkjufell mountain.”
[12:59] Another time when it may be preferable for VoiceOver to not focus
[13:02] on each individual element is when there is a visual
[13:06] or logical grouping between multiple views.
[13:09] For example, when multiple text elements are put in a stack
[13:13] for a certain visual arrangement. If visually someone would read them together,
[13:18] you should make sure that VoiceOver reads them together also.
[13:22] I'm working on a new feature for the Landmarks app to show flights
[13:26] to landmarks I'm interested in visiting.
[13:28] My view shows information about the origin and destination airports,
[13:33] as well as information about the departure or arrival time.
[13:37] VoiceOver reads each view individually,
[13:40] which takes a lot of swipes to get through
[13:43] and is difficult to understand how all the information fits together.
[13:47] “Arriving in, SFO. Airplane departure, image. HND. 15 Minutes.”
[13:58] I can use accessibilityElement: Children combine
[14:01] on the entire stack view to group it together for VoiceOver,
[14:05] and automatically combine the labels of the child views.
[14:10] “SFO to HND arriving in 15 minutes”
[14:16] All right, now I'll put it all together with an example.
[14:20] I’m updating my view to rate landmarks from a slider to an HStack
[14:25] with five stars that you can tap to enter your rating.
[14:29] By default, VoiceOver focuses on each star separately.
[14:34] Even if I set a label for each star to indicate whether it's filled or empty,
[14:40] it's difficult to understand what's going on and what the current rating is.
[14:45] “Filled star, image.”
[14:48] “Filled star, image.”
[14:50] “Filled star, image.”
[14:52] “Filled star, image.”
[14:54] “Empty star, image.”
[14:56] “Empty star, image.”
[14:58] For a more cohesive experience with VoiceOver,
[15:01] I want VoiceOver to focus on this entire control as one element with an easy way
[15:06] to adjust the rating. If I combine this into one accessibilityElement,
[15:12] set the label and value and add an adjustable action to increment
[15:17] and decrement the rating,
[15:19] now it is much easier to navigate and understand with VoiceOver.
[15:24] “Rating, four, adjustable. Swipe up or down with one finger to adjust the value.”
[15:31] “Three.”
[15:32] “Two.”
[15:33] “Three.”
[15:34] “Four.”
[15:35] “Five.”
[15:37] With the changes I just made,
[15:39] VoiceOver is essentially just treating this like a standard slider.
[15:43] If there is a system equivalent to your custom control,
[15:46] there is also a powerful SwiftUI modifier that you can use
[15:50] to have your custom controls inherit accessibility behaviors from the system version.
[15:57] In the same example I just showed.
[15:59] If I apply the accessibilityRepresentation modifier with a system slider view,
[16:05] VoiceOver will automatically apply the proper label, value, and adjustable behavior,
[16:11] making the rating component behave in the same way I just showed.
[16:16] One more important consideration is to review any custom gestures in your app.
[16:21] Most places that you're using UI gesture recognizers or SwiftUI gestures,
[16:26] you’ll need to do some accessibility work also.
[16:30] Some apps might use single tap gestures for interactive elements instead of button
[16:35] or link views, but sighted people may still be able
[16:39] to use visual indicators like color
[16:41] or symbols to tell that the element is interactive.
[16:45] For example, you might have text that says “Learn more,” has your app’s accent color,
[16:50] and is accompanied by a chevron symbol,
[16:53] but if it just has a tap recognizer rather than truly being a button.
[16:58] VoiceOver won't announce it as a button.
[17:01] If you do this, make sure that you add the button trait
[17:04] so that people using VoiceOver can also know that it is interactive
[17:09] even without seeing the visual indicators.
[17:13] Remember that gestures are mapped differently with VoiceOver,
[17:17] and people using Voice Control may not be able to touch the screen.
[17:21] So if you have gestures with multiple taps or touches or with swipes or drags,
[17:27] there needs to be an alternative way for people using VoiceOver
[17:31] or Voice Control to perform the same action.
[17:34] I added a quick way for people to add landmarks
[17:37] to their favorites by double tapping the image at the top of the detail page.
[17:43] I can use the accessibilityAction modifier to allow VoiceOver
[17:47] to access this same functionality in the actions rotor.
[17:51] To go even deeper on accessibility custom actions
[17:54] and other SwiftUI accessibility modifiers.
[17:57] Check out ”Catch up on accessibility in SwiftUI” from WWDC24
[18:03] Next, I’ll talk about supporting larger text sizes.
[18:08] Vision is a wide spectrum,
[18:10] and increasing the text size is one of the most commonly used accessibility settings.
[18:15] Some people may have had some degree of vision loss for their entire life,
[18:20] while others may be finding they need to increase the size a bit as they get older.
[18:24] To make sure everyone can view the content in your app at their preferred text size,
[18:29] It's important that your content scales with Dynamic Type and does not truncate
[18:34] or overlap in display and brightness settings.
[18:37] People can increase the text size from the default 100% up to 135%.
[18:45] If you go into display and text size settings under accessibility
[18:49] and turn on larger accessibility sizes,
[18:52] you can increase the text size up to 310%.
[18:57] To add Larger Text support to your Accessibility Nutrition Labels,
[19:01] you should make sure that your app works well up to a minimum of 200%.
[19:08] The best way to make sure that text in your app scales with Dynamic Type is
[19:13] to use standard system font styles like title, headline, body, and caption.
[19:19] These fonts automatically adapt to the device's text size setting.
[19:24] For example, a body font at the default text size on iOS is a 17 point font,
[19:30] while it scales up to 28 points at the first larger accessibility size
[19:35] and all the way up to 53 points at the largest accessibility size.
[19:40] Note that different font styles scale at different rates.
[19:45] Titles are large to begin with
[19:47] and don't need to scale by as large of a multiplier as a caption font,
[19:52] which starts off small. While the exact percentage change
[19:56] at a given text size is not identical for all font styles,
[20:00] the relative size of font styles is maintained across all text sizes.
[20:07] To use these system font styles in SwiftUI,
[20:10] just use the font modifier with one of the predefined styles,
[20:14] and your text will automatically scale as the text size setting is adjusted in UIKit.
[20:20] Set the font with UIFont.preferredFont forTextStyle
[20:25] and set adjustsFontForContentSizeCategory to true
[20:28] to have the text automatically scale.
[20:33] If you use custom fonts,
[20:35] you can also have them match the auto scaling behavior of system font styles.
[20:40] In SwiftUI, just use the font modifier with a custom font and specify the name, size,
[20:48] and what font style you want to scale relative to.
[20:52] In UIKit, create your custom font
[20:56] and then use UIFontMetrics for the text style you want to scale with.
[21:00] To set your label's font,
[21:03] remember that different font styles scale at different rates,
[21:07] so make sure to use a text style that is similar in size to your custom font.
[21:13] When designing an app, it's common to work with designers
[21:16] to produce a detailed specification and then build to match it.
[21:21] Having good support for larger text sizes starts at the design stage.
[21:26] Make sure the entire team understands that text can scale based
[21:31] on preferences, and layouts may need to change based on Dynamic Type.
[21:36] This is a process that happens all the time here at Apple.
[21:40] Designers start by providing an initial spec
[21:42] for roughly how things should be laid out,
[21:45] and then will follow up with more specific metrics for different text sizes
[21:49] and how layouts should change if needed.
[21:52] Take Control Center, for example,
[21:55] a one by two control can show the name of the control,
[21:58] but the layout doesn't allow much room for the text to grow.
[22:03] At larger accessibility sizes,
[22:05] these controls can grow to one by four to give text more room
[22:10] to expand across the width of the screen.
[22:14] If you've encountered challenges from inflexible designs that limit your support
[22:18] for Dynamic Type, I encourage you to make some improvements to your design process.
[22:24] The Human Interface Guidelines for typography have specifications
[22:28] for what size text will be for each style at each setting,
[22:33] which can help figure out a good mapping
[22:35] for how the fonts you use in your app can scale.
[22:39] Once you’re using fonts that can scale,
[22:41] Xcode Previews are a great way to test how different screens in your app respond
[22:47] to Dynamic Type. You can easily add previews for different text sizes
[22:52] to identify where text may be truncating or overlapping.
[22:57] I'll go through an example of how I can use Xcode Previews to identify
[23:01] and fix large text bugs.
[23:04] I'm adding a new screen to the Landmarks app to congratulate people
[23:08] when they earn a new badge.
[23:10] I have a VStack with an image, a title, and a message in the middle of the screen,

## Code

### 6:39 - Add descriptive accessibility labels

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=399)

```swift
// Add descriptive accessibility labels

// SwiftUI
Image(landmark.backgroundImageName)
  .accessibilityLabel("Vibrant cherry blossoms frame a snow-capped mountain rising in the background.")


// UIKit
let imageView = UIImageView(image: UIImage(named: landmark.backgroundImageName))
imageView.isAccessibilityElement = true
imageView.accessibilityLabel = "Vibrant cherry blossoms frame a snow-capped mountain rising in the background."
```

### 7:43 - Add alternate labels for Voice Control

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=463)

```swift
// Add alternate labels for Voice Control

Button {
  addFavorite()
} label: {
  Image(systemName: "heart")
}
.accessibilityLabel("Favorite")
.accessibilityInputLabels(["Favorite", "Heart", "Like", "Love"])
```

### 8:23 - Set accessibility traits to match an element’s role

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=503)

```swift
// Set accessibility traits to match an element’s role

// SwiftUI
Text("Accessibility Nutrition Labels")
  .font(.title)
  .accessibilityAddTraits(.isHeader)


// UIKit
let label = UILabel()
/*...*/
label.accessibilityTraits = .header
```

### 9:29 - Implement custom adjustable behavior

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=569)

```swift
// Implement custom adjustable behavior

// SwiftUI
MySliderView()
  .accessibilityAdjustableAction { direction in
    switch direction {
    case .increment:
      // Increase value
    case .decrement:
      // Decrease value
    }
  }


// UIKit
class MySliderView: UIView {
  override var accessibilityTraits: UIAccessibilityTraits { get { .adjustable } set {} }
  override func accessibilityIncrement() { /* Increase value */ }
  override func accessibilityDecrement() { /* Decrease value */ }
}
```

### 9:54 - Set an accessibility value

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=594)

```swift
// Set an accessibility value

// SwiftUI
MyView()
  .accessibilityValue("Value")


// UIKit
myView.accessibilityValue = "Value"
```

### 12:26 - Hide decorative images from VoiceOver

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=746)

```swift
// Hide decorative images from VoiceOver

// SwiftUI
Image(decorative: landmark.thumbnailImageName)
/* or */
Image(landmark.thumbnailImageName)
  .accessibilityHidden(true)


// UIKit
imageView.isAccessibilityElement = false
```

### 12:59 - Combine elements to improve VoiceOver navigation

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=779)

```swift
// Combine elements to improve VoiceOver navigation

HStack {
  HStack {
    Text("SFO")
    Image(systemName: "airplane.departure")
      .accessibilityLabel("to")
    Text("HND")
  }
  .font(.title3.bold())
  Spacer()
  VStack {
    Text("Arriving in")
    Text("15").font(.title.bold())
    Text("minutes")
  }
}
.accessibilityElement(children: .combine)
```

### 15:03 - Make a custom component accessible

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=903)

```swift
// Make a custom component accessible

HStack {
  ForEach(1...5, id: \.self) { index in
    Image(systemName: index <= Int(badgeProgress.rating) ? "star.fill" : "star") 
  }
}
.accessibilityElement()
.accessibilityLabel("Rating")
.accessibilityValue("\(Int(badgeProgress.rating))")
.accessibilityAdjustableAction { direction in
  switch direction {
  case .increment:
    badgeProgress.rating = min(5, badgeProgress.rating + 1)
  case .decrement:
    badgeProgress.rating = max(0, badgeProgress.rating - 1)
  }
}
```

### 15:37 - Make a custom component accessible

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=937)

```swift
// Make a custom component accessible

HStack {
  ForEach(1...5, id: \.self) { index in
    Image(systemName: index <= Int(badgeProgress.rating) ? "star.fill" : "star")
  }
}
.accessibilityRepresentation {
  Slider(value: $badgeProgress.rating, in: 0...5, step: 1.0) {
    Text("Rating")
  }
}
```

### 16:30 - Add accessibility traits for tap gestures

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=990)

```swift
// Add accessibility traits for tap gestures

HStack {
  Text("Learn more")
  Image(systemName: "chevron.forward")
}
.foregroundColor(.blue)
.onTapGesture {
  /*...*/
}
.accessibilityAddTraits(.isButton)
```

### 17:13 - Add accessibility actions for custom gestures

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=1033)

```swift
// Add accessibility actions for custom gestures

Image(landmark.backgroundImageName)
  .accessibilityLabel(landmark.imageDescription ?? landmark.name)
  .onTapGesture(count: 2) {
    modelData.addFavorite(landmark)
  }
  .accessibilityAction(named: "Favorite") {
    modelData.addFavorite(landmark)
  }
```

### 20:07 - Adopt system text styles for automatic scaling

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=1207)

```swift
// Adopt system text styles for automatic scaling

// SwiftUI
Text("Hello World")
  .font(.body)


// UIKit
label.font = UIFont.preferredFont(forTextStyle: .body)
label.adjustsFontForContentSizeCategory = true
```

### 20:33 - Make custom fonts scale proportionally with system font styles

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=1233)

```swift
// Make custom fonts scale proportionally with system font styles

// SwiftUI
Text("Hello World")
  .font(.custom("MyFont", size: 17, relativeTo: .body))


// UIKit
guard let customFont = UIFont(name: "MyFont", size: 17) else { return }
label.font = UIFontMetrics(forTextStyle: .body).scaledFont(for: customFont)
label.adjustsFontForContentSizeCategory = true
```

### 22:57 - Embed content in ScrollView to avoid truncation

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=1377)

```swift
// Embed content in ScrollView to avoid truncation

ScrollView {
  VStack(spacing: 24) {
    EarnedBadgeView(badge: badge)
    Text("Congratulations!")
    Text("...")
  }
}
.scrollBounceBehavior(.basedOnSize)
.safeAreaBar(edge: .bottom) {
    VStack {
        Button("Share badge") { }
        Button("Close") { }
    }
}
```

### 25:17 - Set number of lines to 0 to avoid truncation

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=1517)

```swift
// Set number of lines to 0 to avoid truncation

// SwiftUI

Text("Some longer text that takes up multiple lines.")
  .lineLimit(nil)


// UIKit

label.numberOfLines = 0
```

### 26:53 - Check the differentiate without color setting

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=1613)

```swift
// Check the differentiate without color setting

// SwiftUI

@Environment(\.accessibilityDifferentiateWithoutColor) var differentiateWithoutColor


// UIKit

let differentiateWithoutColor = UIAccessibility.shouldDifferentiateWithoutColor
NotificationCenter.default.addObserver(self, selector: #selector(diffWithoutColorDidChange), name: UIAccessibility.differentiateWithoutColorDidChangeNotification, object: nil)
```

### 27:42 - Differentiate without color alone in Swift Charts

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=1662)

```swift
// Differentiate without color alone in Swift Charts

Chart(visitorData) { data in
  LineMark(
    x: .value("Month", data.month),
    y: .value("Visitors", data.numVisitors)
  )
  .foregroundStyle(by: .value("Landmark", data.landmark))

  PointMark(
    x: .value("Month", data.month),
    y: .value("Visitors", data.numVisitors)
  )
  .foregroundStyle(by: .value("Landmark", data.landmark))
  .symbol(by: .value("Landmark", data.landmark))
}
```

### 30:36 - Check the preference for Reduce Transparency

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=1836)

```swift
// Check the preference for Reduce Transparency

// SwiftUI

@Environment(\.accessibilityReduceTransparency) var reduceTransparencyEnabled


// UIKit

let reduceTransparencyEnabled = UIAccessibility.isReduceTransparencyEnabled
NotificationCenter.default.addObserver(self, selector: #selector(reduceTransparencyDidChange), name: UIAccessibility.reduceTransparencyStatusDidChangeNotification, object: nil)
```

### 31:22 - Check the preference for Increase Contrast

[Jump to snippet](https://developer.apple.com/videos/play/tech-talks/111433/?time=1882)

```swift
// Check the preference for Increase Contrast

// SwiftUI

@Environment(\.colorSchemeContrast) var colorSchemeContrast


// UIKit

let increaseContrastEnabled = view.traitCollection.accessibilityContrast == .high
registerForTraitChanges([UITraitAccessibilityContrast.self], action: #selector(accessibilityContrastDidChange))
```
