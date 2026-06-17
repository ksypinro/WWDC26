---
source_url: "https://developer.apple.com/videos/play/wwdc2025/313/"
video_id: "wwdc2025-313"
title: "Bring Swift Charts to the third dimension"
year: 2025
fetched_at: "2026-06-17T14:42:20+00:00"
---

# Bring Swift Charts to the third dimension

## Title

Bring Swift Charts to the third dimension

## Description

Learn how to bring your 2D Swift Charts to the third dimension with Chart3D and visualize your data sets from completely new perspectives. Plot your data in 3D, visualize mathematical surfaces, and customize everything from the camera to the materials to make your 3D charts more intuitive and delightful. To get the most out of this session, we recommend being familiar with creating 2D Swift Charts.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/313/5/01490c3f-6737-43db-b2fb-f3ccfb1e824c/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 114 | [Open](https://developer.apple.com/videos/play/wwdc2025/313/?time=0) |
| 1:54 | Plotting in 3D | 114 | 305 | [Open](https://developer.apple.com/videos/play/wwdc2025/313/?time=114) |
| 5:05 | Surface plot | 305 | 423 | [Open](https://developer.apple.com/videos/play/wwdc2025/313/?time=305) |
| 7:03 | Customization | 423 | 677 | [Open](https://developer.apple.com/videos/play/wwdc2025/313/?time=423) |

## Resources

- [Swift Charts updates](https://developer.apple.com/documentation/Updates/SwiftCharts)
- [Swift Charts](https://developer.apple.com/documentation/Charts)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/313/5/01490c3f-6737-43db-b2fb-f3ccfb1e824c/downloads/wwdc2025-313_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/313/5/01490c3f-6737-43db-b2fb-f3ccfb1e824c/downloads/wwdc2025-313_sd.mp4?dl=1)

## Related Video Links

- **WWDC24**: [Swift Charts: Vectorized and function plots](https://developer.apple.com/videos/play/wwdc2024/10155)
- **WWDC22**: [Design an effective chart](https://developer.apple.com/videos/play/wwdc2022/110340)
- **WWDC22**: [Design app experiences with charts](https://developer.apple.com/videos/play/wwdc2022/110342)

## Summary

### 0:00 - Introduction

Swift Charts supports 3D charts in iOS, macOS, and visionOS 26. Create 3D visualizations that enable people to explore data from new perspectives.

### 1:54 - Plotting in 3D

Making a 3D chart is similar to the approach to make 2D charts. Explore how a single 3D chart can represent multiple perspectives of 2D charts. Build a 3D scatter plot with PointMark and Chart3D. 3D charts are interactive and can be rotated to reveal different insights, like clusters of data. Many Marks for 2D charts have been reimagined for 3D.

### 5:05 - Surface plot

SurfacePlot plots functions of 2 variables in 3D, creating a continuous surface. Provide an expression that produces a y value in terms of x and z. These surfaces can be simple, like a plane, or more complex with interesting shapes.

### 7:03 - Customization

Swift Charts has modifiers to customize the appearance of 3D charts. Set the viewing angle of the chart with chart3DPose modifier. Specify the 3D behavior of the chart with the chart3DCameraProjection modifier. There are also new foreground styles for Surface Plots. Change the color at points pasted on the angle of the surface at a particular point, or relative height. These techniques, as well as many modifiers from 2D charts, customize 3D charts to be beautiful.

## Transcript

[00:07] Hi, I’m Mike, and I'm an engineer on the System Experience team.
[00:11] Today, I'd like to discuss an exciting new feature in Swift Charts.
[00:16] Swift Charts is a framework for creating approachable and stunning charts.
[00:21] Charts are used across Apple platforms for things like
[00:24] checking the temperature in Weather,
[00:27] showing battery usage in Settings,
[00:30] and graphing mathematical functions in Math Notes.
[00:34] Using the building blocks available in Swift Charts,
[00:37] you can create 2D charts using components such as axis marks,
[00:42] labels, and line plots.
[00:46] But, the plot thickens!
[00:49] New in iOS, macOS, and visionOS 26, Swift Charts now supports 3D charts.
[00:56] That's right, you can now enable people to explore and understand datasets
[01:00] from completely new perspectives.
[01:03] In this session, I'll show how to bring a set of 2D charts to the third dimension
[01:07] by plotting in 3D,
[01:09] I'll cover how surface plots
[01:11] can be used for graphing three-dimensional math functions,
[01:14] and lastly, I'll go over ways you can customize your charts
[01:17] to make them more intuitive and delightful.
[01:20] But first, I have an important announcement:
[01:26] I love penguins!
[01:28] In fact, one of my favorite datasets
[01:30] contains measurements for hundreds of penguins
[01:33] across the Palmer Archipelago in Antarctica.
[01:37] This data includes the beak length,
[01:39] flipper length, and weight of each penguin,
[01:44] and is grouped by the species of penguin: Chinstrap,
[01:49] Gentoo, and Adélie.
[01:54] I'll use Swift Charts to fish for insights in this data,
[01:58] and show how plotting in 3D
[01:59] can help visualize the differences between the penguin species.
[02:03] So, I built a 2D chart here
[02:06] to show the relationship between the flipper lengths
[02:08] and weights of the penguins.
[02:10] PointMark is used to plot each penguin's flipper length and weight,
[02:15] and foregroundStyle colors the points by species,
[02:18] and creates the legend in the corner.
[02:21] This is great, and Swift Charts made it easy to construct a chart.
[02:25] This chart shows that Chinstrap and Adélie penguins
[02:29] have similar flipper lengths and weights,
[02:31] while Gentoo penguins have longer flippers and weigh more.
[02:37] The penguin dataset also includes beak length,
[02:39] so I also made a chart that plots the beak length and weight.
[02:44] This one shows that Chinstrap and Gentoo penguins have similar beak lengths,
[02:48] while Adélie penguins have shorter beaks.
[02:53] Lastly, I made a chart for the beak lengths and flipper lengths,
[02:56] where it seems penguins with longer beaks tend to have longer flippers too.
[03:02] Each of these 2D charts are great,
[03:05] and they provide good insights
[03:06] into the relationships between two properties at a time.
[03:10] However, Swift Charts can now take these charts to the next level,
[03:13] by making a single chart that contains all of this data.
[03:18] And it's called Chart3D.
[03:20] Chart3D takes familiar concepts from 2D charts, such as scatter plots,
[03:25] and brings them into full 3D.
[03:28] To use a 3D chart, I'll change Chart to Chart3D.
[03:35] PointMark works great in Chart3D, and it now takes a Z value.
[03:40] Here, I use the Beak Length.
[03:44] I'll set the Z-axis label to "Beak Length" as well. That's it!
[03:51] With a few lines of code and Chart3D, I can immediately see the differences
[03:55] between the penguin species in a fun and interactive way.
[04:00] I can use simple gestures to rotate the chart to precise angles
[04:04] and see three clusters of data points.
[04:08] I can also view the chart from the sides to compare two properties at a time,
[04:13] similar to if I was viewing the chart in 2D.
[04:17] 3D charts work great when the shape of the data
[04:20] is more important than the exact values.
[04:23] This can happen naturally when the data itself is three-dimensional,
[04:27] especially if it represents a physical position in 3D space.
[04:32] Also, interactivity is key to understanding three-dimensional datasets,
[04:37] so only consider 3D charts if requiring interaction
[04:40] enhances the experience in your app.
[04:43] When it comes to the best representation for your dataset,
[04:46] the choice between 2D and 3D isn't black and white.
[04:51] PointMarks, RuleMarks,
[04:54] and RectangleMarks have all been updated for 3D charts.
[04:59] And now, unique to Chart3D, is SurfacePlot
[05:05] Next, I'll take a deep dive into how SurfacePlot works.
[05:09] SurfacePlot is the three-dimensional extension of LinePlot.
[05:13] It plots a mathematical surface containing up to two variables in three dimensions.
[05:20] The new SurfacePlot API is similar to the LinePlot API.
[05:25] It accepts a closure that takes two doubles, and returns a double.
[05:31] After entering a math expression in the closure,
[05:34] SurfacePlot evaluates the expression for different values of X and Z
[05:39] and creates a continuous surface of the computed Y values.
[05:43] These surfaces can be as intricate, or as simple, as you want.
[05:50] To learn more about function plots via the LinePlot API,
[05:54] check out "Swift Charts: Vectorized and function plots" from WWDC24.
[06:01] You know what? Now that I'm looking at the penguin dataset again,
[06:04] there appears to be a linear relationship
[06:07] between the beak length and flipper length of a penguin, and how much it weighs.
[06:12] That seems like a reasonable guess, but instead of winging it,
[06:15] I can use SurfacePlot to show a linear regression of the data.
[06:20] I've defined a LinearRegression class that estimates a y value
[06:25] based on the independent x and z variables.
[06:29] More specifically, I set the linear regression
[06:32] to estimate the weight of a penguin based on the flipper length and beak length.
[06:38] This linear regression is then used in SurfacePlot
[06:41] to plot the estimated weights as a continuous surface.
[06:47] Great! It does seem like there's a linear relationship in this data.
[06:52] The SurfacePlot shows a positive correlation
[06:55] between the flipper length and weight, and there's a slight positive correlation
[06:59] between the beak length and weight as well.
[07:03] Now, I'll go over some of the great ways
[07:04] to customize the style and behavior of Chart3D.
[07:08] While I was interacting with the penguin dataset earlier,
[07:12] I noticed that changing the angle of the chart
[07:14] also changes the appearance of the data.
[07:18] This angle is great for showing the clusters of data points.
[07:22] While this angle works well for showing a linear relationship.
[07:27] These angles are known as the pose of the chart.
[07:33] It's important to choose an initial pose
[07:35] that provides a good representation for your data.
[07:39] For dynamic data where you don't know the values beforehand,
[07:43] try to choose an initial pose that works well for typical datasets of that type.
[07:50] The pose of the chart is adjusted using the Chart3DPose modifier,
[07:56] and it takes a Chart3DPose.
[08:01] I can set the pose to specific values, such as front,
[08:08] or I can define a custom pose.
[08:11] This initializer takes two parameters:
[08:14] the azimuth, which rotates the chart left and right,
[08:20] and the inclination, which tilts the chart up and down.
[08:27] Next, notice how points near the back of the chart
[08:30] are the same size as points near the front of the chart.
[08:34] This can make it easier to compare sizes and distances across the chart
[08:38] regardless of depth.
[08:41] It's also great for viewing charts from the side,
[08:43] as it effectively turns a 3D chart into a 2D one.
[08:48] This is known as an orthographic camera projection.
[08:53] Chart3D offers two camera projections:
[08:56] orthographic, which is the default behavior, and perspective.
[09:02] With Perspective projection, data points farther away appear smaller,
[09:06] and parallel lines converge.
[09:08] This allows for an immersive experience and can help with depth perception.
[09:15] The camera projection is set using the chart3DCameraProjection modifier.
[09:23] SurfacePlots have a few customization options for the surface styles as well.
[09:29] ForegroundStyle accepts gradients such as LinearGradient or EllipticalGradient,
[09:35] and it supports two new values: heightBased,
[09:39] which colors points on the surface
[09:41] based on the height of the surface at that point,
[09:45] and normalBased, which colors points on the surface
[09:49] based on the angle of the surface at that point.
[09:53] There are many other modifiers available for Chart3D,
[09:57] some of which may be familiar from 2D charts.
[10:00] Use these to customize surface styles, PointMark symbols,
[10:04] the chart domain and axis marks, or the behavior of selection.
[10:09] By combining these view modifiers along with PointMark, RuleMark, RectangleMark,
[10:14] and SurfacePlot, there are all sorts of interesting charts that can be achieved.
[10:19] This is just the tip of the iceberg.
[10:23] And, 3D charts work and look great on Vision Pro,
[10:27] where it's a natural fit for three dimensional data sets!
[10:32] That's some of the new 3D features coming to Swift Charts.
[10:37] Once you've decided 3D is a good representation for your data,
[10:41] try plotting with Chart3D to bring a new level of depth to your charts,
[10:45] and use Swift Charts' customization APIs
[10:48] to design your own approachable and stunning charts.
[10:53] To learn about best practices for incorporating Swift Charts into your apps,
[10:57] check out "Design app experiences with charts" from WWDC22.
[11:04] Thank you. I can't wait to see the types of charts
[11:07] that you bring to the third dimension.

## Code

### 2:03 - A scatterplot of a penguin's flipper length and weight

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=123)

```swift
// A scatterplot of a penguin's flipper length and weight

import SwiftUI
import Charts

struct PenguinChart: View {
  var body: some View {
    Chart(penguins) { penguin in
      PointMark(
        x: .value("Flipper Length", penguin.flipperLength),
        y: .value("Weight", penguin.weight)
      )
      .foregroundStyle(by: .value("Species", penguin.species))
    }
    .chartXAxisLabel("Flipper Length (mm)")
    .chartYAxisLabel("Weight (kg)")
    .chartXScale(domain: 160...240)
    .chartYScale(domain: 2...7)
    .chartXAxis {
      AxisMarks(values: [160, 180, 200, 220, 240]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartYAxis {
      AxisMarks(values: [2, 3, 4, 5, 6, 7]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
  }
}
```

### 2:39 - A scatterplot of a penguin's beak length and weight

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=159)

```swift
// A scatterplot of a penguin's beak length and weight

import SwiftUI
import Charts

struct PenguinChart: View {
  var body: some View {
    Chart(penguins) { penguin in
      PointMark(
        x: .value("Beak Length", penguin.beakLength),
        y: .value("Weight", penguin.weight)
      )
      .foregroundStyle(by: .value("Species", penguin.species))
    }
    .chartXAxisLabel("Beak Length (mm)")
    .chartYAxisLabel("Weight (kg)")
    .chartXScale(domain: 30...60)
    .chartYScale(domain: 2...7)
    .chartXAxis {
      AxisMarks(values: [30, 40, 50, 60]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartYAxis {
      AxisMarks(values: [2, 3, 4, 5, 6, 7]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
  }
}
```

### 2:51 - A scatterplot of a penguin's beak length and flipper length

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=171)

```swift
// A scatterplot of a penguin's beak length and flipper length

import SwiftUI
import Charts

struct PenguinChart: View {
  var body: some View {
    Chart(penguins) { penguin in
      PointMark(
        x: .value("Beak Length", penguin.beakLength),
        y: .value("Flipper Length", penguin.flipperLength)
      )
      .foregroundStyle(by: .value("Species", penguin.species))
    }
    .chartXAxisLabel("Beak Length (mm)")
    .chartYAxisLabel("Flipper Length (mm)")
    .chartXScale(domain: 30...60)
    .chartYScale(domain: 160...240)
    .chartXAxis {
      AxisMarks(values: [30, 40, 50, 60]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartYAxis {
      AxisMarks(values: [160, 180, 200, 220, 240]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
  }
}
```

### 3:28 - A scatterplot of a penguin's flipper length, beak length, and weight

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=208)

```swift
// A scatterplot of a penguin's flipper length, beak length, and weight

import SwiftUI
import Charts

struct PenguinChart: View {
  var body: some View {
    Chart3D(penguins) { penguin in
      PointMark(
        x: .value("Flipper Length", penguin.flipperLength),
        y: .value("Weight", penguin.weight),
        z: .value("Beak Length", penguin.beakLength)
      )
      .foregroundStyle(by: .value("Species", penguin.species))
    }
    .chartXAxisLabel("Flipper Length (mm)")
    .chartYAxisLabel("Weight (kg)")
    .chartZAxisLabel("Beak Length (mm)")
    .chartXScale(domain: 160...240, range: -0.5...0.5)
    .chartYScale(domain: 2...7, range: -0.5...0.5)
    .chartZScale(domain: 30...60, range: -0.5...0.5)
    .chartXAxis {
      AxisMarks(values: [160, 180, 200, 220, 240]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartYAxis {
      AxisMarks(values: [2, 3, 4, 5, 6, 7]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartZAxis {
      AxisMarks(values: [30, 40, 50, 60]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
  }
}
```

### 5:19 - A surface plot showing mathematical functions (x * z)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=319)

```swift
// A surface plot showing mathematical functions

import SwiftUI
import Charts

var SurfacePlotChart: View {
  var body: some View {
    Chart3D {
      SurfacePlot(x: "X", y: "Y", z: "Z") { x, z in
        // (Double, Double) -> Double
        x * z
      }
    }
  }
}
```

### 5:43 - A surface plot showing mathematical functions

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=343)

```swift
// A surface plot showing mathematical functions

import SwiftUI
import Charts

var SurfacePlotChart: View {
  var body: some View {
    Chart3D {
      SurfacePlot(x: "X", y: "Y", z: "Z") { x, z in
        // (Double, Double) -> Double
        (sin(5 * x) + sin(5 * z)) / 2
      }
    }
  }
}
```

### 5:46 - A surface plot showing mathematical functions (-z)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=346)

```swift
// A surface plot showing mathematical functions

import SwiftUI
import Charts

var SurfacePlotChart: View {
  var body: some View {
    Chart3D {
      SurfacePlot(x: "X", y: "Y", z: "Z") { x, z in
        // (Double, Double) -> Double
        -z
      }
    }
  }
}
```

### 6:19 - Present a linear regression of the penguin data

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=379)

```swift
// Present a linear regression of the penguin data

import SwiftUI
import Charts
import CreateML
import TabularData

final class LinearRegression: Sendable {
  let regressor: MLLinearRegressor

  init<Data: RandomAccessCollection>(
    _ data: Data,
    x xPath: KeyPath<Data.Element, Double>,
    y yPath: KeyPath<Data.Element, Double>,
    z zPath: KeyPath<Data.Element, Double>
  ) {
    let x = Column(name: "X", contents: data.map { $0[keyPath: xPath] })
    let y = Column(name: "Y", contents: data.map { $0[keyPath: yPath] })
    let z = Column(name: "Z", contents: data.map { $0[keyPath: zPath] })
    let data = DataFrame(columns: [x, y, z].map { $0.eraseToAnyColumn() })
    regressor = try! MLLinearRegressor(trainingData: data, targetColumn: "Y")
  }

  func callAsFunction(_ x: Double, _ z: Double) -> Double {
    let x = Column(name: "X", contents: [x])
    let z = Column(name: "Z", contents: [z])
    let data = DataFrame(columns: [x, z].map { $0.eraseToAnyColumn() })
    return (try? regressor.predictions(from: data))?.first as? Double ?? .nan
  }
}

let linearRegression = LinearRegression(
  penguins,
  x: \.flipperLength,
  y: \.weight,
  z: \.beakLength
)

struct PenguinChart: some View {
  var body: some View {
    Chart3D {
      ForEach(penguins) { penguin in
        PointMark(
          x: .value("Flipper Length", penguin.flipperLength),
          y: .value("Weight", penguin.weight),
          z: .value("Beak Length", penguin.beakLength),
        )
        .foregroundStyle(by: .value("Species", penguin.species))
      }

      SurfacePlot(x: "Flipper Length", y: "Weight", z: "Beak Length") { flipperLength, beakLength in
        linearRegression(flipperLength, beakLength)
      }
      .foregroundStyle(.gray)
    }
    .chartXAxisLabel("Flipper Length (mm)")
    .chartYAxisLabel("Weight (kg)")
    .chartZAxisLabel("Beak Length (mm)")
    .chartXScale(domain: 160...240, range: -0.5...0.5)
    .chartYScale(domain: 2...7, range: -0.5...0.5)
    .chartZScale(domain: 30...60, range: -0.5...0.5)
    .chartXAxis {
      AxisMarks(values: [160, 180, 200, 220, 240]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartYAxis {
      AxisMarks(values: [2, 3, 4, 5, 6, 7]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartZAxis {
      AxisMarks(values: [30, 40, 50, 60]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
  }
}
```

### 7:50 - Adjust the initial chart pose (Default)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=470)

```swift
// Adjust the initial chart pose

import SwiftUI
import Charts

struct PenguinChart: View {
  @State var pose: Chart3DPose = .default

  var body: some View {
    Chart3D(penguins) { penguin in
      PointMark(
        x: .value("Flipper Length", penguin.flipperLength),
        y: .value("Weight", penguin.weight),
        z: .value("Beak Length", penguin.beakLength)
      )
      .foregroundStyle(by: .value("Species", penguin.species))
    }
    .chart3DPose($pose)
    .chartXAxisLabel("Flipper Length (mm)")
    .chartYAxisLabel("Weight (kg)")
    .chartZAxisLabel("Beak Length (mm)")
    .chartXScale(domain: 160...240, range: -0.5...0.5)
    .chartYScale(domain: 2...7, range: -0.5...0.5)
    .chartZScale(domain: 30...60, range: -0.5...0.5)
    .chartXAxis {
      AxisMarks(values: [160, 180, 200, 220, 240]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartYAxis {
      AxisMarks(values: [2, 3, 4, 5, 6, 7]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartZAxis {
      AxisMarks(values: [30, 40, 50, 60]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
  }
}
```

### 8:02 - Adjust the initial chart pose (Front)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=482)

```swift
// Adjust the initial chart pose

import SwiftUI
import Charts

struct PenguinChart: View {
  @State var pose: Chart3DPose = .front

  var body: some View {
    Chart3D(penguins) { penguin in
      PointMark(
        x: .value("Flipper Length", penguin.flipperLength),
        y: .value("Weight", penguin.weight),
        z: .value("Beak Length", penguin.beakLength)
      )
      .foregroundStyle(by: .value("Species", penguin.species))
    }
    .chart3DPose($pose)
    .chartXAxisLabel("Flipper Length (mm)")
    .chartYAxisLabel("Weight (kg)")
    .chartZAxisLabel("Beak Length (mm)")
    .chartXScale(domain: 160...240, range: -0.5...0.5)
    .chartYScale(domain: 2...7, range: -0.5...0.5)
    .chartZScale(domain: 30...60, range: -0.5...0.5)
    .chartXAxis {
      AxisMarks(values: [160, 180, 200, 220, 240]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartYAxis {
      AxisMarks(values: [2, 3, 4, 5, 6, 7]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartZAxis {
      AxisMarks(values: [30, 40, 50, 60]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
  }
}
```

### 8:09 - Adjust the initial chart pose (Custom)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=489)

```swift
// Adjust the initial chart pose

import SwiftUI
import Charts

struct PenguinChart: View {
  @State var pose = Chart3DPose(
    azimuth: .degrees(20),
    inclination: .degrees(7)
  )

  var body: some View {
    Chart3D(penguins) { penguin in
      PointMark(
        x: .value("Flipper Length", penguin.flipperLength),
        y: .value("Weight", penguin.weight),
        z: .value("Beak Length", penguin.beakLength)
      )
      .foregroundStyle(by: .value("Species", penguin.species))
    }
    .chart3DPose($pose)
    .chartXAxisLabel("Flipper Length (mm)")
    .chartYAxisLabel("Weight (kg)")
    .chartZAxisLabel("Beak Length (mm)")
    .chartXScale(domain: 160...240, range: -0.5...0.5)
    .chartYScale(domain: 2...7, range: -0.5...0.5)
    .chartZScale(domain: 30...60, range: -0.5...0.5)
    .chartXAxis {
      AxisMarks(values: [160, 180, 200, 220, 240]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartYAxis {
      AxisMarks(values: [2, 3, 4, 5, 6, 7]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartZAxis {
      AxisMarks(values: [30, 40, 50, 60]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
  }
}
```

### 9:15 - Adjust the initial chart pose and camera projection

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=555)

```swift
// Adjust the initial chart pose and camera projection

import SwiftUI
import Charts

struct PenguinChart: View {
  @State var pose = Chart3DPose(
    azimuth: .degrees(20),
    inclination: .degrees(7)
  )

  var body: some View {
    Chart3D(penguins) { penguin in
      PointMark(
        x: .value("Flipper Length", penguin.flipperLength),
        y: .value("Weight", penguin.weight),
        z: .value("Beak Length", penguin.beakLength)
      )
      .foregroundStyle(by: .value("Species", penguin.species))
    }
    .chart3DPose($pose)
    .chart3DCameraProjection(.perspective)
    .chartXAxisLabel("Flipper Length (mm)")
    .chartYAxisLabel("Weight (kg)")
    .chartZAxisLabel("Beak Length (mm)")
    .chartXScale(domain: 160...240, range: -0.5...0.5)
    .chartYScale(domain: 2...7, range: -0.5...0.5)
    .chartZScale(domain: 30...60, range: -0.5...0.5)
    .chartXAxis {
      AxisMarks(values: [160, 180, 200, 220, 240]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartYAxis {
      AxisMarks(values: [2, 3, 4, 5, 6, 7]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
    .chartZAxis {
      AxisMarks(values: [30, 40, 50, 60]) {
        AxisTick()
        AxisGridLine()
        AxisValueLabel()
      }
    }
  }
}
```

### 9:24 - Customize the surface styles for a sinc function

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=564)

```swift
// Customize the surface styles for a sinc function

import SwiftUI
import Charts

struct SurfacePlotChart: View {
  var body: some View {
    Chart3D {
      SurfacePlot(x: "X", y: "Y", z: "Z") { x, z in
        let h = hypot(x, z)
        return sin(h) / h
      }
    }
    .chartXScale(domain: -10...10, range: -0.5...0.5)
    .chartZScale(domain: -10...10, range: -0.5...0.5)
    .chartYScale(domain: -0.23...1, range: -0.5...0.5)
  }
}
```

### 9:29 - Customize the surface styles for a sinc function (EllipticalGradient)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=569)

```swift
// Customize the surface styles for a sinc function

import SwiftUI
import Charts

struct SurfacePlotChart: View {
  var body: some View {
    Chart3D {
      SurfacePlot(x: "X", y: "Y", z: "Z") { x, z in
        let h = hypot(x, z)
        return sin(h) / h
      }
      .foregroundStyle(EllipticalGradient(colors: [.red, .orange, .yellow, .green, .blue, .indigo, .purple]))
    }
    .chartXScale(domain: -10...10, range: -0.5...0.5)
    .chartZScale(domain: -10...10, range: -0.5...0.5)
    .chartYScale(domain: -0.23...1, range: -0.5...0.5)
  }
}
```

### 9:38 - Customize the surface styles for a sinc function (heightBased)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=578)

```swift
// Customize the surface styles for a sinc function

import SwiftUI
import Charts

struct SurfacePlotChart: View {
  var body: some View {
    Chart3D {
      SurfacePlot(x: "X", y: "Y", z: "Z") { x, z in
        let h = hypot(x, z)
        return sin(h) / h
      }
      .foregroundStyle(.heightBased)
    }
    .chartXScale(domain: -10...10, range: -0.5...0.5)
    .chartZScale(domain: -10...10, range: -0.5...0.5)
    .chartYScale(domain: -0.23...1, range: -0.5...0.5)
  }
}
```

### 9:47 - Customize the surface styles for a sinc function (normalBased)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/313/?time=587)

```swift
// Customize the surface styles for a sinc function

import SwiftUI
import Charts

struct SurfacePlotChart: View {
  var body: some View {
    Chart3D {
      SurfacePlot(x: "X", y: "Y", z: "Z") { x, z in
        let h = hypot(x, z)
        return sin(h) / h
      }
      .foregroundStyle(.normalBased)
    }
    .chartXScale(domain: -10...10, range: -0.5...0.5)
    .chartZScale(domain: -10...10, range: -0.5...0.5)
    .chartYScale(domain: -0.23...1, range: -0.5...0.5)
  }
}
```
