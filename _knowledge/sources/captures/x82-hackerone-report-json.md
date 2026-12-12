fetched 2026-12-09 01:12  by the knowledge lane from https://hackerone.com/reports/3000510

HackerOne | Report #3000510 - The /reports/:id.json endpoint discloses potentially sensitive user attributes when reporter summary is present | HackerOne — hackerone.com (2025-02-19)
https://hackerone.com/reports/3000510

HackerOne | Report #3000510 - The /reports/:id.json endpoint discloses potentially sensitive user attributes when reporter summary is present | HackerOne

The /reports/:id.json endpoint discloses potentially sensitive user attributes when reporter summary is present

Timeline 

avinash_

 submitted a report to HackerOne.

February 19, 2025, 10:52am UTC

Hi

The.json endpoint of any disclosed report is leaking reporter's email, OTP backup codes, reporter's phone number, "graphql_secret_token", tshirt size all the reporter account's internal details etc. 

Code• 61 Bytes

1 GET /reports/█████.json HTTP/2 2 Host: hackerone.com

- I was checking Hackerone's disclosed report ██████████ and suddenly during check found .json point is leaking too much data of reporter `████` . I immediately reported it to you.

- PoC:- Leakage of data of reporter

## Impact

Reporter H1 account private data disclosed

avinash_

February 20, 2025, 4:21pm UTC

Anyone listening?

avinash_

February 21, 2025, 2:59pm UTC

Not want to spam here but this report's severity is Critical, It should be remediated faster. Please check this report soon.

jobert

HackerOne staff

February 21, 2025, 4:45pm UTC

Thanks, we're on it.

jobert

HackerOne staff

changed the status to Triaged. 

February 21, 2025, 7:36pm UTC

Thanks again, @avinash_, we were able to reproduce the issue.

jobert

HackerOne staff

changed the status to Retesting The reporter has been invited to perform a retest for $100. 

Updated February 21, 2025, 7:37pm UTC

We've deployed a fix. Would you mind checking whether you can still reproduce the vulnerability?

alfow

filed a duplicate (#3005009) and was invited to participate in this report. 

February 21, 2025, 7:37pm UTC

yash_005

filed a duplicate (#3004950) and was invited to participate in this report. 

February 21, 2025, 7:39pm UTC

cindy0103

filed a duplicate (#3002335) and was invited to participate in this report. 

February 21, 2025, 7:43pm UTC

avinash_

Updated February 21, 2025, 8:49pm UTC

Retest finding result

Are you able to reproduce the vulnerability report?

No, the fix works.

Please provide a short summary with the results of your retest

I went to the same report and found the data is no more getting leaked under "summaries" section, in summaries section it is now detaling only few info about team/reporter like name, bio etc which is always in public. This new behaviour is intended and applicable for both Team and reporter. It seems it is fixed.

avinash_

Updated February 21, 2025, 8:50pm UTC

Hi @jobert - Thank you fo your super duper quick response and fix. The fix is too fast it is really appreciable.

Thank you for redacting sensitive things in report but Please redact the report id: `███` mentoned, it will show other peoples which user's data was leaked and mentioned in this report.

Please also redact the screenshot mentioned in "restest" summary.

awarded $100 to avinash_ for completing the retest. 

February 21, 2025, 8:49pm UTC

Thanks for confirming the fix!

jobert

closed the report and changed the status to Resolved. 

February 21, 2025, 8:49pm UTC

rewarded avinash_ with a $25,000 bounty. 

February 21, 2025, 9:03pm UTC

This was an awesome find, well done! You submitted this vulnerability less than 90 minutes after the change was deployed to production. We will follow up in the next few days with more details about the vulnerability.

jobert

changed the report title from CRITICAL- Leakage of reporter's email, OTP backup codes, password change dates, phone number etc with disclosed report .json endpoint to The /reports/:id.json endpoint discloses potentially sensitive user attributes when reporter summary is present. 

February 21, 2025, 9:04pm UTC

avinash_

February 21, 2025, 9:07pm UTC

@jobert - Surprised, Thank you so much for this amazing bounty. 😊

jobert

added weakness "Information Disclosure". 

February 21, 2025, 9:11pm UTC

Updated April 1, 2025, 6:09pm UTC

Hi @jobert - I went through some of disclosed reports of H1, I've noticed one thing:- When in a report, there is summary written from team side then on opening .json endpoint of that report it is disclosing which participant from team member has posted the summary. For ex:-

The report:- https://hackerone.com/reports/2598548 , A summary has provided by Hackerone, UI shows it as:- "Summary By Hackerone"

Image• 30.57 KiB• F4080488: Screenshot_2025-02-22_at_4.12.48_PM.png

![](https://hackerone-us-west-2-production-attachments.s3.us-west-2.amazonaws.com/29d6nj7r3gfxjz8fpzbzqhhfocsj?response-content-disposition=attachment%3B%20filename%3D%22Screenshot_2025-02-22_at_4.12.48_PM.png%22%3B%20filename%2A%3DUTF-8%27%27Screenshot_2025-02-22_at_4.12.48_PM.png&response-content-type=image%2Fpng&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=ASIAQGK6FURQSQ4OEIMR%2F20261208%2Fus-west-2%2Fs3%2Faws4_request&X-Amz-Date=20261208T204003Z&X-Amz-Expires=3600&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEBwaCXVzLXdlc3QtMiJHMEUCIQDK4ssycprfVbn7P0JDr3Mef6bcgFUJ0MjBUJj98vjUqAIgKePpNrmXh8aTZmjjUxpXAnnpgT5ipzGtLRCXlAzaKLMquwUI5f%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FARADGgwwMTM2MTkyNzQ4NDkiDL99c0WmB1pQVOXpeyqPBVP3wQb%2Fu8tpZtNOj1LUVearkGOqut5eFGjnG3M%2FeGBGN%2Ff%2Fa%2FEkGsWIDtXZmSSAUgVMVT9hIh37A84pHk6z%2B5OYRL9gF3ZL8LtcA1w3b0WCK1qjsDl9NP0zWJSPp6b3JIbDP03T3pjGyTexDFpmaRbGTB%2BpHKiuM3Z1IOH5EXJsFf25FBr6zNuwlDsVh7PRmdgZj%2BolkstC9lcqf2fJzP0rvX4DW1V46Hrub8uybbegUre1ES6Xg3vD9mbup8dUmPqsofZsO%2F8mA477i6EQwItpTqUlVEnGHxg50OR29DYuuJre7R8jcyStbgUzYTpXt%2FD1lGOSiXOBh659gLRvRzE0bUhAz9WEwtzpURS4kZIfa1et%2FJEAVeGQmKedsvllSFlKEajJ33Fuhwz3NVc2Av2gmtiQq479mlzUDE0VWz8ekftrAV3dLQiaU5D8JBhF4P1vJ5gilEhA7aYLruxVAAxYvUjpaFEzjeKCGmn5EhKIEhqfIIlfMqnI1R74vPTcWNy6IM2sjcBE68h2cGk9fitg2XX8XNKsFuf%2BFHvuEMdeW8yGa6ec6AF5fIz4Ym3u3GXU6NfIWqM1tPHoXzFGpWoRNBRIO%2FLGHR0f%2FcBt%2FjsT4izSq36UY2RR1mNotBMB9Ias4W%2BJz81uWgZ%2F8squM656FJeMD25Rorw%2BpMsAGVcvju%2FVojJmTP25jThU4JftI76a8Ts6OdnJM6Ze%2Fb874GRx%2FDgOHmPfaIJJiJobzO%2FzmnNz2rZGimkPPjeqqAtL6Z%2FNC%2FTTuRqYZbX3kA2FtCuomphZWbXEjzc8sTvdgdFNNX%2BpJrCAQZXcEgHt%2B0Dla2ZmiyvtD92T%2FFBuFLj45zLxwiX8emne1iFuF8lk60Yw57Ph2AY6sQFVJnEw%2BEe6KI%2FYnyTe496aR7IJgRP0lz4nV5tsoGEQucCeL2gg%2F3uvlU3Y25k%2BkN5DMD0NIvG3X1p6svbLYdzWUUr0TUQI3pzfWpXMt8XoW%2FqUcXWubjN0XDeXKUNiIb3tQQZLCKhw2amwBntKY%2BbQzOZ6aQCQrErjoMm3isjsO%2FmT9NakNM3ZhPD%2BIByklop9S3sUypYldXgsiJnxzYTKlpv2Lyzz6gUyL%2BX9%2F5Jtx30%3D&X-Amz-SignedHeaders=host&X-Amz-Signature=58ad89b90092f8d8c544dfadeca9d517154e874c4ecc3e83cc0c7970e77e5038)

On opening .json endpoint of report, It is disclosing which participant from team side has posted the summary.

Is disclosing this information publicly an intended behaviour?

Thanks!

- F4080488: Screenshot_2025-02-22_at_4.12.48_PM.png

jobert

February 22, 2025, 9:19pm UTC

No, that's intentional. Thanks for checking!

jobert

February 26, 2025, 6:35pm UTC

Hey @avinash_, we wanted to provide some context on the root cause of this issue and why it wasn't caught through automated testing.

On February 19, 2025 HackerOne upgraded from Rails 6.1.7.9 to Rails 7.1.5.1. Both versions offer the ability to serialize Ruby hashes into JSON. There is a slight difference between the way this works in both versions. Let’s assume we have the following Ruby hash:

Code• 64 Bytes

1 hash = { 2 my_key: 'my_value', 3 'my_key' => 'my_other_value', 4}

This hash contains two keys with the same name, but one key is a symbol and the other a string. You can access them independently, as such:

Code• 67 Bytes

1 hash [:my_key] 2# => 'my_value' 3 4 hash ['my_key'] 5# => 'my_other_value'

If `to_json` is called on this hash in Rails 6.1.7.9, the duplicate key is the one that is used in the JSON output:

Code• 45 Bytes

1 hash. to_json 2# => {"my_key":"my_other_value"}

However, in Rails 7.1.5.1, this behavior changed due to the implementation of the `ActiveSupport::JSON.encode` method. Here is the output in Rails 7.1.5.1, which shows that the JSON output contains a duplicate key due to the fact that JSON does not distinguish between symbols and strings and ActiveSupport now treats them as unique keys:

Code• 65 Bytes

1 hash. to_json 2# => {"my_key":"my_value","my_key":"my_other_value"}

This resulted in exposing sensitive data on the `/reports/:id.json` endpoint. Here is an excerpt of the jbuilder template that serializes report summaries:

Code• 151 Bytes

1 json. merge!(summary. json_attributes) 2 3# ... 4 5 if summary. persisted? 6 # … 7 json. user do 8 json. partial!('users/user', user: summary. user) 9 end 10 end

The `summary.json_attributes` method was implemented as following:

Code• 203 Bytes

1 class ReportSummary < ApplicationRecord 2 # ... 3 belongs_to :user 4 # ... 5 def json_attributes 6 { 7 id:, 8 category:, 9 content:, 10 updated_at:, 11 user:, 12 } 13 end 14 15 # ... 16 end

The `json_attributes` method returns an instance of a `User` object with a symbol as its key, called “user”. When merging this into the jbuilder object, it implicitly calls `to_json` on this object, which serializes all the user attributes. These user attributes contain sensitive information such as email, unverified account recovery phone number, account backup codes, and GraphQL secret token.

When the template is being generated, it eventually calls `json.user` with a partial. The key that is appended to the hash is a string, not a symbol. In Rails 6.1.7.9, when the final hash would be serialized to a JSON string, it would only retain the key that was added last, which was the sanitized user partial. However, after the upgrade to Rails 7.1.5.1, it would retain both keys and, thus, the final JSON would contain a duplicate key; one with the user attributes and one with the user partial. 

At HackerOne we have many automated tests, including tests that verify the JSON structure of this particular endpoint. However, none of these tests failed, which was unexpected. We use the approvals gem to verify JSON structures, often using code that looks similar to this:

Code• 38 Bytes

1 verify(format: :json) { subject. body }

We verified that subject.body after the upgrade did indeed return a duplicate key. The reason why none of the tests failed is because verify parses the JSON again in order to normalize information like IDs, which may change between tests. When parsing JSON in Ruby, only the last instance of a duplicate key is returned:

This means that even though the view returned a duplicate key, tests didn’t fail because it would only see the last instance, which was the exact shape of the object prior to the upgrade.

avinash_

Updated February 28, 2025, 7:58am UTC

Hi @jobert - Sorry for the delay,

Thank you for providing such a great explanation about how and why this issue emerged?, So the villain here was the rails 7.1.5.1 implemented hash key-value pair, As I understood, The main issue is that JSON was not differentiate between symbols and string keys, leading to duplicate keys appearing in the serialized output. This change resulted in exposing sensitive user data at report's .json endpoint. 

> We use the approvals gem to verify JSON structures, often using code that looks similar to this:
> 
> Code• 38 Bytes
> 
> 1 verify(format: :json) { subject.body }

The approval gem parses json structure and comparing them with previous body here? , which is helping to compare and track if there is more data(sensitive/non-sensitive) is getting disclosed or not? Right? 

I've few questions:- 

- Instead of doing single check Can HackerOne add additional checks which inspect raw JSON output here and other json endpoints? or this single "approvals gem" check is sufficient? 
- As you've indicated about `to_json`, Why HackerOne is not using `as_json` instead of `to_json` to avoid unexpected serialization behavior? Since `as_json` will return a hash before serialization and does not retain duplicate keys. I'm only asking this because I got some information about both calls in this blog: https://jonathanjulian.com/2010/04/rails-to_json-or-as_json/ 
- (Optional question): Am I eligible for any swag? 😂

Again Thank you for all of your responses and clarification in this issue.

avinash_

requested to disclose this report. 

March 11, 2025, 5:53am UTC

Hi @jobert - If everything is Ok then Let's disclose it, Thanks! 

jerboa

agreed to disclose this report. 

April 1, 2025, 6:22pm UTC

Hi @avinash_ 

We've publicly disclosed your report on HackerOne. This aligns with our dedication to transparency and improving overall security. Thank you for your valuable contribution to a safer internet!

This report has been disclosed. 

April 1, 2025, 6:23pm UTC

HackerOne

has locked this report. 

April 1, 2025, 7:50pm UTC

h1_chriszo111

April 4, 2025, 9:04am UTC

Hi Avinash, about your swag question: Please check your email inbox. If you don't see anything there, please let me know.

February 19, 2025, 10:52am UTC

Disclosed

April 1, 2025, 6:23pm UTC

Weakness

Bounty
