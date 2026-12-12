## Personal Blog

On this static website, I plan to explore and archive some of my thoughts on a variety of topics that interest me.

> My name is Fritz Ali Agildere, I study physics with a special interest in astronomy and cosmology, but regularly
> get distracted by various other topics. On this blog, I plan to document my work, organize my thoughts and learn
> some basic webdesign in the process.

To keep things simple, this project is written purely in `HTML` and `CSS` without resorting to `JavaScript` or the
like.

### Cloning

<pre>git clone https://fritzali:<i>PAT</i>@github.com/fritzali/fritzali.github.io.git website</pre>

### Installing

1. Install `ruby` from your package manager.

2. For the `github-pages` gem, which includes `jekyll` and all other dependencies, run:

   <pre>gem install github-pages</pre>

   To stay up to date and keep the local build looking like the deployed `GitHub` site, use:

   <pre>gem update github-pages</pre>

3. Follow the instructions given by the executables:

   - If a new version of `RubyGems` is available:
   
     <pre>gem update --system <i>version</i></pre>
   
   - If any `LoadError` is thrown with a <code>cannot load such file -- <i>name</i></code> message:

     <pre>gem install <i>name</i></pre>

### Testing

- To build the project:

  <pre>make build</pre>

- To serve the project:

  <pre>make serve</pre>

- To stop the server:

  <pre>make kill</pre>

  View the page at [`127.0.0.1:4000`](http://127.0.0.1:4000) in your browser.

### Linking

By creating symbolic links in parent directories, we keep the site location structure clean:

<pre>ln -s <i>actual</i> <i>desired</i></pre>

### Domain

To connect a **GitHub Pages** site with an [**INWX**](https://www.inwx.com/en) hosted domain, follow these steps:

1. Sign in to the **INWX** web interface, navigate to the **Domain List** and access the **DNS** records via the gear icon. Add the following entries:

   | NAME | TYPE  | PRIO |        VALUE        | TTL  |
   | ---- | ----- | ---- | ------------------- | ---- |
   |      |   A   |      |   185.199.108.153   | 3600 |
   |      |   A   |      |   185.199.109.153   | 3600 |
   |      |   A   |      |   185.199.110.153   | 3600 |
   |      |   A   |      |   185.199.111.153   | 3600 |
   | www  | CNAME |      | fritzali.github.io  | 3600 |
   |      | AAAA  |      | 2606:50c0:8000::153 | 3600 |
   |      | AAAA  |      | 2606:50c0:8001::153 | 3600 |
   |      | AAAA  |      | 2606:50c0:8002::153 | 3600 |
   |      | AAAA  |      | 2606:50c0:8003::153 | 3600 |

   Delete the parking entries **INWX** creates by default, which are **A** records pointing to `185.181.104.242` for the domain itself, for `www` and
   for the `*` wildcard. Otherwise some visitors reach the **INWX** parking page, and **GitHub** cannot include the bare domain in its certificate.
   The **SOA** entry is provided by **INWX** so that no changes are needed here.

2. Navigate to the repository **Settings** under the **Pages** header and add your **Custom Domain** `www.fritzali.de` into the respective field and save.
3. After all checks have passed and a certificate has been issued, you can select **Enforce HTTPS** to disable **HTTP** connections altogether.
4. If it has not happened automatically, create a `CNAME` file that just contains the domain string in your repository.
5. Keep in mind that these changes might take a while to propagate, so stay patient and wait before trying to change settings for troubleshooting purposes.

   *Adapted from [Marcel Epp](https://www.marcelepp.de/posts/2024/12/github-pages-domain-aufschalten/).*

### Forwarding

To receive mail at `agildere@fritzali.de` all messages are forwarded to an existing inbox by a free [**ImprovMX**](https://improvmx.com) account. Replies are sent from whichever inbox receives them, since the free plan only forwards incoming mail.

1. Register at **ImprovMX** and add the domain `fritzali.de` where you create the alias `agildere` with the current inbox as destination.
   Remove the automatically generated wildcard, so that mail to random addresses is not forwarded.
2. Sign in to the **INWX** web interface, navigate to the **Domain List** and access the **DNS** records via the gear icon. Remove any existing **MX** entries and add the following:

   |  NAME  | TYPE | PRIO |                VALUE                 | TTL  |
   | ------ | ---- | ---- | ------------------------------------ | ---- |
   |        |  MX  |  10  |           mx1.improvmx.com           | 3600 |
   |        |  MX  |  20  |           mx2.improvmx.com           | 3600 |
   |        | TXT  |      | v=spf1 include:spf.improvmx.com ~all | 3600 |
   | _dmarc | TXT  |      |          v=DMARC1; p=reject          | 3600 |

   Only one **SPF** entry starting with `v=spf1` may exist. The **DMARC** entry tells receiving servers to reject forged mail claiming to come from the domain.
   This is fine as long as no mail is sent from it. Loosen it to `p=none` before sending from the domain through a mail provider.

3. Wait until the **ImprovMX** dashboard shows the domain as **Forwarding** with all records confirmed, then send test mails from different providers and
   check that they arrive outside the spam folder.
4. To change the destination later, for example when moving institutions, only the alias in the **ImprovMX** dashboard needs to be updated. The public address stays the same.

   Mail from domains on the **Spamhaus** blocklist is rejected by **ImprovMX** as it would be by most mail servers.
   If a sender reports a bounce mentioning **Spamhaus** only their domain administrators can request removal.

### Search

To see how the site appears in **Google** search results, it is registered as a domain property in the free [**Google Search Console**](https://search.google.com/search-console/about) tool.

1. Sign in with a **Google** account, choose **Domain** as property type and enter `fritzali.de` to cover both `www` and the bare domain.
2. Sign in to the **INWX** web interface, navigate to the **Domain List** and access the **DNS** records via the gear icon. Add the verification entry as **Google** shows it:

   | NAME | TYPE | PRIO |              VALUE               | TTL  |
   | ---- | ---- | ---- | -------------------------------- | ---- |
   |      | TXT  |      | google-site-verification=*token* | 3600 |

   This entry exists alongside the **SPF** entry and must not be merged with it. Keep it permanently, since **Google** checks it again from time to time.

3. Confirm the ownership in the **Search Console** once the entry has propagated, then add `https://www.fritzali.de/sitemap.xml` under **Sitemaps** as a new submission.
4. After publishing new pages, request indexing through the **URL Inspection** at the top to speed up their appearance in search results.
5. Sign in to [**Bing Webmaster Tools**](https://www.bing.com/webmasters) with the same **Google** account and import the site from its **Search Console** entry, which also covers **DuckDuckGo** and **Yahoo** as well as **Ecosia** searches. New pages can be submitted under **URL Submission** in the same way.
