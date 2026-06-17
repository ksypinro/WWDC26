---
source_url: "https://developer.apple.com/videos/play/wwdc2026/335/"
video_id: "wwdc2026-335"
title: "Improve your prompts by hill-climbing with Evaluations"
year: 2026
fetched_at: "2026-06-17T14:33:22+00:00"
---

# Improve your prompts by hill-climbing with Evaluations

## Title

Improve your prompts by hill-climbing with Evaluations

## Description

Learn comparative evaluation techniques to guide your prompt engineering and select the right model for your app. Explore how to baseline performance, expand your evaluation strategy, and convert results to JSON for integration with other tools. Discover when to apply different prompting strategies and how to iteratively refine prompts for best results.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/335/4/a464d330-6aa2-456d-9a07-eae997aef08c/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 162 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=0) |
| 2:42 | BookTracker's tagging problem | 162 | 327 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=162) |
| 5:27 | Analyzing the evaluation results | 327 | 506 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=327) |
| 8:26 | Drift between judge and human | 506 | 577 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=506) |
| 9:37 | Measuring drift with Cohen's kappa | 577 | 746 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=577) |
| 12:26 | Building a judge alignment evaluation | 746 | 916 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=746) |
| 15:16 | Analyzing alignment failures | 916 | 1036 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=916) |
| 17:16 | Comparative evaluation: control vs experimental | 1036 | 1152 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=1036) |
| 19:12 | Refining the scoring dimensions | 1152 | 1283 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=1152) |
| 21:23 | Adding few-shot examples to the judge | 1283 | 1418 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=1283) |
| 23:38 | Going beyond prompts: adding a tool | 1418 | 1637 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=1418) |
| 27:17 | Next steps | 1637 | 1601 | [Open](https://developer.apple.com/videos/play/wwdc2026/335/?time=1637) |

## Resources

- [Book Tracker: Using Evaluations to evaluate an intelligent feature](https://developer.apple.com/documentation/Evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature)
- [Designing effective model-as-judge evaluators](https://developer.apple.com/documentation/Evaluations/designing-effective-model-judges)
- [Designing specific, measurable criteria in an evaluation suite](https://developer.apple.com/documentation/Evaluations/designing-evaluation-criteria)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/335/4/a464d330-6aa2-456d-9a07-eae997aef08c/downloads/wwdc2026-335_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/335/4/a464d330-6aa2-456d-9a07-eae997aef08c/downloads/wwdc2026-335_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

### 0:00 - Introduction

Hill-climbing — iteratively improving an intelligence feature using evaluation scores as a guide (develop, run, analyze) — framed around bringing scientific thinking to that loop. Assumes you've already built an evaluation pipeline (see "Meet the Evaluations framework").

### 2:42 - BookTracker's tagging problem

Revisits BookTracker, whose tag generator produces tags that miss key themes or reflect the reader's feelings rather than the book. The existing evaluation judges tag quality via score dimensions (Relevance, Usefulness) and a ModelJudgeEvaluator.

### 5:27 - Analyzing the evaluation results

Adds two reviews to the dataset, runs the evaluation (Swift Testing #expect), and uses the Xcode evaluation report and assistant editor to compare generated tags against expected ones, revealing the human and model judge disagree on usefulness.

### 8:26 - Drift between judge and human

That disagreement is drift, the divergence between a model judge's ratings and an expert's. As the dataset grows, drift widens, making it hard to trust the evaluation, so the judge must be aligned to expert opinion.

### 9:37 - Measuring drift with Cohen's kappa

Accuracy alone misleads on unevenly-distributed scores (a high-scoring judge looks aligned by luck). Cohen's kappa coefficient measures true alignment by subtracting the chance of random agreement from accuracy and normalizing, a robust drift metric.

### 12:26 - Building a judge alignment evaluation

Builds an evaluation comparing the presenter's ratings to the judge's over a shared dataset: extract summary/tag pairs from the prior run's attachment, add human ratings, reuse the same ModelJudgeEvaluator as subject, and aggregate Cohen's kappa (plus mean and standard deviation), targeting an alignment of 0.6.

### 15:16 - Analyzing alignment failures

The alignment test fails. Drilling into the report (for example Frankenstein, The Ramakien) shows the judge rating overly-specific or off-theme tags too highly, the judge's prompt lacks the context to tell a good tag from a bad one.

### 17:16 - Comparative evaluation: control vs experimental

Xcode 27 can compare two evaluations like a controlled experiment: a baseline (control) prompt versus an experimental prompt that adds app context plus examples of good and bad tags. Running both shows relevance improved while usefulness dropped, a tradeoff to weigh.

### 19:12 - Refining the scoring dimensions

Keeping the prompt change, the side-by-side comparison view reveals the judge grading usefulness too harshly. Applying the new prompt to the baseline to isolate one variable, the ScoreDimension descriptions are sharpened (emphasizing genre tags; being critical of overly-specific ones), improving both scores.

### 21:23 - Adding few-shot examples to the judge

Still short of the goal, the judge prompt is grounded with the feature's purpose and a few worked examples of how the presenter rates, deliberately few to avoid overfitting the alignment score. Scores finally exceed expectations, so the judge is trusted and the loop exits.

### 23:38 - Going beyond prompts: adding a tool

Hill-climbing isn't only prompts: to give the on-device tag model more context, a BookLookupTool supplies the title and author. BookTaggingService gains a tools parameter (defaulting empty), and a second evaluation compares the feature with versus without the tool, the tool version scores better, though the small 13-sample dataset and unobserved tool calls point to "Create robust evaluations for agentic apps."

### 27:17 - Next steps

Think like a scientist (one change at a time), invest the time (failed experiments still inform), be creative (instructions, tools, models, datasets, aggregations, and evaluators are all fair game), and watch for drift. Download the Book Tracker sample and review the documentation.

## Transcript

[00:07] HI! My name is Marcus, a manager on the Evaluations framework team.
[00:12] I'm excited to show you
[00:14] how to use Evaluations to improve your intelligence-powered feature.
[00:17] As you probably know by now,
[00:19] using AI in your app is a powerful way
[00:21] to provide new levels of personalization to your users.
[00:25] This technology can add a level of depth to your app
[00:27] that was not previously possible with traditional software.
[00:30] However,
[00:31] it's also a challenge to know whether or not your intelligence-powered feature
[00:35] behaves as you'd expect in all cases.
[00:38] To help with this, we're releasing the Evaluations framework
[00:42] to provide you with the tools you need to ship with confidence.
[00:46] Shipping with confidence takes more than just a framework.
[00:50] The Evaluations framework also allows you to hill climb,
[00:53] which is a process of iteratively improving
[00:56] the quality of your feature using the scores of your evaluation as a guide.
[01:01] Hill-climbing starts with development,
[01:04] that is making some change you want to measure against your existing feature.
[01:09] Once all your changes are made,
[01:10] you then need to run the evaluation.
[01:12] And see if the results have passed your expectations.
[01:16] From there, you analyze the results to understand
[01:19] how your feature could be further improved.
[01:22] Leveraging the hill-climbing process
[01:24] is a great way to systematically improve your feature,
[01:28] but effective hill-climbing takes a little bit more than just following the loop.
[01:32] It also takes a little bit of… Science!
[01:35] So, in this video,
[01:37] I'll walk you through how to improve prompts
[01:39] by following the hill-climbing loop,
[01:41] while incorporating some scientific thinking along the way.
[01:45] Next, I'll walk you through how to conduct comparative Evaluations
[01:48] to make the process of hill-climbing easier.
[01:52] And finally, we'll go beyond changing prompts,
[01:55] by improving other aspects of an intelligence-powered feature.
[01:59] But, before we go any further,
[02:01] this video is about the process of hill-climbing an existing evaluation.
[02:05] That means you've already written the foundations of an evaluation pipeline,
[02:10] which provides a wholistic understanding of the strengths
[02:12] and weaknesses of your intelligence-powered feature.
[02:16] If you're unfamiliar with how to do that,
[02:18] go check out our other video,
[02:20] "Meet the Evaluations framework".
[02:22] It covers everything you need to know
[02:24] in order to build a great evaluation pipeline.
[02:28] With that covered, let's get started.
[02:31] In the "Meet the Evaluations framework" video we introduced you to Book Tracker.
[02:35] In case you forgot, Book Tracker allows readers to catalog and review books.
[02:40] Recently, I've been reading a lot of classics,
[02:43] so I've added the books to my catalog.
[02:46] In fact, I just finished reading "Treasure Island"!
[02:49] It's such a thought-provoking read
[02:51] that covers the tension between loyalty and betrayal.
[02:54] One of Book Tracker's new features is a tagging service,
[02:58] which uses a model to generate tags based on the readers review.
[03:02] While the tags for this review cover the general themes of the book,
[03:06] I feel like something is missing.
[03:09] I would have expected to see tags like "tense" or "morally grey",
[03:13] which speak to the themes of the story.
[03:16] The tags generated for "Little Women" had a similar problem.
[03:20] Tags like poignant has more to do with how the reader felt
[03:23] than the contents of the book.
[03:25] Emotion in book reviews is great,
[03:27] but it should not make it into the list of tags.
[03:31] Also, a tag like quiet-steadiness,
[03:33] which is pulled directly from the review,
[03:36] isn't going to be a very useful tag when I want to search my library later.
[03:41] It seems like Book Tracker's tag generator
[03:43] isn't as good as I think it could be.
[03:46] Fortunately, when my colleagues wrote this feature,
[03:49] they wrote an Evaluation,
[03:51] which measures the tags against a set of criteria.
[03:54] And here is my Evaluation for Book Tracker's book tags.
[03:58] I'm particularly interested in how we are judging the quality of my tags
[04:02] so I'll scroll down and take a look.
[04:05] The qualitative aspects of my app
[04:07] are captured by the score dimensions type.
[04:10] Relevance tracks the how well the tags represent information
[04:14] about the book's plot,
[04:15] theme, or other relevant information.
[04:18] Usefulness, measures how good the tags are as search terms.
[04:24] The ModelJudgeEvaluator uses the score dimensions
[04:27] and a prompt to generate a score for each set of tags.
[04:32] My plan is to add these two books to my Evaluation,
[04:36] and review the tags I get back.
[04:39] It will also be a good opportunity to see how my ratings stack up
[04:43] against the ratings of my model judge.
[04:46] Wanting to improve some part of an intelligence powered feature
[04:50] is how the hill-climbing process starts.
[04:52] So, to start the loop you begin in the development phase.
[04:57] Here, you make any changes you need to feature as well as your Evaluation.
[05:03] In this case,
[05:04] I'll add my review of "Treasure Island" to my Evaluation dataset.
[05:08] And I've done the same thing for "Little Women".
[05:11] With those two entries now in my dataset,
[05:14] I now want to run my Evaluation
[05:16] and see what tags the model produces
[05:18] and how the judge scores them.
[05:20] But, to get there we need to first ask if the Evaluation we ran
[05:25] met our expectations.
[05:28] As a reminder,
[05:29] your expectations can be defined using Swift Testing's expect macro.
[05:34] That way, you can tell if your expectations are met
[05:37] by whether or not your tests pass.
[05:40] In this case, my Evaluation met all of my expectations;
[05:44] however, because I know the tags aren't as good as I'd like them to be,
[05:49] I need to investigate further.
[05:51] And that brings us to the analyze phase.
[05:55] Xcode's new evaluations report gives me in depth information
[05:59] about my last Evaluation run.
[06:02] To see more details I can click on my BookTaggingEvaluation run.
[06:07] This brings up the Evaluation detail view.
[06:10] On the top are our aggregate metric charts.
[06:14] And below is our table of results.
[06:17] What I'd like to do now is compare the response of the model
[06:21] to the list of expected tags I generated before.
[06:24] I can do that by opening up the Assistant Editor.
[06:28] And now I can see detailed information
[06:31] about the tags generated for each item in my dataset.
[06:35] I want to focus on the difference between what the model generated
[06:39] and what I expected.
[06:41] I can review that in detail in this table.
[06:44] The collection of terms isn't bad
[06:47] but it leaves out a number of key details
[06:49] from the story which the user might want to search for.
[06:53] Because of that, I would have scored these tags a 4 for relevance
[06:57] and a 2 for usefulness.
[07:00] My model judge also gave the tags a relevance score of 4 which is great,
[07:05] but it also gave usefulness a score of 4, which isn't right.
[07:10] I should see if I feel the same way about the tags for my review of "Little Women".
[07:16] The tags don't really contain all the useful information that I'd expect.
[07:22] And it turns out I disagree with the judge's scores here as well.
[07:27] Once again, I think relevance should be a 4
[07:30] and usefulness should be a 2.
[07:33] Doing this analysis has made it clear to me
[07:35] that there is a discrepancy between how my model judge and I rate tags.
[07:41] This discrepancy between model and human is known as drift,
[07:45] and it is a problem faced by all developers
[07:47] trying to evaluate intelligent features.
[07:49] Here's why.
[07:51] Say I have an evaluation with 10 samples.
[07:54] I then ask a model judge and a person to rate each sample.
[07:59] The model and person then give their ratings on a scale from 1 to 4,
[08:04] and at the end we average those scores to build an aggregate.
[08:08] If the model and the human tend to disagree in their ratings,
[08:12] then their average scores will diverge from one another, hence the name drift.
[08:17] As your data set continues to grow and grow
[08:20] the drift will get wider and wider.
[08:22] At which point, it'll be hard for you to know whether or not
[08:25] your feature is being properly evaluated.
[08:28] To help with this,
[08:29] you can align your judge to a person's expert opinion.
[08:33] Now that we know drift is a problem,
[08:35] we need a way to know how much
[08:37] our model judge has drifted from our expert ratings.
[08:41] One way to accomplish this
[08:42] would be to line up the ratings of the expert
[08:44] and mark where the two match.
[08:46] You can then use this to generate a percentage.
[08:49] This percentage is called accuracy,
[08:52] and it is a great way to measure alignment
[08:54] if every value in your scoring scale is equally likely to appear.
[08:59] However, it's more likely that your dataset will contain values
[09:03] that have an uneven distribution of scores.
[09:06] Think about it, datasets often contain examples of high quality output.
[09:11] Therefore it is often the case that a human rater
[09:14] is likely to rate items in the dataset with higher scores.
[09:19] If a model then happens to judge your smaller dataset
[09:22] with high scores,
[09:23] it may seem like the two are aligned.
[09:25] But then when unleashed on a larger dataset
[09:28] with more variations in scores,
[09:30] it's tendency to score high will still result in drift.
[09:34] So we need an alternative to accuracy,
[09:37] one that accounts for the weighted nature of our dataset
[09:40] and the chance that the model might guess the right answer.
[09:43] Fortunately there is a solution!
[09:47] Cohen's kappa coefficient is a mathematical formula
[09:50] made popular by statistician and psychologist Jacob Cohen in 1960.
[09:55] Cohen's kappa measures alignment,
[09:57] that is how often do two raters agree.
[10:01] To do that, we need to know what percentage of the time the raters agreed,
[10:06] better known as accuracy.
[10:08] And this is exactly what the accuracy metric from before was calculating.
[10:13] But now we need to calculate a new value.
[10:16] Coincidence, which represents the chance that one rater
[10:20] might get lucky and happen to align.
[10:23] This luck is then weighted based on the chances
[10:26] certain answers are more likely to appear.
[10:28] So now the question is, how do you calculate it?
[10:31] To calculate alignment,
[10:33] we start with our accuracy score.
[10:36] From the accuracy score
[10:38] we subtract the possibility of two raters randomly agreeing.
[10:42] Finally, we divide the difference by the inverse of random agreement,
[10:47] namely the chance that the two raters intentionally agreed.
[10:52] The result of that gives us alignment.
[10:55] Cohen's kappa is a powerful way to measure the alignment
[10:58] between a model judge and your expert opinion.
[11:01] I can use this to hill climb the alignment scores
[11:04] between me and my model judge.
[11:06] So now, we start back at the beginning of hill-climbing loop
[11:10] in the develop phase.
[11:12] To do this, I am going to set up an evaluation
[11:15] to compare my ratings against my judge and produce and alignment score.
[11:20] To do that, I need to write an evaluation,
[11:22] which is made up of four components.
[11:25] First is my dataset.
[11:27] Then the subject of my evaluation.
[11:29] Then, I need to define my evaluators.
[11:32] And finally, I need to aggregate my results.
[11:35] So let's start with the dataset.
[11:38] For this evaluation to work properly,
[11:40] both my model judge and I need to evaluate the exact same dataset.
[11:45] In this case the model judge reviews tags,
[11:48] so I need to produce a common set of tags
[11:51] for the judge and I to review.
[11:53] And I have just the perfect dataset.
[11:55] My evaluation from before
[11:57] contains a collection of reviews and tags.
[12:01] Because I ran this evaluation in a test,
[12:03] Xcode generated an attachment
[12:05] containing all the of evaluation data that was generated.
[12:09] I can retrieve that attachment and extract summary and tag pairs.
[12:14] Now, with the summary and tag pairs extracted,
[12:17] I need to add my ratings.
[12:20] After that,
[12:21] I can pass the contents of this file as the input to my evaluation.
[12:26] Next, I need to capture the subject of my evaluation.
[12:30] Normally, the subject method is for calling API
[12:34] related to your feature,
[12:35] but since the generated model responses are part of our dataset,
[12:39] we can simply return the already generated tags.
[12:43] Now, I need to define my evaluators.
[12:47] As you might have guessed,
[12:48] my evaluator is the exact same model judge evaluator
[12:52] as in our book tags evaluation.
[12:54] This is where the judge provides its rating.
[12:57] Finally, I need to aggregate my results.
[13:01] Here is where we compare my ratings against the judge's.
[13:05] To do that, we need to calculate Cohen's kappa,
[13:08] which I can do that with a custom aggregation method.
[13:12] In addition to just Cohen's kappa,
[13:14] I'll also calculate the mean
[13:15] and standard deviation of each score dimension.
[13:19] This will be helpful to know if the scores of the judge
[13:21] are going up or down.
[13:24] Now, I can setup my test with my evaluation.
[13:27] For this test, I've set an expectation
[13:30] that my ratings and the judges ratings
[13:33] should produce an alignment score of 0.6.
[13:36] We've chosen this number because according to statisticians,
[13:39] an alignment score of 0.6 represents a meaningful level of agreement.
[13:44] Now, it's time to evaluate
[13:46] and get a baseline for our alignment.
[13:49] And then determine if my evaluation has passed my expectations.
[13:54] It appears that the tests failed,
[13:56] which means my expectations weren't met.
[13:59] So once again, it's time to analyze the results in detail.
[14:03] I now know that my alignment scores didn't match my expectations.
[14:08] I can now go to the evaluation report to get more information.
[14:12] As I expected, the scores for both usefulness
[14:16] and relevance are quite low,
[14:18] meaning my model judge and I aren't aligned.
[14:21] Now, I want to get more information
[14:24] about how each sample in my dataset performed.
[14:27] To do that, I need to open the assistant
[14:29] and view the results in detail.
[14:32] As I scanned through the results,
[14:34] this review of "Frankenstein" caught my eye.
[14:37] I can see a pretty large discrepancy between my rating of the tags
[14:41] and the judge's.
[14:43] It seems like our judge thinks tags like self-help
[14:46] and self-improvement are relevant to the story.
[14:49] Also psychological is an okay search term,
[14:53] but probably not a term a user is likely to search for.
[14:57] I then started looking through other items in my dataset
[15:00] that had a similar problem
[15:01] and came across this review of "The Ramakien".
[15:05] The judge and I agree that these collection of terms are helpful
[15:09] and relevant to the contents of the book.
[15:11] Where we disagree is on usefulness.
[15:14] Terms like visual-dimension and quaint-dignity are way too specific.
[15:20] So what's the problem here?
[15:22] I believe the model doesn't have enough knowledge
[15:25] on it's own to distinguish between a good tag and bad one.
[15:30] That's likely because the prompt of my judge doesn't provide enough context.
[15:35] To do that, I need to develop a new prompt.
[15:39] That way I can compare the alignment scores of my current prompt
[15:42] against my scores of my new prompt.
[15:45] Fortunately, in Xcode 27,
[15:47] we've made so you can compare the results of two evaluations against each other.
[15:52] When doing comparisons,
[15:53] some scientific thinking can go a long way.
[15:57] In a science experiment, you have two groups.
[15:59] The control group, which represents the baseline
[16:03] and the experimental group
[16:04] which represents the change we are trying to compare against.
[16:08] We can think of the two versions of our instructions in the same way,
[16:12] where the control group is represented by our base prompt
[16:15] and our experimental group is represented by our newly changed prompt.
[16:19] I now need to create a second version of our evaluation
[16:23] with an experimental prompt.
[16:25] For our baseline,
[16:26] we will use the same evaluation with the same model judge prompt as before.
[16:31] For our experimental prompt,
[16:33] I've written a more thorough description
[16:35] about how to judge the set of tags.
[16:38] It starts by providing the judge context about the app
[16:42] and what it's about to be judging.
[16:44] Then it gives examples of good tags.
[16:48] As well as ways to identify bad tags.
[16:51] With both prompts written,
[16:53] I can add both evaluations to a test suite,
[16:56] which will run both evaluations.
[16:58] So, I'll run that suite now and compare the results.
[17:03] With the evaluation now finished
[17:05] I can return to the evaluation report.
[17:08] Looks like my alignment scores for relevance improved.
[17:11] While my alignment score for usefulness dropped considerably.
[17:15] Balancing tradeoffs like this are tricky
[17:18] so I need to think carefully how to proceed.
[17:21] But before in depth analysis comes checking if we passed.
[17:25] And my test confirms the obvious, we haven't.
[17:29] After thinking about it further,
[17:31] I am going to keep this prompt change
[17:33] and focus the next round of iteration on improving my usefulness score.
[17:37] Therefore, the most effective way to review my results
[17:40] is to compare the usefulness scores of both judges against one another.
[17:45] To do that, I can use the new comparison view in the evaluation report.
[17:50] From the evaluation report
[17:52] I can open the comparison button
[17:54] and open my baseline evaluation.
[17:57] Here, I can review the scores of the two prompts side by side.
[18:02] One thing that jumped out to me immediately
[18:04] is the discrepancy between usefulness scores
[18:06] of this review of "Picture of Dorian Gray".
[18:09] It seems to me that the model may be judging too harshly on usefulness.
[18:14] The usefulness column of the experimental evaluation seems to corroborate my guess.
[18:20] I noticed that all the scores are either a 3 or 2,
[18:24] which is way too harsh.
[18:26] I think what could help here
[18:28] is being more specific about how to grade each scoring dimension.
[18:33] To do that, I'll need to make some changes to my experimental evaluation.
[18:38] But before I can make changes to the experimental evaluation,
[18:41] I applied the new prompt
[18:43] from my experimental evaluation into my baseline.
[18:46] This ensures there's only one different variable.
[18:50] Namely, the changes to my scoring dimensions.
[18:53] For relevance, I've provided a slightly longer description
[18:57] which emphasizes the need for a genre tag.
[19:00] And here is the one for usefulness.
[19:02] Which emphasizes being more critical of overly specific tags.
[19:07] And once again I'll wait for my evaluation to run.
[19:11] And the scores both improved greatly over the baseline.
[19:15] It looks like these specific scoring dimensions
[19:17] are going to be a lot more helpful.
[19:20] But, we've still not quite hit our alignment goals.
[19:23] So now, I need to do another comparison
[19:26] to see where we might be able to make improvements.
[19:29] To analyze further, I've gone back to the experimental evaluation.
[19:34] I want to review the results in detail so I'll bring up the assistant view.
[19:38] Thumbing through the results brought me to the review of "Moby Dick".
[19:42] My relevance score is starting to align.
[19:46] But my usefulness score could still use some work.
[19:50] While some results are looking promising, others are still way off.
[19:54] This review of "Frankenstein" continues to give our judge trouble.
[19:58] What I think our judge needs now is some examples of the way I judge things,
[20:04] which should give it a pattern for how to judge according to my scale.
[20:08] That means we need another round of hill-climbing.
[20:12] I've already added the new score dimensions to my baseline evaluation.
[20:16] Now, I've reworked my main judge prompt
[20:19] to give it more detail about the goal
[20:21] of the tag generation feature
[20:23] to help ground the model in the problem space.
[20:26] From there, I've written out a number of examples
[20:29] for the model to use as a guideline for reviewing.
[20:32] I've made sure to only give the model a few examples.
[20:36] By giving it a longer list
[20:37] I am prone to overfit the alignment score,
[20:40] which would make it hard to tell
[20:41] if my judge is actually aligned with me.
[20:44] Now that it's a fair comparison,
[20:46] I need to run my evaluation and view the results.
[20:49] And now finally my scores are over my expected value!
[20:53] Which means I've finally passed
[20:55] and can exit out of the loop!
[20:58] This now means I can be confident that when my model judge provides ratings,
[21:03] I can confidently say that the tags are good or bad according my standards.
[21:08] That means I can now put my judge to work
[21:11] on evaluating Book Tracker's Book Tagging Service.
[21:14] So far we've seen how to hill climb on prompts,
[21:17] making them incrementally better and better,
[21:20] now I'd like to show you how to improve your feature
[21:23] through something other than your prompts.
[21:26] To generate its tags,
[21:27] Book Tracker uses the on-device model.
[21:30] We use it because readers tend to be in all kinds of places when cataloging books,
[21:35] so using the on-device model ensures they can generate tags
[21:39] no matter where they are.
[21:41] What I want to do is give the model some more context about the book
[21:45] it's generating tags for.
[21:48] I think the additional context will help the model generate more relevant
[21:52] and useful tags.
[21:54] Better still, Book Tracker already has the data needed for this
[21:58] because we store the author's name
[22:00] and book title when they write their review.
[22:03] So, to help the tag generator,
[22:05] I've created a tool to get additional information on the book,
[22:09] which provides the book title and author if they are available.
[22:13] Adding this tool is a form of hill-climbing
[22:16] because we are attempting to improve the quality of our feature
[22:19] through an incremental change.
[22:21] For this evaluation we will use the book tagging Evaluation,
[22:25] now with an improved model judge.
[22:28] But I need a way to compare the quality of my feature
[22:31] without the tool to the quality of my feature with it.
[22:34] So to do that, I'll need to make a change to Book Tagging Service
[22:38] BookTaggingService now takes a list of tools as input.
[22:43] I also set the default to an empty array
[22:45] so my existing evaluation won't need any changes.
[22:49] But now I need to write a new evaluation
[22:52] to compare the service with the tool to the service without the tool.
[22:56] Here is the new evaluation I wrote.
[22:58] It's exactly the same as the other evaluation.
[23:02] The only difference is I now pass my new lookup tool in the tools array.
[23:07] So all I have to do is define two instances of my evaluation.
[23:12] One without the tool
[23:13] and one with it.
[23:16] And now, let's evaluate it
[23:18] and determine if I'm ready to ship.
[23:21] Well, my service which uses tools met all my expectations,
[23:26] so things are looking good.
[23:28] But, my dataset for Book Tracker contains only 13 book and review pairs,
[23:34] that doesn't cover the wide variety of books and reviews
[23:37] a user might submit for tagging.
[23:40] In addition,
[23:41] I was looking at the results of the evaluation of my service
[23:44] with the tool.
[23:45] I can see that the service with the tool is performing better,
[23:49] however it does seem like my tool
[23:51] isn't being called in all the places I think it needs to.
[23:55] What I really need is a way to tell whether or not
[23:57] my tool has been called in the right situations.
[24:01] Fortunately, the Evaluations framework can help with both of those problems.
[24:05] To learn more about our APIs for evaluating tool usage
[24:09] and generating comprehensive datasets,
[24:11] take a look at the "Create robust evaluations for agentic apps" video.
[24:16] There, you'll learn about tool call Evaluators
[24:19] and how to use the Sample Generator API
[24:21] to test the wide variety of uses cases your app might see.
[24:25] Before we wrap up, I'd like to recap what we covered today.
[24:29] Hill-climbing works best when you focus on making one change at a time.
[24:33] To do this, treat every iteration of the loop like a science experiment.
[24:38] Being able to isolate your changes will help you to understand
[24:42] how each part of your feature contributes to the overall quality.
[24:46] Knowing how each part works individually
[24:48] will also help you to know where you might need to make changes
[24:51] to resolve a bug or unwanted pattern later down the line.
[24:56] Second, this process takes time.
[24:59] Not every change you make will result in positive change.
[25:03] However, failed experiments tell you just as much as successful ones.
[25:08] Third, good experiments require creativity.
[25:12] In an intelligent feature there are so many things you can change.
[25:17] In your feature you can change
[25:19] the instructions,
[25:20] the tools,
[25:22] as well as the model or models you use to generate responses.
[25:27] On the evaluation side you can change the dataset,
[25:30] aggregation methods,
[25:32] and even the evaluators themselves.
[25:35] Everything is fair game.
[25:36] Make sure to consider all of these
[25:38] when thinking about how to hill climb.
[25:41] Finally, watch out for drift.
[25:44] It can feel a bit meta to evaluate your evaluators
[25:47] but a well tuned model evaluator will save you time in the long run.
[25:52] Models can generate ratings much faster than humans can.
[25:55] So by keeping them aligned,
[25:57] you get useful signal as your dataset grows to cover more and more use cases.
[26:03] If you want to learn more about what we've covered here today,
[26:06] you can review the Book Tracker app I've been using
[26:09] as well as the evaluations for aligning the model judge.
[26:13] You can also get a comprehensive rundown of all our new APIs
[26:17] on the developer documentation website.
[26:19] Thank you for taking the time to learn about how to improve
[26:22] your evaluation scores by hill-climbing.
[26:25] Your dedication will pay off
[26:27] as you deliver high quality experiences to your users.
[26:31] Thanks for watching and happy hill-climbing!

## Code

### 3:54 - The BookTaggingEvaluation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=234)

```swift
// MARK: - Evaluation
  struct BookTaggingEvaluation: Evaluation {
      func subject(from sample: ModelSample<BookTags>) async throws -> ModelSubject<BookTags> {
          let result = try await BookTaggingService.generateTags(for: sample.promptDescription)
          return ModelSubject(value: result)
      }

      // MARK: - Dataset
      var dataset = ArrayLoader(samples:
          Book.sampleBooks.map { book in
              ModelSample(prompt: book.review, expected: BookTags(tags: book.tags))
          }
      )

      // MARK: - Evaluators & Metrics
      var tagCount = Metric("Tag Count")
      let hasGenreTag = Metric("Has Genre Tag")
      let noDuplicates = Metric("No Duplicates")

      let relevance = ScoreDimension(
          "Relevance",
          description: """
              Whether each tag describes a quality, theme, or tone of the
              book itself rather than incidental details or the reader's
              personal reactions.
              """,
          scale: .numeric([
              4: "Every tag describes the book itself",
              3: "Most tags describe the book, one picks up a reader reaction or minor detail",
              2: "Most tags are surface details or personal reactions, not book descriptors",
              1: "Tags don't meaningfully describe the book"
          ])
      )

      let usefulness = ScoreDimension(
          "Usefulness",
          description: """
              Whether tags are at the right granularity for browsing — broad
              enough that multiple books could share the tag, specific enough
              to help filter.
              """,
          scale: .numeric([
              4: "Every tag could group multiple books while still narrowing a search",
              3: "Most tags are at the right level, one is either too broad or too narrow",
              2: "Most tags are too broad to filter or too narrow to group",
              1: "Tags would not help with browsing"
          ])
      )

      var evaluators: Evaluators {
          // 1. Tag count is within the required 3–8 range
          Evaluator { _, subject in
              let count = subject.value.tags.count
              if (count >= 3 && count <= 8) {
                  return tagCount.passing(rationale: "\(count) tags")
              }
              return tagCount.failing(rationale: "Got \(count) tags, expected 3–8")
          }
  
          // 2. At least one tag identifies the genre or literary form
          Evaluator { _, subject in
              let tags = subject.value.tags.map { $0.lowercased() }
              let knownGenres = await BookTaggingService.knownGenres
              for tag in tags {
                  if knownGenres.contains(tag) {
                      return hasGenreTag.passing(rationale: "Matched \(tag)")
                  }
              }
              return hasGenreTag.failing()
          }

          // 3. No duplicate tags
          Evaluator { _, subject in
              let uniqueCount = Set(subject.value.tags.map { $0.lowercased() }).count
              if (subject.value.tags.count - uniqueCount) > 0 {
                  return noDuplicates.failing(rationale: "Found \(subject.value.tags.count - uniqueCount) duplicates")
              }
              return noDuplicates.passing()
          }
  
          // 4. Overall tag quality — groundedness, coverage, specificity
          ModelJudgeEvaluator(
              judge: .default,
              dimensions: [relevance, usefulness],
              prompt: ModelJudgePrompt(
                  instructions: """
                      You are evaluating automatically generated tags for Shelf, a personal
                      book tracking app. Users write a short summary of their reading
                      experience, and the app generates tags to make their library browsable.
                      A good tag describes the book itself — its genre, themes, tone, or
                      setting. A bad tag picks up incidental details or the reader's personal
                      reactions that don't describe the book.
                      """,
                  evaluationTarget: { output in output.tags.joined(separator: ", ") },
                  reference: { input, _ in
                      ["Expected Tags": input.expected?.tags.joined(separator: ", ") ?? ""]
                  }
              )
          )
      }

      // MARK: - Analysis
      func aggregateMetrics(using aggregator: inout MetricsAggregator) {
          aggregator.group("Heuristics") { group in
              group.computeMean(of: tagCount)
              group.computeMean(of: hasGenreTag)
              group.computeMean(of: noDuplicates)
          }
          aggregator.group("Quality") { group in
              group.computeMean(of: relevance.metric)
              group.computeMean(of: usefulness.metric)
          }
      }
  }
```

### 4:05 - Refined Relevance & Usefulness score dimensions

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=245)

```swift
let relevance = ScoreDimension(
      "Relevance",
      description: """
          Whether each tag describes the book itself — its genre, themes,
          tone, or setting — rather than the reader's reactions, meta-
          commentary about the review, or facts about the author. A book
          can be "suspenseful" (a property of the text); a reader is
          "exhausted" (a reaction). Mis-labeling the genre is a serious failure.
          """,
      scale: .numeric([
          4: "Every tag describes the book itself",
          3: "Most tags describe the book, one picks up a reader reaction or minor detail",
          2: "Most tags are surface details or personal reactions, not book descriptors",
          1: "Tags don't meaningfully describe the book"
      ])
  )

  let usefulness = ScoreDimension(
      "Usefulness",
      description: """
          Whether tags work as library shelf labels — broad enough that
          several books could plausibly share the tag, specific enough to
          meaningfully narrow a search. Standard genre and theme tags work;
          made-up phrases, character names, hyper-specific descriptors, and
          overly generic words like "interesting" don't.
          """,
      scale: .numeric([
          4: "Every tag could group multiple books while still narrowing a search",
          3: "Most tags are at the right level, one is either too broad or too narrow",
          2: "Most tags are too broad to filter or too narrow to group",
          1: "Tags would not help with browsing"
      ])
  )
```

### 11:56 - The alignment dataset, extracted to JSON

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=716)

```swift
// Model judge alignment dataset
  [
    {
      "input": "I have read this book more times than I can count…",
      "response": "[\"literary-fiction\", \"historical-fiction\", \"family-drama\", \"romantic-drama\", 
  \"character-driven\", \"emotional-intensity\", \"multigenerational-narrative\", \"penned-by-a-woman\"]"
    }
    // ... add your expert ratings to each entry
  ]
```

### 12:31 - The judge alignment evaluation: dataset, subject, evaluator

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=751)

```swift
// Model judge alignment evaluation
  struct BookTagJudgmentCalibration: Evaluation {

      // MARK: Dataset — load the extracted summary/tag pairs
      static let samples: [ModelSample<BookTagJudgmentValue>] = {
          guard let url = Bundle(for: BundleToken.self).url(
                  forResource: "BookTaggingEvaluation-extracted", withExtension: "json"),
                let data = try? Data(contentsOf: url) else { return [] }
          // Build ModelSample array (adding expert ratings)
          // ...
      }()

      var dataset: some Loader { ArrayLoader(samples: Self.samples) }
  
      // MARK: Capture Subject — tags are already generated, so just return them
      func subject(from sample: ModelSample<BookTagJudgmentValue>) async throws -> ModelSubject<BookTagJudgmentValue> {
          ModelSubject(value: sample.expected ?? BookTagJudgmentValue(
              tags: [], expertRelevanceScore: 0, expertUsefulnessScore: 0))
      }

      // MARK: Evaluators — the same model judge as the book-tags evaluation
      var evaluators: Evaluators {
          ModelJudgeEvaluator(
              judge: .default,
              dimensions: [relevance, usefulness],
              prompt: ModelJudgePrompt(
                  instructions: "You are evaluating automatically generated tags for Book Tracker…",
                  evaluationTarget: { output in output.tags.joined(separator: ", ") },
                  reference: { input, _ in
                      ["Expected Tags": input.expected?.tags.joined(separator: ", ") ?? ""]
                  }
              )
          )
      }
  }
```

### 13:00 - Cohen's kappa aggregation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=780)

```swift
func aggregateMetrics(using aggregator: inout MetricsAggregator) {
      let expertRelevance = Self.samples.map { Double($0.expected?.expertRelevanceScore ?? 0) }
      let expertUsefulness = Self.samples.map { Double($0.expected?.expertUsefulnessScore ?? 0) }

      aggregator.group("Relevance") { group in
          group.computeMean(of: relevance.metric)
          group.computeStandardDeviation(of: relevance.metric)
          group.custom(of: relevance.metric, label: "Relevance Alignment Score") { judge in
              cohensKappa(ratings1: expertRelevance, ratings2: judge) ?? 0
          }
      }
      aggregator.group("Usefulness") { group in
          group.computeMean(of: usefulness.metric)
          group.computeStandardDeviation(of: usefulness.metric)
          group.custom(of: usefulness.metric, label: "Usefulness Alignment Score") { judge in
              cohensKappa(ratings1: expertUsefulness, ratings2: judge) ?? 0
          }
      }
  }
```

### 13:24 - The judge calibration test

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=804)

```swift
// Model judge alignment tests
  @Suite("Book Tag Judge Calibration")
  struct BookTagJudgmentCalibrationTests {
      static let evaluation = BookTagJudgmentCalibration()

      @Test("Judge Calibration", .evaluates(evaluation))
      func evaluateJudgeCalibration() async throws {
          let result = EvaluationContext.current.result

          let usefulnessMetric = BookTagJudgmentCalibrationTests.evaluation.usefulness.metric
          let relevanceMetric = BookTagJudgmentCalibrationTests.evaluation.relevance.metric

          #expect(result.aggregateValue(.custom(label: "Relevance: Judge vs Expert")) > 0.6)
          #expect(result.aggregateValue(.custom(label: "Usefulness: Judge vs Expert")) > 0.6)
      }
  }
```

### 16:33 - The experimental judge prompt

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=993)

```swift
// Experimental evaluation
  struct BookTagJudgmentCalibrationExperimental: Evaluation {
      var evaluators: Evaluators {
          ModelJudgeEvaluator(
              judge: .default,
              dimensions: [relevance, usefulness],
              prompt: ModelJudgePrompt(
                  instructions: """
                      You are an experienced reader and librarian evaluating tags
                      automatically generated for Book Tracker... Score the tag set on two
                      independent dimensions: Relevance and Usefulness.

                      ## What a good tag looks like
                      - Genre/form, theme/subject, tone/atmosphere, setting/era

                      ## Common failure modes
                      - Reader reactions, meta-commentary, author facts, genre contradictions
                      """,   // ← full prompt is ~40 lines; abbreviated here
                  evaluationTarget: { output in output.tags.joined(separator: ", ") },
                  reference: { input, _ in
                      ["Book Review": input.promptDescription,
                       "Tags Generated for the Review": input.expected?.tags.joined(separator: ", ") ?? ""]
                  }
              )
          )
      }
  }
```

### 20:12 - Few-shot worked examples in the judge prompt

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=1212)

```swift
struct ExperimentalBookTagJudgmentCalibration: Evaluation {
      var evaluators: Evaluators {
          ModelJudgeEvaluator(
              judge: SystemLanguageModel(),
              dimensions: [relevance, usefulness],
              prompt: ModelJudgePrompt(
                  instructions: """
                      You are calibrating with an expert librarian who scores
                      automatically generated tags for Book Tracker... Your goal is to
                      match how the librarian scores. Use the worked examples to calibrate.

                      ## Worked examples
                      ### Example A — clean fit (Pride and Prejudice)
                      Tags: romance, historical-fiction, love, redemption, passion
                      Librarian: Relevance 4, Usefulness 4

                      ### Example E — flat genre contradiction (Frankenstein)
                      Tags: horror, science-fiction, ... self-help, self-improvement
                      Librarian: Relevance 2, Usefulness 3
                      ... (6 examples A–F; keep the set small to avoid overfitting)
                      """,   // ← full prompt is ~60 lines; abbreviated here
                  evaluationTarget: { output in output.tags.joined(separator: ", ") },
                  reference: { input, _ in
                      ["Book Review": input.promptDescription,
                       "Tags Generated for the Review": input.expected?.tags.joined(separator: ", ") ?? ""]
                  }
              )
          )
      }
  }

  9. The BookLookupTool — slides 166–167
```

### 22:03 - The BookLookupTool

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=1323)

```swift
// Book Information Lookup Tool
  struct BookLookupTool: Tool {
      let name = "lookupBook"
      let description = "Looks up the title and author of a book given distinguishing details — such as character names, 
  settings, quoted lines, or notable plot points — extracted from a reader's review."

      @Generable
      struct Arguments {
          @Guide(description: "Distinguishing details from the review that identify the book, such as character names, 
  settings, quoted lines, or notable plot points.")
          var details: String
      }
  
      @Generable
      struct Output {
          @Guide(description: "The title of the identified book, or an empty string if no match was found.")
          var title: String

          @Guide(description: "The author of the identified book, or an empty string if no match was found.")
          var author: String
      }
  
      func call(arguments: Arguments) async throws -> Output {
          let needles = arguments.details
              .lowercased()
              .split(whereSeparator: { !$0.isLetter && !$0.isNumber })
              .map(String.init)
              .filter { $0.count >= 4 }

          let best = Book.sampleBooks
              .map { book -> (book: Book, score: Int) in
                  let review = book.review.lowercased()
                  let score = needles.reduce(0) { partial, needle in
                      partial + (review.contains(needle) ? 1 : 0)
                  }
                  return (book, score)
              }
              .max(by: { $0.score < $1.score })

          guard let match = best, match.score > 0 else {
              return Output(title: "", author: "")
          }
          return Output(title: match.book.title, author: match.book.author)
      }
  }
```

### 22:36 - BookTaggingService with a tools parameter

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=1356)

```swift
// Book Tagging Service
  struct BookTaggingService {
      static func generateTags(for review: String, tools: [any Tool] = []) async throws -> BookTags {
          let prompt = tagsPrompt(review: review)
          let session = LanguageModelSession(
              model: SystemLanguageModel(guardrails: .permissiveContentTransformations),
              tools: tools,
              instructions: instructions
          )
          let response = try await session.respond(to: prompt, generating: BookTags.self)
          return response.content
      }
  }
```

### 22:57 - Evaluation with the lookup tool

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=1377)

```swift
// Evaluation of tags with tool
  struct BookTaggingWithLookupEvaluation: Evaluation {
      func subject(from sample: ModelSample<BookTags>) async throws -> ModelSubject<BookTags> {
          let result = try await BookTaggingService.generateTags(
              for: sample.promptDescription,
              tools: [BookLookupTool()]
          )
          return ModelSubject(value: result)
      }
      // ... same dataset, evaluators, and aggregation as BookTaggingEvaluation
  }
```

### 23:09 - Compare with/without the tool in one suite

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/335/?time=1389)

```swift
@Suite("Book Tag Evaluations")
  struct BookTagEvaluationTests {
      static let evaluation = BookTaggingEvaluation()
      static let lookupEvaluation = BookTaggingWithLookupEvaluation()

      @Test("Book Tag Evaluations", .evaluates(evaluation, info: evaluationInfo))
      func evaluateBookTagging() async throws {
          let result = EvaluationContext.current.result
          let rangeMetric = BookTagEvaluationTests.evaluation.tagCount
          let dupeMetric = BookTagEvaluationTests.evaluation.noDuplicates
          #expect(result.aggregateValue(.mean(of: rangeMetric)) >= 0.8)
          #expect(result.aggregateValue(.mean(of: dupeMetric)) == 1)
      }

      @Test("Book Tag Evaluations (with BookLookupTool)", .evaluates(lookupEvaluation, info: lookupEvaluationInfo))
      func evaluateBookTaggingWithLookup() async throws {
          let result = EvaluationContext.current.result
          let rangeMetric = BookTagEvaluationTests.lookupEvaluation.tagCount
          let dupeMetric = BookTagEvaluationTests.lookupEvaluation.noDuplicates
          #expect(result.aggregateValue(.mean(of: rangeMetric)) >= 0.8)
          #expect(result.aggregateValue(.mean(of: dupeMetric)) == 1)
      }
  }
```
