---
source_url: "https://developer.apple.com/videos/play/tech-talks/111381/"
video_id: "tech-talks-111381"
title: "Get started with Apple Pay on the Web"
year: 2024
fetched_at: "2026-06-17T14:51:05+00:00"
---

# Get started with Apple Pay on the Web

## Title

Get started with Apple Pay on the Web

## Description

Adding Apple Pay to your website elevates your customer experience. Learn how to present Apple Pay as a payment option, validate your merchant session, and authenticate and process payments. You'll also find out how to configure your environment, set up transactions using the Apple Pay demo site, and test your implementation.

## Video Link

https://devstreaming-cdn.apple.com/videos/tech-talks/111381/1/5390DD57-0C09-48CF-B913-BE4CA90D712B/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:38 | Apple Pay Overview | 38 | 252 | [Open](https://developer.apple.com/videos/play/tech-talks/111381/?time=38) |
| 4:12 | Configure Environment | 252 | 404 | [Open](https://developer.apple.com/videos/play/tech-talks/111381/?time=252) |
| 6:44 | Implement Apple Pay | 404 | 1284 | [Open](https://developer.apple.com/videos/play/tech-talks/111381/?time=404) |
| 21:24 | Test Solution | 1284 | 1368 | [Open](https://developer.apple.com/videos/play/tech-talks/111381/?time=1284) |

## Resources

- [Apple Pay Platform Integration Guide](https://developer.apple.com/download/files/Apple-Pay-Platform-Integration-Guide.pdf)
- [Apple Pay Sandbox Testing](https://developer.apple.com/apple-pay/sandbox-testing/)
- [TN3103: Apple Pay on the Web troubleshooting guide](https://developer.apple.com/documentation/Technotes/tn3103-apple-pay-on-the-web-troubleshooting-guide)
- [Apple Pay Merchant Integration Guide](http://developer.apple.com/apple-pay/Apple-Pay-Merchant-Integration-Guide.pdf)
- [Apple Pay on the Web Interactive Demo](https://applepaydemo.apple.com)
- [Apple Pay](https://developer.apple.com/documentation/passkit/apple_pay)
- [HD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111381/1/5390DD57-0C09-48CF-B913-BE4CA90D712B/downloads/tech-talks-111381_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111381/1/5390DD57-0C09-48CF-B913-BE4CA90D712B/downloads/tech-talks-111381_sd.mp4?dl=1)

## Related Video Links

- **WWDC23**: [Rediscover Safari developer features](https://developer.apple.com/videos/play/wwdc2023/10262)

## Summary

Not available on page

## Transcript

[00:00] Tom Grant: Welcome! My name is Tom and I'm a member
[00:02] of the Apple Pay E-Commerce team.
[00:05] Since the launch of Apple Pay, I've worked with various
[00:07] technical teams to help launch merchant and payment gateway
[00:10] Apple Pay e-commerce integrations.
[00:12] Today, I'm excited to share some of the key knowledge
[00:15] and best practices we've accumulated over the years,
[00:17] and show you how to integrate Apple Pay
[00:19] into your website using the Payment Request API.
[00:23] Apple Pay was launched in the US in October 2014.
[00:26] And since then, we have made incredible progress.
[00:30] Apple Pay is now live in over 75 markets around the world,
[00:33] and millions of brands have it integrated
[00:35] into their apps and websites.
[00:38] Apple Pay works by using
[00:39] device-specific tokenized card credentials.
[00:43] Apple Pay transactions are processed
[00:44] just like a regular credit or debit card.
[00:47] And Apple does not process Apple Pay payments,
[00:49] so you will still need a relationship
[00:51] with a payment service provider.
[00:53] This might be the same provider that you use
[00:55] to accept payments online today.
[00:57] To get a better understanding of the payment process,
[01:00] let's look at what happens during a transaction
[01:02] for Apple Pay on the web.
[01:04] The transaction flow starts when your customer clicks
[01:06] on the Apple Pay button and the payment sheet appears,
[01:09] allowing them to select and confirm their details.
[01:12] The customer then authenticates the transaction,
[01:14] and the payment data is encrypted
[01:16] and passed to the website.
[01:18] Your website sends the Apple Pay payment object
[01:20] to the merchant server.
[01:22] Your server receives the payment object and sends the data
[01:25] to your payment service provider for processing.
[01:27] The payment service provider decrypts the payment data,
[01:30] then formats and sends an authorization message
[01:33] to the acquirer, who then sends the payment
[01:35] to the payment network.
[01:37] The payment network de-tokenizes the data
[01:39] and sends the card number to the issuer for authorization.
[01:42] The payment confirmation is then sent back through the chain,
[01:45] and the customer is notified by a checkmark
[01:47] on the payment sheet.
[01:49] Now, this journey looks like a lot, but in reality,
[01:52] this all happens in just a few seconds.
[01:55] Now that we know what is happening behind the scenes
[01:57] during an Apple Pay transaction on the web,
[01:59] let's take a look at the customer experience.
[02:02] To do so, we're going to head over
[02:04] to the Apple Pay demo site at applepaydemo.apple.com.
[02:08] This site is a great resource to get to grips
[02:11] with Apple Pay on the web,
[02:12] and allows you to set up and test transactions
[02:14] without your card being charged.
[02:17] If you're running into challenges
[02:18] when working on your integration,
[02:20] the Apple Pay demo website is a great place to come back
[02:23] and help you figure it out.
[02:25] This tool supports many different types
[02:26] of Apple Pay configuration,
[02:28] including shipping information, error handling, and more.
[02:32] But for now, let's keep it simple
[02:34] and stick to the default settings
[02:35] to see what a basic transaction looks like.
[02:39] It starts when clicking the Apple Pay button.
[02:42] A modal will appear on screen,
[02:43] which we refer to as the payment sheet.
[02:46] The customer selects their payment options
[02:48] and authenticates the transaction.
[02:50] The transaction is sent for processing and the outcome
[02:52] will be displayed at the bottom of the payment sheet.
[02:55] And with the payment completed, the payment sheet will dismiss.
[02:59] And as easy as that, we've completed a sample payment.
[03:02] Now that you've seen what a typical Apple Pay transaction
[03:04] looks like, let's get set up to accept Apple Pay.
[03:08] We're going to be taking a look at integrating Apple Pay
[03:11] with the Payment Request API.
[03:13] The Payment Request API provides a cross-browser standard
[03:16] that lets you collect payment, shipping address,
[03:19] and contact information from your customers.
[03:22] You can then use this information
[03:23] to process their order.
[03:25] The Payment Request API simplifies the payment journey
[03:28] while also ensuring security, consistency, and accessibility.
[03:33] If you've integrated Apple Pay already
[03:35] with the Apple Pay JavaScript API,
[03:37] the steps in this video should be familiar to you.
[03:40] So let's see what we need to do to get Apple Pay integrated.
[03:44] First, I'll share the steps required
[03:45] to configure your environment in order to accept Apple Pay.
[03:49] Next, I will show you how to implement Apple Pay,
[03:51] from creating a payment request
[03:53] through to completing a transaction.
[03:56] And finally, I will take you through some tools you can use
[03:59] to test your Apple Pay implementation.
[04:01] We've got a lot to cover, and by the end of the session,
[04:04] you'll have an in-depth understanding
[04:05] on how to integrate Apple Pay into your website.
[04:08] So, let's get started by getting your environment configured.
[04:12] First off, confirm that your payment service provider
[04:15] supports Apple Pay transactions.
[04:18] They may also offer Apple Pay through their own SDK,
[04:21] which can be a reliable and easy way
[04:23] to add Apple Pay to your site.
[04:26] Confirm that your server has a valid SSL certificate
[04:29] and is able to use TLS version 1.2 or newer.
[04:32] This will be needed to communicate
[04:33] with the Apple Pay servers.
[04:35] Finally, make sure all pages where Apple Pay is displayed
[04:39] are served over https://.
[04:42] With these items confirmed, we can begin to create
[04:44] the credentials you will use in your Apple Pay setup.
[04:48] Now, there are two main ways to create these credentials.
[04:51] You can create and manage these yourself
[04:53] through the Apple Developer Portal,
[04:55] or register directly with your payment service provider.
[04:58] To understand the specific configuration
[05:00] required for your website, please reach out
[05:02] to your payment service provider for more information.
[05:06] In the following steps, I'll show you
[05:07] how to create and manage your credentials
[05:09] through the Apple Developer Portal.
[05:11] Your organization may already have an Apple Developer account,
[05:14] especially if they have an app on the App Store already.
[05:17] Ask your account admin to add you
[05:19] under the Users and Access sections on App Store Connect.
[05:23] If your organization doesn't already have an account,
[05:26] sign up on developer.apple.com.
[05:29] At the heart of every Apple Pay transaction
[05:32] is the merchant identifier,
[05:34] which identifies you as able to accept Apple Pay payments.
[05:38] This is unique to each merchant,
[05:39] and we recommend using a reverse domain name-style string.
[05:44] Next, create a payment processing certificate.
[05:47] This will be used to securely encrypt and decrypt
[05:50] the payment data passed to you from your customers' devices.
[05:54] You will likely receive a certificate signing request
[05:56] from your payment service provider to create this,
[05:58] as they will be the party decrypting the transaction.
[06:02] Then, create a merchant identity certificate.
[06:05] This certificate is used to verify your identity
[06:07] as a merchant when your customer initiates a payment.
[06:10] Lastly, register and verify the domains and subdomains
[06:13] where you will display the Apple Pay button on your website.
[06:17] To do this, you will enter the fully qualified domain
[06:20] you wish to be verified under the Merchant Domain section
[06:22] in the Apple Developer Portal.
[06:24] A file will be generated which you will download and place
[06:27] at the .well-known path on your server.
[06:30] You will then click the Verify button,
[06:32] and Apple servers will reach out to that location
[06:34] to verify its presence.
[06:37] With your environment configured and your merchant ID created,
[06:40] you can now implement Apple Pay into your website.
[06:44] For a better understanding of what we are building,
[06:46] let's take a look at a more detailed view
[06:48] of an Apple Pay transaction on the web.
[06:51] It begins when the customer clicks or taps
[06:53] on the Apple Pay button.
[06:55] The website creates a payment request
[06:57] containing all of the details for the transaction,
[07:00] and reaches out to the merchant server to request a new session.
[07:04] Once the merchant's identity is verified,
[07:06] the Apple Pay servers generate and return
[07:08] a merchant session object.
[07:10] This is passed back to the site
[07:12] to complete the validation process.
[07:14] The customer can then confirm the details on the payment sheet
[07:17] and authenticate the transaction using Face ID,
[07:20] Touch ID, or their passcode.
[07:22] The payment data is generated on the user's device
[07:24] and securely sent to Apple Pay servers to be encrypted
[07:27] with the merchant-specific payment processing certificate.
[07:30] The payment data is then returned to your website.
[07:34] The data is then sent to the payment service provider
[07:36] to be decrypted and processed.
[07:39] The payment status is returned by the payment service provider.
[07:42] The website notifies the user whether the transaction
[07:45] was a success, and if so, the payment sheet is dismissed.
[07:49] This overall process can be grouped into four key stages:
[07:53] presenting Apple Pay, merchant validation,
[07:57] payment authentication, and payment processing.
[08:01] First up is presenting Apple Pay,
[08:03] which includes showing the Apple Pay button
[08:05] and displaying the payment sheet.
[08:07] Next up is merchant validation, where certificates are exchanged
[08:11] between Apple and the merchant server using two-way TLS.
[08:15] Then we have payment authentication,
[08:18] where the payment is confirmed and generated.
[08:21] And finally, the payment processing stage,
[08:23] which is largely handled between the merchant
[08:25] and the payment service provider.
[08:28] Together, these steps form the basis
[08:30] of a typical Apple Pay payment on the web.
[08:33] We will use this flow to structure our approach
[08:35] to implementing Apple Pay.
[08:37] Let's start by presenting Apple Pay as a payment option
[08:40] on our website.
[08:42] You should display the Apple Pay button
[08:44] whenever your customer is using a supported device.
[08:47] To check if your customer's device supports Apple Pay,
[08:49] call ApplePaySession.canMakePayments.
[08:53] It's important to consider which type of button
[08:55] best fits your checkout journey.
[08:57] The Apple Pay API provides many button types
[09:00] and a variety of styles to use in your website,
[09:03] so you can choose the button that best fits
[09:05] the flow of your purchase experience.
[09:08] Use the system-provided buttons to guarantee you are using
[09:10] an Apple-approved font, color, caption, and style.
[09:15] The button can be imported into your site
[09:17] using either JavaScript or CSS, and the style, type,
[09:21] and localization can easily be set with attributes.
[09:25] To add the button using the JavaScript SDK,
[09:28] load the button script from the content delivery network.
[09:31] You can set CSS properties, such as the border radius,
[09:34] to better align the button with your current UI.
[09:37] Finally, add the Apple Pay button element to the page,
[09:40] setting the attributes for the style, type, and locale.
[09:44] For this example, we have chosen to use the black button style
[09:47] with the "Check Out with Apple Pay" caption
[09:49] and localized it to German.
[09:52] To view the available Apple Pay button options,
[09:54] let's go back to the Apple Pay demo site
[09:56] that we took a look at earlier.
[09:58] Here, you can quickly and easily change the Apple Pay button's
[10:01] attributes and CSS properties, showing the result in real time
[10:05] at the bottom of the page.
[10:06] This is a quick and easy way to generate Apple Pay buttons
[10:10] and copy and paste the code onto your website.
[10:12] Here, you can select the type of button.
[10:15] I have chosen black.
[10:17] Then you can choose the type to best fit the situation.
[10:20] And the last attribute would be the language.
[10:23] Let's localize this to German like in the previous example.
[10:27] Further down, you have the CSS properties,
[10:30] such as the button width, height,
[10:32] corner radius, and padding.
[10:36] The configuration for the button is displayed and updated
[10:38] within the code block just below the options.
[10:41] This can be copied and pasted into your existing code.
[10:45] There are a number of different payment request types available,
[10:48] allowing you to present additional information
[10:50] about the transaction to the customer.
[10:53] A typical transaction is for a one-time payment,
[10:56] but Apple Pay also provides payment request options
[10:58] for recurring payments, such as subscriptions;
[11:02] automatic reload payments, such as store card top-ups;
[11:06] and deferred payments, such as for a preorder.
[11:09] For now, let's look at building a payment request
[11:11] for a one-time payment.
[11:14] To accept Apple Pay payments using the Payment Request API,
[11:18] you first need to specify it as a payment method
[11:20] using its identifier,
[11:22] in this case apple.com/apple-pay.
[11:26] Alongside the identifier,
[11:28] we also need to include some associated data.
[11:31] This includes a version number, and we recommend using
[11:34] the latest version available, as this comes
[11:36] with all of the latest Apple Pay functionality.
[11:38] Check out developer.apple.com for the latest information.
[11:42] We also need the merchantIdentifier
[11:44] configured earlier,
[11:45] what capabilities and networks you wish to support,
[11:49] and the country code where the payment will be processed.
[11:52] It is especially important that this is set correctly
[11:55] to ensure a compatible cryptogram
[11:56] is generated in PSD2 markets.
[12:00] You can optionally include required contact details
[12:03] for either the customer's billing address,
[12:05] shipping address, or both.
[12:07] Here, we are requesting the customer's shipping address.
[12:11] However, trust and privacy are extremely important
[12:14] to think about when requesting customer data.
[12:17] Only request information necessary
[12:19] to service the transaction to ensure you are getting
[12:21] the best conversion with Apple Pay.
[12:24] You next need to create a details object
[12:26] for the transaction.
[12:27] This includes display items,
[12:30] where you can include taxes, charges, and discounts;
[12:33] shipping options to allow the customer
[12:35] to choose how their order is shipped,
[12:37] which is great for offering an express checkout option;
[12:40] and finally the total,
[12:42] containing the currency and amount to be charged,
[12:44] and a label containing the name for the merchant.
[12:47] The merchant name value should be the name
[12:49] the customer associates with the business,
[12:51] and will be displayed next to the word "pay"
[12:53] in the payment sheet.
[12:55] The details object is also where you would include
[12:57] any modifiers for the transaction.
[13:00] Modifiers contain transaction details that apply
[13:02] only under certain conditions.
[13:05] For example, you may wish to add a surcharge
[13:07] for paying with a credit card.
[13:10] If you wanted to request a recurring payment,
[13:12] such as for a subscription, this is also where
[13:15] you would include the details of the recurring request.
[13:19] We can now bring all of these elements together
[13:21] to initiate a new payment request.
[13:24] Create a new payment request object
[13:25] and pass in the methods, details, and options
[13:28] into the constructor.
[13:30] As we've explored,
[13:31] one of the great benefits of Apple Pay
[13:33] is that it can be used as an express checkout option
[13:36] to help improve conversion.
[13:38] You will want to make the experience
[13:39] as seamless as possible.
[13:41] To do so, you should check
[13:42] that the user has a card available to make the payment
[13:45] before displaying the Apple Pay button.
[13:47] This can be done by using
[13:49] Payment Request's canMakePayment method.
[13:52] This method checks that the customer
[13:54] is on an Apple Pay-supported device and browser,
[13:56] and resolves to true only if the customer
[13:58] has a card available to make a payment.
[14:01] When the customer taps on the Apple Pay button,
[14:03] you should use the show method to display the payment sheet.
[14:07] Once the payment sheet is displayed,
[14:09] it shows the processing animation
[14:11] and immediately starts the merchant validation process.
[14:14] So, let's see what that involves.
[14:17] The merchant validation process is completed
[14:20] for every Apple Pay on the Web transaction
[14:22] and is an important security measure
[14:24] to ensure that the payment is being processed
[14:26] by a legitimate and authorized merchant.
[14:30] This helps protect users from fraudulent transactions
[14:33] and enhances the overall security
[14:34] of the payment process.
[14:36] There are three parties in the merchant validation process:
[14:40] the merchant website, the merchant server,
[14:43] and the Apple Pay server.
[14:45] When the Apple Pay button is pressed,
[14:47] merchant validation is automatically triggered
[14:49] with a call to the onmerchantvalidation handler.
[14:52] Inside of this handler, a call will need to be made
[14:55] to an endpoint on the merchant server
[14:57] asking for a new session to be created
[15:00] using the static hostname, apple-pay-gateway.apple.com
[15:05] as the validation URL.
[15:07] To ensure your certificates remain secure,
[15:09] the request to the Apple Pay servers
[15:11] must come from the merchant server
[15:13] and not from the browser directly.
[15:15] This is so your merchant identity certificates
[15:17] remain secure, are not shared with users and other parties,
[15:21] and they cannot imitate your website.
[15:23] To request a new session,
[15:25] the merchant server builds a session request payload
[15:28] and posts it to the Apple Pay servers
[15:29] using two-way TLS.
[15:32] The certificate used for this connection
[15:34] is the merchant identity certificate.
[15:36] Once the merchant's identity is validated,
[15:39] a new merchant session object is generated
[15:41] and returned to the server.
[15:44] This object should not be modified in any way,
[15:47] otherwise merchant validation will fail.
[15:51] The merchant session object is then passed back to the browser.
[15:54] You then pass the merchant session object
[15:56] to the completion method
[15:58] to complete the merchant validation process.
[16:01] The system will then enable the payment sheet
[16:02] for customer interaction.
[16:04] Let's see how to accomplish this process in your code.
[16:08] As soon as the Apple Pay button is pressed,
[16:10] the onmerchantvalidation handler will be triggered.
[16:13] Inside of this handler, a call should be made
[16:16] to an endpoint on the server
[16:17] to handle requesting the merchant session.
[16:20] When received by the browser,
[16:22] the merchant session object is then passed as JSON
[16:24] and used in the complete callback to finish the process.
[16:28] Successful merchant validation
[16:29] results in the payment sheet updating to notify the customer
[16:33] that the payment is ready to be confirmed.
[16:35] Unsuccessful merchant validation will cause the payment sheet
[16:38] to dismiss right after the customer
[16:40] has clicked the Apple Pay button.
[16:42] If you're having trouble with merchant validation,
[16:44] you can use the console
[16:46] in Safari's built-in Web Inspector tool
[16:48] to log errors and objects
[16:49] when working on merchant validation.
[16:51] If you've never used it before,
[16:53] Web Inspector provides a powerful set of tools
[16:56] to debug and inspect web pages, web extensions, and WKWebViews.
[17:01] While you run Web Inspector on your Mac,
[17:04] you can use it to debug your code
[17:05] running on any connected device.
[17:08] To learn more about Web Inspector,
[17:10] check out "Rediscover Safari Developer Features" from WWDC23.
[17:15] With merchant validation covered,
[17:17] let's now dig into payment authentication.
[17:21] When the user changes or updates fields on the payment sheet,
[17:24] these selections are shared through event handlers,
[17:26] allowing the website to respond to user input.
[17:30] Examples of these handlers are
[17:32] the customer-selected payment method,
[17:33] including coupon codes;
[17:35] the chosen shipping option is updated;
[17:37] or there are changes to the location
[17:39] of their shipping address.
[17:41] When the browser calls one of these handlers,
[17:43] you have 30 seconds to process it
[17:45] and call the updateWith callback function.
[17:48] Ensure any server calls to check shipping address validity
[17:51] occur in this 30-second window.
[17:54] If the callback function is not called in this time,
[17:56] a message will appear on the payment sheet
[17:58] stating that the payment could not be completed.
[18:01] Let's look into the onshippingaddresschange handler
[18:04] in more detail.
[18:06] Before the user has authenticated the transaction,
[18:09] redacted shipping contact information
[18:11] is shared with the merchant website.
[18:13] For privacy purposes, this includes
[18:15] only the necessary data
[18:16] for calculating final transaction costs,
[18:19] such as taxes or shipping.
[18:21] Once you've received this information,
[18:23] you can calculate relevant totals.
[18:26] If you determine there is a problem
[18:28] with the address or contact information
[18:29] provided by the customer, you can also create
[18:32] your own customized error messages.
[18:35] Error messaging allows you
[18:36] to highlight the fields that require attention,
[18:38] and provides clear, actionable guidance
[18:40] to make it easier for customers to resolve problems quickly
[18:43] and complete their transaction.
[18:46] When Apple Pay provides you with the data, you can perform
[18:48] the same validation as you would for any manual input fields
[18:51] that you have today on your website.
[18:54] When you determine that there's a problem
[18:55] with the user's address or contact information,
[18:58] you can use ApplePayError
[18:59] to create a customized error message.
[19:02] The details you provide in an ApplePayError include
[19:05] an error code that identifies the area of the payment sheet
[19:08] with the error;
[19:09] contact field, which is the specific field
[19:11] on the payment sheet with the error;
[19:13] and finally the custom message to display on the payment sheet.
[19:16] The ApplePayError is then passed back into the update
[19:19] with callback from the event.
[19:21] You can also verify the user's full address
[19:23] and contact information after they have authorized
[19:26] the transaction with Face ID, Touch ID, or their passcode.
[19:29] If there is an issue with the user's address information,
[19:32] you can allow them to retry the transaction
[19:34] and highlight the issues that need to be fixed.
[19:38] If there are error objects appended to the errors array,
[19:40] you can prevent the user from checking out
[19:42] until the information is in a format
[19:44] that your validation rules expect.
[19:47] It is recommended to be as flexible as possible
[19:49] with the address formats
[19:50] to ensure your users can perform a successful transaction.
[19:55] Also inside of the Apple Pay payload
[19:57] is the payment token, containing the necessary information
[19:59] to process the transaction.
[20:01] If you are performing the decryption of the payment token,
[20:04] you will do so at this point.
[20:06] In most cases, the payment service provider
[20:08] will handle the decryption process,
[20:10] and you can send the token to them directly for processing.
[20:14] This token will also contain
[20:16] the display name of the card used for the transaction,
[20:18] which includes the network
[20:20] and last four digits of the card number.
[20:22] This will differ from the device-specific token
[20:25] and is what you should use to indicate to the customer
[20:27] what card was used for the transaction,
[20:29] such as in the order confirmation email
[20:31] or on their receipt.
[20:34] So, that was payment authentication.
[20:37] Let's finish up by looking at payment processing.
[20:40] Once the process has been performed
[20:42] by the payment service provider,
[20:43] the result must be passed into the complete method
[20:46] to notify the customer of the outcome.
[20:49] For a successful transaction,
[20:50] this would be done by passing in success.
[20:53] This would update the payment sheet with a checkmark,
[20:55] and then dismiss it to complete the Apple Pay payment process.
[20:58] Sometimes, a payment might fail,
[21:01] in which case you can pass fail into the response handler.
[21:04] The payment sheet displays an exclamation point
[21:06] and the customer is prompted to try again,
[21:09] or you can dismiss the payment sheet.
[21:11] And with that, we have now covered
[21:13] the four primary steps required to implement Apple Pay.
[21:17] But of course, no discussion of implementation is complete
[21:21] without a mention of testing.
[21:22] So finally, let's take a quick look at testing your solution.
[21:26] To do so,
[21:27] head over to the Apple Pay sandbox testing site.
[21:30] There, you'll find sandbox credit card numbers
[21:33] that can be provisioned on devices to test
[21:35] your front-end integration and decryption process.
[21:38] Keep in mind that sandbox credit cards
[21:40] will not be processed successfully if sent
[21:42] to a production payment processing environment.
[21:45] Sandbox credit cards are great for testing.
[21:47] However, we recommend that tests are performed with real cards
[21:51] prior to pushing your implementation to production.
[21:54] Testing with real cards ensures your full end-to-end flow
[21:58] of the payment process works as you would expect.
[22:01] And that wraps up testing and my overview
[22:03] of getting started with Apple Pay on the Web.
[22:05] I've covered a lot,
[22:07] from configuration and implementation,
[22:09] to sandbox testing.
[22:10] But before I leave you, I have some next steps
[22:12] to help you continue your Apple Pay integration journey.
[22:15] First, be sure to visit the Apple Pay demo site.
[22:19] It's the best starting point when building
[22:20] your Apple Pay solution.
[22:22] Review the Merchant Integration Guide linked to this session.
[22:25] It provides a ton of details on each step on the path
[22:27] to a well-designed implementation of Apple Pay.
[22:30] And finally, check out the Apple Pay section
[22:33] of the Human Interface Guidelines.
[22:35] There, you'll find detailed user interface guidance
[22:37] on how to present Apple Pay and the payment sheet
[22:40] on your website.
[22:41] Thanks for joining me,
[22:43] and I wish you the best with your Apple Pay integration.

## Code

Not available on page
