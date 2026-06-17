---
source_url: "https://developer.apple.com/videos/play/wwdc2026/272/"
video_id: "wwdc2026-272"
title: "Use SwiftUI with AppKit and UIKit"
year: 2026
fetched_at: "2026-06-17T14:34:26+00:00"
---

# Use SwiftUI with AppKit and UIKit

## Title

Use SwiftUI with AppKit and UIKit

## Description

Discover how to incrementally adopt SwiftUI in your existing AppKit or UIKit app. We'll show you how to use the Observation framework to automatically update your views, integrate SwiftUI components into an existing view hierarchy, and bring gesture recognizers into SwiftUI. We'll also explore how to add complete SwiftUI scenes to your app without changing your overall architecture.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/272/5/e1e4aa9a-cbe2-4f83-9cea-3dcaae19afd6/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 153 | [Open](https://developer.apple.com/videos/play/wwdc2026/272/?time=0) |
| 2:33 | Observation in AppKit | 153 | 341 | [Open](https://developer.apple.com/videos/play/wwdc2026/272/?time=153) |
| 5:41 | Hosting SwiftUI in AppKit | 341 | 468 | [Open](https://developer.apple.com/videos/play/wwdc2026/272/?time=341) |
| 7:48 | AppKit gestures in SwiftUI | 468 | 556 | [Open](https://developer.apple.com/videos/play/wwdc2026/272/?time=468) |
| 9:16 | SwiftUI in the main menu | 556 | 690 | [Open](https://developer.apple.com/videos/play/wwdc2026/272/?time=556) |
| 11:30 | SwiftUI scenes in AppKit | 690 | 784 | [Open](https://developer.apple.com/videos/play/wwdc2026/272/?time=690) |
| 13:04 | Next steps | 784 | 843 | [Open](https://developer.apple.com/videos/play/wwdc2026/272/?time=784) |

## Resources

- [Updating views automatically with observation tracking](https://developer.apple.com/documentation/UIKit/updating-views-automatically-with-observation-tracking)
- [Updating views automatically with observation tracking](https://developer.apple.com/documentation/AppKit/updating-views-automatically-with-observation-tracking)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/272/5/e1e4aa9a-cbe2-4f83-9cea-3dcaae19afd6/downloads/wwdc2026-272_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/272/5/e1e4aa9a-cbe2-4f83-9cea-3dcaae19afd6/downloads/wwdc2026-272_sd.mp4?dl=1)

## Related Video Links

- **WWDC26**: [Compose advanced graphics effects with SwiftUI](https://developer.apple.com/videos/play/wwdc2026/322)
- **WWDC25**: [What’s new in UIKit](https://developer.apple.com/videos/play/wwdc2025/243)
- **WWDC22**: [Bring multiple windows to your SwiftUI app](https://developer.apple.com/videos/play/wwdc2022/10061)
- **WWDC22**: [Use SwiftUI with AppKit](https://developer.apple.com/videos/play/wwdc2022/10075)
- **WWDC22**: [Use SwiftUI with UIKit](https://developer.apple.com/videos/play/wwdc2022/10072)
- **WWDC21**: [Add rich graphics to your SwiftUI app](https://developer.apple.com/videos/play/wwdc2021/10021)

## Summary

### 0:00 - Introduction

How SwiftUI is designed to work alongside existing AppKit and UIKit apps — already used in Logic Pro plugins, Xcode's Coding Assistant, and even AppKit controls like NSSlider, NSSwitch, and NSSegmentedControl. Previews the agenda using a sample lighting-control app: Observation in AppKit, hosting SwiftUI in AppKit, AppKit gestures in SwiftUI, SwiftUI in the main menu, and SwiftUI scenes in AppKit.

### 2:33 - Observation in AppKit

Replace manual needsDisplay invalidation with automatic updates by adopting @Observable on your model. AppKit (and UIKit) automatically track property reads in draw, updateConstraints, layout, updateLayer, and their NSViewController equivalents — so dependent views redraw when the model changes. Back-deployable to macOS 15 / iOS 18 via NSObservationTrackingEnabled / UIObservationTrackingEnabled, and on by default with the 2026 releases.

### 5:41 - Hosting SwiftUI in AppKit

When a new feature would require very different drawing or interaction code, it's a good moment to move to SwiftUI. Reimplement the color picker as a SwiftUI Canvas — an immediate-mode drawing API similar to drawRect, with withCGContext for reusing existing CoreGraphics code — then embed the SwiftUI view in the existing AppKit hierarchy with NSHostingView.

### 7:48 - AppKit gestures in SwiftUI

Reuse an existing NSGestureRecognizer subclass directly in a SwiftUI view via the new NSGestureRecognizerRepresentable protocol. Implement makeNSGestureRecognizer and handleNSGestureRecognizerAction, then attach it with the standard .gesture modifier — shown adding a Force Click to reset brightness and saturation alongside an existing drag gesture.

### 9:16 - SwiftUI in the main menu

Build a menu in SwiftUI as a regular View — Buttons with actions, keyboard shortcuts, and a palette-style Picker — then add it to the AppKit main menu using NSHostingMenu (an NSMenu subclass) wrapped in an NSMenuItem. Ensures features like the Force Click reset are also available to people on input devices that don't support force gestures.

### 11:30 - SwiftUI scenes in AppKit

Use NSHostingSceneRepresentation to add complete SwiftUI scenes to an app with the AppKit lifecycle. Add a MenuBarExtra for quick light controls, and a Settings scene with a Toggle that inserts or removes the MenuBarExtra dynamically — all from your existing NSApplicationDelegate.

### 13:04 - Next steps

Start using @Observable to keep models and NSViews in sync, consider SwiftUI for new views, reuse existing gestures via the representable protocol, and use SwiftUI for new scenes. There's no expectation that an app needs to be entirely SwiftUI to take advantage of it.

## Transcript

[00:07] Hello, I'm David Nadoba, an engineer on the UI Frameworks team.
[00:12] Today, I'm excited to talk to you about using SwiftUI
[00:15] with your existing AppKit or UIKit app.
[00:18] SwiftUI was designed from the beginning to work great alongside AppKit and UIKit.
[00:23] Just like Swift was designed to work together with Objective-C.
[00:28] This is ideal for incremental adoption without the need to rewrite everything
[00:31] or start from scratch.
[00:33] Apple has used this strategy throughout the years.
[00:36] Logic Pro is using SwiftUI for plugins like the Quantec Room Simulator,
[00:42] or the Beat Breaker plugin for both macOS and iPadOS.
[00:46] The Coding Assistant in Xcode was from start using SwiftUI
[00:50] and in Xcode 27 is expanding from the sidebar to the editor.
[00:55] Even without explicit adoption, most apps use SwiftUI implicitly nowadays.
[01:00] The UI Frameworks team used the new design as an opportunity
[01:03] to implement Controls in SwiftUI.
[01:06] Now, even if you use AppKit types
[01:08] like NSSlider,
[01:11] NSSwitch,
[01:12] and NSSegmentedControl,
[01:14] SwiftUI is used under the hood to render these views and more.
[01:18] Liquid Glass used in those controls and in other parts of the OS
[01:22] is also using SwiftUI to share large parts of the implementation
[01:25] across frameworks and platforms.
[01:28] In this video I will share how you can start adopting SwiftUI in more places too.
[01:34] I will focus on macOS,
[01:35] but the concepts apply to all other Apple platforms as well.
[01:39] First, I will show how you can use @Observable
[01:42] to automatically update your NSView, even before using any SwiftUI.
[01:47] Next, I will talk about when it is a good time to consider using SwiftUI
[01:51] and integrate it in an NSView hierarchy.
[01:55] I will also show you how you can add an NSGestureRecognizer
[01:58] directly to your SwiftUI View.
[02:01] Then, I will create menu items in SwiftUI
[02:04] and add them to the existing main menu.
[02:07] Finally, I will cover how you can use SwiftUI Scenes
[02:10] from your existing NSApplicationDelegate.
[02:13] Over the course of this presentation
[02:15] I will use a reduced version of an existing AppKit app that I made.
[02:19] This app can control lights, like this addressable ring lamp on my desk.
[02:24] It has controls to change the color,
[02:29] and run animations.
[02:34] I'll walk you through how the sliders work
[02:36] and then demonstrate how the @Observable macro can help.
[02:39] The app uses a color picker that is similar to the system color panel
[02:43] or color well, but is displayed inline to keep the controls always within reach.
[02:49] The color is controlled through 3 sliders with a custom track gradient and knob.
[02:54] As I move the knob of one slider,
[02:56] it redraws itself with the newly selected color.
[02:59] At the same time, all other sliders also update accordingly.
[03:05] A slider automatically redraws itself when its own value changes.
[03:10] In my case, the changed value
[03:12] also influences the appearance of the other sliders,
[03:15] but AppKit doesn't automatically redraw them.
[03:19] I currently need to manually tell AppKit
[03:21] to redraw the saturation and brightness slider
[03:24] whenever the hue value changes.
[03:27] This is done by setting needsDisplay to true.
[03:30] This also needs to be implemented similarly for value changes
[03:34] of all the remaining sliders and other external changes.
[03:38] AppKit also supports automatic Observation of properties from @Observable types.
[03:43] Leverage this by adding the @Observable macro to a Swift class.
[03:48] All mutable variables then participate in the observation system.
[03:54] The sliders are implemented as subclasses of NSSliderCell
[03:58] and customize the appearance
[03:59] by overriding certain draw methods like drawKnob.
[04:03] I only need to access the properties of my new ColorModel
[04:06] inside the drawKnob method.
[04:09] AppKit tracks each access and redraws whenever any accessed properties change.
[04:15] No need for manually setting needsDisplay to true anymore.
[04:19] This works for any draw method that is called as part of NSView draw
[04:23] like the drawKnob or this drawBar method from NSSliderCell.
[04:28] NSView.draw(_:) is only one method that supports observation.
[04:32] updateConstraints(), layout(), updateLayer(),
[04:36] and NSViewController equivalents support Observation too.
[04:41] UIKit has even more methods that extend beyond UIView
[04:44] and UIViewController to UIButton, UICollectionViewCell and more.
[04:50] You can back-deploy the integration to macOS 15
[04:53] by adding NSObservationTrackingEnabled to your Info.plist.
[04:58] And to iOS 18 by adding UIObservationTrackingEnabled.
[05:02] It is enabled by default with the 2026 releases and later.
[05:07] For a closer look at Observation Tracking in UIKit
[05:10] watch "What's new in UIKit" from WWDC25.
[05:15] Okay, here it is in action.
[05:18] I will increase the brightness.
[05:24] And change the hue to red.
[05:32] Great, all sliders update
[05:34] and the new color is sent to the light over the network.
[05:42] Adopting @Observable is a great start
[05:44] to get automatic updates in your NSView and NSViewController.
[05:48] It also makes it easier to move to SwiftUI when you want to implement something new.
[05:52] Speaking of something new,
[05:54] I have an idea for a different Color Picker design.
[05:57] Hue starts with red, progresses through all the colors,
[06:01] and returns back to red.
[06:03] I would like to represent this as a circular slider.
[06:07] I can represent Saturation and Brightness
[06:10] as two Semicircles inside the outer hue ring.
[06:15] Right in the middle
[06:16] I want to draw a preview of the resulting color as a circle.
[06:20] The whole drawing code and interaction will completely change,
[06:23] so this is a great time to move to SwiftUI.
[06:27] I can reuse the same @Observable ColorModel
[06:29] from the previous NSSlider based Color Picker.
[06:33] In the view's body I use the Canvas view,
[06:35] which gives me access to an immediate mode drawing API.
[06:39] Canvas is very similar to drawRect in AppKit or UIKit.
[06:43] Each redraw calls your closure with a fresh GraphicsContext,
[06:47] and you issue draw commands like strokes, fills, transforms and filters,
[06:52] directly against it.
[06:54] You can also reuse your existing CoreGraphics drawing code in SwiftUI
[06:59] by calling the withCGContext API.
[07:02] For an introduction to Canvas,
[07:04] watch "Add rich graphics to your SwiftUI app" from WWDC21.
[07:10] If you want to know how you can combine SwiftUI with your own Metal Shaders
[07:14] watch "Compose advanced graphics effects with SwiftUI" from WWDC26.
[07:21] I still have a lot of places
[07:23] where the color picker is embedded in an NSView hierarchy.
[07:26] I can wrap my SwiftUI view in an NSHostingView,
[07:30] which is a subclass of NSView.
[07:33] Because I have already moved my model to @Observable,
[07:36] this is really all I need to do.
[07:38] For an in-depth tour of NSHostingView and related types,
[07:41] watch "Use SwiftUI with AppKit" and "Use SwiftUI with UIKit" from WWDC 2022.
[07:49] Before I show you this new Color Picker in action,
[07:51] I want to add one more feature.
[07:54] I want to quickly reset the Brightness and Saturation to 100%
[07:58] with a single force click, which is a firm press on the trackpad.
[08:02] I already have an NSGestureRecognizer for this
[08:05] that I use in other parts of the app.
[08:08] I can bring this to a new SwiftUI View using NSGestureRecognizerRepresentable.
[08:14] I start by creating a new struct that conforms to
[08:17] the NSGestureRecognizerRepresentable protocol.
[08:20] In makeNSGestureRecognizer
[08:22] I initialize and return my NSGestureRecognizer subclass.
[08:27] ForceClickGestureRecognizer is the type that I use in other parts of my app.
[08:32] It recognizes when the pressure stage 2 is reached,
[08:35] which indicates that enough pressure has been applied to trigger a force click.
[08:41] handleNSGestureRecognizerAction is called when the gesture is recognized.
[08:46] This is the right place to reset the saturation and brightness to 100%.
[08:51] Back in the HSBColorPicker SwiftUI view,
[08:54] I can now add this gesture with the .gesture modifier,
[08:57] just like a SwiftUI Gesture.
[09:00] The ForceClickReset gesture works together with the existing drag gesture
[09:04] without any other changes.
[09:07] SwiftUI also comes with more representable protocols
[09:10] like NSViewRepresentable
[09:12] that allows you to embed NSViews into your SwiftUI views.
[09:16] A Force Click is not possible with all input devices,
[09:19] like the Magic Mouse or the trackpad of the MacBook Neo.
[09:23] To make sure everyone can take advantage of this shortcut,
[09:26] I need to add a different way to access this feature.
[09:29] In this case I will add a menu item with a keyboard shortcut.
[09:34] My app is using AppKit's NSMenu for the main menu.
[09:38] I will explain how to add the new menu item using SwiftUI.
[09:42] I start by creating a new struct that conforms to the View protocol.
[09:46] It has access to the shared ColorModel.
[09:49] In the view's body I create a Button with a label
[09:53] and an action closure which resets the brightness and saturation to 100%.
[09:58] Wrapping the modification in withAnimation makes SwiftUI animate the change.
[10:05] To give quick access, I am adding a keyboardShortcut.
[10:09] I have also added a Picker with the paletteStyle,
[10:11] to precisely select common colors.
[10:15] I now need to add this SwiftUI View to the main menu.
[10:20] I initialize an NSHostingMenu with the ColorMenu view for that.
[10:25] NSHostingMenu is a subclass of NSMenu and therefore has properties
[10:29] like the title to configure the menu.
[10:32] All that is left to do is to create an NSMenuItem,
[10:35] set that colorMenu as its submenu, and add that item to the mainMenu.
[10:40] Now it is time to try it out.
[10:42] I will turn it on.
[10:47] And circle through all the hues to green.
[10:57] I will press the Keyboard shortcut to decrease the brightness a couple times.
[11:04] And then use the menu item to turn it off completely.
[11:13] When I force click, my NSGestureRecognizer resets the brightness.
[11:21] I incrementally added this custom SwiftUI control to my app.
[11:25] The rest of my AppKit app continues to work, just like it did before.
[11:30] As a final step, here is how you can bring complete SwiftUI Scenes to your app
[11:34] using your existing app delegate.
[11:37] I always wanted to give people quick access
[11:39] to change the color or brightness of their lights.
[11:42] For this, I can add a menu bar extra item.
[11:45] SwiftUI's MenuBarExtra scene makes this possible with just a few lines.
[11:50] NSHostingSceneRepresentation wraps a SwiftUI scene
[11:53] and allows it to be added dynamically from an existing AppKit app.
[11:56] A good place to add a scene is applicationWillFinishLaunching
[12:00] in your NSApplicationDelegate.
[12:03] Call addSceneRepresentation with your scenes,
[12:06] and SwiftUI will do the rest.
[12:10] If you have a MenuBarExtra scene,
[12:11] it is also a good idea to make it possible for people to remove and insert it again.
[12:17] A Settings scene is the perfect place to add a Toggle that controls
[12:21] whether the MenuBarExtra scene is inserted.
[12:24] NSHostingSceneRepresentation has an environment property
[12:28] that exposes the openSettings() action.
[12:31] It can be used from an @IBAction to open the settings window programmatically.
[12:37] I'm opening the settings from the apps main menu.
[12:43] And enable the menu bar extra item.
[12:47] Let me quickly open the color picker.
[12:51] And turn the light on one last time.
[12:57] To learn more about SwiftUI scenes,
[12:59] watch "Bring multiple windows to your SwiftUI app" from WWDC22.
[13:04] I have shown how you can mix SwiftUI and AppKit in different ways.
[13:08] The right way to combine them depends on your app
[13:11] and the problem you are solving.
[13:14] All APIs I have talked about today
[13:16] are available already on the 2026 releases or earlier.
[13:21] A great first step is to try out @Observable
[13:24] to keep your model and NSViews automatically in sync
[13:27] and make the transition to SwiftUI seamless.
[13:30] Consider SwiftUI when you implement a new component
[13:32] or rewrite an existing one.
[13:36] Add your existing gesture recognizer subclasses to SwiftUI views.
[13:40] Start with SwiftUI for new scenes even in your existing apps.
[13:44] And remember, there are no expectations
[13:47] that an app needs to be entirely SwiftUI in order to take advantage of it.
[13:52] Thank you for watching and thank you for building great apps!

## Code

### 3:39 - Observation in AppKit

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/272/?time=219)

```swift
// Observation in AppKit

import Observation

@Observable @MainActor
final class ColorModel {
    var hue: Double = 0.6
    var saturation: Double = 1.0
    var brightness: Double = 1.0
}
```

### 6:28 - Circular color picker

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/272/?time=388)

```swift
// Circular color picker

import SwiftUI
import Observation

@Observable @MainActor
final class ColorModel {
    var hue: Double = 0.6
    var saturation: Double = 1.0
    var brightness: Double = 1.0
}

// MARK: - Picker View

@Animatable
struct HSBColorPicker: View {
    var hue: Double
    var saturation: Double
    var brightness: Double
    @AnimatableIgnored var model: ColorModel

    init(model: ColorModel) {
        self.model = model
        self.hue = model.hue
        self.saturation = model.saturation
        self.brightness = model.brightness
    }

    var body: some View {
        Canvas { context, size in
            let metrics = PickerMetrics(size: size)
            drawPicker(in: &context, metrics: metrics, hue: hue, saturation: saturation, brightness: brightness)
        }
        .contentShape(Circle())
        .modifier(ColorPickerDragGesture(model: model))
        .aspectRatio(1, contentMode: .fit)
    }
}

// MARK: - Drag Gesture

private struct ColorPickerDragGesture: ViewModifier {
    var model: ColorModel

    private enum Ring { case hue, saturation, brightness }
    @State private var draggedRing: Ring?

    func body(content: Content) -> some View {
        GeometryReader { proxy in
            content.gesture(
                DragGesture(minimumDistance: 0, coordinateSpace: .local)
                    .onChanged { onDrag(to: $0.location, size: proxy.size) }
                    .onEnded { _ in draggedRing = nil }
            )
        }
    }

    private func onDrag(to location: CGPoint, size: CGSize) {
        let metrics = PickerMetrics(size: size)
        let point = CGPoint(x: location.x - metrics.mid.x, y: location.y - metrics.mid.y)
        if draggedRing == nil {
            let distance = hypot(point.x, point.y)
            if distance >= metrics.radius - metrics.ringWidth - metrics.gap / 2 {
                draggedRing = .hue
            } else if distance >= metrics.radius - metrics.ringWidth * 2 - metrics.gap {
                draggedRing = point.x > 0 ? .brightness : .saturation
            }
        }
        switch draggedRing {
        case .hue: model.hue = (angle0To2Pi(point) / (2 * .pi) + 0.25).truncatingRemainder(dividingBy: 1)
        case .saturation: model.saturation = leftSemicircleValue(point)
        case .brightness: model.brightness = 1 - rightSemicircleValue(point)
        case nil: break
        }
    }
}

// MARK: - Metrics

struct PickerMetrics {
    let mid: CGPoint
    let radius: CGFloat
    let ringWidth: CGFloat
    let gap: CGFloat = 8

    init(size: CGSize) {
        let border: CGFloat = 1 // reserve room so the outer ring's stroke isn't clipped
        mid = CGPoint(x: size.width / 2, y: size.height / 2)
        radius = (min(size.width, size.height) - 2 * border) / 2
        ringWidth = radius / 3
    }

    var diameter: CGFloat { radius * 2 }
    var innerRadius: CGFloat { (diameter - 2 * ringWidth - gap) / 2 }
    var centerRadius: CGFloat { radius - 2 * ringWidth - gap }
}

// MARK: - Geometry Helpers

func angle0To2Pi(_ point: CGPoint) -> CGFloat {
    let a = atan2(point.y, point.x)
    return a >= 0 ? a : a + 2 * .pi
}

func rightSemicircleValue(_ point: CGPoint) -> CGFloat {
    let angle = atan2(point.y, point.x)
    return point.x >= 0 ? (angle + .pi / 2) / .pi : (point.y >= 0 ? 1 : 0)
}

func leftSemicircleValue(_ point: CGPoint) -> CGFloat {
    guard point.x <= 0 else { return point.y >= 0 ? 1 : 0 }
    return (atan2(point.y, -point.x) + .pi / 2) / .pi
}

private extension Path {
    /// A circle whose stroke of `lineWidth` lands inside `radius`.
    init(ring radius: CGFloat, center: CGPoint, lineWidth: CGFloat) {
        let inset = radius - lineWidth / 2
        self.init(ellipseIn: CGRect(x: center.x - inset, y: center.y - inset, width: inset * 2, height: inset * 2))
    }
}

// MARK: - Drawing

private func drawPicker(in context: inout GraphicsContext, metrics: PickerMetrics, hue: Double, saturation: Double, brightness: Double) {
    drawHueRing(in: &context, metrics: metrics, hue: hue, saturation: saturation, brightness: brightness)
    drawValueRings(in: &context, metrics: metrics, hue: hue, saturation: saturation, brightness: brightness)
    drawCenter(in: &context, metrics: metrics, hue: hue, saturation: saturation, brightness: brightness)
}

private func drawHueRing(in context: inout GraphicsContext, metrics: PickerMetrics, hue: Double, saturation: Double, brightness: Double) {
    let ring = Path(ring: metrics.radius, center: metrics.mid, lineWidth: metrics.ringWidth)
    // A custom metal shader would be work great here as well
    let colors = stride(from: 0.0, through: 1, by: 1.0 / 64).map { Color(hue: $0, saturation: saturation, brightness: brightness) }
    context.stroke(ring, with: .conicGradient(Gradient(colors: colors), center: metrics.mid, angle: .degrees(-90)), lineWidth: metrics.ringWidth)
    context.stroke(ring.strokedPath(StrokeStyle(lineWidth: metrics.ringWidth)), with: .color(.black), lineWidth: 1)
    // Tick marks are left as a fun exercise for the reader.
    drawKnob(in: &context, metrics: metrics, radius: metrics.radius, rotation: 2 * .pi * hue + .pi)
}

private func drawValueRings(in context: inout GraphicsContext, metrics: PickerMetrics, hue: Double, saturation: Double, brightness: Double) {
    drawSemicircle(in: &context, metrics: metrics, start: .degrees(90), conicAngle: .degrees(0), stops: (0...1).map {
        Gradient.Stop(color: Color(hue: hue, saturation: 1 - Double($0), brightness: brightness), location: 0.25 + Double($0) * 0.5)
    })
    drawSemicircle(in: &context, metrics: metrics, start: .degrees(270), conicAngle: .degrees(180), stops: (0...1).map {
        Gradient.Stop(color: Color(hue: hue, saturation: saturation, brightness: 1 - Double($0)), location: 0.25 + Double($0) * 0.5)
    })
    drawKnob(in: &context, metrics: metrics, radius: metrics.innerRadius, rotation: .pi * (1 - saturation))
    drawKnob(in: &context, metrics: metrics, radius: metrics.innerRadius, rotation: .pi * (1 - brightness) + .pi)
}

private func drawSemicircle(in context: inout GraphicsContext, metrics: PickerMetrics, start: Angle, conicAngle: Angle, stops: [Gradient.Stop]) {
    var path = Path()
    path.addArc(center: metrics.mid, radius: metrics.innerRadius - metrics.ringWidth / 2, startAngle: start, endAngle: start + .degrees(180), clockwise: false)
    let band = path.strokedPath(StrokeStyle(lineWidth: metrics.ringWidth))
    context.fill(band, with: .conicGradient(Gradient(stops: stops), center: metrics.mid, angle: conicAngle))
    context.stroke(band, with: .color(.black), lineWidth: 1)
    // Tick marks are left as a fun exercise for the reader.
}

private func drawCenter(in context: inout GraphicsContext, metrics: PickerMetrics, hue: Double, saturation: Double, brightness: Double) {
    let r = metrics.centerRadius
    let disc = Path(ellipseIn: CGRect(x: metrics.mid.x - r, y: metrics.mid.y - r, width: r * 2, height: r * 2))
    context.fill(disc, with: .color(Color(hue: hue, saturation: saturation, brightness: brightness)))
    context.stroke(disc, with: .color(.black))
}

private func drawKnob(in context: inout GraphicsContext, metrics: PickerMetrics, radius: CGFloat, rotation: CGFloat) {
    let lineWidth: CGFloat = 5
    let inset: CGFloat = 3 + lineWidth / 2
    var path = Path()
    path.move(to: CGPoint(x: 0, y: radius - metrics.ringWidth + inset))
    path.addLine(to: CGPoint(x: 0, y: radius - inset))
    path = path.applying(CGAffineTransform(rotationAngle: rotation))
    path = path.applying(CGAffineTransform(translationX: metrics.mid.x, y: metrics.mid.y))
    context.stroke(path, with: .color(.black.opacity(0.8)), style: StrokeStyle(lineWidth: lineWidth + 1, lineCap: .round))
    context.stroke(path, with: .color(.white), style: StrokeStyle(lineWidth: lineWidth, lineCap: .round))
}

#Preview {
    @Previewable @State var model = ColorModel()
    HSBColorPicker(model: model)
        .frame(width: 320, height: 320)
        .padding()
}
```

### 7:21 - Hosting SwiftUI in AppKit

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/272/?time=441)

```swift
// Hosting SwiftUI in AppKit

NSHostingView(
    rootView: HSBColorPicker(model: model)
)
```

### 8:14 - Mix NSGestureRecognizer with SwiftUI

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/272/?time=494)

```swift
// Mix NSGestureRecognizer with SwiftUI

import SwiftUI
import AppKit

@Observable @MainActor
final class ColorModel {
    var hue: Double = 0.6
    var saturation: Double = 1.0
    var brightness: Double = 1.0
}

struct ForceClickReset: NSGestureRecognizerRepresentable {
    var model: ColorModel

    func makeNSGestureRecognizer(context: Context) -> ForceClickGestureRecognizer {
        ForceClickGestureRecognizer()
    }

    func handleNSGestureRecognizerAction(_ recognizer: ForceClickGestureRecognizer, context: Context) {
        withAnimation {
            model.saturation = 1
            model.brightness = 1
        }
    }
}

final class ForceClickGestureRecognizer: NSGestureRecognizer {
    private var didActivate = false

    override func pressureChange(with event: NSEvent) {
        if event.stage >= 2 && !didActivate {
            didActivate = true
            state = .ended
        }
    }

    override func mouseDown(with event: NSEvent) {
        didActivate = false
        state = .possible
    }

    override func mouseUp(with event: NSEvent) {
        didActivate = false
        state = .possible
    }
}
```

### 9:42 - Adding ColorMenu to the Main Menu

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/272/?time=582)

```swift
// Adding ColorMenu to the Main Menu

import AppKit
import SwiftUI
import Observation

@Observable @MainActor
final class ColorModel {
    var hue: Double = 0.6
    var saturation: Double = 1.0
    var brightness: Double = 1.0
}

// Menu definition in SwiftUI.
struct ColorMenu: View {
    var model: ColorModel

    private static let hues: [(name: String, hue: Double)] = [
        ("Red", 0), ("Yellow", 0.17), ("Green", 0.33), ("Cyan", 0.5), ("Blue", 0.67), ("Purple", 0.83),
    ]

    var body: some View {
        Button("Full Intensity") {
            withAnimation {
                model.saturation = 1
                model.brightness = 1
            }
        }
        .keyboardShortcut(.upArrow, modifiers: [.command, .shift])

        Button("Blackout") {
            withAnimation {
                model.brightness = 0
            }
        }
        .keyboardShortcut(.downArrow, modifiers: [.command, .shift])

        Divider()

        Button("Brighten") {
            withAnimation {
                model.brightness = min(1, model.brightness + 0.1)
            }
        }
        .keyboardShortcut(.upArrow, modifiers: .command)

        Button("Dim") {
            withAnimation {
                model.brightness = max(0, model.brightness - 0.1)
            }
        }
        .keyboardShortcut(.downArrow, modifiers: .command)

        Divider()

        Picker("Color", selection: Bindable(model).hue) {
            ForEach(Self.hues, id: \.hue) { entry in
                Label(entry.name, systemImage: "circle.fill")
                    .tint(Color(hue: entry.hue, saturation: 1, brightness: 1))
                    .tag(entry.hue)
            }
        }
        .pickerStyle(.palette)
    }
}

@MainActor
class AppDelegate: NSObject, NSApplicationDelegate {
    let colorModel = ColorModel()

    func setupMainMenu() {
        let mainMenu = NSMenu()

        let colorMenu = NSHostingMenu(rootView: ColorMenu(model: colorModel))
        colorMenu.title = "Color"

        let colorMenuItem = NSMenuItem()
        colorMenuItem.submenu = colorMenu
        mainMenu.addItem(colorMenuItem)
    }
}

#Preview {
    Menu("Color") {
        ColorMenu(model: ColorModel())

    }.padding()
}
```

### 11:36 - Adding SwiftUI scenes dynamically

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/272/?time=696)

```swift
// Adding SwiftUI scenes dynamically

import AppKit
import SwiftUI
import Observation

@MainActor
class AppDelegate: NSObject, NSApplicationDelegate {
    let model = AppModel()
    var openSettingsAction: (() -> Void)?

    func applicationWillFinishLaunching(_ notification: Notification) {
        let scenes = NSHostingSceneRepresentation {
            LightMenuBarExtra(appModel: model)
            LightSettings(appModel: model)
        }
        NSApplication.shared.addSceneRepresentation(scenes)
        openSettingsAction = {
            scenes.environment.openSettings()
        }
    }

    @IBAction func openSettings(_ sender: Any?) {
        openSettingsAction?()
    }
}

@Observable @MainActor
final class ColorModel {
    var hue: Double = 0.6
    var saturation: Double = 1.0
    var brightness: Double = 1.0

    var color: Color {
        Color(hue: hue, saturation: saturation, brightness: brightness)
    }
}

@Observable @MainActor
final class AppModel {
    var showMenuBarExtra: Bool = true

    var colorModel = ColorModel()

    var startUniverse: Int = 1
    var numberOfPixels: Int = 50

    var maxBrightness: Double = 1.0
    var isConnected: Bool = false
}

struct LightMenuBarExtra: Scene {
    var appModel: AppModel

    var body: some Scene {
        MenuBarExtra("Light Mix", systemImage: "lightbulb.fill", isInserted: Bindable(appModel).showMenuBarExtra) {
            MenuBarContent(appModel: appModel)
        }
        .menuBarExtraStyle(.window)
    }
}


struct MenuBarContent: View {
    @Bindable var appModel: AppModel

    var body: some View {
        // TODO: Use HSBColorPicker
        VStack {
            RoundedRectangle(cornerRadius: 10)
                .fill(appModel.colorModel.color)
                .frame(height: 80)
                .overlay(RoundedRectangle(cornerRadius: 10).stroke(.black.opacity(0.1)))

            LabeledContent("Brightness") {
                Slider(value: $appModel.colorModel.brightness)
                    .frame(width: 140)
            }
        }
        .padding()
        .frame(width: 280)
    }
}

struct LightSettings: Scene {
    var appModel: AppModel

    var body: some Scene {
        Settings {
            SettingsView(appModel: appModel)
        }
    }
}

struct SettingsView: View {
    var appModel: AppModel

    var body: some View {
        TabView {
            Tab("General", systemImage: "gearshape") {
                GeneralTab(appModel: appModel)
            }
            Tab("Output", systemImage: "antenna.radiowaves.left.and.right") {
                OutputTab(appModel: appModel)
            }
            Tab("About", systemImage: "info.circle") {
                AboutTab()
            }
        }
        .formStyle(.grouped)
        .scrollDisabled(true)
        .frame(width: 460)
        .fixedSize(horizontal: false, vertical: true)
    }
}

struct GeneralTab: View {
    @Bindable var appModel: AppModel

    var body: some View {
        Form {
            Section("Appearance") {
                Toggle("Show in Menu Bar", isOn: $appModel.showMenuBarExtra)
            }
            Section("DMX Configuration") {
                LabeledContent("Start Universe") {
                    TextField("", value: $appModel.startUniverse, format: .number)
                        .textFieldStyle(.roundedBorder)
                        .frame(width: 80)
                }
                LabeledContent("Number of Pixels") {
                    TextField("", value: $appModel.numberOfPixels, format: .number)
                        .textFieldStyle(.roundedBorder)
                        .frame(width: 80)
                }
            }
        }
    }
}

struct OutputTab: View {
    @Bindable var appModel: AppModel

    var body: some View {
        Form {
            Section("Output") {
                LabeledContent("Max Brightness") {
                    HStack {
                        Slider(value: $appModel.maxBrightness, in: 0...1)
                        Text("\(Int((appModel.maxBrightness * 100).rounded()))%")
                            .monospacedDigit()
                            .foregroundStyle(.secondary)
                            .frame(width: 40, alignment: .trailing)
                    }
                }
            }
        }
    }
}

struct AboutTab: View {
    var body: some View {
        VStack(spacing: 16) {
            Image(systemName: "lightbulb.fill")
                .font(.system(size: 48))
                .foregroundStyle(.yellow.gradient)

            Text("Light Mix")
                .font(.title2.bold())

            Text("WWDC26 — Bring SwiftUI to your AppKit and UIKit App")
                .multilineTextAlignment(.center)
                .foregroundStyle(.secondary)
        }
    }
}

#Preview("Menu Bar") {
    MenuBarContent(appModel: AppModel())
}

#Preview("Settings") {
    SettingsView(appModel: AppModel())
}
```
