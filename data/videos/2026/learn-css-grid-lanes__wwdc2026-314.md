---
source_url: "https://developer.apple.com/videos/play/wwdc2026/314/"
video_id: "wwdc2026-314"
title: "Learn CSS Grid Lanes"
year: 2026
fetched_at: "2026-06-17T14:34:13+00:00"
---

# Learn CSS Grid Lanes

## Title

Learn CSS Grid Lanes

## Description

Build adaptive web layouts that embrace content of all shapes and sizes. Explore how Grid Lanes lets you arrange differently-shaped elements into clean, flexible designs with simple CSS. And find out how flow-tolerance helps you refine accessibility while keeping your layouts malleable.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/314/4/72928edd-5728-4010-b8f0-27f1a7bdec8c/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 95 | [Open](https://developer.apple.com/videos/play/wwdc2026/314/?time=0) |
| 1:35 | CSS Flexbox and Grid | 95 | 165 | [Open](https://developer.apple.com/videos/play/wwdc2026/314/?time=95) |
| 2:45 | CSS Grid Lanes | 165 | 235 | [Open](https://developer.apple.com/videos/play/wwdc2026/314/?time=165) |
| 3:55 | Build a Grid Lanes container | 235 | 271 | [Open](https://developer.apple.com/videos/play/wwdc2026/314/?time=235) |
| 4:31 | Implement brick variation | 271 | 289 | [Open](https://developer.apple.com/videos/play/wwdc2026/314/?time=271) |
| 4:49 | Experiment with different layouts | 289 | 340 | [Open](https://developer.apple.com/videos/play/wwdc2026/314/?time=289) |
| 5:40 | Control individual items | 340 | 425 | [Open](https://developer.apple.com/videos/play/wwdc2026/314/?time=340) |
| 7:05 | Flow Tolerance | 425 | 526 | [Open](https://developer.apple.com/videos/play/wwdc2026/314/?time=425) |
| 8:46 | Web Inspector | 526 | 560 | [Open](https://developer.apple.com/videos/play/wwdc2026/314/?time=526) |
| 9:20 | Next steps | 560 | 625 | [Open](https://developer.apple.com/videos/play/wwdc2026/314/?time=560) |

## Resources

- [WebKit.org - CSS Grid Lanes Field Guide](https://gridlanes.webkit.org)
- [WebKit.org – Report issues to the WebKit open-source project](https://bugs.webkit.org)
- [Submit feedback](http://feedbackassistant.apple.com)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/314/4/72928edd-5728-4010-b8f0-27f1a7bdec8c/downloads/wwdc2026-314_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/314/4/72928edd-5728-4010-b8f0-27f1a7bdec8c/downloads/wwdc2026-314_sd.mp4?dl=1)

## Related Video Links

- **WWDC26**: [Rediscover the HTML select element](https://developer.apple.com/videos/play/wwdc2026/315)
- **WWDC26**: [What’s new in WebKit for Safari 27](https://developer.apple.com/videos/play/wwdc2026/204)

## Summary

### 0:00 - Introduction

Learn about CSS Grid Lanes, a new layout mode for masonry-style "waterfall" and "brick wall" design patterns in just a few lines of CSS, available now in Safari 26.4.

### 1:35 - CSS Flexbox and Grid

Understand what a layout mode actually does and see why Flexbox and Grid fall short for content with mixed aspect ratios, where stretching, zooming, and cropping all distort your design.

### 2:45 - CSS Grid Lanes

Learn how Grid Lanes fits between Grid and Flexbox, structuring one axis while leaving the other free so items pack tightly without distortion. Each item lands in whichever column leaves it closest to the top, and the same rules apply to images, text, or any other content.

### 3:55 - Build a Grid Lanes container

Build your first Grid Lanes layout in three lines of CSS: `display: grid-lanes`, `grid-template-columns` with `fr` units to divide available space into fractions, and `gap` to space items apart.

### 4:31 - Implement brick variation

Flip the layout 90 degrees by swapping `grid-template-columns` for `grid-template-rows` to flow items horizontally into a brick-wall layout. Grid Lanes structures one direction at a time — pick columns or rows, not both.

### 4:49 - Experiment with different layouts

Use the full power of CSS track sizing inside Grid Lanes: unequal column widths, `auto-fill` with `minmax()` to let the browser choose how many columns fit, and repeating patterns of narrow and wide columns.

### 5:40 - Control individual items

Shape individual items using familiar Grid properties — `grid-column: span 2` to stretch an item across columns, explicit column placement (rows are still chosen for you), and `grid-template-columns: subgrid` to align nested content with the parent layout.

### 7:05 - Flow Tolerance

Discover why the shortest-column rule can produce visually pleasing layouts that confuse keyboard users when DOM order and visual order diverge. The `flow-tolerance` property loosens the rule so items prefer to fill earlier columns when heights are similar, with a default of `1em` you can tune to your content.

### 8:46 - Web Inspector

Debug Grid Lanes layouts visually with Safari Web Inspector. Turn on the overlay to see column and row lines, gaps, and order numbers projected over each item — useful when tuning `flow-tolerance` or diagnosing surprising placements.

### 9:20 - Next steps

Explore the WebKit team's Grid Lanes Field Guide for interactive demos, try Grid Lanes in your own projects (available in Safari 26.4), and share feedback with the team. To see what else is coming to Safari, watch "What's new in WebKit for Safari 27."

## Transcript

[00:07] Hi, I'm Brandon, an engineer on the Safari team.
[00:11] Today, I'm excited to share CSS Grid Lanes,
[00:15] a new layout mode for the web.
[00:17] If you've ever wanted a design,
[00:18] where items of any size flow naturally into the space available,
[00:23] I'm going to show you how to build it — in just a few lines of CSS.
[00:28] You may already know this pattern by another name: masonry layout.
[00:32] Think of a waterfall — content flows naturally down the page in columns,
[00:37] each item settling into place beneath the last.
[00:41] Flip the direction and it becomes a brick wall
[00:44] where items flow across the page in rows.
[00:47] And the best part: you don't have to wait for it.
[00:50] Grid Lanes is available today in Safari 26.4
[00:54] and behind a flag in other browsers.
[00:57] If you've ever tried to build this layout, you know it's not straightforward.
[01:01] You've probably reached for a JavaScript library,
[01:03] or improvised with floats or Flexbox
[01:06] that almost works — until it doesn't.
[01:09] CSS Grid Lanes is built for exactly this.
[01:13] To understand Grid Lanes, it helps to zoom out
[01:16] and think about what a layout mode actually does.
[01:19] Every layout mode answers the same two questions:
[01:23] where do items go, and how much space do they get?
[01:26] Flexbox and Grid each answer those questions differently.
[01:30] Grid Lanes is a new mode that fits somewhere in between.
[01:34] Here's what I mean by that:
[01:36] Flexbox, for example, gives you one axis
[01:39] and a single lane of items flowing along it.
[01:42] When items wrap, they continue flowing in the same direction.
[01:46] You choose that direction: row or column,
[01:50] and items are placed one after another.
[01:53] Switch to column, and the same rule applies —
[01:56] items flow top to bottom, wrapping into the next column over.
[02:01] Grid takes a different approach.
[02:04] Where Flexbox gives you one axis, Grid gives you two: columns and rows.
[02:10] Grid places items into cells at the intersection of those tracks.
[02:14] But when items have different aspect ratios,
[02:17] you end up with large empty areas where shorter items don't fill their cells.
[02:22] Now, if these boxes were images, we've really only got three options,
[02:27] and none are great.
[02:29] We could stretch each image to fill its cell,
[02:31] but that distorts them.
[02:33] Or you could zoom in and fill the space,
[02:37] but now the image is overflowing the bounds of its container.
[02:41] You may also crop the image,
[02:43] but you risk losing important information.
[02:47] That's where Grid Lanes comes in.
[02:49] It sits between Grid and Flex.
[02:51] Instead of structuring across two dimensions like Grid,
[02:54] it structures just one, and leaves the other free.
[02:58] But unlike Flex, where content flows in a single lane and wraps down the page,
[03:03] Grid Lanes distributes content across multiple lanes.
[03:08] The result is a tightly packed, staggered layout
[03:11] that preserves each item's natural proportions.
[03:15] Items are placed one by one, and each one lands
[03:18] in whichever column leaves it closest to the top.
[03:21] That's why earlier items sit higher up, and later items fill in below.
[03:27] So far, everything's been images.
[03:29] But Grid Lanes isn't picky, it works with any kind of content.
[03:34] Try adding some text.
[03:35] Each block wraps to fit its column, and the browser sizes the heights for you.
[03:40] And if something needs to stand out, like a headline,
[03:43] you can span it across columns.
[03:46] And it doesn't matter what you change - different shapes, different sizes,
[03:51] or a totally different design.
[03:52] Grid Lanes handles it.
[03:55] So you've seen what Grid Lanes can do.
[03:57] Now, let's build one.
[03:59] We start with a new display type — grid-lanes.
[04:02] Then we define the columns.
[04:04] grid-template-columns sets the number of tracks
[04:07] and how wide each track becomes.
[04:09] You'll notice the fr unit here.
[04:11] fr stands for 'fractional unit'.
[04:14] It tells the browser to take the available space in the container
[04:17] and divide it up into fractions.
[04:19] So, this piece of code says to divide the space,
[04:22] into three equal fractions,
[04:24] creating three columns all equally sized.
[04:27] And add a gap of 10px, just like you do with Grid.
[04:31] Want to flip this into a brick wall instead?
[04:34] Just swap the columns for rows.
[04:38] Replace the grid-template-columns property with grid-template-rows
[04:42] and watch the layout turn into a brick wall.
[04:45] The only catch: you pick one direction - not both.
[04:49] That's Grid Lanes in three lines of CSS.
[04:52] But those three lines give you more control than you might expect.
[04:57] Let me show you what I mean.
[04:59] I start here with three equal columns.
[05:02] But my columns don't have to be equal.
[05:04] Here, the center column
[05:06] takes up twice the space of the left and right columns.
[05:09] Now, instead of picking the number of columns yourself,
[05:13] let the browser decide.
[05:15] auto-fill creates as many columns as will fit.
[05:18] minmax() says each one should be at least 200 pixels,
[05:22] but can grow to fill the space.
[05:24] Take that same idea,
[05:25] but now with a repeating pattern of narrow and wide columns.
[05:30] Honestly, what I love most is how much you can do
[05:33] with just a few lines of CSS.
[05:36] Once you start exploring, I think you'll be amazed too.
[05:40] So that's the layout.
[05:41] But Grid Lanes also lets you shape individual items.
[05:45] Let's start again with a simple grid-lanes container
[05:48] with 3 equally sized columns.
[05:51] I'd love to give the orange colored item more space.
[05:53] With Grid Lanes, I can do that using properties that already exist in Grid.
[05:59] With grid-column: span 2; the item stretches across two columns,
[06:03] and the rest of the layout adjusts around it.
[06:07] Or, place it exactly where you want it.
[06:10] Here I set the item to start in column 2, spanning columns 2 and 3.
[06:15] Notice you can control column placement, but not row.
[06:19] Grid Lanes decides the row for you.
[06:23] I've turned one of our items into a recipe card that spans two columns.
[06:27] Inside the card is an image and some text,
[06:31] neither of which participate in the Grid Lanes layout.
[06:35] Add display: grid-lanes and grid-template-columns: subgrid to the card,
[06:39] and its contents join the parent layout as their own items.
[06:43] The image takes one column, the text takes the other,
[06:46] each sized to its content.
[06:49] And you can nest them however you like.
[06:52] A regular grid inside a Grid Lanes container,
[06:55] or the other way around.
[06:57] The same tools and syntax you already know carry over,
[07:01] so Grid Lanes just fits right in.
[07:04] Grid Lanes places each item in whichever column is the shortest.
[07:08] Most of the time, that looks great.
[07:11] But sometimes… it doesn't quite feel right.
[07:15] That's where flow tolerance comes in.
[07:17] The browser normally picks the shortest column for the next item.
[07:21] Flow tolerance is the dial that loosens or tightens that rule.
[07:25] I'll break that down.
[07:27] Looking at this layout,
[07:29] the two items in a row here are almost the same height, but not quite.
[07:33] That second item is a few pixels shorter than item 1.
[07:37] That means the area under item 2 is closer to the top of my container,
[07:42] so the second column is where the browser will place my next item,
[07:46] and item 4 will fill in the first column.
[07:50] This makes our item layout go from left-to-right on the first row,
[07:53] and right-to-left on our last row.
[07:56] The difference between tab order and how the content appears visually
[07:59] will impact accessibility for people and can create a confusing experience.
[08:04] Now turn flow-tolerance on.
[08:07] We're back to two items in two columns, but flow-tolerance changes the rules.
[08:12] For each new item, the browser asks the same question:
[08:15] is the taller column less than the shorter column plus flow-tolerance?
[08:20] For item 3, yes - the gap is within tolerance,
[08:24] so it fills column 1.
[08:26] But now column 1 is even taller.
[08:29] For item 4, the gap is too big to ignore,
[08:32] so it drops into the shorter column: column 2.
[08:36] By default, Grid Lanes uses a flow-tolerance of 1em.
[08:41] Try different flow-tolerance values to find what works for your content.
[08:46] Flow-tolerance is great when it works for your content,
[08:49] but the flip side of giving the browser flexibility
[08:52] is that sometimes the result may surprise you.
[08:55] And when that happens,
[08:57] pop open Web Inspector to figure out what's going on.
[09:00] The good news is, Web Inspector has full support for Grid Lanes.
[09:04] You get lines showing your columns and rows.
[09:07] You get order numbers projected right over each item,
[09:10] so you can see exactly how items are placed.
[09:13] And it even draws in the gaps between items.
[09:16] All of that, just by turning on the overlay.
[09:21] CSS Grid Lanes gives you a layout that used to require JavaScript
[09:25] in just a few lines of CSS.
[09:28] It builds on what you already know from Grid,
[09:30] and it adapts to your content, not the other way around.
[09:34] It's a great addition to the web platform,
[09:36] and I can't wait to see what you build with it.
[09:40] Check out the Grid Lanes Field Guide the WebKit team created for you
[09:43] for detailed walkthroughs and interactive demos
[09:46] where you can experiment with every property we covered today.
[09:50] Try grid-lanes in your own projects.
[09:52] It's been available since Safari 26.4,
[09:55] and we think it can genuinely change how you approach image-heavy layouts.
[10:00] And share your feedback.
[10:02] We'd love to hear how grid-lanes is working for you
[10:04] and what you'd like to see next.
[10:07] To learn about all of the other features coming to Safari, be sure to check out
[10:11] "What's new in WebKit for Safari 27".
[10:13] Thanks for watching and have a great WWDC!

## Code

### 3:58 - Create a Grid Lanes Container

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=238)

```swift
.container {
	display: grid-lanes;
}
```

### 4:02 - Create a Grid Lanes Container

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=242)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: repeat(3, 1fr);
}
```

### 4:26 - Create a Grid Lanes Container

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=266)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
}
```

### 4:33 - Implement a Brick Variation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=273)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
}
```

### 4:36 - Implement a Brick Variation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=276)

```swift
.container {
	display: grid-lanes;
  grid-template-rows: repeat(3, 1fr);
  gap: 10px;
}
```

### 4:58 - Experiment with different layouts

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=298)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 10px;
}
```

### 5:02 - Experiment with different layouts

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=302)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: 1fr 2fr 1fr;
  gap: 10px;
}
```

### 5:10 - Experiment with different layouts

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=310)

```swift
.container {
	display: grid-lanes;
  grid-template-columns:
    repeat(auto-fill,
      minmax(200px, 1fr));
  gap: 10px;
}
```

### 5:24 - Experiment with different layouts

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=324)

```swift
.container {
	display: grid-lanes;
  grid-template-columns:
    repeat(auto-fill,
      minmax(8rem, 1fr)
      minmax(14rem, 2fr);
  gap: 10px;
}
```

### 5:45 - Control Individual Items

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=345)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 10px;
}
```

### 5:59 - Control Individual Items

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=359)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 10px;
}

.item {
  grid-column: span 2;
}
```

### 6:07 - Control Individual Items

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=367)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 10px;
}

.item {
  grid-column: 2 / span 2;
}
```

### 6:22 - Integrate Subgrid

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=382)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 10px;
}

.item {
  grid-column: span 2;
}
```

### 6:34 - Integrate Subgrid

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=394)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 10px;
}

.item {
  display: grid-lanes;
  grid-template-columns: subgrid;
  grid-column: span 2;
}
```

### 6:48 - Integrate Subgrid

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=408)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 10px;
}

.item {
  display: grid;
  grid-template-columns: subgrid;
  grid-column: span 2;
}
```

### 8:37 - Improve item positioning

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=517)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  flow-tolerance: normal;
}
```

### 8:41 - Improve item positioning

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/314/?time=521)

```swift
.container {
	display: grid-lanes;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  flow-tolerance: 2.1em;
}
```
