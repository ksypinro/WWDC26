---
source_url: "https://developer.apple.com/videos/play/wwdc2024/10195/"
video_id: "wwdc2024-10195"
title: "Go further with Swift Testing"
year: 2024
fetched_at: "2026-06-17T14:50:19+00:00"
---

# Go further with Swift Testing

## Title

Go further with Swift Testing

## Description

Learn how to write a sweet set of (test) suites using Swift Testing's baked-in features. Discover how to take the building blocks further and use them to help expand tests to cover more scenarios, organize your tests across different suites, and optimize your tests to run in parallel.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2024/10195/4/7FBA1EC9-FB05-46DA-852F-C090FB5A53E6/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 36 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=0) |
| 0:36 | Why we write tests | 36 | 51 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=36) |
| 0:51 | Challenges in testing | 51 | 81 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=51) |
| 1:21 | Writing expressive code | 81 | 95 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=81) |
| 1:35 | Expectations | 95 | 238 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=95) |
| 3:58 | Required expectations | 238 | 269 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=238) |
| 4:29 | Tests with known issues | 269 | 354 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=269) |
| 5:54 | Custom test descriptions | 354 | 443 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=354) |
| 7:23 | Parameterized testing | 443 | 767 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=443) |
| 12:47 | Organizing tests | 767 | 778 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=767) |
| 12:58 | Test suites | 778 | 813 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=778) |
| 13:33 | The tag trait | 813 | 1238 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=813) |
| 20:38 | Xcode Cloud support | 1238 | 1269 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=1238) |
| 21:09 | Testing in parallel | 1269 | 1296 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=1269) |
| 21:36 | Parallel testing basics | 1296 | 1466 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=1296) |
| 24:26 | Asynchronous conditions | 1466 | 1592 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=1466) |
| 26:32 | Wrap up | 1592 | 1636 | [Open](https://developer.apple.com/videos/play/wwdc2024/10195/?time=1592) |

## Resources

- [Swift Testing vision document](https://github.com/apple/swift-testing/blob/main/Documentation/Vision.md)
- [Swift Testing GitHub repository](https://github.com/apple/swift-testing)
- [Running tests and interpreting results](https://developer.apple.com/documentation/Xcode/running-tests-and-interpreting-results)
- [Adding tests to your Xcode project](https://developer.apple.com/documentation/Xcode/adding-tests-to-your-xcode-project)
- [Swift Testing](https://developer.apple.com/documentation/Testing)
- [Forum: Developer Tools & Services](https://developer.apple.com/forums/topics/developer-tools-and-services?cid=vf-a-0010)
- [Improving code assessment by organizing tests into test plans](https://developer.apple.com/documentation/Xcode/organizing-tests-to-improve-feedback)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10195/4/7FBA1EC9-FB05-46DA-852F-C090FB5A53E6/downloads/wwdc2024-10195_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10195/4/7FBA1EC9-FB05-46DA-852F-C090FB5A53E6/downloads/wwdc2024-10195_sd.mp4?dl=1)

## Related Video Links

- **WWDC24**: [Meet Swift Testing](https://developer.apple.com/videos/play/wwdc2024/10179)
- **WWDC21**: [Meet async/await in Swift](https://developer.apple.com/videos/play/wwdc2021/10132)

## Summary

Not available on page

## Transcript

[00:07] Hi I’m Jonathan and I’m part of the Swift Testing team.
[00:11] My colleague Dorothy and I,
[00:12] are here to walk you through some of the powerful features in Swift Testing
[00:16] that will elevate your test development to the next level.
[00:19] Swift Testing is a modern, open-source testing library for Swift
[00:23] powerful and expressive capabilities.
[00:26] It's included with Xcode 16.
[00:29] If you haven’t already,
[00:30] watch “Meet Swift Testing” to learn about the building blocks of Swift Testing.
[00:35] Testing is a crucial step in the development process.
[00:38] It helps surface issues before your code reaches your users
[00:42] and gives you confidence that you’re shipping a quality product.
[00:45] However, you may run into challenges as you maintain your project's
[00:48] ever-growing collection of tests.
[00:51] Tests document and enforce the behavior of your code.
[00:55] The more complex your code gets,
[00:57] the more critical it is that your tests are easy to read and understand.
[01:01] It takes a lot of thought and effort
[01:03] to cover all possible edge cases in your code.
[01:06] Organizing and relating a large collection of tests can be a complex task,
[01:11] and hidden dependencies between your tests
[01:13] may make them fragile and prone to unexpected failures.
[01:17] To get us started, here’s Dorothy.
[01:19] The readability of your tests is important.
[01:22] Readable tests are easier to work with,
[01:24] and make test failures more understandable
[01:26] especially as your code gets more and more complex.
[01:30] Swift Testing includes several features
[01:32] that can help you write clear, expressive tests.
[01:36] Expectations are how you validate
[01:37] that your code is behaving as expected in Swift Testing.
[01:41] They leverage Swift language features and syntax
[01:43] to provide a highly expressive and concise interface.
[01:47] Here are some examples of expectations
[01:49] with simple expressions that evaluate to true or false.
[01:53] However, the expect macro is much more powerful
[01:56] and can handle even more complicated validations.
[02:00] Error handling is often less tested
[02:02] but is an important part of the user’s experience.
[02:05] You want to make sure your code fails gracefully in the face of invalid input
[02:09] and unexpected conditions.
[02:11] The expect throws macro make this workflow much easier
[02:14] by building on expectations.
[02:17] When you’re testing your code's happy path
[02:19] and are expecting a throwing function to return successfully,
[02:22] just call it inside your test.
[02:24] If the function does end up throwing an error, the test will fail.
[02:28] If the function runs successfully and returns a value,
[02:31] you can use an expectation to verify that it’s what you're expecting it to be.
[02:36] On the other hand, to verify failure cases behave as intended,
[02:41] you need to catch, and examine the error, thrown by the function.
[02:45] You could add your own do catch statement around the code and examine the error,
[02:50] but it's pretty wordy, and if an error is not thrown,
[02:53] this code won't let you know that things went terribly right.
[02:57] Swift Testing is here to help with the expect throws macro.
[03:01] Instead of manually writing your own do catch statement,
[03:04] the expect throws macro does the hard work for you.
[03:07] If the brew function throws an error, then this test passes.
[03:11] If no error was thrown, the test fails.
[03:16] If you want to check that a particular type of error is thrown,
[03:19] you can pass that type instead of any Error.
[03:22] Now this test will fail if no error is thrown,
[03:24] or, if any error is thrown that isn't an instance of BrewingError.
[03:29] To take it one step further,
[03:31] you can be even more thorough and validate that a specific error is thrown.
[03:36] For the most complex cases,
[03:38] you can also customize the validation performed by the expect throws macro.
[03:43] You can customize your error validation
[03:45] to check for specific types or cases of errors,
[03:48] whether associated values or properties are correct,
[03:51] or whatever else you need to do to ensure the error your code threw
[03:54] was the right one for the job.
[03:57] In the “Meet Swift Testing” session,
[03:58] Stuart introduced the concept of required expectations.
[04:03] As a quick reminder, any regular expectation, including throwing ones,
[04:07] can be made into a required expectation.
[04:11] In cases where you’re validating an optional value,
[04:14] you can use a required expectation to document the control flow.
[04:19] It doesn’t make sense to examine a value that ended up being nil,
[04:23] so adding a required expectation lets you end your test early
[04:26] if there's nothing left to do.
[04:29] Next, let’s go over how to document known errors in your test
[04:32] using the withKnownIssue function.
[04:35] Triaging test failures is a time-consuming process.
[04:39] When you cannot immediately fix a failing test,
[04:42] or if it’s failing due to factors outside of your control,
[04:45] the failure can add noise to your test results
[04:47] that obscures real customer-facing problems.
[04:51] This test is checking that a soft serve ice cream machine
[04:53] can make an ice cream cone,
[04:55] but it looks like the machine is out of service right now
[04:57] and the test is failing as a result.
[05:00] It may be a while before the mechanic can fix the machine.
[05:05] While you're waiting for them to arrive,
[05:07] your first intuition may be to use the disabled trait on this test.
[05:11] However, withKnownIssue is a better option in this case.
[05:15] The test will continue to run and you will be notified of compilation errors.
[05:20] If the function returns an error,
[05:21] the test’s results will not count towards a test failure,
[05:25] as this failure is expected.
[05:27] Instead, the test will be surfaced as an expected failure in the results.
[05:32] When the issue is fixed and an error is no longer thrown, you'll be notified,
[05:36] and you can go ahead and remove the withKnownIssue call
[05:39] and run the test normally again.
[05:42] Your test may also perform multiple checks.
[05:45] In this case, you can just wrap the failing function in withKnownIssue
[05:49] and allow the rest of your validations to run.
[05:52] The last topic in this section I want to cover is custom test descriptions.
[05:57] In a perfect world, all of your tests pass all of the time
[06:01] and the ice cream machine is always working, of course.
[06:04] In the real world, tests do fail.
[06:07] Custom test descriptions can help you see at a glance what's going on inside a test
[06:12] and can help guide you to a solution when something is wrong.
[06:16] When working with simple enumerations,
[06:18] the default description is usually succinct and straightforward.
[06:23] However, more complex types like structures and classes
[06:27] can produce a lot more noise because their descriptions, by default,
[06:30] include a lot of extra data that may not be useful during testing.
[06:36] These values show up in Xcode with a lot of information.
[06:40] The information is accurate,
[06:42] but it can be hard to find the important bits
[06:44] that distinguish one value from another.
[06:47] In this case, you may want to give each one a concise test description
[06:51] without affecting production code.
[06:54] You can make your type conform
[06:55] to the CustomTestStringConvertible protocol
[06:58] which lets you provide a tailored, test-specific description.
[07:02] Now you'll get a much more readable
[07:04] and descriptive value in both the test navigator
[07:06] and the test report!
[07:08] We covered handling thrown errors, ending a test early with required expectations,
[07:13] handling known issues, and making test output more readable.
[07:17] Your tests are now ready to handle anything you throw at them!
[07:21] Now back to Jonathan.
[07:23] As we mentioned earlier,
[07:24] one of the challenges in preserving your code’s quality
[07:27] is covering all its edge cases:
[07:29] those bits of complex functionality
[07:32] that rarely happen in your day to day testing.
[07:35] It’s good practice to run your tests
[07:37] under various conditions to ensure you catch edge cases,
[07:40] but this previously took lots of time
[07:42] and writing a separate test for every possible variation
[07:46] is a maintenance nightmare.
[07:48] With Swift Testing, you can easily run a single test function
[07:51] with many different arguments.
[07:54] Let me show you what I mean:
[07:56] this enumeration lists various ice cream flavors
[07:59] and you can check if a particular flavor contains nuts.
[08:02] The containsNuts property needs test coverage
[08:05] for every case in the enumeration.
[08:08] Swift Testing’s parameterized testing
[08:10] makes adding that test coverage a piece of cake.
[08:14] This test function checks whether or not one of the cases in the enumeration
[08:18] vanilla, in this case contains nuts.
[08:21] You could write a separate test function for each case in the enumeration,
[08:25] but that's a lot of code.
[08:27] It would be easy to accidentally check for the wrong value
[08:31] after copying and pasting the same function so many times.
[08:35] Instead, you really only need one or two test functions here.
[08:39] After all, the logic of the tests is the same
[08:41] except for a single input value.
[08:44] And that's what a parameterized test is:
[08:46] A test that takes one or more parameters.
[08:49] When the test function runs,
[08:51] Swift Testing automatically splits it up
[08:53] into separate test cases:
[08:55] one per argument.
[08:58] These test cases are entirely independent of each other
[09:01] and are able to run in parallel.
[09:03] This means less time is needed to test them all
[09:06] all than would be needed with a for loop or separate test functions.
[09:09] Xcode supports re-running individual test cases of a test function,
[09:14] when the type of input conforms to Codable.
[09:16] This allows you to retry individual failing test cases
[09:20] without needing to re-run other test cases that have run successfully.
[09:24] Let's walk through how to parameterize our test function in more detail.
[09:29] You might start by writing a test function that loops over
[09:31] all the cases in the enumeration and tests each one.
[09:35] This function works, but we can improve it.
[09:39] One problem jumps out:
[09:40] If this test function fails for one of the values in the array,
[09:44] it will stop execution and won't test subsequent arguments.
[09:47] It may be unclear which value failed,
[09:50] and you won't get the coverage you want.
[09:53] You can move the inputs up and pass them to the test attribute
[09:56] instead of iterating over them inside the test function.
[09:59] When a collection is passed to the Test attribute for parameterization
[10:03] the testing library will pass each element in the collection,
[10:06] one, at at time, to the test function as its first and only argument.
[10:10] Then, if the test fails for one of these arguments,
[10:13] the corresponding diagnostics
[10:15] will clearly indicate which inputs need your attention.
[10:18] You're almost done!
[10:20] If you add a second function that tests those flavors that do contain nuts,
[10:24] you'll have 100% code coverage for this enumeration.
[10:27] And it's easy to add new test cases if you expand the enumeration in the future.
[10:33] That example looked at the cases of an enumeration,
[10:36] but parameterized test functions can also accept many other kinds of input.
[10:40] Any sendable collection, including arrays, dictionaries, ranges, and more
[10:45] can be passed to the test attribute.
[10:48] Test Cases along with their arguments are displayed in both the test navigator
[10:52] where each argument will get its own run button, and a test report,
[10:56] where you’ll get a rich information view for failed parameterized tests.
[11:00] So far, you've learned how to write parameterized tests with 1 input,
[11:04] but what if you need to pass more?
[11:07] Test functions in Swift Testing can accept multiple inputs,
[11:11] and you can add another argument to this test
[11:13] by simply appending it after the first argument.
[11:16] Every element from the first collection is passed
[11:18] as the first argument to the test function,
[11:21] and every element from the second collection
[11:22] is passed as the second argument.
[11:25] All combinations of elements from these two collections are automatically tested.
[11:30] Being able to test every combination in a single test function
[11:34] is a powerful way to improve your test coverage!
[11:37] To help visualize just how powerful, let’s consider two arrays of arguments,
[11:42] raw ingredients and the foods you can make with them.
[11:45] A test function with two arguments will test every possible combination,
[11:48] sixteen in total.
[11:50] You might find yourself taste testing some strange pairings.
[11:54] I like egg salad and omurice as much as the next engineer,
[11:57] but help me out here what are lettuce fries?
[12:01] And that was just four values in each array.
[12:03] As you add more inputs to the two sets,
[12:06] the number of test cases will grow and grow and grow, exponentially!
[12:11] To help control this exponential growth,
[12:14] test functions accept a maximum of two collections.
[12:17] You can also use the Swift standard library's zip function
[12:20] to match up pairs of inputs that should go together.
[12:24] Instead of testing every combination of raw ingredient and final dish.
[12:28] Call zip and they'll be paired up.
[12:31] Zip will produce a sequence of tuples,
[12:33] where each element from your first collection
[12:35] is paired with its corresponding element
[12:37] in your second collection, and nothing else.
[12:40] Now you've got the tools you need
[12:41] to expand your test coverage with parameterized testing!
[12:44] Back to Dorothy to talk about organizing test.
[12:48] With all these new features to help you write more tests,
[12:51] you need strategies to manage them.
[12:53] Let’s go over the tools Swift Testing provides to organize your tests.
[12:58] To recap, suites are types containing test functions.
[13:02] Their functionality can be documented with traits, such as, a display name.
[13:07] New in Swift Testing, suites can now contain other suites
[13:11] to give you more flexibility in organizing tests.
[13:14] This is a pretty, sweet set of tests but it’s not organized very clearly.
[13:19] The test suite includes tests
[13:20] for warm desserts, and tests for cold desserts.
[13:24] By adding sub suites, you can reflect this organization in the tests themselves,
[13:28] and make relationships between these groups of tests, more obvious.
[13:33] Tags are another trait that help you organize your tests.
[13:36] A complex package or project may contain hundreds or thousands of tests and suites.
[13:41] You probably have multiple test suites covering different parts of your code.
[13:46] Although they're not directly connected,
[13:48] some subset of your tests may share common characteristics.
[13:52] In this example, some tests involve foods that are caffeinated,
[13:56] and some involve foods that are chocolatey.
[13:59] In this case, tags can help you associate these tests across the two suites.
[14:04] Keep in mind: Tags are not a replacement for test suites.
[14:07] Suites impose structure on test functions at the source level,
[14:10] while tags help you associate tests from different files,
[14:14] suites and targets that share something in common.
[14:17] That's tags in a nutshell but how do you declare a tag and add it to a test?
[14:23] All of these drinks contain caffeine, as does any espresso brownie worth eating.
[14:28] You can create a caffeinated tag
[14:29] to relate these tests even though they exist in separate suites.
[14:34] First, extend the Tag type,
[14:35] and declare a static variable with the name caffeinated.
[14:39] The variable needs to be an instance of Tag.
[14:42] And the secret ingredient:
[14:44] Add the tag attribute to the variable to make it usable as a tag in your tests.
[14:50] Now that you've created the tag, you can add it to these tests.
[14:54] You can add it at the suite level for DrinkTests
[14:56] because all the drinks used in those tests are caffeinated,
[14:59] and tests inherit tags from their suites.
[15:02] Then, you can add it to espressoBrownieTexture.
[15:06] It's the only caffeinated food in DessertTests,
[15:08] so you wouldn't want to add it to the entire DessertTests suite.
[15:13] Suites and tests can also have multiple tags.
[15:16] For example, while mocha and espresso brownies are both caffeinated,
[15:21] they're also both made with chocolate!
[15:24] You can create a chocolatey tag and add it to those two tests.
[15:28] Tests are grouped together by tags in the test navigator
[15:31] and allow you to run tests that have specific tags.
[15:34] Let's take a tour and see how you can use your tags in Xcode 16.
[15:39] The test navigator has several new features
[15:41] to help you work with tagged tests.
[15:43] By default, the navigator shows tests
[15:46] organized by their location in your source code.
[15:49] I've been busy perfecting my top-secret hot sauce recipe,
[15:52] and I want to improve my test coverage for code that uses it.
[15:55] These are the tests I've already written.
[15:58] I'm going to use the filter field at the bottom of the test navigator
[16:01] to find tests related to my hot sauce.
[16:04] As I start typing, Xcode will suggest tags
[16:06] based on the ones available in my project.
[16:09] Xcode is now surfacing a few tag suggestions, like seasonal,
[16:13] spicy, and street food.
[16:15] I’ll continue typing to narrow down my results.
[16:19] By default, the filter field matches the tests’ display and function names.
[16:23] That’s why tests like Spice blend in gingerbread cookies
[16:26] and Spinach and artichoke dip ratio are showing up.
[16:30] Xcode is also suggesting tests
[16:32] that do not have any words highlighted in their names.
[16:35] That's because they have tags that match what I've typed.
[16:39] When I click spicy in the suggestions popover,
[16:41] The Test Navigator will convert what I typed into a tag filter
[16:45] which will remove all tests that don’t have that tag.
[16:48] Now the test navigator is showing me only tests with the spicy tag.
[16:52] The test navigator can also group tests by their tags.
[16:56] I can switch to this view
[16:57] by clicking on the tag icon at the top of the test navigator.
[17:01] I'll remove the tag filter
[17:02] so all the tags in my project will show up in the results.
[17:06] This view gives me a convenient way to run my tests.
[17:09] Like the hierarchy view,
[17:11] I can click the play button beside any tag to run all tests with this tag.
[17:16] As I’m developing,
[17:17] I can run my hot sauce-related tests and get quick feedback on my changes.
[17:22] In addition to running these tests manually
[17:24] you can save these tag preferences to your test plan
[17:27] using the redesigned test plan editor!
[17:30] I've created a new test plan that includes a core set of reliable tests
[17:34] so I can quickly catch any bugs I might introduce as I make changes.
[17:38] This test plan includes all of my test targets.
[17:41] I can switch to the new test plan by selecting its name, Core Food,
[17:45] from the list of test plans in the test navigator.
[17:49] Then, I'll open the test plan editor
[17:50] by clicking its name directly in the test navigator.
[17:54] I’ll expand my unit test target to view all my tests.
[17:58] I'll also hide the navigator to give myself a bit more room to look around.
[18:02] As a reminder: a test plan can reference one or more test targets,
[18:06] and the test plan editor lets you organize tests across all of those targets.
[18:11] The tags for each suite and tests are displayed in the right-hand column.
[18:16] I can choose which tests to include or exclude
[18:18] by specifying tags in these fields at the top of the test plan editor.
[18:23] Suppose I want to update this test plan to run all my core tests
[18:26] except for those with the seasonal tag.
[18:29] Those tests cover code that is only expected
[18:31] to work at certain times of the year,
[18:33] so I don't want them to always run.
[18:36] I can exclude tests with the seasonal tag
[18:38] by adding that tag in the exclude field.
[18:41] The test plan preview automatically updates to match my changes.
[18:45] Tags that are currently active in the include and exclude fields
[18:49] will be highlighted in purple.
[18:51] Tags that are excluded from the test plan will be crossed out.
[18:55] I'll add another tag to the exclude field,
[18:57] and that will give me some additional filtering options.
[19:01] When my test plan is filtered by more than one tag,
[19:03] Xcode gives me the option to match either all tags or any tags.
[19:07] All tags is the default.
[19:10] In this case, I'll use any tags because I want to exclude all tests
[19:14] tests that have the seasonal or the unreleased tag.
[19:17] Now both tags are highlighted in purple,
[19:20] and both are crossed out
[19:21] because they’re being actively excluded from my test plan.
[19:25] Tags are also a useful tool
[19:26] that helps you analyze your results across entire test targets.
[19:30] This is the test report that was generated
[19:32] after running the test plan we just created.
[19:35] There are quite a few failures,
[19:37] so let’s investigate how the test report can help us
[19:40] fix failures faster with tags.
[19:43] Let’s explore the tests outline screen.
[19:46] Tags now appear in the outline, next to their corresponding suites and tests.
[19:51] We can narrow down the results by using the tags filter.
[19:55] But because I have so many failures,
[19:56] it will be tedious to look through each one.
[20:00] Navigating to the all insights screen,
[20:02] there’s a new section for distribution insights,
[20:05] which surfaces patterns in test failures
[20:07] that have common run destinations, tags, or bugs.
[20:11] This insight is interesting.
[20:13] All of the tests with the spicy tag failed.
[20:16] We can navigate to the details screen by double clicking on the insight row.
[20:21] All the associated failing tests with their failure messages
[20:24] appear in this screen.
[20:26] I recently modified the chili pepper that we use in our secret hot sauce,
[20:30] so that could be the reason all the spicy tests are failing.
[20:34] I’ll review my changes and fix my tests.
[20:37] Xcode Cloud has also been updated to support Swift Testing.
[20:42] Just like in Xcode, you can view the results of your test suites
[20:45] in the Xcode Cloud tab of App Store Connect.
[20:48] This includes details about the traits that have been defined in your tests.
[20:53] When you organize and relate your tests,
[20:55] Xcode can help you gain insight into problems affecting them.
[20:58] Suites and tags make large collections of tests more efficient to navigate
[21:03] and easier to manage.
[21:05] Back to Jonathan to talk about running test in parallel.
[21:09] Now that you have a sizable and manageable test suite,
[21:12] it's time to consider how testing in parallel
[21:14] can keep your tests passing quickly
[21:17] and how to ensure they run reliably in a concurrent environment.
[21:20] Parallel testing is enabled by default in Swift Testing,
[21:23] so you can start taking advantage of these features with no extra code.
[21:28] For the first time, you can run parallel tests on all physical devices,
[21:32] bringing all these great advantages to even more tests!
[21:36] Let’s begin by going over the basics of parallel testing.
[21:39] Tests run one after another in serial testing.
[21:43] If you've used XCTest before, this is how it runs tests by default.
[21:48] This is in contrast to parallel testing, where tests execute concurrently.
[21:53] You gain several advantages when your tests run in parallel.
[21:57] First, execution time will be reduced,
[21:59] which is crucial in CI where every minute counts.
[22:03] This also means a faster turnaround to get your results.
[22:06] Swift Testing runs test functions in parallel by default,
[22:10] regardless of whether they are synchronous or asynchronous.
[22:13] This is a notable difference from XCTest,
[22:16] which only supports parallelization using multiple processes,
[22:19] each running one test at a time.
[22:22] Test functions can be isolated to a global actor like MainActor when needed.
[22:27] Next, the order in which your tests run is randomized.
[22:31] This helps surface hidden dependencies between tests
[22:34] and exposes areas where you may need to make adjustments.
[22:38] Let's look at an example.
[22:39] I have two tests: in the first one, I bake a cupcake,
[22:42] and in the second one I eat it.
[22:45] If these tests always run in order and run one after the other,
[22:48] then I'll always have a cupcake ready for the second test
[22:51] because it was baked in the first test.
[22:53] That wasn't intentional!
[22:55] If the tests run in parallel,
[22:57] then the second test's dependency on the first will be exposed at runtime
[23:01] and I'll be able to fix it.
[23:03] If you’re converting older test code,
[23:04] some of those dependencies may already be baked in.
[23:08] Swift 6 will be able to help you find some of the problems with your existing code
[23:12] as you rewrite it,
[23:13] but others will be harder to find.
[23:15] As your first step, you may just want to convert your code to Swift Testing
[23:19] and come back to address those problems later.
[23:22] You may not be able to fix them all just yet,
[23:24] which is where the .serialized trait can help.
[23:27] The .serialized trait can be added to a test suite
[23:30] to indicate that its tests need to be run serially.
[23:33] These tests will lose the advantages we just discussed,
[23:36] so you should first consider refactoring your test code,
[23:39] whenever possible, to run in parallel.
[23:42] .serialized can also be applied to a parameterized test function
[23:45] to ensure its test cases run one at a time.
[23:48] If applied to a suite that contains another suite,
[23:51] it’s automatically inherited and you don’t need to add it twice.
[23:55] Tests in a suite with the .serialized trait will run one after another.
[23:59] However, Swift is still free to run other unrelated tests
[24:03] in parallel with these serialized tests,
[24:05] so you can still get parallel performance.
[24:08] If necessary, you can run tests serially
[24:11] but we recommend refactoring your tests so they can run in parallel.
[24:15] Parallel testing is on by default when you use Swift Testing
[24:19] and will let your tests run as fast as possible.
[24:22] And Swift 6 can help you find issues with your tests
[24:24] that prevent them from running in parallel.
[24:27] Next, we’ll show you techniques for waiting on asynchronous conditions
[24:30] with Swift Testing.
[24:32] When writing concurrent test code, you can use the same concurrency features in Swift
[24:36] as you would in your production code.
[24:39] await works exactly the same way and will suspend a test
[24:42] allowing other test code to keep the CPU busy while work is pending.
[24:47] Some code, especially older code written in C or Objective-C,
[24:51] uses completion handlers to signal the end of an asynchronous operation.
[24:55] This code will run after the test function returns,
[24:58] and you won't be able to verify the function succeeded.
[25:02] For most completion handlers, Swift provides an async overload
[25:05] automatically that you can use instead.
[25:08] If the code you're testing uses a completion handler
[25:11] and an async overload is NOT available,
[25:13] you can instead use withCheckedContinuation
[25:16] or withCheckedThrowingContinuation
[25:19] to convert it to an expression that can be awaited.
[25:22] For more information about continuations in Swift,
[25:25] watch "Meet async/await in Swift".
[25:28] Another kind of callback is an event handler that may fire more than once.
[25:33] This version of the eat function calls its callback once for each cookie
[25:37] instead of at the end of the whole meal.
[25:40] However, trying to count the number of cookies eaten with a variable
[25:43] will result in a concurrency error in Swift 6
[25:46] because it's unsafe to set a variable this way.
[25:50] If the code you’re testing may invoke a callback more than once
[25:53] and you need to test how many times it is called,
[25:55] you can use a confirmation instead.
[25:58] By default, a confirmation is expected to occur exactly once
[26:02] but you can specify a different expected count.
[26:05] I'm baking and eating 10 delicious cookies,
[26:08] so I expect this event will occur 10 times.
[26:11] You can also specify 0 if the confirmation should never occur during testing.
[26:16] Swift concurrency is a powerful tool in your production code and in your tests.
[26:21] Get faster results by running your tests in parallel,
[26:24] and use async/await, continuations, and confirmations
[26:27] to ensure your test code runs correctly in a concurrent environment.
[26:32] In this session, you learned how Swift Testing can improve your testing workflow.
[26:36] We’ve covered a large range of topics, so let’s do a quick recap!
[26:40] To start, we looked at how Swift Testing’s APIs help you write expressive tests.
[26:46] With parameterization, you can exercise many different cases with a single test.
[26:52] Tools such as suites and tags help you organize and document your test code.
[26:58] And finally, testing in parallel can reduce the time it takes to run your tests
[27:02] and may help identify dependencies between them.
[27:06] Thanks for tuning in
[27:07] Happy testing!

## Code

### 0:01 - Successful throwing function

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=1)

```swift
// Expecting errors

import Testing

@Test func brewTeaSuccessfully() throws {
    let teaLeaves = TeaLeaves(name: "EarlGrey", optimalBrewTime: 4)
    let cupOfTea = try teaLeaves.brew(forMinutes: 3)
}
```

### 0:02 - Validating a successful throwing function

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=2)

```swift
import Testing

@Test func brewTeaSuccessfully() throws {
    let teaLeaves = TeaLeaves(name: "EarlGrey", optimalBrewTime: 4)
    let cupOfTea = try teaLeaves.brew(forMinutes: 3)
    #expect(cupOfTea.quality == .perfect)
}
```

### 0:03 - Validating an error is thrown with do-catch (not recommended)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=3)

```swift
import Testing

@Test func brewTeaError() throws {
    let teaLeaves = TeaLeaves(name: "EarlGrey", optimalBrewTime: 3)

    do {
        try teaLeaves.brew(forMinutes: 100)
    } catch is BrewingError {
        // This is the code path we are expecting
    } catch {
        Issue.record("Unexpected Error")
    }
}
```

### 0:04 - Validating a general error is thrown

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=4)

```swift
import Testing

@Test func brewTeaError() throws {
    let teaLeaves = TeaLeaves(name: "EarlGrey", optimalBrewTime: 4)
    #expect(throws: (any Error).self) {
        try teaLeaves.brew(forMinutes: 200) // We don't want this to fail the test!
    }
}
```

### 0:05 - Validating a type of error

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=5)

```swift
import Testing

@Test func brewTeaError() throws {
    let teaLeaves = TeaLeaves(name: "EarlGrey", optimalBrewTime: 4)
    #expect(throws: BrewingError.self) {
        try teaLeaves.brew(forMinutes: 200) // We don't want this to fail the test!
    }
}
```

### 0:06 - Validating a specific error

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=6)

```swift
import Testing

@Test func brewTeaError() throws {
    let teaLeaves = TeaLeaves(name: "EarlGrey", optimalBrewTime: 4)
    #expect(throws: BrewingError.oversteeped) {
        try teaLeaves.brew(forMinutes: 200) // We don't want this to fail the test!
    }
}
```

### 0:07 - Complicated validations

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=7)

```swift
import Testing

@Test func brewTea() {
    let teaLeaves = TeaLeaves(name: "EarlGrey", optimalBrewTime: 4)
    #expect {
        try teaLeaves.brew(forMinutes: 3)
    } throws: { error in
        guard let error = error as? BrewingError,
              case let .needsMoreTime(optimalBrewTime) = error else {
            return false
        }
        return optimalBrewTime == 4
    }
}
```

### 0:08 - Throwing expectation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=8)

```swift
import Testing

@Test func brewAllGreenTeas() {
  #expect(throws: BrewingError.self) {
    brewMultipleTeas(teaLeaves: ["Sencha", "EarlGrey", "Jasmine"], time: 2)
  }
}
```

### 0:09 - Required expectations

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=9)

```swift
import Testing

@Test func brewAllGreenTeas() throws {
  try #require(throws: BrewingError.self) {
    brewMultipleTeas(teaLeaves: ["Sencha", "EarlGrey", "Jasmine"], time: 2)
  }
}
```

### 0:10 - Control flow of validating an optional value (not recommended)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=10)

```swift
import Testing

struct TeaLeaves {symbols
    let name: String
    let optimalBrewTime: Int

    func brew(forMinutes minutes: Int) throws -> Tea { ... }
}

@Test func brewTea() throws {
    let teaLeaves = TeaLeaves(name: "Sencha", optimalBrewTime: 2)
    let brewedTea = try teaLeaves.brew(forMinutes: 100)
    guard let color = brewedTea.color else {
        Issue.record("Tea color was not available!")
    }
    #expect(color == .green)
}
```

### 0:11 - Failing test with a throwing function

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=11)

```swift
import Testing

@Test func softServeIceCreamInCone() throws {
    try softServeMachine.makeSoftServe(in: .cone)
}
```

### 0:12 - Disabling a test with a throwing function (not recommended)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=12)

```swift
import Testing

@Test(.disabled) func softServeIceCreamInCone() throws {
    try softServeMachine.makeSoftServe(in: .cone)
}
```

### 0:13 - Wrapping a failing test in withKnownIssue

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=13)

```swift
import Testing

@Test func softServeIceCreamInCone() throws {
    withKnownIssue {
        try softServeMachine.makeSoftServe(in: .cone)
    }
}
```

### 0:14 - Wrap just the failing section in withKnownIssue

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=14)

```swift
import Testing

@Test func softServeIceCreamInCone() throws {
    let iceCreamBatter = IceCreamBatter(flavor: .chocolate)
    try #require(iceCreamBatter != nil)
    #expect(iceCreamBatter.flavor == .chocolate)

    withKnownIssue {
        try softServeMachine.makeSoftServe(in: .cone)
    }
}
```

### 0:15 - Simple enumerations

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=15)

```swift
import Testing

enum SoftServe {
    case vanilla, chocolate, pineapple
}
```

### 0:16 - Complex types

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=16)

```swift
import Testing

struct SoftServe {
    let flavor: Flavor
    let container: Container
    let toppings: [Topping]
}

@Test(arguments: [
    SoftServe(flavor: .vanilla, container: .cone, toppings: [.sprinkles]),
    SoftServe(flavor: .chocolate, container: .cone, toppings: [.sprinkles]),
    SoftServe(flavor: .pineapple, container: .cup, toppings: [.whippedCream])
])
func softServeFlavors(_ softServe: SoftServe) { /*...*/ }
```

### 0:17 - Conforming to CustomTestStringConvertible

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=17)

```swift
import Testing

struct SoftServe: CustomTestStringConvertible {
    let flavor: Flavor
    let container: Container
    let toppings: [Topping]

    var testDescription: String {
        "\(flavor) in a \(container)"
    }
}

@Test(arguments: [
    SoftServe(flavor: .vanilla, container: .cone, toppings: [.sprinkles]),
    SoftServe(flavor: .chocolate, container: .cone, toppings: [.sprinkles]),
    SoftServe(flavor: .pineapple, container: .cup, toppings: [.whippedCream])
])
func softServeFlavors(_ softServe: SoftServe) { /*...*/ }
```

### 0:18 - An enumeration with a computed property

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=18)

```swift
extension IceCream {
    enum Flavor {
        case vanilla, chocolate, strawberry, mintChip, rockyRoad, pistachio

        var containsNuts: Bool {
            switch self {
            case .rockyRoad, .pistachio:
                return true
            default:
                return false
            }
        }
    }
}
```

### 0:19 - A test function for a specific case of an enumeration

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=19)

```swift
import Testing

@Test func doesVanillaContainNuts() throws {
    try #require(!IceCream.Flavor.vanilla.containsNuts)
}
```

### 0:20 - Separate test functions for all cases of an enumeration

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=20)

```swift
import Testing

@Test func doesVanillaContainNuts() throws {
    try #require(!IceCream.Flavor.vanilla.containsNuts)
}

@Test func doesChocolateContainNuts() throws {
    try #require(!IceCream.Flavor.chocolate.containsNuts)
}

@Test func doesStrawberryContainNuts() throws {
    try #require(!IceCream.Flavor.strawberry.containsNuts)
}

@Test func doesMintChipContainNuts() throws {
    try #require(!IceCream.Flavor.mintChip.containsNuts)
}

@Test func doesRockyRoadContainNuts() throws {
    try #require(!IceCream.Flavor.rockyRoad.containsNuts)
}
```

### 0:21 - Parameterizing a test with a for loop (not recommended)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=21)

```swift
import Testing

extension IceCream {
    enum Flavor {
        case vanilla, chocolate, strawberry, mintChip, rockyRoad, pistachio
    }
}

@Test
func doesNotContainNuts() throws {
    for flavor in [IceCream.Flavor.vanilla, .chocolate, .strawberry, .mintChip] {
        try #require(!flavor.containsNuts)
    }
}
```

### 0:22 - Swift testing parameterized tests

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=22)

```swift
import Testing

extension IceCream {
    enum Flavor {
        case vanilla, chocolate, strawberry, mintChip, rockyRoad, pistachio
    }
}

@Test(arguments: [IceCream.Flavor.vanilla, .chocolate, .strawberry, .mintChip])
func doesNotContainNuts(flavor: IceCream.Flavor) throws {
    try #require(!flavor.containsNuts)
}
```

### 0:23 - 100% test coverage

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=23)

```swift
import Testing

extension IceCream {
    enum Flavor {
        case vanilla, chocolate, strawberry, mintChip, rockyRoad, pistachio
    }
}

@Test(arguments: [IceCream.Flavor.vanilla, .chocolate, .strawberry, .mintChip])
func doesNotContainNuts(flavor: IceCream.Flavor) throws {
    try #require(!flavor.containsNuts)
}

@Test(arguments: [IceCream.Flavor.rockyRoad, .pistachio])
func containNuts(flavor: IceCream.Flavor) {
   #expect(flavor.containsNuts)
}
```

### 0:24 - A parameterized test with one argument

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=24)

```swift
import Testing

enum Ingredient: CaseIterable {
    case rice, potato, lettuce, egg
}

@Test(arguments: Ingredient.allCases)
func cook(_ ingredient: Ingredient) async throws {
    #expect(ingredient.isFresh)
    let result = try cook(ingredient)
    try #require(result.isDelicious)
}
```

### 0:26 - Adding a second argument to a parameterized test

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=26)

```swift
import Testing

enum Ingredient: CaseIterable {
    case rice, potato, lettuce, egg
}

enum Dish: CaseIterable {
    case onigiri, fries, salad, omelette
}

@Test(arguments: Ingredient.allCases, Dish.allCases)
func cook(_ ingredient: Ingredient, into dish: Dish) async throws {
    #expect(ingredient.isFresh)
    let result = try cook(ingredient)
    try #require(result.isDelicious)
    try #require(result == dish)
}
```

### 0:28 - Using zip() on arguments

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=28)

```swift
import Testing

enum Ingredient: CaseIterable {
    case rice, potato, lettuce, egg
}

enum Dish: CaseIterable {
    case onigiri, fries, salad, omelette
}

@Test(arguments: zip(Ingredient.allCases, Dish.allCases))
func cook(_ ingredient: Ingredient, into dish: Dish) async throws {
    #expect(ingredient.isFresh)
    let result = try cook(ingredient)
    try #require(result.isDelicious)
    try #require(result == dish)
}
```

### 0:29 - Suites

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=29)

```swift
@Suite("Various desserts") 
struct DessertTests {
    @Test func applePieCrustLayers() { /* ... */ }
    @Test func lavaCakeBakingTime() { /* ... */ }
    @Test func eggWaffleFlavors() { /* ... */ }
    @Test func cheesecakeBakingStrategy() { /* ... */ }
    @Test func mangoSagoToppings() { /* ... */ }
    @Test func bananaSplitMinimumScoop() { /* ... */ }
}
```

### 0:30 - Nested suites

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=30)

```swift
import Testing

@Suite("Various desserts")
struct DessertTests {
    @Suite struct WarmDesserts {
        @Test func applePieCrustLayers() { /* ... */ }
        @Test func lavaCakeBakingTime() { /* ... */ }
        @Test func eggWaffleFlavors() { /* ... */ }
    }

    @Suite struct ColdDesserts {
        @Test func cheesecakeBakingStrategy() { /* ... */ }
        @Test func mangoSagoToppings() { /* ... */ }
        @Test func bananaSplitMinimumScoop() { /* ... */ }
    }
}
```

### 0:31 - Separate suites

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=31)

```swift
@Suite struct DrinkTests {
    @Test func espressoExtractionTime() { /* ... */ }
    @Test func greenTeaBrewTime() { /* ... */ }
    @Test func mochaIngredientProportion() { /* ... */ }
}

@Suite struct DessertTests {
    @Test func espressoBrownieTexture() { /* ... */ }
    @Test func bungeoppangFilling() { /* ... */ }
    @Test func fruitMochiFlavors() { /* ... */ }
}
```

### 0:32 - Separate suites

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=32)

```swift
@Suite struct DrinkTests {
    @Test func espressoExtractionTime() { /* ... */ }
    @Test func greenTeaBrewTime() { /* ... */ }
    @Test func mochaIngredientProportion() { /* ... */ }
}

@Suite struct DessertTests {
    @Test func espressoBrownieTexture() { /* ... */ }
    @Test func bungeoppangFilling() { /* ... */ }
    @Test func fruitMochiFlavors() { /* ... */ }
}
```

### 0:35 - Using a tag

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=35)

```swift
import Testing 

extension Tag {
    @Tag static var caffeinated: Self
}

@Suite(.tags(.caffeinated)) struct DrinkTests {
    @Test func espressoExtractionTime() { /* ... */ }
    @Test func greenTeaBrewTime() { /* ... */ }
    @Test func mochaIngredientProportion() { /* ... */ }
}

@Suite struct DessertTests {
    @Test(.tags(.caffeinated)) func espressoBrownieTexture() { /* ... */ }
    @Test func bungeoppangFilling() { /* ... */ }
    @Test func fruitMochiFlavors() { /* ... */ }
}
```

### 0:36 - Declare and use a second tag

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=36)

```swift
import Testing 

extension Tag {
    @Tag static var caffeinated: Self
    @Tag static var chocolatey: Self
}

@Suite(.tags(.caffeinated)) struct DrinkTests {
    @Test func espressoExtractionTime() { /* ... */ }
    @Test func greenTeaBrewTime() { /* ... */ }
    @Test(.tags(.chocolatey)) func mochaIngredientProportion() { /* ... */ }
}

@Suite struct DessertTests {
    @Test(.tags(.caffeinated, .chocolatey)) func espressoBrownieTexture() { /* ... */ }
    @Test func bungeoppangFilling() { /* ... */ }
    @Test func fruitMochiFlavors() { /* ... */ }
}
```

### 0:37 - Two tests with an unintended data dependency (not recommended)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=37)

```swift
import Testing

// ❌ This code is not concurrency-safe.

var cupcake: Cupcake? = nil

@Test func bakeCupcake() async {
    cupcake = await Cupcake.bake(toppedWith: .frosting)
    // ...
}

@Test func eatCupcake() async {
    await eat(cupcake!)
    // ...
}
```

### 0:38 - Serialized trait

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=38)

```swift
import Testing

@Suite("Cupcake tests", .serialized)
struct CupcakeTests {
    var cupcake: Cupcake?

    @Test func mixingIngredients() { /* ... */ }
    @Test func baking() { /* ... */ }
    @Test func decorating() { /* ... */ }
    @Test func eating() { /* ... */ }
}
```

### 0:39 - Serialized trait with nested suites

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=39)

```swift
import Testing

@Suite("Cupcake tests", .serialized)
struct CupcakeTests {
    var cupcake: Cupcake?

    @Suite("Mini birthday cupcake tests")
    struct MiniBirthdayCupcakeTests {
        // ...
    }

    @Test(arguments: [...]) func mixing(ingredient: Food) { /* ... */ }
    @Test func baking() { /* ... */ }
    @Test func decorating() { /* ... */ }
    @Test func eating() { /* ... */ }
}
```

### 0:40 - Using async/await in a test

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=40)

```swift
import Testing

@Test func bakeCookies() async throws {
    let cookies = await Cookie.bake(count: 10)
    try await eat(cookies, with: .milk)
}
```

### 0:41 - Using a function with a completion handler in a test (not recommended)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=41)

```swift
import Testing

@Test func bakeCookies() async throws {
    let cookies = await Cookie.bake(count: 10)
    // ❌ This code will run after the test function returns.
    eat(cookies, with: .milk) { result, error in
        #expect(result != nil)
    }
}
```

### 0:42 - Replacing a completion handler with an asynchronous function call

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=42)

```swift
import Testing

@Test func bakeCookies() async throws {
    let cookies = await Cookie.bake(count: 10)
    try await eat(cookies, with: .milk)
}
```

### 0:43 - Using withCheckedThrowingContinuation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=43)

```swift
import Testing

@Test func bakeCookies() async throws {
    let cookies = await Cookie.bake(count: 10)
    try await withCheckedThrowingContinuation { continuation in
        eat(cookies, with: .milk) { result, error in
            if let result {
                continuation.resume(returning: result)
            } else {
                continuation.resume(throwing: error)
            }
        }
    }
}
```

### 0:44 - Callback that invokes more than once (not recommended)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=44)

```swift
import Testing

@Test func bakeCookies() async throws {
    let cookies = await Cookie.bake(count: 10)
    // ❌ This code is not concurrency-safe.
    var cookiesEaten = 0
    try await eat(cookies, with: .milk) { cookie, crumbs in
        #expect(!crumbs.in(.milk))
        cookiesEaten += 1
    }
    #expect(cookiesEaten == 10)
}
```

### 0:45 - Confirmations on callbacks that invoke more than once

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=45)

```swift
import Testing

@Test func bakeCookies() async throws {
    let cookies = await Cookie.bake(count: 10)
    try await confirmation("Ate cookies", expectedCount: 10) { ateCookie in
        try await eat(cookies, with: .milk) { cookie, crumbs in
            #expect(!crumbs.in(.milk))
            ateCookie()
        }
    }
}
```

### 0:46 - Confirmation that occurs 0 times

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10195/?time=46)

```swift
import Testing

@Test func bakeCookies() async throws {
    let cookies = await Cookie.bake(count: 10)
    try await confirmation("Ate cookies", expectedCount: 0) { ateCookie in
        try await eat(cookies, with: .milk) { cookie, crumbs in
            #expect(!crumbs.in(.milk))
            ateCookie()
        }
    }
}
```
