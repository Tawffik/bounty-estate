# X75 - Mass assignment and IDOR on a live app, with the requests that carried the fields
fetched 2026-12-08 by the class-knowledge lane from https://blog.koalasec.co/hunting-vulnerabilities-and-securing-mizbanapp-mass-assignment-and-idor

[1] Hunting Vulnerabilities and Securing MizbanApp: Mass Assignment & IDOR — blog.koalasec.co (2025-08-19)
https://blog.koalasec.co/hunting-vulnerabilities-and-securing-mizbanapp-mass-assignment-and-idor

Hunting Vulnerabilities and Securing MizbanApp: Mass Assignment & IDOR

KoalaSEC's blog

KoalaSEC's blog

Write

# Hunting Vulnerabilities and Securing MizbanApp: Mass Assignment & IDOR

PublishedAugust 19, 2025

•6 min read

![Hunting Vulnerabilities and Securing MizbanApp: Mass Assignment & IDOR](https://blog.koalasec.co/_next/image?url=https%3A%2F%2Fcdn.hashnode.com%2Fres%2Fhashnode%2Fimage%2Fupload%2Fv1755584504517%2F7e5cfb8f-f9f7-4177-b406-9ceedbf6cfbd.jpeg&w=3840&q=75)

Senior Student of Computer Science | 21 y/o Web Application Pentester My HackerOne Profile: https://hackerone.com/amir_shah

## Intro,

Yo, I hope you’re all doing well!I decided to write a new article once again. The journey of finding these vulnerabilities started when I came across a post about MizbanApp on LinkedIn — an application where you can discover restaurants, cafés, and more. It’s built by Afghan developers for Afghan people, so kudos to them for pushing Afghanistan further into the digital age.

## First Vulnerability: Becoming Admin

As the title implies, I was able to gain admin access in the application compromising entire application. The vulnerability that made this possible is known as Mass Assignment. In this section, I’ll briefly explain what Mass Assignment is and then walk you through the process of discovering and exploiting it.

### What is Mass Assignment?

Mass Assignment is a vulnerability that occurs when an application automatically assigns user-supplied input to internal objects or database fields without proper filtering or restrictions. This can allow an attacker to modify fields they shouldn’t have access to. for example, changing their own role to admin.

### Discovery & Exploitation: Mass Assignment on MizbanApp

I started by creating an account and logging in. I quickly noticed that the application was still under development, and some features weren’t fully implemented yet. I began mapping the app and navigated to my profile, which simply displayed my information. However, when I intercepted the request, I observed an API call to:

```
GET /api/v1/user/profile HTTP/1.1
Host: site.com

```

As you can see from the request and response, this API endpoint loads your profile information. It returns all the details the application knows about you:

![](https://cdn.hashnode.com/res/hashnode/image/upload/v1755586330552/270da550-4bc5-4dc5-a56d-10ab1ee80711.png)

At this point, I thought to myself — if there’s a route to show my profile info, there should probably be a function (HTTP method) or route to update it as well. Classic hacker thinking :))

So, I tried changing the HTTP method to POST, PUT, and PATCH, and noticed something interesting. The PATCH request returned a different JSON response. To my surprise, it even leaked my hashed password and included a field called`role: customer`. Wow — that was a clear sign that something interesting was happening.

As you can probably guess, I added`"role": "admin"` to the request body to see if I could actually change my role. And guess what? Yes! Surprisingly, it worked — I was able to change my role to admin 😎🎉

![](https://cdn.hashnode.com/res/hashnode/image/upload/v1755587251319/4fb5cdf6-a8e2-487b-9011-9ea524f59a26.png)

After that, I wanted to prove that this actually worked. To confirm, I logged out and then logged back in to my account. As shown in the image below, I was now an admin, and the admin dashboard appeared.

![](https://cdn.hashnode.com/res/hashnode/image/upload/v1755587689747/b7979cb0-3bec-45d7-8ca3-623c76a68360.png)

From there, I had full control — I could add, edit, or delete restaurants, manage users, see their feedback, and basically do anything an admin can do. This clearly demonstrated the severity of the Mass Assignment vulnerability.

### Root Cause of Mass Assignment

The root cause of this Mass Assignment vulnerability is insufficient input filtering and improper handling of user-supplied data. Essentially, the application blindly accepted fields from the request body and mapped them directly to database attributes — including sensitive fields like`role`.

For example, in a Node.js/Express app using Mongoose, an insecure implementation might look like this:

```
// Insecure code
app.patch('/api/v1/user/profile', async (req, res) => {
  const user = await User.findById(req.user.id);
  Object.assign(user, req.body); // blindly assigns all user input
  await user.save();
  res.json(user);
});

```

Here, any field sent in the request body, including`role`, will be updated in the database.

A safer approach would be to whitelist only allowed fields:

```
// Secure code
app.patch('/api/v1/user/profile', async (req, res) => {
  const user = await User.findById(req.user.id);
  const allowedFields = ['name', 'email']; // whitelist only safe fields
  allowedFields.forEach(field => {
    if (req.body[field] !== undefined) {
      user[field] = req.body[field];
    }
  });
  await user.save();
  res.json(user);
});

```

This ensures that sensitive fields like`role` cannot be modified by the user, preventing Mass Assignment exploits.

## Second Vulnerability: IDOR Leading to Viewing Users’ Information

After discovering the first vulnerability, I shared it with my friend. He was curious and asked me how to reproduce the Mass Assignment (we’re both learning). During our chat, he mentioned that there might be an IDOR vulnerability in the app as well!

Before diving in, let’s first understand what IDOR is.

### What is IDOR?

IDOR (Insecure Direct Object Reference) is a vulnerability that occurs when an application allows users to access objects or data they shouldn’t just by changing a parameter, like an ID in a URL or request. In simple terms, it’s like giving someone a key to a locker they don’t own — the app fails to check if they’re allowed to access it.

### Discovery & Exploitation: IDOR on MizbanApp

My friend, Nadir, mentioned that the application is vulnerable to IDOR and that you could retrieve users’ information using their UUIDs via this API endpoint:

```
GET /api/v1/user/UUID HTTP/1.1
Host: site.com

```

In addition to the usual`/api/v1/user/profile` API endpoint. He thought it might not be exploitable because guessing users’ UUIDs would be extremely difficult — they’re long and random.

![](https://cdn.hashnode.com/res/hashnode/image/upload/v1755590175158/09c06f0e-f997-4d8c-b7cc-8ee2ab36e630.png)

But here’s what I thought :), I had mapped the app and realized that users can post reviews on restaurants. By intercepting the responses, I noticed that users’ UUIDs were actually being leaked along with their reviews. This made the IDOR vulnerability exploitable after all!

So, I asked Nadir to post a review on a restaurant. As you can see in the intercepted response, his _ID was leaked along with his name and review.

![](https://cdn.hashnode.com/res/hashnode/image/upload/v1755590319370/fb37b006-e663-4daf-a55d-d1d3fc831fec.png)

By replacing this ID with our own UUID in the API request, I was able to retrieve Nadir’s full object data, which included his name, email, role, favorite restaurants, and all his reviews.

![](https://cdn.hashnode.com/res/hashnode/image/upload/v1755590660047/9139dd57-111c-45e5-b071-4408962ed95c.png)

Fields like email, role, isVerified, favorite restaurants, and favorite dishes are sensitive and should never be exposed. Yet, in this case, we could access all of this information simply by changing or obtaining a user’s UUID. This clearly demonstrates the severity of the IDOR vulnerability in MizbanApp.

### Root Cause of IDOR

The main reason IDOR occurs is improper access control. The application assumes that if someone knows an object’s ID (like a UUID), they’re allowed to access it, without actually verifying whether the user has permission. In other words, the server doesn’t check ownership or roles before returning sensitive data.

### How to Secure Against IDOR

Verify Ownership / Access RightsAlways check that the authenticated user has permission to access the requested object. For example:

```
app.get('/api/v1/user/:uuid', async (req, res) => {
  const user = await User.findOne({ uuid: req.params.uuid });

  // Ensure the logged-in user is requesting their own data
  if (user.id !== req.user.id) {
    return res.status(403).json({ error: 'Access denied' });
  }

  res.json(user);
});

```

### Final Words

I hope this article gave you some insight into how Mass Assignment and IDOR vulnerabilities work in real-world applications. All of these issues were responsibly reported to the MizbanApp team, who responded professionally and promptly patched the vulnerabilities.

Security is a shared responsibility — even small mistakes can have big consequences, but with awareness and proper practices, we can make applications safer.Be happy,Be nice,

## References

OWASP cheatsheet for Mass Assignment

What is Mass Assignment

## Comments (3)

Great write-up! One of the IDOR you found still isn’t patched

1

Ali Hussainzada 9mo ago

Thanks Yes, I know. They said it is patched in staging app, and will implement a fix to the main app soon. Happy to see that you tested by yourself, do not make any malicious action man :)

1

Mohammad Mahdi Jafari 9mo ago

It's a great article. Thanks for sharing your knowledge

1

Ali Hussainzada 9mo ago

Thank you for reading this :)

Working in this website with you was fun 😊

1

## Security

Part 5 of 6

In the series I will post about my finding on HackerOne

### From LaTeX Injection to RCE: A Real Bug Bounty Case

Up nextHello Friends It’s been two months since I took a break from bug bounty hunting. During that time, I graduated from university 🎓, recharged, and now I’m officially back in the game. And guess what? Within just a few days of returning, I landed a cri...

## More from this blog

### Stored XSS leads to Zero-Click Account Takeover

![Stored XSS leads to Zero-Click Account Takeover](https://blog.koalasec.co/_next/image?url=https%3A%2F%2Fcdn.hashnode.com%2Fres%2Fhashnode%2Fimage%2Fupload%2Fv1759903648236%2F92470ebc-06e8-4037-b256-668eab432f32.jpeg&w=3840&q=75)

Hey, yolo guys! Long time no chat! As we already know, bug bounty is a scam (just kidding 🙂). I recently started doing penetration testing for startups in my country. In this case, it was an online marketplace, where I discovered eight security vuln...Jan 3, 20264 min read

### How a Second-Order IDOR Lets You Delete Other Users’ Posts, Profile Picture, and Cover Photo

![How a Second-Order IDOR Lets You Delete Other Users’ Posts, Profile Picture, and Cover Photo](https://blog.koalasec.co/_next/image?url=https%3A%2F%2Fcdn.hashnode.com%2Fres%2Fhashnode%2Fimage%2Fupload%2Fv1762018244803%2F543a812d-9059-44f9-9b54-3a27dd805e90.jpeg&w=3840&q=75)

Hey Geeks, It was a cool bug, so let’s skip the formalities and dive straight in. So, the target was a social media application, pretty standard stuff. Users could upload profile pictures, cover photos, and post images. For obvious confidentiality re...Nov 2, 20254 min read

### From LaTeX Injection to RCE: A Real Bug Bounty Case

![From LaTeX Injection to RCE: A Real Bug Bounty Case](https://blog.koalasec.co/_next/image?url=https%3A%2F%2Fcdn.hashnode.com%2Fres%2Fhashnode%2Fimage%2Fupload%2Fv1754666607562%2F9100d652-0dfa-4bf3-8bec-f7059af00c82.png&w=3840&q=75)

Hello Friends It’s been two months since I took a break from bug bounty hunting. During that time, I graduated from university 🎓, recharged, and now I’m officially back in the game. And guess what? Within just a few days of returning, I landed a cri...Aug 25, 20253 min read

### Is CSRF Dead? Discovering and Exploiting CSRF vulnerabilities in Modern Web Apps

![Is CSRF Dead? Discovering and Exploiting CSRF vulnerabilities in Modern Web Apps](https://blog.koalasec.co/_next/image?url=https%3A%2F%2Fcdn.hashnode.com%2Fres%2Fhashnode%2Fimage%2Fupload%2Fv1750238785237%2F80bbf035-d785-4ede-8352-c216fde4a716.jpeg&w=3840&q=75)

Hello world! Wait... I probably shouldn’t say that — this isn’t my first blog post. Never mind.How are you doing, mates? How’s life going? Let’s get started. In this article, I want to talk about the CSRF vulnerability, and based on my own findings, ...Jun 20, 20256 min read

KoalaSEC's blog

9 posts
