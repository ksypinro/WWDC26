---
source_url: "https://developer.apple.com/videos/play/wwdc2026/315/"
video_id: "wwdc2026-315"
title: "Rediscover the HTML select element"
year: 2026
fetched_at: "2026-06-17T14:33:33+00:00"
---

# Rediscover the HTML select element

## Title

Rediscover the HTML select element

## Description

Learn how to unlock full control of styling select menus on the web. The HTML select element is getting a major upgrade with a new CSS appearance value, and new pseudo-elements. Discover how the select options can contain rich content with new possibilities in HTML. Build selects that match your design system, while keeping all the accessibility and robustness of the default element.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/315/4/f3bd9835-9ced-4f6a-a0f1-655000972674/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 152 | [Open](https://developer.apple.com/videos/play/wwdc2026/315/?time=0) |
| 2:32 | Style the select button | 152 | 227 | [Open](https://developer.apple.com/videos/play/wwdc2026/315/?time=152) |
| 3:47 | Customize the drop-down | 227 | 300 | [Open](https://developer.apple.com/videos/play/wwdc2026/315/?time=227) |
| 5:00 | Go beyond text options | 300 | 410 | [Open](https://developer.apple.com/videos/play/wwdc2026/315/?time=300) |
| 6:50 | The selectedcontent element | 410 | 466 | [Open](https://developer.apple.com/videos/play/wwdc2026/315/?time=410) |
| 7:46 | Fallback for unsupported browsers | 466 | 529 | [Open](https://developer.apple.com/videos/play/wwdc2026/315/?time=466) |
| 8:49 | Next steps | 529 | 570 | [Open](https://developer.apple.com/videos/play/wwdc2026/315/?time=529) |

## Resources

- [WebKit.org - The golden rule of Customizable Select](https://webkit.org/blog/18117/the-golden-rule-of-customizable-select/)
- [WebKit.org - Example website demonstrating Customizable Select](https://webkit.org/demos/customizable-select/)
- [WebKit.org - CSS Grid Lanes Field Guide](https://gridlanes.webkit.org)
- [WebKit.org – Report issues to the WebKit open-source project](https://bugs.webkit.org)
- [Submit feedback](http://feedbackassistant.apple.com)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/315/4/f3bd9835-9ced-4f6a-a0f1-655000972674/downloads/wwdc2026-315_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/315/4/f3bd9835-9ced-4f6a-a0f1-655000972674/downloads/wwdc2026-315_sd.mp4?dl=1)

## Related Video Links

- **WWDC26**: [Learn CSS Grid Lanes](https://developer.apple.com/videos/play/wwdc2026/314)
- **WWDC26**: [What’s new in WebKit for Safari 27](https://developer.apple.com/videos/play/wwdc2026/204)

## Summary

### 0:00 - Introduction

Introducing Customizable Select, a way to fully style the HTML Select Element in CSS while keeping its built-in accessibility, available in Safari 27 and Chrome 135. Follow along as a "Sort by" menu and a category picker are built to fit right into a photographer's portfolio site.

### 2:32 - Style the select button

Apply `appearance: base-select` to opt into the new styling model, then customize the button with familiar CSS — fonts, background, border, and padding. Use the new `::picker-icon` pseudo-element to swap the dropdown arrow, and the `:open` pseudo-class to change colors when the menu is showing.

### 3:47 - Customize the drop-down

Style the menu itself by applying `appearance: base-select` to the `::picker(select)` pseudo-element. Adjust spacing, borders, and box-shadow, emphasize the active option with the `:checked` pseudo-class, and replace the default checkmark using `::checkmark`.

### 5:00 - Go beyond text options

Place rich content like SVG icons, images, or labels directly inside elements to build visually richer menus. Then break out of the default vertical list with a grid layout using `grid-template` and `gap`, while preserving accessibility — including handling alt text so screen readers don't double-announce labels.

### 6:50 - The selectedcontent element

Replace the built-in select button by placing a element as the first child of , and use the new element inside it to mirror the rich content of the currently selected option — making the chosen icon and label visible in the button itself.

### 7:46 - Fallback for unsupported browsers

Browsers that don't support customizable select fall back to the native popup automatically — progressive enhancement just works because you're still using a semantic . Users keep all the built-in accessibility either way.

### 8:49 - Next steps

Try the demo on webkit.org, experiment with customizable select in your own projects, and test against assistive tools and non-supporting browsers. To see the Grid Lanes layout used to display the photos, watch "Learn CSS Grid Lanes."

## Transcript

[00:07] Hi! I'm Tim, a Safari Engineer.
[00:09] Today, I'm going to take you through a new way
[00:12] to use the select element that makes it completely customizable,
[00:16] while still reusing the power of semantic HTML.
[00:19] As a web developer, you've probably wrestled with drop-downs.
[00:22] Going beyond the default select element meant
[00:25] using heavy JavaScript libraries
[00:27] or lots of div elements.
[00:29] Accessibility can also get tricky to handle.
[00:32] Now, there's an easier way, all using just HTML and CSS:
[00:37] Customizable select.
[00:38] Starting in Safari 27 and Chrome 135, you can use the pre-existing select element
[00:44] to seamlessly integrate your drop-downs into your website.
[00:49] To see how it works,
[00:50] I'm going to implement customizable select
[00:52] on a website I'm building for a client.
[00:55] I've been working with a photographer to build their portfolio
[00:58] so they can showcase and sell their photos.
[01:01] My client wants some sorting and filtering options,
[01:04] for which I'll use the select element.
[01:07] And yes, my client is also named Tim.
[01:11] As a reminder, this is the HTML markup for the select element with its label.
[01:16] The select element is a powerful tool,
[01:19] giving us basic accessibility right out of the box.
[01:23] I'm able to use the keyboard to navigate option elements
[01:26] and it works well with screen readers, all without needing any external libraries.
[01:31] I'll use that to build the Sort by button on my page.
[01:34] This is the native select, which by the way,
[01:37] are called pull down buttons on Apple platforms.
[01:41] What's great about the native select
[01:43] is it matches every other control on the platform,
[01:46] giving users a familiar way to navigate them.
[01:50] But when I place my form control on my photo site,
[01:53] it feels a little out of place.
[01:55] It doesn't quite blend into the style of my site the way I want.
[02:00] This is where customizable select comes in.
[02:03] I'll take you through the different steps of customization
[02:06] so that I get a select that better matches my design.
[02:09] I'll start by styling the select buttons on my site.
[02:12] The button is the part of the select element
[02:14] that I can click to show the select menu.
[02:17] Then, I'll use customizable select to style that menu,
[02:20] which displays my options.
[02:22] Finally, I'll show you how you can break away
[02:25] from the classic select element layouts
[02:27] with content that goes beyond just text.
[02:30] Let's go back to our first item,
[02:32] I'm going to style the most basic part of the control, the button.
[02:37] Starting from scratch, I get the native control.
[02:40] But now, I can use the new customizable select appearance
[02:44] to get a smaller set of styles
[02:46] to change to match my site's design.
[02:48] The first step is to apply — appearance: base-select.
[02:52] Since I previously set up font-family: Gill Sans
[02:54] on the body element,
[02:56] the body font is now inherited by the select button,
[02:59] matching the label beside it.
[03:02] That's already bringing me one step closer
[03:04] to matching the design of my site.
[03:07] As a next step, I'll adjust the background, border, and padding.
[03:11] I like how well it matches my site.
[03:13] One last detail I want to change is the arrow.
[03:17] With customizable select,
[03:18] I can use a new selector called ::picker-icon to change it.
[03:22] I'll use the ::picker-icon selector to set the content property to a new glyph
[03:26] and to size it correctly with a width.
[03:29] Using the:open pseudo-class,
[03:30] I can also set different colors on the button
[03:33] when the drop-down menu is open.
[03:35] I've also updated the arrow to match the text color for the open state.
[03:40] Here is my select, matching the rest of my site.
[03:43] And that took me only a few lines of CSS to write.
[03:46] Now, I want to style the drop-down itself, and customizable select lets me do this!
[03:51] I'll show you how.
[03:53] Like ::picker-icon, the drop-down menu also comes with styleable parts:
[03:58] the menu itself can be styled with ::picker(select) on the select element
[04:02] and the check with ::checkmark on the option element.
[04:05] Now let's add some CSS.
[04:08] To start with a clean slate,
[04:09] I need to first opt-out of the native menu.
[04:12] I can do that by using the new ::picker(select) selector,
[04:16] and by setting appearance: base-select.
[04:18] Now, I'm ready to go.
[04:20] First, I'm going to arrange my spacing with some padding and margin.
[04:24] Let's handle the borders and the box-shadow on my drop-down.
[04:28] Perfect!
[04:30] Now I want to put some emphasis on the selected option
[04:33] so it's clear to my customer what they've picked.
[04:36] I can set a bold font on the checked option
[04:38] and gray out the other ones.
[04:41] As a final step, I'll change the default checkmark
[04:44] by setting the content CSS property
[04:46] and the width on the ::checkmark selector,
[04:49] similarly to what I did with ::picker-icon.
[04:52] It's amazing how far I was able to go styling my Sort by menu
[04:56] with so little code.
[04:58] How much further can I go?
[05:01] With customizable select,
[05:03] I can now go beyond the simple list of options displayed as text.
[05:07] I'll go through an example with my next feature.
[05:10] My client is best known for photography in a handful of categories
[05:14] and I want to spotlight those photos.
[05:16] So, I'll add a way to browse photographs by their most popular categories.
[05:21] I decide to create another select element using the previous styling.
[05:25] However, I want the select to have symbols to make it more visually interesting.
[05:30] With customizable select, I can put any kind of content:
[05:34] images, videos, emojis, whatever I like.
[05:38] In this case, I've chosen to use an SVG and a label inside each option element
[05:43] so the customer can explore the categories more easily.
[05:46] I left the image alt text empty
[05:49] because I don't want the "Flowers" label to be called out twice on screen readers.
[05:53] Since I removed the checkmark,
[05:55] I want to highlight the selected option more prominently.
[05:59] I'll use the checked selector to change the colors.
[06:03] This works, but my layout doesn't really fit my window.
[06:06] The symbols make the drop-down very long.
[06:09] I need to try something else.
[06:11] With customizable select,
[06:12] it's simpler than ever to bring different layouts to the select drop-down,
[06:17] while reusing the power of other CSS features in my drop-down.
[06:20] Here, I've gone with a grid layout.
[06:23] Grid-template defines the number of rows and columns,
[06:26] while gap defines the spacing between the grid cells.
[06:29] That puts my drop-down in a nice grid.
[06:32] I think this looks much more organized.
[06:35] I've finished my drop-down,
[06:37] but I realize I now want to have the SVG of the selected option
[06:41] inside the button itself.
[06:42] My symbols were already in the HTML markup,
[06:45] so why aren't they in the button?
[06:48] I need to do one more thing for this to happen.
[06:51] Select comes with a button.
[06:53] That's what people click to open the drop-down.
[06:56] But that button only displays text.
[06:58] My image is rich content.
[07:01] I'm going to use another tool that I get from customizable select
[07:04] to solve that problem:
[07:06] the element.
[07:08] Customizable select now lets me replace the built-in button
[07:11] by placing a button element
[07:13] as the first child of the select element.
[07:16] Since my button is currently empty, I only see the arrow.
[07:20] Putting a button in a select element was previously not allowed in HTML,
[07:25] now it lets me put custom content inside the button,
[07:28] like labels or like the new element.
[07:32] What's special about is that it shows the rich content
[07:35] that's part of my selected option,
[07:37] like my SVG that's next to the "Everything" label.
[07:41] I think Tim is really going to like how this menu looks and works,
[07:45] but I'm not quite done yet.
[07:48] I need to check how this looks in browsers that don't support customizable select.
[07:53] Here's where progressive enhancement kicks in -
[07:56] it's still usable in browsers that don't support the feature.
[08:00] Customers get the native pop-up.
[08:02] This is one of the things that are great about re-using the select element.
[08:06] And because it is a semantic element,
[08:08] I still get those built-in accessibility features.
[08:13] This was exciting!
[08:14] My select elements blend in nicely with the look and feel of the site.
[08:18] I even added a fun radial color picker,
[08:20] also built entirely with customizable select.
[08:24] Now, my client has a beautiful, sortable home for their photographs.
[08:28] I also got to take advantage of Safari's support
[08:30] for Grid Lanes to lay out my images.
[08:34] To learn more, check out "Learn CSS Grid Lanes"
[08:37] where Brandon shows you how this new layout method works.
[08:40] These features are coming to Safari 27.
[08:43] If you want to try them now,
[08:45] you can download Safari Technology Preview or Safari Beta.
[08:49] Be sure to check out the demo on webkit.org,
[08:52] and try styling something simple
[08:53] with customizable select on your own website.
[08:57] Make sure to test your select with browsers
[08:59] that don't support the technology and with assistive tools.
[09:02] Webkit.org has a blog post to learn more about best practices
[09:06] to help make your interface work for everyone.
[09:09] Finally, get creative and try experimenting with different ways to implement it.
[09:14] Most importantly, I hope you have fun!
[09:17] I can't wait to see how you use this feature on your website.
[09:20] Thanks for watching!

## Code

### 1:11 - Basic markup

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=71)

```swift
<label for="sort-select">Sort by</label>
<select id="sort-select">
    <option>Newest</option>
    <option>Oldest</option>
</select>
```

### 2:37 - Native form control

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=157)

```swift
select {
 
}
```

### 2:50 - appearance: base-select

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=170)

```swift
body {
    font-family: Gill Sans, sans-serif;
}

select {
    appearance: base-select;
}
```

### 3:07 - Style the select button

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=187)

```swift
select {
    appearance: base-select;
    background-color: var(--green-10);
    border: none;
    padding: 0.6em 1em;
}
```

### 3:08 - Picker icon

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=188)

```swift
select:open {
    background-color: var(--green-100);
    color: white;
}
```

### 3:29 - Picker icon open state

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=209)

```swift
select:open {
    background-color: var(--green-100);
    color: white;
}

select:open::picker-icon {
    content: url(icons/arrow-white.svg);
}
```

### 4:08 - Picker select

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=248)

```swift
::picker(select) {

}
```

### 4:21 - Picker select spacing

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=261)

```swift
::picker(select) {
    appearance: base-select;
    padding: 4px;
    margin-top: 0.5em;
}
```

### 4:28 - Picker select border and shadow

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=268)

```swift
::picker(select) {
    appearance: base-select;
    padding: 4px;
    margin-top: 0.5em;
    border: 1px solid rgba(0,0,0,0.2);
    border-radius: 9px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.2);
}
```

### 4:36 - Custom option styles

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=276)

```swift
option:checked {
    font-weight: 600;
}

option:not(:checked) {
    color: #777;
}
```

### 4:42 - Picker option checkmark

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=282)

```swift
option::checkmark {
    content: url(checkmark.svg);
    width: 0.65em;
}
```

### 5:31 - Images in option

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=331)

```swift
<option value="flower">
    <img src="flowers.svg" alt="">
    <span class="text">Flowers</span>
</option>
```

### 5:52 - Custom option highlight

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=352)

```swift
option::checkmark {
    display: none;
}

option:checked {
    background: #00857e;
    color: white;
}
```

### 6:20 - Grid layout in drop downs

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=380)

```swift
::picker(select) {
    display: grid;
    grid-template: 
       1fr 1fr / 1fr 1fr 1fr;
    gap: 1rem;
}
```

### 6:43 - Select with image options

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=403)

```swift
<select>
    <option value="anywhere">
        <img src="icons/all.svg" alt="">
        <span class="text">Everything</span>
    </option>
    <option value="buildings">
        <img src="icons/buildings.svg" alt="">
        <span class="text">Buildings</span>
    </option>
    <option value="flowers">
        <img src="icons/flower.svg" alt="">
        <span class="text">Flowers</span>
    </option>
    
</select>
```

### 7:11 - Select menu

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=431)

```swift
<select>
    
    
    
    <option>    </option>
    <option>    </option>
    <option>    </option>
</select>
```

### 7:13 - Select menu button

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=433)

```swift
<select>
    <button>
    
    </button>
    <option>    </option>
    <option>    </option>
    <option>    </option>
</select>
```

### 7:29 - SelectedContent Element

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/315/?time=449)

```swift
<select>
    <button>
        <selectedcontent></selectedcontent>
    </button>
    <option>     </option>
    <option>     </option>
    <option>     </option>
</select>
```
