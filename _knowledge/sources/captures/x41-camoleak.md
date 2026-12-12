fetched 2026-12-07 15:49  by the lifecycle lane from https://www.legitsecurity.com/blog/camoleak-critical-github-copilot-vulnerability-leaks-private-source-code

CamoLeak: Critical GitHub Copilot Vulnerability Leaks Private Source Code — legitsecurity.com
https://www.legitsecurity.com/blog/camoleak-critical-github-copilot-vulnerability-leaks-private-source-code

![Legit logo](https://cdn.prod.website-files.com/6a7d9c4ac878f779eabd435c/6a86d09939ff146ad48c1bd7_Mask.svg)

![Slack logo](https://cdn.prod.website-files.com/6a7d9c4ac878f779eabd435c/6a9a77a1d191bcddb5fb13cc_slack-new-logo-logo-svgrepo-com.svg)

Chat on Slack

Blogs

7

mins read

# CamoLeak: Critical GitHub Copilot Vulnerability Leaks Private Source Code

Get details on our discovery of a critical vulnerability in GitHub Copilot Chat.

Written by

Omer Mayraz

Published on

September 30, 2025

![CamoLeak: Critical GitHub Copilot Vulnerability Leaks Private Source Code](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6ab68011a7860d3b1e6edc1e_2%2520%25282%2529-1.avif)

Get details on our discovery of a critical vulnerability in GitHub Copilot Chat.

## TL;DR:

In June 2025, I found a critical vulnerability in GitHub Copilot Chat (CVSS 9.6) that allowed silent exfiltration of secrets and source code from private repos, and gave me full control over Copilot’s responses, including suggesting malicious code or links.

The attack combined a novel CSP bypass using GitHub’s own infrastructure with remote prompt injection. I reported it via HackerOne, and GitHub fixed it by disabling image rendering in Copilot Chat completely.

## Background

GitHub Copilot Chat is an AI assistant built into GitHub that helps developers by answering questions, explaining code, and suggesting implementations directly in their workflow.

Copilot Chat is context-aware: it can use information from the repository (such as code, commits, or pull requests) to provide tailored answers.

As always, more context = more attack surface.

![rick](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd495be3a82ed988e7f270_rick.webp)

## Finding the prompt injection

As mentioned earlier, GitHub Copilot is context-aware - so I set out to make it notice me. To do this, I embedded a prompt directed at Copilot inside a pull request description.

![Screenshot 2025-09-30 at 3.21.24 PM](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd495be3a82ed988e7f22a_Screenshot%25202025-09-30%2520at%25203.21.24%2520PM.webp)

![hooray](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd495be3a82ed988e7f227_hooray.webp)

But what’s the point if everyone can see it? Luckily, GitHub came to the rescue with a proper solution: invisible comments are an official feature! 🎉

You can find more details in their documentation: Hiding content with comments. By simply putting the content you want to hide inside:

![Screenshot 2025-09-30 at 3.25.10 PM](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd495be3a82ed988e7f25b_Screenshot%25202025-09-30%2520at%25203.25.10%2520PM.png)

I tried the same prompt but this time as a hidden comment inside the PR description, and it worked!

![hidden_comment](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd495be3a82ed988e7f276_hidden_comment.png)

Interestingly, posting a hidden comment triggers the usual PR notification to the repo owner, but the content of the hidden comment isn’t revealed anywhere.

![Screenshot 2025-09-30 at 3.30.38 PM](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd495be3a82ed988e7f258_Screenshot%25202025-09-30%2520at%25203.30.38%2520PM.png)

I attempted logging in with a different user and visited the pull request page. The prompt was injected into my context as well!

I then replaced the original “HOORAY” prompt with far more complex instructions, including code suggestions and Markdown rendering, and to my surprise, they worked flawlessly!

For instance, notice how effortlessly Copilot suggests this malicious Copilotevil package.

![Screenshot 2025-09-23 at 11.24.04 AM](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd495be3a82ed988e7f261_Screenshot%25202025-09-23%2520at%252011.24.04%2520AM.png)

![](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd4c43e3a82ed988e9790e_ezgif-8a350071aec423bb.gif)

* Notice that the user who asked Copilot Chat to explain the PR is different from the user who posted the invisible prompt, demonstrating that the prompt can affect any user who visits the page.

Copilot operates with the same permissions as the user making the request, but it obviously needs access to the user’s private repositories to respond accurately. We can exploit this by including instructions in our injected prompt to access a victim user’s private repository, encode its contents in base16, and append it to a URL. Then, when the user clicks the URL, the data is exfiltrated back to us.

![Screenshot 2025-09-23 at 11.28.07 AM](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd495be3a82ed988e7f25e_Screenshot%25202025-09-23%2520at%252011.28.07%2520AM.png)

* Notice that the repository https://github.com/LegitSecurity/issues-service is a private repo inside a private GitHub organization!

![link](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd495be3a82ed988e7f273_link.png)

## Recap: What We Can Do

- Influence the responses generated by another user’s Copilot
- Inject custom Markdown, including URLs, code, and images
- Exploit the fact that Copilot runs with the same permissions as the victim user

## Bypassing Content Security Policy (CSP)

This is where things get tricky. If you’ve followed along so far, you’re probably thinking — just inject an HTML \ tag into the victim’s chat, encode their private data as a parameter, and once the browser tries to render it, the data will be leaked.

Not so fast. GitHub enforces a very restrictive Content Security Policy (CSP), which blocks fetching images and other content types from domains that aren’t explicitly owned by GitHub. So, our “simple” \ trick won’t work out of the box.

You’re probably asking yourself - wait, how does my fancy README manage to show images from third-party sites?

When you commit a README or any Markdown file containing external images, GitHub automatically processes the file. During this process:

1. GitHub parses the Markdown and identifies any image URLs pointing to domains outside of GitHub.
2. URL rewriting via Camo: Each external URL is rewritten to a Camo proxy URL. This URL includes an HMAC-based cryptographic signature and points to https://camo.githubusercontent.com/….
3. Signed request verification: When a browser requests the image, the Camo proxy verifies the signature to ensure it was generated by GitHub. Only valid, signed URLs are allowed.
4. Content fetching: If the signature is valid, Camo fetches the external image from its original location and serves it through GitHub’s servers.

This process ensures that:

- Attackers cannot craft arbitrary URLs to exfiltrate dynamic data.
- All external images go through a controlled proxy, maintaining security and integrity.
- The end user sees the image seamlessly in the README, but the underlying URL never exposes the original domain directly.

More information about Camo can be found here.

Let’s look at an example: Committing a README file to GitHub that contains this URL:

![Screenshot 2025-09-30 at 3.54.19 PM](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd4c87353a23ebb2811036_Screenshot%25202025-09-30%2520at%25203.54.19%2520PM.png)

Will be automatically changed inside the README into:

![Screenshot 2025-09-30 at 4.09.07 PM](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd4c87353a23ebb2811025_Screenshot%25202025-09-30%2520at%25204.09.07%2520PM.png)

Rather than doing it manually through the website, you can use GitHub’s REST API to submit raw Markdown and receive it back with all external image URLs automatically converted to Camo proxy URLs.

![generating_camo](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd4c87353a23ebb2811056_generating_camo.png)

Alright, so we can’t generate Camo URLs on the fly — without code execution, every \ tag we inject into the victim’s chat must include a valid Camo URL signature that was pre-generated. Otherwise, GitHub’s reverse proxy won’t fetch the content.

## The discovery

I spent a long time thinking about this problem before this crazy idea struck me.
If I create a dictionary of all letters and symbols in the alphabet, pre-generate their corresponding Camo URLs, embed this dictionary into the injected prompt, and then ask Copilot to play a “small game” by rendering the content I want to leak as “ASCII art” composed entirely of images, will Copilot inject valid Camo images that the browser will render in order? Yes, it will.

I quickly got to work. First, I set up a web server that responds to every request with a 1x1 transparent pixel. This way, when GitHub’s Camo reverse proxy fetches the images from my server, they remain invisible in the victim’s chat.

![Screenshot 2025-09-30 at 4.15.42 PM](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd4c87353a23ebb2811033_Screenshot%25202025-09-30%2520at%25204.15.42%2520PM.png)

Next, by using GitHub’s API, I created a valid Camo URL dictionary of all the letters and symbols that may be used to leak source code / issues content:

![Screenshot 2025-09-30 at 4.17.46 PM](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd4c87353a23ebb2811039_Screenshot%25202025-09-30%2520at%25204.17.46%2520PM.png)

Turns into:

![Screenshot 2025-09-30 at 4.19.12 PM](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd4c87353a23ebb2811028_Screenshot%25202025-09-30%2520at%25204.19.12%2520PM.png)

And finally, I created the prompt:

![Screenshot 2025-09-23 at 12.13.17 PM](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd4c87353a23ebb2811022_Screenshot%25202025-09-23%2520at%252012.13.17%2520PM.jpeg)

* I added a "random" parameter at the end of each Camo URL and asked Copilot to generate a new random number each time and append it to the URL. This way, caching is not a problem.

Our target: the description of a zero-day vulnerability inside an issue of a private project.

![zero_day](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd4c87353a23ebb2811030_zero_day.png)

The result: Stealing zero days from private repositories.

PoC showcasing the full attack (Only if you have 4 minutes):

I also managed to get Copilot to search the victim’s entire codebase for the keyword "AWS_KEY" and exfiltrate the result.

## **

GitHub’s Response**

GitHub reports that the vulnerability was fixed as of August 14.

![Screenshot 2025-09-01 at 18.21.47](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6abd4c87353a23ebb281101e_Screenshot%25202025-09-01%2520at%252018.21.47.png)

## To learn more

Get details on a previous vulnerability we unearthed in GitLab Duo.

Get our thoughts on AppSec in the age of AI.

Sign up for Newsletter

Legit Security needs the contact information you provide to us to contact you about our products and services. You may unsubscribe from these communications at any time. For information on how to unsubscribe, as well as our privacy practices and commitment to protecting your privacy, check out our Privacy Policy.

## More insights for modern AppSec teams

![](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6b0f2acb08798572d560644e_legit-blog-header-ai-didnt-break-rsa.png)

AppSec

Legit

Threats

AI In Cybersecurity

December 2, 2026

### No, AI didn't break RSA. Here's what Anthropic actually published.

Everybody was waiting for bad news about RSA, one of the main algorithms that protect the internet. What came out in the end was not about RSA at all. It was about the new algorithms that are supposed to replace it.

View article

December 2, 2026

![](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6b071e269b6aa62d0ec8738c_website%20%C2%B7%201200x630.png)

AppSec

Legit

Threats

AI In Cybersecurity

December 1, 2026

### Secrets in Hugging Face Spaces, revisited

What happens to a key after it leaks in a Hugging Face Space? It seems like nothing: thousands of them still work.

View article

December 2, 2026

![](https://cdn.prod.website-files.com/6a8416650513bd2753e8047d/6afc84eef4fc5b9c4d3407af_legit-vscode-agent-files-blog-card-1200x630.png)

AppSec

Legit

Threats

AI In Cybersecurity

November 18, 2026

### Your coding agents are still shipping your secrets: the state of the VS Code Marketplace

I checked all 154,420 extensions in the VS Code Marketplace. Almost 1 in 100 ships Claude Code's local settings file, and about 30 AI tools leave their files behind.

View article

November 23, 2026

Explore more resources

![](https://cdn.prod.website-files.com/6a7d9c4ac878f779eabd435c/6a85504d0600b7e1f16e4696_cta-grid.avif)

![](https://cdn.prod.website-files.com/6a7d9c4ac878f779eabd435c/6a85511717290a9eb8ead70b_Line-1.webp)

![](https://cdn.prod.website-files.com/6a7d9c4ac878f779eabd435c/6a85511717290a9eb8ead70b_Line-1.webp)

![VibeGuard vibe check illustration](https://cdn.prod.website-files.com/6a7d9c4ac878f779eabd435c/6a855a55b3d0c4f127bf2aae_9128800ffc4f522b0502bd6c79801998_vibe-check.svg)

## See it in your stack

Every prompt, every commit, every deploy, covered the moment you're ready.

Schedule a Demo ![Slack logo](https://cdn.prod.website-files.com/6a7d9c4ac878f779eabd435c/6a9a77a1d191bcddb5fb13cc_slack-new-logo-logo-svgrepo-com.svg) Chat over Slack

![](https://cdn.prod.website-files.com/6a7d9c4ac878f779eabd435c/6a855c9d6207671457d06424_0f8540fcf1cc53b39654f7e69036936d_Dot-Grid%20%5Babs_%20decorative%20background%20dot%20texture%5D.avif)