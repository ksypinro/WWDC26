---
source_url: "https://developer.apple.com/videos/play/tech-talks/111386/"
video_id: "tech-talks-111386"
title: "Improve your subscriber retention with App Store features"
year: 2024
fetched_at: "2026-06-17T14:51:03+00:00"
---

# Improve your subscriber retention with App Store features

## Title

Improve your subscriber retention with App Store features

## Description

Learn how to minimize churn and win back subscribers on the App Store. Explore App Store data, review different types of subscriber churn, discover tools you can use to enhance your retention efforts, and learn implementation best practices.

## Video Link

https://devstreaming-cdn.apple.com/videos/tech-talks/111386/2/7E5193EB-C506-450C-9475-0A311E73EAC4/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111386/2/7E5193EB-C506-450C-9475-0A311E73EAC4/downloads/tech-talks-111386_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111386/2/7E5193EB-C506-450C-9475-0A311E73EAC4/downloads/tech-talks-111386_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

Not available on page

## Transcript

[00:00] Bryan: Hello and welcome.
[00:02] Today we're going to discuss how you can improve
[00:04] your app's subscription retention strategy
[00:07] using the App Store features.
[00:10] I'm Bryan and I'm part of the App Store Monetization team.
[00:13] And I'll be joined by Hemant,
[00:15] a developer advocate on our App Store Commerce team.
[00:18] We'll start by sharing key insights to help you think about
[00:21] managing your approach to subscriber retention.
[00:25] We'll then walk through the features
[00:26] the App Store provides to help you improve
[00:29] your subscriber retention and provide some sample strategies
[00:32] you can consider to elevate them.
[00:35] I'll then hand it over to Hemant
[00:37] to discuss engineering considerations.
[00:40] So, let's get started.
[00:43] For over 15 years, the App Store has been a safe
[00:46] and trusted place for people to discover and download apps.
[00:50] You can use in-app purchases
[00:52] to support a variety of business models on the App Store.
[00:56] Customers trust that purchases made through the App Store
[00:59] are held to high privacy standards,
[01:01] and are encrypted and protected
[01:02] to keep their personal information safe.
[01:06] Auto-renewable subscriptions have proven to be
[01:09] a popular way for developers to grow their business
[01:11] on the App Store, as evidenced by the continued growth
[01:14] in new subscription starts each year.
[01:18] Since auto-renewable subscriptions
[01:20] are a recurring revenue model, they have a unique customer
[01:24] life cycle that require monitoring and tracking
[01:26] at all stages.
[01:28] A customer must first discover your app,
[01:31] either organically on the App Store
[01:33] or through your own marketing channels,
[01:35] before downloading it to their device.
[01:38] Once in your app, you need to acquire paid subscribers
[01:41] by informing customers of your subscription
[01:44] and communicating the value of the service.
[01:48] And once they become paying customers,
[01:50] you need to ensure they're consistently engaging
[01:52] with the service and provided with ongoing value.
[01:56] While these stages are important for scaling your business,
[02:00] we've observed the most successful subscriptions
[02:02] to have thoughtful strategies in place
[02:04] to make sure they're retaining customers longer.
[02:08] The classic way to think about this
[02:10] is by imagining your subscription service
[02:12] as a leaky water bucket that's been punctured with holes.
[02:16] If you spent all of your time and resources
[02:18] filling up your bucket or acquiring new subscribers,
[02:22] you would slowly lose water, or subscribers, over time.
[02:27] However, you can help remedy and address this
[02:29] by focusing your efforts to plug some of these holes
[02:32] to effectively help retain more of your subscribers.
[02:36] And one of the big benefits of retaining customers longer
[02:39] is that it increases your revenue.
[02:42] When a customer acquired on the App Store
[02:44] stays subscribed to your app for more than one year,
[02:47] your proceeds increase from 70 to 85 percent in year two.
[02:52] One of the main metrics you can monitor
[02:54] to understand your subscriber retention is your churn rate.
[02:59] Churn occurs when a customer's subscription comes to an end
[03:02] and does not auto-renew.
[03:04] This can occur for a variety of reasons,
[03:06] which fall into two categories.
[03:09] Voluntary, which is when a customer chooses to cancel
[03:12] their subscription themselves.
[03:14] And involuntary, which occurs when a customer doesn't intend
[03:18] for their subscription to end.
[03:21] Customers may voluntarily churn from your subscription
[03:24] for a variety of reasons.
[03:26] For example, if your service isn't consistently
[03:29] adding new content or features,
[03:32] or if it's intended for shorter-term use.
[03:35] It can also occur if a customer is no longer able
[03:38] to justify the financial commitment.
[03:41] Involuntary churn primarily occurs when a customer
[03:44] experiences a billing issue, such as when their credit card
[03:48] expires and their billing details haven't been updated.
[03:52] There are a number of factors that can contribute
[03:55] to an app's voluntary churn rate,
[03:57] such as where a subscriber is located.
[04:00] For example, we can see that compared to the United States,
[04:04] churn rates tend to be higher in mainland China,
[04:07] where the concept of an auto-renewing payment
[04:09] is less common.
[04:11] Similarly, churn can vary depending on an app's category.
[04:15] Let's take a look at the differences
[04:17] between a few sample categories.
[04:20] On the lower side of the spectrum,
[04:22] health and fitness apps tend to have lower median churn rates
[04:25] because customers oftentimes commit to services
[04:28] for longer periods of time to help achieve their goals.
[04:32] And music apps come with a deep library of content
[04:35] that customers can consistently find value and engage with.
[04:40] On the other hand, some categories might see
[04:42] slightly higher median churn, like entertainment,
[04:46] which customers oftentimes churn from
[04:48] when their favorite shows have ended.
[04:51] And lifestyle apps, which is a category primarily made up
[04:55] of dating apps that are designed to no longer be needed
[04:58] once a romantic goal is met.
[05:01] However, involuntary churn is not necessarily correlated
[05:04] to factors like region and category,
[05:07] as it's not linked to customer behavior.
[05:10] Here you can see the involuntary churn rates
[05:12] from some of our top worldwide apps.
[05:15] As we'll discuss in a moment, the App Store
[05:17] does a number of things on your behalf
[05:19] to help combat involuntary churn and keep these numbers low.
[05:23] Keep in mind that these data benchmarks
[05:25] are directional and include a wide range of apps.
[05:28] Each subscription is unique,
[05:30] and metrics for your specific app may vary.
[05:35] So now you might be wondering how to quantify
[05:37] the impact of improving your retention.
[05:40] Let's look at an example to visualize.
[05:43] This app starts out the year
[05:44] with a cohort of 10,000 subscribers.
[05:47] If they observe an 85 percent retention rate for the cohort
[05:51] every month through the end of the year,
[05:53] they'll end the year with 1,673 subscribers.
[05:58] This equates to a loss of nearly 83 percent of these subscribers.
[06:02] If they improve their retention rate to 90 percent each month,
[06:06] they'd end the year with 3,487 subscribers.
[06:11] And if they improved it to 95 percent each month,
[06:14] they would end the year with 5,688 subscribers.
[06:19] This means they would end the year
[06:20] with triple the subscribers they would have had
[06:22] at an 85 percent retention rate.
[06:25] While this visual is meant to serve as a helpful
[06:28] directional representation, do note that it does not account
[06:31] for every variable in the subscriber life cycle.
[06:36] Apple provides you with a number of tools to help you
[06:38] track and grow your business on the App Store.
[06:41] Within App Store Connect, you can use Sales & Trends
[06:44] to view data related to your subscriber retention rate.
[06:48] You can also download your subscription report
[06:50] to track information about your total paid subscribers
[06:54] and the subscription events report to help understand
[06:57] aggregated subscriber updates.
[07:00] And App Analytics provides you with retention benchmarks.
[07:04] This can help you understand how your specific app
[07:06] performs against a cohort of similar apps in usage retention,
[07:10] which can help you directionally understand how much time
[07:13] your customers spend engaging in your app.
[07:17] Now that we've discussed the importance of retention,
[07:20] let's talk about some of the features
[07:22] the App Store offers to help you minimize churn
[07:25] and support retention.
[07:27] The App Store has a number of features
[07:29] to help you retain your subscribers for longer.
[07:32] Billing retry and billing problem message
[07:34] are two tools that are automatically initiated
[07:37] for all subscriptions and don't require
[07:39] any additional implementation work.
[07:42] And billing grace period and subscription offers
[07:45] are tools you can choose to adopt
[07:47] to help amplify your subscriber retention strategy.
[07:51] Let's start with an overview of the features
[07:53] the App Store does on your behalf.
[07:56] Billing retry is a feature that Apple automatically provides
[07:59] to help you to recover failed renewals
[08:01] and prevent involuntary churn.
[08:04] In the event of a payment failure,
[08:06] a customer is automatically entered
[08:08] into the billing retry state,
[08:10] where they have 60 days to recover their subscription.
[08:13] During this window, Apple attempts to collect payment
[08:16] from the customer through a number of communication methods,
[08:19] such as the App Store push notification shown here.
[08:23] If the customer is recovered within 60 days,
[08:25] their subscription resumes and they continue to accrue
[08:28] their days of paid service,
[08:30] which can help you increase your proceeds to 85 percent.
[08:34] Here's a visual to help explain this further
[08:37] using a customer on a monthly subscription.
[08:40] Let's say at the end of the term,
[08:42] their credit card information on file has expired.
[08:45] Without a valid payment method, their renewal fails
[08:48] and they automatically enter the billing retry state
[08:50] for up to 60 days.
[08:53] It then takes the customer 10 days
[08:55] to update credit card information.
[08:57] And after they've done so, their subscription
[08:59] is successfully recovered and a new billing date
[09:02] is established on the date of recovery,
[09:04] which is what all subsequent renewal dates will be based on.
[09:09] During the 60-day billing retry window,
[09:11] Apple attempts to notify customers of their billing issue
[09:14] through email, push notification,
[09:16] and an App Store banner.
[09:18] If a customer selects any of these methods,
[09:21] they will be automatically taken to their device settings
[09:23] to update their payment details.
[09:26] And Apple has developed a methodology
[09:29] to effectively use these channels to notify customers
[09:32] of the billing issue at multiple points
[09:34] throughout the entirety of the 60-day window.
[09:37] As you can see here, customers are notified
[09:40] by email and push notification
[09:42] at multiple points throughout the window,
[09:44] while the App Store banner goes live at the start of the period.
[09:49] The billing problem message takes the functionality
[09:51] of billing retry a step further by providing customers
[09:55] in the billing retry state a low-friction solution
[09:58] to update their payment instrument details
[10:00] within the app that also prevents involuntary churn.
[10:04] If a customer tries to use your service after entering
[10:07] the billing retry state, they will automatically
[10:09] be notified of the billing error and be prompted
[10:12] to update their payment details.
[10:14] This both alerts the user of the issue
[10:16] and provides a simple way to resolve it
[10:18] without needing to leave your app and navigate to Settings.
[10:23] Now that we've covered what Apple does
[10:24] to help you keep subscribers, let's discuss features
[10:27] you can implement to help elevate your retention strategy.
[10:32] Billing grace period helps you prevent lost revenue
[10:34] while improving your involuntary churn rate.
[10:37] This feature builds on the functionality of billing retry,
[10:40] allowing customers who have encountered a billing issue
[10:43] to retain access to their subscription
[10:45] while the App Store tries to remediate the issue with them.
[10:48] This means that rather than immediately
[10:50] losing access to your service, customers can still access it
[10:54] while Apple attempts to recover the subscription on your behalf.
[10:58] This can be helpful for you since customers that resubscribe
[11:01] during the grace period retain their original renewal date,
[11:04] meaning you won't accrue any unpaid days of service.
[11:07] Best of all, billing grace period
[11:09] can easily be implemented within App Store Connect,
[11:12] which Hemant will walk you through in a moment.
[11:16] Billing grace period is also configurable
[11:18] to help fit the needs of your business.
[11:21] You can apply the grace period
[11:22] to all of your active subscription plans,
[11:24] or choose to exclude customers in a free trial
[11:27] so that it only applies to those on a paid plan.
[11:32] You can also choose to set the grace period
[11:34] to be 3, 16, or 28 days long.
[11:37] Keep in mind that the more time
[11:39] you give a customer to resolve their billing issue,
[11:41] the higher your chances will be of reestablishing a subscription
[11:45] during the grace period.
[11:48] In fact, when looking at successful subscription
[11:51] recoveries over time, we see that 40 percent of customers
[11:55] correct their billing information within three days
[11:57] of the billing issue being recognized.
[12:00] The number of billing recoveries
[12:02] jumps to 75 percent within 16 days
[12:05] and up to 90 percent within 28 days
[12:08] of the billing issue being recognized.
[12:11] Let's use another visual to explain how this feature works.
[12:15] As with our previous example,
[12:17] the customer's credit card information has expired,
[12:20] causing the renewal to fail.
[12:22] With billing grace period, the developer has now
[12:24] carved out the first 28 days of the billing retry period
[12:28] to reengage customers without impacting billings.
[12:32] During this time, customers will still be able
[12:34] to access their subscription.
[12:36] It then takes the customer 14 days
[12:38] to update their credit card information.
[12:41] After they've done so, their subscription is reestablished,
[12:44] and they will remain on the existing billing cycle
[12:47] so you won't lose any days of paid service.
[12:51] We've seen developers successfully use
[12:53] billing grace period to recover and save subscription plans.
[12:56] And in the past year,
[12:58] we successfully recovered nearly 80 million
[13:00] involuntarily churned subscriptions for developers
[13:03] who have enabled the billing grace period feature.
[13:07] Finally, subscription offers can be an effective way
[13:10] to retain customers for longer
[13:12] and improve your voluntary churn rate
[13:14] by surfacing free content or enticing discounts to your app.
[13:18] App Store has two distinct offer features
[13:20] to help retain your customers for longer.
[13:23] Promotional offers is a feature that allows you to give
[13:26] custom cohorts of existing or previous subscribers
[13:29] a free or discounted subscription
[13:31] for a specific duration distributed inside of your app.
[13:36] And offer codes equip you with additional flexibility
[13:38] for merchandising offers both inside and outside of your app.
[13:44] There are a few key scenarios to consider
[13:46] in order to create relevant subscription offers
[13:48] that entice customers to stay subscribed
[13:51] to your service for longer.
[13:53] You can use offers to save low-engaging customers
[13:55] from canceling their subscription.
[13:58] And you can also use offers to try and reengage customers
[14:01] that have already turned off auto-renewal for your service.
[14:05] Some of these customers might still have
[14:07] remaining days of service to enjoy your subscription,
[14:10] while others might have fully churned
[14:11] from the subscription already.
[14:13] Let's now discuss some strategies
[14:15] to help engage customers in each of these three scenarios.
[14:20] You may have active customers
[14:22] who still have auto-renew enabled,
[14:24] but are at risk of canceling their subscription
[14:26] due to low engagement in the product.
[14:28] This is a critical opportunity to save customers
[14:31] from turning off auto-renew and churning from your service.
[14:35] You can use these offers as opportunities
[14:37] to communicate the value of your service,
[14:39] or point customers to new features and capabilities
[14:42] that they may not be aware of.
[14:44] You can provide them with a free period or offer
[14:47] to upgrade or downgrade them to a different product
[14:50] that may be more suitable for their desired usage.
[14:54] It's most effective to distribute these offers
[14:56] outside of your app,
[14:58] such as in emails or push notifications,
[15:00] to improve your chances of the customer seeing them.
[15:04] Here's an example from the hypothetical app Ocean Journal.
[15:07] They've sent an email to a low-engaged customer
[15:10] with an offer to enjoy the next month of service for free.
[15:13] They've contextualized the message
[15:15] with an announcement of a new subscription feature
[15:18] that allows customers to access content offline.
[15:21] If a customer has already turned off auto-renew
[15:24] but still has access to your subscription,
[15:26] you can surface offers to attempt to prevent them
[15:29] from fully churning and losing service.
[15:32] Many customers find themselves in this scenario,
[15:35] as they tend to cancel their plans in advance
[15:37] of their renewal date.
[15:38] In fact, over 90 percent of customers cancel plans
[15:42] with at least two days of service remaining,
[15:44] and many continue to return to the app
[15:46] while throughout the remainder of the term.
[15:49] You can leverage this window to provide offers
[15:52] for discounted service that motivate customers to continue
[15:55] subscribing while showcasing the value of your subscription.
[15:59] Consider distributing these offers in your app
[16:02] to reach the customers who are still utilizing aspects
[16:05] of your subscription.
[16:07] Here's another example from Ocean Journal.
[16:10] They're presenting an offer for 50 percent off
[16:12] of a customer's next month of service
[16:14] in the home screen of their app.
[16:16] In the message,
[16:17] they've highlighted the customer's progress
[16:19] towards their monthly surfing goal, and clearly communicated
[16:22] the subscription's impact in helping them achieve it.
[16:26] In the event that a customer fully churns
[16:28] from your subscription and loses access to your service,
[16:32] you can use subscription offers to try and win them back.
[16:35] However, it's important to determine the optimal time
[16:38] after a customer churns to begin providing discounts
[16:41] for your specific app.
[16:43] Keep in mind that providing discounts
[16:45] as soon as your customer's subscription ends
[16:47] may lead to unintended behavior,
[16:50] as users may cancel their plans in order to receive discounts.
[16:54] Once you begin distributing these offers,
[16:56] consider giving deeper discounts as the amount of time churned
[16:59] continues to grow.
[17:01] And since these customers are likely no longer using your app,
[17:04] the most effective method to distribute these offers
[17:07] are through emails and push notifications.
[17:10] Here's how this might look if Ocean Journal
[17:12] surfaced preexisting customers with an offer.
[17:15] They're using push notifications to distribute an offer
[17:18] for 50 percent off the next three months of service.
[17:21] If the customer dismisses it,
[17:23] they can consider sending another offer in the future.
[17:26] But they should avoid sending the customer too many offers
[17:29] to prevent the behavior from feeling spammy.
[17:33] So billing retry, billing problem message,
[17:35] billing grace period, and subscription offers
[17:38] are some of the ways the App Store
[17:39] helps retain your customers for longer.
[17:42] Now that we know what these features are
[17:44] and how to use them,
[17:46] Hemant will discuss how to successfully engineer them.
[17:50] Hemant: Thank you, Bryan.
[17:51] In this section, we'll discuss the best practices you'll need
[17:54] to consider when implementing App Store features
[17:57] to prevent churn and retain subscribers for your app.
[18:02] Before the subscription renewal,
[18:03] the App Store checks for any billing issues
[18:06] that might delay or prevent the subscription
[18:09] from being automatically renewed.
[18:12] These checks include ensuring a customer has an active
[18:16] and valid payment method on file
[18:18] to process the subscription renewal.
[18:21] In case they do not, the App Store proactively
[18:24] notifies the customer to update the payment method on file
[18:27] before the subscription renewal.
[18:30] To deter fraud, the App Store conducts fraud and risk checks
[18:34] on the customer profile and payment method on file.
[18:38] And lastly, when applicable, the customers are also notified
[18:42] about upcoming subscription renewal.
[18:45] In addition to all these checks,
[18:47] App Store provides a set of features to prevent churn
[18:50] and retain subscribers, which Bryan covered earlier.
[18:54] Let's begin by taking a look at the best practices
[18:57] you need to consider when implementing these features,
[19:01] starting with features such as billing retry
[19:04] and billing problem message.
[19:06] These features are a platform benefit and are enabled
[19:09] for you by default to prevent involuntary churn.
[19:13] A subscription automatically enters a billing retry period
[19:18] for 60 days when it fails to renew due to payment issue.
[19:23] During this period,
[19:25] Apple attempts to recover a subscription.
[19:28] And depending upon the scenarios,
[19:30] the subscription status may change.
[19:32] Let's cover scenarios that you need to account for
[19:35] when a subscription is in a billing retry period.
[19:39] Here, we have a customer whose subscription failed to renew
[19:42] due to payment issue and is in a billing retry period.
[19:46] To identify a subscription in billing retry
[19:49] and to stop providing service,
[19:51] you can use the StoreKit renewal state property
[19:54] inBillingRetryPeriod.
[19:56] This allows you to identify subscription status
[19:59] and determine access to service without a need for a server.
[20:04] However, to receive updated subscription status in real time
[20:08] you can choose to enable App Store server notifications.
[20:12] Once enabled, you'll receive a notification type
[20:15] DID_FAIL_TO_RENEW when a customer enters billing retry.
[20:20] Now, a subscription in billing retry can be recovered anytime
[20:24] over the period of 60 days.
[20:26] And once recovered,
[20:27] you need to start providing service to the customer.
[20:31] So in this scenario, consider the customer
[20:33] has updated their payment method on file,
[20:36] which renewed their subscription.
[20:38] Once a subscription is recovered,
[20:40] the renewal state will be updated to subscribed.
[20:44] And you'll receive notification
[20:46] DID_RENEW with subtype BILLING_RECOVERY
[20:49] indicating a successful renewal.
[20:51] Since the subscription is recovered
[20:53] in the billing retry period,
[20:55] you'll have a new subscription expiration date.
[20:58] Now, for a scenario when the App Store reaches
[21:01] the billing retry limit
[21:03] and is unable to recover the subscription,
[21:05] the subscription expires and the renewal state
[21:08] will be updated to EXPIRED.
[21:10] And you'll receive App Store server notification EXPIRED
[21:14] with subtype BILLING_RETRY.
[21:18] In addition, some of the best practices
[21:20] you need to consider for subscription
[21:22] in billing retry include:
[21:25] is to not merchandise a customer if they are
[21:28] already in billing retry since the App Store
[21:31] is in process of recovering the subscription.
[21:34] This is also important if you provide service cross platform.
[21:39] As Bryan mentioned earlier, if the customer is recovered
[21:42] within 60 days, they continue to accrue
[21:45] their days of paid service, which can help you increase
[21:48] your proceeds to 85 percent.
[21:52] It's important to know that the customer can opt out
[21:55] of billing retry by cancelling the subscription.
[21:58] In this case, App Store stops the billing retry attempts.
[22:03] A subscription can also enter a billing retry when you remove
[22:08] an auto-renewal product from sale.
[22:10] This subscription is not recovered
[22:13] unless the auto-renewal product is cleared for sale again
[22:17] within 60 days.
[22:19] You can use the StoreKit property expirationReason
[22:22] and expirationIntent on a server
[22:25] to identify subscriptions in this state.
[22:28] And to summarize, you can validate your app
[22:31] and server implementation using App Store sandbox
[22:35] for a subscription in the billing retry state.
[22:39] To further accelerate the subscription recovery,
[22:41] App Store sends a billing problem message
[22:44] to customers in app to help them resolve the issue.
[22:49] You can choose to defer the billing problem message
[22:51] for a customer if you do not want to interrupt
[22:54] their specific app experience.
[22:56] To do so, you can use
[22:58] StoreKit Message API, property .reason
[23:01] and value .billingIssue.
[23:04] For more information, see WWDC23 sessions
[23:09] "What's New in StoreKit 2 and StoreKit Testing in Xcode"
[23:12] and "Explore testing in-app purchases."
[23:16] Now, let's discuss the feature
[23:18] you as a developer can adopt to handle the impact
[23:22] of involuntary and voluntary churn.
[23:25] We'll start by looking into the billing grace period.
[23:29] To enable grace period configuration for your app,
[23:32] navigate to your App Subscription section
[23:34] in App Store Connect.
[23:36] This will open up a dialog which will allow you
[23:38] to configure a billing grace period
[23:40] for your app.
[23:43] You can then select from available grace period duration.
[23:47] You can also select the eligibility
[23:50] for the billing grace period and select the environment.
[23:54] You can choose to enable it first in the sandbox
[23:57] or choose to enable it in both sandbox and production.
[24:01] Your selected configuration will be visible in App Store Connect
[24:05] once you confirm.
[24:07] Once enabled, a billing grace period begins
[24:10] when subscription fails to renew.
[24:13] Here are all the billing retry scenarios
[24:15] that we previously discussed.
[24:18] When you enable the billing grace period,
[24:20] you need to account for additional scenarios
[24:22] in the subscription life cycle.
[24:25] Now, let's illustrate the scenario for the customer
[24:28] after enabling the billing grace period.
[24:32] Here, since the grace period is enabled, the customer
[24:35] will retain full access to your app's paid content
[24:38] while Apple attempts to recover the subscription.
[24:42] To identify a subscription in a billing grace period
[24:45] and to continue providing service,
[24:47] the renewal state will be updated to inGracePeriod
[24:50] and you'll receive notification type DID_FAIL_TO_RENEW
[24:54] along with subtype GRACE_PERIOD.
[24:57] A customer can recover in the billing grace period
[25:00] with no interruption to your paid days of service
[25:03] and the subscription expiration date remains the same.
[25:07] Once the customer recovers, the renewal state
[25:10] will be updated to subscribed, and you'll receive notification
[25:14] DID_RENEW with subtype BILLING_RECOVERY.
[25:18] A customer may not recover in the billing grace period,
[25:22] after which you can stop providing them the service
[25:25] as the customer enters in billing retry.
[25:29] And the renewal state
[25:30] will be updated to inBillingRetryPeriod
[25:34] and you'll receive notification GRACE_PERIOD_EXPIRED.
[25:39] Similarly, these additional use cases can also be validated
[25:43] in the App Store sandbox for both your app and server,
[25:47] when you enable a billing grace period.
[25:50] Lastly, now let's discuss subscription offers.
[25:54] We'll take a look at these two scenarios.
[25:56] And I'm going to cover things you need to consider
[25:59] when implementing a relevant subscription offer
[26:01] into your app and server.
[26:04] In this first scenario, we try to reengage a customer
[26:07] who has turned off auto-renewal,
[26:09] but still has remaining days of service
[26:12] to enjoy your app.
[26:13] Here we are using promotional offers
[26:16] as our tool to create subscription offers
[26:18] for the cohort of existing subscribers.
[26:21] To identify subscription in this cohort, you can use
[26:25] StoreKit "RenewalStateProperty = subscribed"
[26:28] and renewal info property "willAutoRenew = false."
[26:33] On the server side, you can use
[26:35] Subscription Status API properties "status = 1"
[26:39] and "autoRenewStatus = 0."
[26:42] In addition, if you have
[26:44] App Store Server Notification enabled,
[26:47] you'll receive notification type DID_CHANGE_RENEWAL_STATUS
[26:51] and subtype AUTO_RENEW_DISABLED
[26:53] in real time when the customer turns off
[26:56] the subscription renewal.
[26:58] Now, some of the best practices you need to consider
[27:01] when implementing a promotional offer
[27:03] is to merchandise the offer details to the customer
[27:07] using the promotionalOffers property of StoreKit,
[27:10] instead of hardcoding or fetching it from your server.
[27:14] For promotional offers, it's important to send a signature
[27:18] at the time of purchase,
[27:20] for example, right before merchandising offer.
[27:24] This will help you to ensure
[27:25] that you have a recent time stamp
[27:27] and are using up-to-date offer configuration.
[27:31] To streamline the process
[27:33] and to help you generate signature,
[27:35] we have introduced App Store Server Library,
[27:37] which provides you with a framework
[27:39] to securely generate signature on your server.
[27:42] In addition, it helps you easily adopt
[27:45] App Store Server API and notifications.
[27:49] To identify promotional offer redemption, you can use
[27:53] JWSTransaction, which will contain offerType value = 2
[27:58] and the offerIdentifier.
[28:00] The offerIdentifier will contain the value
[28:03] which you have configured in App Store Connect
[28:06] when setting up the promotional offer.
[28:09] You'll receive the notification type
[28:11] OFFER_REDEEMED in real time when the customer redeems
[28:14] an offer along with all applicable subtypes.
[28:18] For more information
[28:19] on promotional offer best practices,
[28:21] watch the WWDC sessions "Meet App Store Server Library"
[28:26] and "Subscription offers best practices."
[28:31] Now, for a scenario when a customer is churned
[28:34] and may not be actively using your app.
[28:37] To identify subscribers in this cohort,
[28:40] you can use StoreKit: RenewalState property = expired
[28:44] and renewal info property: willAutoRenew = false.
[28:49] On the server side, you can use
[28:50] Subscription Status API properties "status = 2"
[28:54] and "autoRenewStatus = 0."
[28:58] On App Store Server Notification,
[29:00] you'll receive notification type EXPIRED
[29:03] and subtype VOLUNTARY when the subscription expires.
[29:08] For this scenario, we are using offer code
[29:10] as a tool to win back the customer for two reasons.
[29:14] First, it will help you merchandise and provide offers
[29:18] to customers within your app or outside the app.
[29:22] Second, you can embed the offer code deep link
[29:25] in push notification or emails
[29:28] to begin the offer redemption flow and win back the customer.
[29:32] For more information on offer code implementation
[29:35] and best practices, watch our Tech Talks
[29:38] "Subscription Offer Codes"
[29:40] and "Optimize subscription for success: acquisition."
[29:45] Now, the App Store provides you
[29:47] with all the helpful transaction information on the device
[29:51] and server that enables you to entitle customers accurately
[29:55] and provide service.
[29:57] Expanding on that, we introduce new properties
[30:00] in transaction information to help you know
[30:03] your App Store product and offer configuration,
[30:06] which includes properties such as price, currency,
[30:11] and offerDiscountType.
[30:13] You can leverage these properties to understand
[30:16] your offer redemption details.
[30:19] You can also leverage
[30:21] the recentSubscriptionStartDate property
[30:23] to calculate the total period the customer was subscribed
[30:26] to a subscription.
[30:29] This will help you get an idea about customer loyalty
[30:32] and make the decision to provide subscription offer.
[30:36] Let's take an example.
[30:38] A customer purchased a monthly subscription on January 25
[30:43] and continuously renewed over a monthly period.
[30:47] However, on December 5, the customer decided
[30:50] to disable the subscription renewal, which may result
[30:54] in the subscription getting churned on December 25.
[30:57] We'll consider this period as a safe period.
[31:01] During the period, you can make a proactive decision
[31:04] to present a subscription offer to the customer
[31:07] based on their length of the subscribed period.
[31:10] If the customer chooses to accept the offer,
[31:13] they will renew on December 25.
[31:16] To summarize, Apple initiated features
[31:19] like billing retry and billing problem message --
[31:22] and in addition, adopting features
[31:25] like billing grace period and subscription offers --
[31:28] will help you prevent churn and retain subscribers for your app.
[31:33] For more information on getting started
[31:35] with subscriptions or details about our subscription tools,
[31:40] you can find auto-enable subscription documentation
[31:42] on developer.apple.com.
[31:45] This documentation contains all resources
[31:48] and applicable links for your reference in one place.

## Code

Not available on page
