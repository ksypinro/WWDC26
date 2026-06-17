---
source_url: "https://developer.apple.com/videos/play/wwdc2026/322/"
video_id: "wwdc2026-322"
title: "Compose advanced graphics effects with SwiftUI"
year: 2026
fetched_at: "2026-06-17T14:33:42+00:00"
---

# Compose advanced graphics effects with SwiftUI

## Title

Compose advanced graphics effects with SwiftUI

## Description

Discover how to craft rich, custom experiences by creatively composing SwiftUI layout and graphics APIs. We'll show you how to break down complex designs and use a creative pipeline to chain simple building blocks together. Learn how to draw with layer shaders, animate with timelines, and anchor views with alignment guides.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/322/4/db4c622a-2091-45ef-a024-df317a5b55a5/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 100 | [Open](https://developer.apple.com/videos/play/wwdc2026/322/?time=0) |
| 1:40 | Design breakdown | 100 | 251 | [Open](https://developer.apple.com/videos/play/wwdc2026/322/?time=100) |
| 4:11 | Cover art and shader effects | 251 | 667 | [Open](https://developer.apple.com/videos/play/wwdc2026/322/?time=251) |
| 11:07 | Driving animation with time | 667 | 720 | [Open](https://developer.apple.com/videos/play/wwdc2026/322/?time=667) |
| 12:00 | Time-synced transcript view | 720 | 798 | [Open](https://developer.apple.com/videos/play/wwdc2026/322/?time=720) |
| 13:18 | Floating timestamps with alignment guides | 798 | 976 | [Open](https://developer.apple.com/videos/play/wwdc2026/322/?time=798) |
| 16:16 | Creative pipelines | 976 | 1033 | [Open](https://developer.apple.com/videos/play/wwdc2026/322/?time=976) |
| 17:13 | Next steps | 1033 | 1075 | [Open](https://developer.apple.com/videos/play/wwdc2026/322/?time=1033) |

## Resources

- [Alignment](https://developer.apple.com/documentation/SwiftUI/Alignment)
- [Composing advanced graphics effects with SwiftUI](https://developer.apple.com/documentation/SwiftUI/Composing-advanced-graphics-effects-with-SwiftUI)
- [Shader](https://developer.apple.com/documentation/SwiftUI/Shader)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/322/4/db4c622a-2091-45ef-a024-df317a5b55a5/downloads/wwdc2026-322_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/322/4/db4c622a-2091-45ef-a024-df317a5b55a5/downloads/wwdc2026-322_sd.mp4?dl=1)

## Related Video Links

- **WWDC24**: [Create custom visual effects with SwiftUI](https://developer.apple.com/videos/play/wwdc2024/10151)

## Summary

### 0:00 - Introduction

A way of thinking about advanced graphics and layout in SwiftUI as a creative pipeline — a series of stages that take data in, transform it, and pass it along.

### 1:40 - Design breakdown

Take a finished design and decompose it into pipeline stages. Working from a podcast app's existing UI — cover art, playback info, transcript text — see how each piece can be transformed and connected: a shader pipe converts cover art into a visualizer, a time pipe drives motion, and another time pipe syncs transcript scrolling.

### 4:11 - Cover art and shader effects

Soften the cover art with a blur, then layer on shader effects. Learn how shaders run per pixel on the GPU and how SwiftUI exposes them through three modifiers — color, distortion, and layer effects — each with different inputs and trade-offs. Build a layer-effect 'background warp' shader that samples a noise texture for organic, per-pixel offsets.

### 11:07 - Driving animation with time

Shaders are stateless — for animation, time has to come from outside. Use TimelineView to fire every frame with a timestamp, pass it into the shader, and watch the warp pattern flow as time advances.

### 12:00 - Time-synced transcript view

Build the foreground transcript using Text views in a LazyVStack inside a ScrollView. Use the playback timestamp to highlight the current line and fade the rest, then use onChange to scroll the current line to center as playback progresses.

### 13:18 - Floating timestamps with alignment guides

Position a small timestamp on the edge of the current line without resorting to manual offsets. Walk through how SwiftUI's alignment system pins views together at their alignment points, then use alignmentGuide to override an alignment semantically — moving the subview's bottom guide to its top edge so it floats neatly outside its container.

### 16:16 - Creative pipelines

Step back and see the pattern: each stage's output becomes the next stage's input. The same approach extends beyond this podcast app — swap audio for gyroscope data, a twist shader for a ripple, or a scroll view for a freeform canvas — to compose your own advanced effects.

### 17:13 - Next steps

Download the sample project, experiment with the shader, and look for opportunities in your own app where a small visual effect could make a big difference.

## Transcript

[00:07] Hi!
[00:08] I am Haotian, an engineer on the UI Frameworks team.
[00:13] Since its inception,
[00:15] SwiftUI has been steadily growing with its capabilities in graphics and layout,
[00:21] making it the choice for people who want to ship rich and custom experiences
[00:26] on Apple devices.
[00:28] Apple uses SwiftUI to build advanced effects across its own apps, too.
[00:35] Well, the word advanced can sound intimidating.
[00:39] But here's the thing, even with advanced effects,
[00:43] SwiftUI apps share the same basic elements.
[00:47] It is like a pipeline.
[00:50] Data flows through a series of standard pipes.
[00:54] It takes something in, transforms it, and passes it along.
[01:01] SwiftUI's progressive disclosure means each pipe already works on its own.
[01:08] But you can connect them, create branches,
[01:12] or merge the flows. That's when you get creative.
[01:17] The 'advanced' lies in the construction, not the complexity.
[01:22] Here's the roadmap.
[01:24] First, I will take a design and break it apart.
[01:29] Then I will build advanced effects.
[01:32] And finally, I will share how you can incorporate these techniques in your apps,
[01:38] using a creative pipeline.
[01:40] Here is a design I am building.
[01:43] So, I have been building my own podcast app.
[01:48] This is what it currently looks like, a bare-bones transcript view.
[01:53] And I am going to make it fancy,
[01:55] like the live lyrics view in Apple Music.
[01:59] With animated cover art and transcripts that scroll in sync with time.
[02:05] How do I even start?
[02:08] I start with what I already have.
[02:11] My existing user interface already contains all the data I need,
[02:15] including the cover art,
[02:19] the playback info, and the transcript text.
[02:25] The question isn't what data I need,
[02:28] it's how I transform it using the pipeline.
[02:31] Here are a couple of examples.
[02:36] Starting with the cover art,
[02:38] I need a pipe that converts the image into a visualizer,
[02:43] and the shader pipe fits here.
[02:47] The visualizer needs to be in motion to reflect our playback state.
[02:53] For dynamic visuals, I connect the time pipe to the pipeline,
[02:58] that is two pipes merged into one.
[03:03] Well, the time pipe can do more than that.
[03:07] The transcript pipe was transformed to have timestamp overlays,
[03:12] but it does not know about the current time
[03:15] and therefore cannot scroll correctly.
[03:19] I can connect the same time pipe to form a pipeline of time-synced scrolling text.
[03:26] And now I have dynamic visuals for the background,
[03:30] and a scrolling transcript for the foreground.
[03:34] Time to connect those two parallel pipes together.
[03:38] And if you zoom out, you realize that every modifier,
[03:43] every API, is another stage in the pipeline.
[03:46] It just flows.
[03:49] Just like what was shown,
[03:51] my podcast app contains advanced layout and graphics.
[03:56] I have a full-screen cover art,
[03:58] applied with shader effect, and time-driven animation.
[04:03] On the other front, I have a time-synced scrollable transcript view,
[04:07] refined with floating-view attachment!
[04:11] I will go through each of those and explain how to achieve them,
[04:15] starting with the cover art.
[04:19] Here's our raw material.
[04:22] A cover art image.
[04:25] The cover art is beautiful but it's going to sit behind the transcript.
[04:30] I soften it with a .blur modifier so it doesn't compete.
[04:36] Now that my cover art is blurred,
[04:39] next, I will apply some shader magic.
[04:42] You might ask, what is a shader?
[04:45] And how different is it from writing SwiftUI code?
[04:50] Let me explain.
[04:52] This icon here starts as vector,
[04:56] then it was rasterized by GPU to pixels.
[05:01] At this point, I can run a program on GPU called shader
[05:05] to decide which color to fill in those pixels.
[05:10] The shader function runs in parallel.
[05:13] Each pixel executes independently, with no awareness of its neighbors.
[05:19] Knowing that, it will make perfect sense how Metal shader
[05:23] can be called from SwiftUI's shader effect APIs.
[05:27] There are three types of shader effects.
[05:30] Each has different method signature, certain parameters are required,
[05:36] although you can also append additional ones
[05:38] for the information you want to forward from SwiftUI to shaders.
[05:44] colorEffect works by transforming each pixel's color to a new color,
[05:49] where each pixel is provided with the pixel position
[05:53] and the original view's pixel color at that position.
[05:58] You then return a new color based on that information.
[06:03] This is useful for simple effects
[06:05] like turning a colored image into a black and white one.
[06:12] distortionEffect works differently.
[06:15] Instead of expecting a color on a certain position,
[06:19] distortionEffectFunction takes the existing position for a new position
[06:24] that SwiftUI will sample from the original image.
[06:28] There is no pixel color involved,
[06:31] you tell SwiftUI 'I want this position's color to follow that position's color'.
[06:37] This is useful for geometric effects like the sheer effect shown here.
[06:44] layerEffect is the most flexible.
[06:48] The layerEffectFunction still works per pixel,
[06:52] but it provides the layer of the entire view,
[06:55] which allows you to sample adjacent pixels or the entire region.
[07:00] This is useful for effects like blur
[07:03] where the output pixel color depends on multiple input pixels.
[07:09] For my use case, distortionEffect works,
[07:13] but layer effect provides the most flexibility.
[07:17] I'll add a layerEffect modifier,
[07:21] then I will add a shader function called backgroundWarp.
[07:26] For now it just samples from the original layer at the given position,
[07:31] which gives me back the same image.
[07:34] But now I have a shader function I can build on.
[07:40] With layerEffect, I can sample anywhere from the original view.
[07:45] For example, I can pass a float2 vector to the shader function,
[07:50] and use it to offset the sample position in the shader.
[07:56] To match with the function parameters,
[07:59] I now put a float2 vector from the SwiftUI side.
[08:04] Now as I increase the offset, each pixel runs the shader with this offset value
[08:11] and so they all uniformly and increasingly sample from a distance.
[08:18] And as I decrease offset to zero, the image goes back.
[08:24] Still, because of the uniform offset,
[08:27] I only get the shifted pixels in a fixed pattern.
[08:31] I need something more organic, something that varies per pixel.
[08:38] For organic variation, I use a NoiseTexture,
[08:41] a pre-computed image of smooth, random values.
[08:46] This time, on the SwiftUI side,
[08:49] I pass the view size alongside the NoiseTexture as an image parameter.
[08:55] And on the Metal side, the image arrives as texture2d.
[09:02] Now I am about to show some really metal Metal code.
[09:08] I first use the current pixel position and the size to get the uv value,
[09:14] which stands for where I am relative to this image,
[09:19] it allows me to sample textures without an absolute position.
[09:25] Now I'll unpack the NoiseTexture.
[09:29] It has RGB channels,
[09:31] the red and green channels are interesting
[09:34] because each one contains a different noise pattern.
[09:38] If I move my uv, I get different red and green values.
[09:43] This pair of constantly changing values happen to be a good fit
[09:48] for our organic offset in X and Y since it is different per pixel.
[09:55] Now come back to the Metal shader.
[09:58] I create a sampler with repeat mode so it tiles,
[10:03] then I sample the noise at each pixel's UV position.
[10:07] The red and green channels give me a two-dimensional offset,
[10:12] which I scaled and added to the position to sample from the original view.
[10:17] Now, the shader twists the image slightly.
[10:23] That was per-pixel variation, but I want something richer.
[10:28] So I experiment,
[10:30] what if, instead of one noise sample, I do it twice.
[10:35] The first gives me an initial offset.
[10:39] Then I sample the noise again,
[10:42] but this time at a position shifted by the initial offset,
[10:47] and just like that,
[10:48] I get these organic, flowing blobs.
[10:52] This layered noise approach is a well known technique called domain warping.
[10:58] To explore how I did it, download the sample app,
[11:01] it even has a preview so you can play with the parameters as you want.
[11:07] Now I have a cool shader effect, but it's still frozen.
[11:11] I need to make it move.
[11:13] That's where time comes in.
[11:17] Different from SwiftUI's transaction-based animation,
[11:21] shaders are stateless.
[11:23] They have no memory of the previous frame, the output relies only on the parameters.
[11:30] So, if I want animation, I need to pass in a value that changes over time.
[11:38] TimelineView is exactly the pipe that I need to connect.
[11:43] With the animation schedule, it fires every frame with a timestamp.
[11:48] I pass that timestamp into the shader,
[11:51] add it to the position to sample from noise,
[11:55] and the pattern starts flowing.
[12:00] That was shader animation, driven by time.
[12:04] For my transcript view, I also need to add time to the mix,
[12:09] so that the current running transcript line
[12:11] will be highlighted and centered in the scroll view.
[12:17] Here's my transcript.
[12:20] Text views in a LazyVStack inside a ScrollView.
[12:24] Each line is its own view, familiar SwiftUI.
[12:29] Now I need to make it follow the playback state.
[12:34] I use the playback timestamp to determine which line is current.
[12:39] The current line is bold and clear, the rest fades back.
[12:44] And with the onChange modifier to monitor the current line change,
[12:48] I scroll to keep the current line centered.
[12:53] I have got my time-synced scroll view working.
[12:56] Now, I want to focus on the small timestamp on the current line.
[13:02] Every line has a timestamp in its overlay,
[13:06] but only the one for the current line is visible.
[13:10] This way, it doesn't interfere with the layout.
[13:13] It's always there, just waiting to be shown.
[13:18] Let's focus on this one row,
[13:21] a sub view, attached on the edge of its container.
[13:26] How do I get it there?
[13:27] The offset modifier cannot do it without knowing the size of both views.
[13:34] First, let's talk about alignment.
[13:37] Every view has alignments.
[13:39] Think of it as the point the layout system uses to position the view,
[13:45] and it is defined by both axes.
[13:49] When I place the sub view in the overlay container,
[13:52] the layout system aligns them using the default center alignment.
[13:58] Think of it like a pin punching through both views,
[14:03] so it holds them together at each view's alignment point.
[14:08] I change the overlay's alignment to .bottomLeading.
[14:13] Now the pin goes through the bottom leading point of each view
[14:18] and they lock together there.
[14:22] Right now, the layout system asks for the bottom leading alignment,
[14:27] and so the subview returns its bottom leading point to punch through.
[14:33] If I were to explicitly express this in code,
[14:36] I would write an alignment guide here to mean bottom is bottom.
[14:42] Now, remember the goal is that
[14:44] the subview's top edge should touch the bottom edge of the container.
[14:51] What if, I tell the subview that,
[14:54] when the layout system asks about the bottom alignment,
[14:58] don't use the default one.
[15:00] Instead, I have a custom override
[15:03] that moves the bottom alignment to the top edge.
[15:08] And now, when the pin comes to punch through,
[15:11] it follows that point instead.
[15:15] I get the result by just writing a purely semantic override
[15:19] without manually offsetting the view.
[15:22] There's more to this API.
[15:24] I can define my own custom alignments,
[15:27] and the closure gives me ViewDimensions
[15:30] so I can compute point from the view's actual size.
[15:35] Check out the documentation on "SwiftUI Alignment" for the full picture.
[15:43] And here it is.
[15:45] The bare-bones transcript view I started with,
[15:49] now with an animated background driven by a shader and time,
[15:54] a transcript that scrolls in sync with playback,
[15:58] and a floating timestamp positioned with alignment guides.
[16:04] All from the simple pipes,
[16:06] composed together,
[16:09] and it works across Apple devices.
[16:14] Let's step back.
[16:16] I took a design, broke it down into layers,
[16:20] and for each layer I found the right API to turn raw data into views.
[16:26] Each stage's output fed the next stage's input.
[16:31] Connecting stages like this is what I called a creative pipeline.
[16:37] But those were the choices I made for this podcast app.
[16:41] For your own app, the pipeline can get even more creative.
[16:45] The inputs could have been gyroscope data instead of audio.
[16:50] The shader could have been a ripple instead of a twist.
[16:54] The foreground could have been a freeform canvas instead of a scroll view.
[16:59] Every combination gives you something different.
[17:02] That's the creative part, the APIs are the same.
[17:08] What you feed in and how you connect them, that's yours.
[17:13] So go make it your thing.
[17:16] Download the sample project and experiment with the shader,
[17:20] change the noise, tweak the speed, try a different image.
[17:24] Look for opportunities in your own app
[17:27] where a small visual effect could make a big difference.
[17:31] And when you start connecting those pipes together,
[17:34] you'll be surprised how quickly something simple becomes something advanced.
[17:44] Thank you for watching,
[17:45] and goodbye!

## Code

### 4:18 - Cover art image

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=258)

```swift
Image("CoverArt")
```

### 4:24 - Blurred cover art image

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=264)

```swift
Image("CoverArt")
    .blur(radius: 30)
```

### 7:09 - Applying layer effect in SwiftUI

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=429)

```swift
GeometryReader { proxy in
    CoverArtView()
        .layerEffect(
            ShaderLibrary.backgroundWarp(),
            maxSampleOffset: .zero
        )
}
.ignoresSafeArea()
```

### 7:21 - Writing layer effect shader in Metal

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=441)

```swift
[[stitchable]] half4 backgroundWarp(
    float2 position, SwiftUI::Layer layer
) {
    return layer.sample(position);
}
```

### 7:39 - Metal shader with offset parameter

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=459)

```swift
[[stitchable]] half4 backgroundWarp(
    float2 position, SwiftUI::Layer layer,
    float2 offset
) {
    return layer.sample(position + offset);
}
```

### 7:55 - SwiftUI layer effect with offset parameter

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=475)

```swift
GeometryReader { proxy in
    CoverArtView()
        .layerEffect(
            ShaderLibrary.backgroundWarp(
               .float2(.init(x: 0, y: 0))
            ),
            maxSampleOffset: .zero
        )
}
.ignoresSafeArea()
```

### 8:04 - SwiftUI layer effect with full-width offset

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=484)

```swift
GeometryReader { proxy in
    CoverArtView()
        .layerEffect(
            ShaderLibrary.backgroundWarp(
               .float2(.init(x: proxy.size.width, y: 0))
            ),
            maxSampleOffset: .zero
        )
}
.ignoresSafeArea()
```

### 8:37 - SwiftUI layer effect with noise sampling

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=517)

```swift
GeometryReader { proxy in
    CoverArtView()
        .layerEffect(
            ShaderLibrary.backgroundWarp(
                .float2(proxy.size),
                .image(Image("NoiseTexture"))
            ),
            maxSampleOffset: .zero
        )
}
.ignoresSafeArea()
```

### 8:55 - Metal shader with noise sampling

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=535)

```swift
[[stitchable]] half4 backgroundWarp(
    float2 position, SwiftUI::Layer layer,
    float2 size, texture2d<half> noiseTex
) {
    constexpr sampler s(address::repeat, filter::linear);
    float2 uv = position / size;

    half4 n = noiseTex.sample(s, uv);
    float2 offset = (float2(n.r, n.g) - 0.5) * 200.0;

    return layer.sample(position + offset);
}
```

### 10:22 - Metal shader with domain warping

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=622)

```swift
[[stitchable]] half4 backgroundWarp(
    float2 position, SwiftUI::Layer layer,
    float2 size, texture2d<half> noiseTex
) {
    constexpr sampler s(address::repeat, filter::linear);
    float2 uv = position / size;

    half4 n = noiseTex.sample(s, uv);

    float2 q = float2(n.r, n.g);
    n = noiseTex.sample(s, uv + q);

    float2 offset = (float2(n.r, n.g) - 0.5) * 200.0;

    return layer.sample(position + offset);
}
```

### 11:16 - SwiftUI layer effect with static visual

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=676)

```swift
GeometryReader { proxy in
    CoverArtView()
        .layerEffect(
            ShaderLibrary.backgroundWarp(
                .float2(proxy.size),
                .image(Image("NoiseTexture"))
            ),
            maxSampleOffset: .zero
        )
}
.ignoresSafeArea()
```

### 11:37 - SwiftUI layer effect with animated visual

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=697)

```swift
@State private var startDate = Date.now

TimelineView(.animation) { timeline in
    let elapsed = timeline.date.timeIntervalSince(
        startDate
    )
    CoverArtView()
        .layerEffect(
            ShaderLibrary.backgroundWarp(
                .float2(proxy.size),
                .image(Image("NoiseTexture")),
                .float(elapsed)
            ),
            maxSampleOffset: .zero
        )
}
```

### 12:15 - Basic transcript view

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=735)

```swift
ScrollView {
    LazyVStack(alignment: .leading, spacing: 12) {
        ForEach(sampleTranscript) { line in
                .font(.title)
                .fontWeight(.bold)
        }
    }
}
```

### 12:33 - Time-synced transcript view

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=753)

```swift
@State private var playback = PlaybackState()

ScrollViewReader { scrollProxy in
    ScrollView {
        LazyVStack(alignment: .leading, spacing: 12) {
            ForEach(sampleTranscript) { line in
                Text(line.text)
                    .transcriptLineStyle(isCurrent: 
                        line.id == playback.currentLineIndex
                    )
            }
        }
    }
    .onChange(of: playback.currentLineIndex, { _, i in
        scrollProxy.scrollTo(i, anchor: .center)
    })
}
```

### 13:53 - Overlay with center alignment

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=833)

```swift
Text(line.text)
     .overlay {
          Text(line.formattedTimestamp)
     }
```

### 14:06 - Overlay with bottom leading alignment

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=846)

```swift
Text(line.text)
     .overlay(alignment: .bottomLeading) {
          Text(line.formattedTimestamp)
     }
```

### 14:32 - Overlay with alignment guide override

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/322/?time=872)

```swift
Text(line.text)
     .overlay(alignment: .bottomLeading) {
          Text(line.formattedTimestamp)
              .alignmentGuide(.bottom) { $0[.top] }
     }
```
