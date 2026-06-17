---
source_url: "https://developer.apple.com/videos/play/wwdc2024/10155/"
video_id: "wwdc2024-10155"
title: "Swift Charts: Vectorized and function plots"
year: 2024
fetched_at: "2026-06-17T14:50:35+00:00"
---

# Swift Charts: Vectorized and function plots

## Title

Swift Charts: Vectorized and function plots

## Description

The plot thickens! Learn how to render beautiful charts representing math functions and extensive datasets using function and vectorized plots in your app. Whether you're looking to display functions common in aerodynamics, magnetism, and higher order field theory, or create large interactive heat maps, Swift Charts has you covered.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2024/10155/4/61F720F1-1AED-48CC-A380-9E1D01E87E4A/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 61 | [Open](https://developer.apple.com/videos/play/wwdc2024/10155/?time=0) |
| 1:01 | Function plots | 61 | 408 | [Open](https://developer.apple.com/videos/play/wwdc2024/10155/?time=61) |
| 6:48 | Vectorized plots | 408 | 687 | [Open](https://developer.apple.com/videos/play/wwdc2024/10155/?time=408) |
| 11:27 | Best practices | 687 | 809 | [Open](https://developer.apple.com/videos/play/wwdc2024/10155/?time=687) |

## Resources

- [Creating a data visualization dashboard with Swift Charts](https://developer.apple.com/documentation/Charts/creating-a-data-visualization-dashboard-with-swift-charts)
- [Swift Charts updates](https://developer.apple.com/documentation/Updates/SwiftCharts)
- [Forum: UI Frameworks](https://developer.apple.com/forums/topics/ui-frameworks?cid=vf-a-0010)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10155/4/61F720F1-1AED-48CC-A380-9E1D01E87E4A/downloads/wwdc2024-10155_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10155/4/61F720F1-1AED-48CC-A380-9E1D01E87E4A/downloads/wwdc2024-10155_sd.mp4?dl=1)

## Related Video Links

- **WWDC23**: [Explore pie charts and interactivity in Swift Charts](https://developer.apple.com/videos/play/wwdc2023/10037)
- **WWDC22**: [Hello Swift Charts](https://developer.apple.com/videos/play/wwdc2022/10136)
- **WWDC22**: [Swift Charts: Raise the bar](https://developer.apple.com/videos/play/wwdc2022/10137)

## Summary

Not available on page

## Transcript

[00:07] Hi, I’m Apollo.
[00:09] Let me tell you about what's new in Swift Charts.
[00:14] Swift Charts enables the creation of informative,
[00:18] accessible, and delightful visualizations using SwiftUI.
[00:24] This release brings to you new charts to present weather trends,
[00:30] track your mood and vitals,
[00:35] and graph functions in Math Notes.
[00:39] That's right!
[00:42] Swift Charts now allows you to visualize things beyond data,
[00:46] by plotting mathematical functions in your apps.
[00:51] Swift Charts now also has vectorized plotting APIs
[00:55] that support visualizing larger data sets even more efficiently.
[01:01] I've plotted this video
[01:03] to teach you more about each of these exciting new capabilities of Swift Charts.
[01:08] Starting with function plots, which introduce two new APIs:
[01:15] LinePlot, for visualizing a single function,
[01:20] And AreaPlot, to fill in the area between two functions.
[01:26] Let me take you through how function plots can help me
[01:29] with data analysis.
[01:32] I’ve been researching Large-Scale Solar energy projects
[01:36] in the contiguous United States,
[01:38] using a dataset from US Geological Survey.
[01:43] I built a histogram to visualize the solar panels’ capacity densities
[01:49] with a ForEach over the data points,
[01:52] and a BarMark for each element.
[01:56] You know what?
[01:58] This histogram suggests that capacity density
[02:01] may be normally distributed.
[02:04] I’ll compare by plotting a normal distribution
[02:07] using the new function plot API.
[02:12] I've defined a function that calculates the points on a normal distribution curve
[02:18] and I can plot it using the new LinePlot API,
[02:23] which accepts a closure that takes a double and returns a double,
[02:30] so I can call my function with a precomputed mean and standard deviation.
[02:36] It's fundamental to Swift Charts that data visualizations are accessible to everyone.
[02:43] Swift Charts makes your chart accessible by default.
[02:49] I can use Voice Over to describe the chart.
[02:52] “The x axis is capacity density,
[02:54] The y axis is probability. There are two data series."
[03:00] Audio Graph works on a function plot, too.
[03:16] "Complete."
[03:18] Great! And just like in SwiftUI,
[03:22] you can use modifiers to customize how your functions look.
[03:28] Here, because the LinePlot has the same default color as the bars,
[03:34] it's a good idea to customize the color of my function plot
[03:38] with a different foregroundStyle.
[03:42] Much better now.
[03:44] But, to make it stand out just a little more, I would like to fill in the area
[03:49] below the curve.
[03:51] To do that, I can simply change the LinePlot to an AreaPlot.
[03:59] Then, to increase the contrast, I can further customize the AreaPlot
[04:05] with an opacity to make it more legible.
[04:10] So that's how to plot a simple math function.
[04:15] But Swift Charts makes it just as easy to build more advanced function plots.
[04:22] For example, not only can AreaPlot visualize the area under a curve,
[04:28] you can use it to visualize the area between two functions as well,
[04:33] by returning a tuple
[04:35] of yStart
[04:38] and yEnd for a given input x.
[04:43] Unlike visualizing data, a function can accept an unbounded range of x values.
[04:51] By default, Swift Charts automatically infers the domain
[04:55] by sampling the function.
[04:59] But I can customize the overall bounds of the chart
[05:02] by setting the X scale and the Y scale
[05:07] to include only parts of the function that I find interesting.
[05:13] I also have the ability to limit the domain of the function plot itself.
[05:19] By restricting AreaPlot’s sampling domain, the chart now includes only
[05:25] the middle part of this function.
[05:30] Swift Charts also supports plotting parametric functions.
[05:36] Here's a parametric function, where x and y
[05:41] are defined in terms of a 3rd variable, T.
[05:46] Let's plot it.
[05:48] You can graph parametric functions in Swift Charts by using
[05:52] the same LinePlot API, but return both x and y values given the value t.
[06:01] I love it!
[06:04] Next, let's talk about how to handle piece-wise functions.
[06:09] Sometimes, a piece-wise function doesn't have an output
[06:14] for certain values in it's domain.
[06:18] In those cases, you can return .nan to inform Swift Charts
[06:23] that there's not a number for that input value x.
[06:29] In other cases, your code might trap for certain x values,
[06:34] such as when evaluating 1 over x when x is equal to 0.
[06:41] Similarly, you should handle the special values by returning .nan.
[06:48] That's function plotting with Line Plot and Area Plot,
[06:52] where they treat an entire math function as a single entity.
[06:57] But the plot APIs are useful for more than just functions.
[07:02] They can make it more convenient and more efficient to visualize larger datasets.
[07:09] So we've added plot API variants for all the other mark types, too.
[07:16] These vectorized plot APIs can handle an entire collection in parallel
[07:21] to draw extensive data visualizations, such as a scatter plot
[07:27] for a classification model, or a heatmap visualizing self attention
[07:32] in a transformer language model.
[07:36] But before I let the plot thicken, let's review how you would declare
[07:40] a Chart using the Mark API.
[07:44] Marks are super flexible, allowing you to style
[07:48] each individual data point differently;
[07:51] from choosing which modifiers to apply, to even what kind of mark to use.
[07:59] However, most often you don't need this level of customization.
[08:04] It's common for an entire collection of data points to be styled homogeneously,
[08:09] using the same element properties for X, Y,
[08:15] foregroundStyle, and other visual attributes.
[08:20] In contrast, the new Vectorized Plot API, such as RectanglePlot,
[08:26] allows Swift Charts to process larger collections of data more efficiently.
[08:32] For an example of vectorized plots, let’s go back to our solar panel dataset.
[08:39] I want to add a visualization of ALL the solar panel installations to my app.
[08:46] For all the points in this chart, I'd like to customize them in the same way.
[08:52] The size will be determined by the capacity,
[08:56] and they'll be colored differently based on the panel's axis type.
[09:02] The dataset has raw GPS coordinates in longitude and latitudes,
[09:08] but I want to apply Albers projection to display the points on a flat surface.
[09:14] I could add computed properties in an extension to do this conversion
[09:19] on the fly, but to get the most out of vectorized plots,
[09:24] I'll add them as stored properties instead.
[09:28] Stored properties allows Swift Charts to access the x and y values
[09:33] for all data points with a constant memory offset
[09:37] instead of calling the getter for every data point.
[09:43] The new PointPlot API takes an entire collection of data to plot.
[09:52] For the x and y values of all the points in the plot,
[09:56] I can use the same .value syntax with a label,
[10:01] And a KeyPath to the stored properties x and y of the DataPoint structure.
[10:08] If you've used SwiftUI before, you might have already used KeyPaths.
[10:13] Using KeyPaths lets Swift Charts style all the points
[10:17] without iterating over the dataset.
[10:21] Modifiers for vectorized plots take keyPaths as well.
[10:26] With symbolSize, I make the size of each point represent its solar panel capacity.
[10:32] And similarly, I use a key path to the solar panel's axis type
[10:37] to customize the color of each point.
[10:41] All other modifiers that are often used for homogenous modification
[10:46] support a key path parameter, too.
[10:51] My app looks stunning in Apple Vision Pro with spatial computing.
[10:56] The vectorized plot on my left animates smoothly,
[11:00] and all the charts on my dashboard update simultaneously
[11:04] when I scrub through the bar chart.
[11:09] With pinch and drag, I can get a closer look at the vectorized plot we just added
[11:15] to learn more about each solar panel installation
[11:19] and glance over the normal distribution plot that we created earlier.
[11:25] That's vectorized plots.
[11:27] Now you might be wondering how Vectorized plots and Marks complement each other.
[11:34] Use Vectorized Plots for larger datasets where the entire plot is customized
[11:40] with the same modifiers and properties.
[11:45] Use the Mark API when you have fewer data points,
[11:49] but need to customize each element with individual mark types and modifiers,
[11:55] or if you need complex layering with zIndex.
[12:02] When using vectorized plots, you can help Swift Charts
[12:06] reduce the number of style alternation
[12:09] by grouping the collection of data by the style you'll use for them.
[12:14] Avoiding other computations during rendering can help too,
[12:19] such as by converting computed properties to stored properties.
[12:26] If you already know the few distinct styles you'll use,
[12:29] or the over all bounds of the chart, specifying them will render your Charts
[12:35] more efficiently.
[12:37] And lastly, it's common for some style customizations to be unnoticeable
[12:42] with larger amount of datapoints, so you can skip those entirely
[12:47] to make your chart even more performant.
[12:51] That's the new vectorized and function plots in Swift Charts.
[12:57] Try out these new features to take your visualizations to the next level.
[13:02] And download the Sample Project to check out more examples of function plots,
[13:07] including how you can add interactions to them.
[13:12] If you are new to Swift Charts, check out previous talks to get started.
[13:18] Thank you, and I look forward to what you'll plot next.

## Code

### 1:43 - Histogram that shows distribution of capacity density

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=103)

```swift
Chart {
  ForEach(bins) { bin in
    BarMark(
      x: .value("Capacity density", bin.range),
      y: .value("Probability", bin.probability)
    )
  }
}
```

### 2:18 - Visualize function with LinePlot​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=138)

```swift
Chart {
  LinePlot(
    x: "Capacity density", y: "Probability"
  ) { x in // (Double) -> Double
    normalDistribution(
      x,
      mean: mean, 
      standardDeviation: standardDeviation
    )
  }
}
```

### 3:36 - Customize function plot with modifiers

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=216)

```swift
Chart {
  LinePlot(
    x: "Capacity density", y: "Probability"
  ) { x in
    normalDistribution(x, ...)
  }
  .foregroundStyle(.gray
}
```

### 3:57 - Visualize area under a curve with AreaPlot​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​​

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=237)

```swift
Chart {
  AreaPlot(
    x: "Capacity density", y: "Probability"
  ) { x in
    normalDistribution(x, ...)
  }
  .foregroundStyle(.gray)
  .opacity(0.2)
}
```

### 4:21 - Visualize area between curves with AreaPlot

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=261)

```swift
Chart {
  AreaPlot(
    x: "x", yStart: "cos(x)", yEnd: "sin(x)"
  ) { x in
    (yStart: cos(x / 180 * .pi),
     yEnd: sin(x / 180 * .pi))
  }
}
```

### 4:59 - Specify domain for function plots

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=299)

```swift
Chart {
  AreaPlot(
    x: "x", yStart: "cos(x)", yEnd: "sin(x)"
  ) { x in
    (yStart: cos(x / 180 * .pi),
     yEnd: sin(x / 180 * .pi))
  }
}
.chartXScale(domain: -315...225)
.chartYScale(domain: -5...5)
```

### 5:18 - Specify sampling domain for function plots

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=318)

```swift
Chart {
  AreaPlot(
    x: "x", yStart: "cos(x)", yEnd: "sin(x)",
    domain: -135...45
  ) { x in
    (yStart: cos(x / 180 * .pi),
     yEnd: sin(x / 180 * .pi))
  }
}
.chartXScale(domain: -315...225)
.chartYScale(domain: -5...5)
```

### 5:55 - Visualize parametric functions

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=355)

```swift
Chart {
  LinePlot(
    x: "x", y: "y", t: "t", domain: -.pi ... .pi
  ) { t in
    let x = sqrt(2) * pow(sin(t), 3)
    let y = cos(t) * (2 - cos(t) - pow(cos(t), 2))
    return (x, y)
  }
}
.chartXScale(domain: -3...3)
.chartYScale(domain: -4...2)
```

### 6:40 - Use Double.nan to represent no value

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=400)

```swift
Chart {
  LinePlot(x: "x", y: "1 / x") { x in
    guard x != 0 else {
      return .nan
    }
    return 1 / x
  }
}
.chartXScale(domain: -10...10)
.chartYScale(domain: -10...10)
```

### 7:43 - Highly customized Chart

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=463)

```swift
Chart {
  ForEach(model.data) {
    if $0.capacityDensity > 0.0001 {
      RectangleMark(
        x: .value("Longitude", $0.x),
        y: .value("Latitude", $0.y)
      )
      .foregroundStyle(by: .value("Axis type", $0.axisType))
    } else {
      PointMark(
        x: .value("Longitude", $0.x),
        y: .value("Latitude", $0.y)
      )
      .opacity(0.5)
    }
  }
}
```

### 8:00 - Homogeneously styled Chart

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=480)

```swift
Chart {
  ForEach(model.data) {
    RectangleMark(
      x: .value("Longitude", $0.x),
      y: .value("Latitude", $0.y)
    )
    .foregroundStyle(by: .value("Axis type", $0.panelAxisType))
    .opacity($0.capacityDensity)
  }
}
```

### 8:23 - Vectorized plot for homogeneously styled chart

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=503)

```swift
Chart {
  RectanglePlot(
    model.data,
    x: .value("Longitude", \.x),
    y: .value("Latitude", \.y)
  )
  .foregroundStyle(by: .value("Axis type", \.panelAxisType))
  .opacity(\.capacityDensity)
}
```

### 9:42 - Vectorized point plot API

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=582)

```swift
Chart {
  PointPlot(
    model.data,
    x: .value("Longitude", \.x),
    y: .value("Latitude", \.y)
  )
}
```

### 10:26 - Vectorized plot modifiers

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10155/?time=626)

```swift
Chart {
  PointPlot(
    model.data,
    x: .value("Longitude", \.x),
    y: .value("Latitude", \.y)
  )
  .symbolSize(by: .value("Capacity", \.capacity))
  .foregroundStyle(
    by: .value("Axis type", \.panelAxisType)
  )
}
```
