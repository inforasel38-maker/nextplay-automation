# Nextplay Cloud Automation — Starter

এটি Android ফোন থেকে GitHub-এ সেটআপ করা যায় এমন একটি ক্লাউড-রানার স্টার্টার।

## কী করে
- GitHub Actions প্রতিদিন বাংলাদেশ সময় সকাল ১০টায় Python স্ক্রিপ্ট চালায়।
- `approved_movies.json`-এ আগে থেকে যাচাই করে অনুমোদিত মুভির তথ্য থাকলে Blogger-এ Draft তৈরি করে।
- একই Internet Archive identifier দ্বিতীয়বার পোস্ট করে না।
- ডিফল্টভাবে `PUBLISH_LIVE=false`, তাই সরাসরি প্রকাশ করে না।

## গুরুত্বপূর্ণ সীমাবদ্ধতা
Internet Archive-এ `licenseurl` বা rights metadata থাকলেই কোনো আপলোডারের অধিকার নিশ্চিত হয় না। Archive নিজেও rights-এর নিশ্চয়তা দেয় না। তাই এই starter স্বয়ংক্রিয়ভাবে সন্দেহজনক ভিডিও অনুমোদন করে না। প্রতিটি entry-র অধিকার নিজে যাচাই করে `rights_review`-কে `approved` করতে হবে। ভিডিও stream/download URL-ও কেবল তখনই যোগ করবেন, যখন সেই ফাইল পুনঃপ্রচার ও ডাউনলোডের অনুমতি নিশ্চিত।

## GitHub Secrets লাগবে
- `BLOG_ID`
- `GOOGLE_CLIENT_ID`
- `GOOGLE_CLIENT_SECRET`
- `GOOGLE_REFRESH_TOKEN`

কোনো Secret বা token চ্যাটে পাঠাবেন না। GitHub repository → Settings → Secrets and variables → Actions-এ যোগ করতে হবে।

## OAuth
Blogger API-তে পোস্ট তৈরি করতে OAuth 2.0 user authorization লাগে; API key একা যথেষ্ট নয়। Google Cloud-এ Blogger API enable করে OAuth client তৈরি এবং Blogger scope `https://www.googleapis.com/auth/blogger` অনুমোদন করতে হবে। Refresh token নিরাপদে তৈরি করতে হবে। এই অংশটি না হওয়া পর্যন্ত workflow কাজ করবে না।

## প্রথম পরীক্ষা
1. `approved_movies.json`-এ placeholder বদলে অধিকার যাচাই করা একটি রেকর্ড দিন।
2. `rights_review`-কে `approved` করুন।
3. GitHub Secrets যোগ করুন।
4. Actions tab → Nextplay scheduled publisher → Run workflow।
5. Blogger Drafts-এ ফলাফল দেখুন।

সফল Draft পরীক্ষা না করা পর্যন্ত `PUBLISH_LIVE`-কে `true` করবেন না।
