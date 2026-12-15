# What is a website? A primer

A short explainer for readers who are new to the terms. It unpacks the definition in [Getting started](../getting-started.md#what-is-a-website) and ends with a brief to write before the scoping questions. The [Glossary](../reference/glossary.md) holds short meanings for the terms used here and elsewhere.

## The definition, piece by piece

- **Resources.** Everything a site serves is a resource with an address: pages, images, style sheets, scripts, fonts, documents and data. A site is more than its pages
- **Interactions.** A site also does things: it takes a form, signs someone in, takes a payment, answers a search. The address can stay the same while the response changes
- **Related.** Resources belong to one site when they share an owner, a purpose and navigation, usually under one [registrable domain](https://developer.mozilla.org/en-US/docs/Glossary/Site) such as `example.com`
- **Web addresses.** A URL names a resource and says how to reach it. Anyone with the link can reach a public page, with no account and nothing to install. A profile on someone else's platform has an address too: what makes a website the owner's is that the owner runs it
- **Usually over HTTP(S).** A page opened straight from a local file is the exception, and it behaves differently
- **Public, authenticated, private, local or embedded.** Public means reachable by anyone. Authenticated is a layer that any site can add to part or all of itself. Private means kept from the public, inside a network or behind access control. Local means running on the builder's own machine. Embedded means shown inside an app

## How a visit works

1. The browser asks the DNS for the address of the server behind the name ([MDN: How the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works)).
2. It sends that server a request, encrypted when the address begins with `https`.
3. The server answers with a status code and the files of the page. It labels each file with a [media type](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/MIME_types), and the browser normally goes by that label, not by the file extension.
4. The browser assembles the files into the page. Following a link to another page usually starts the same steps again.

Publishing a public site takes three services, from one provider or from several: a registrar for the domain name, DNS hosting that answers lookups for it and web hosting that serves the files. A platform can supply the address and DNS itself, on a subdomain of its own. [Infrastructure](../considerations/infrastructure.md) holds the checks for all three.

## What a site is made of

HTML gives a page its structure, CSS its presentation and JavaScript its behavior. Around them sit media files and data.

Two pairs of words cause confusion:

- **Static and dynamic** say when a page is prepared: ahead of time as files, or for each request by code on a server. A static page can still animate, filter and calculate in the browser
- **Interactive does not mean a database.** A calculator can run in the browser, and a form can hand its submission to an existing service. A database matters when something has to be remembered: accounts, bookings, orders, saved work. The scoping question on the back end turns on this

## Site and origin

Browsers draw two boundaries, and several checks depend on which one applies.

| Two addresses | Same site? | Same origin? |
|---|---|---|
| `https://www.example.com/` and `https://shop.example.com/` | Yes: one registrable domain | No: different hosts |
| `http://example.com/` and `https://example.com/` | Yes, unless the scheme is counted | No: different schemes |
| `https://example.com/` and `https://example.com:8080/` | Yes: the port is ignored | No: different ports |
| `https://example.com/a/` and `https://example.com/b/` | Yes | Yes: the path does not matter |

An [origin](https://developer.mozilla.org/en-US/docs/Glossary/Origin) is a scheme, a host and a port together. It is the unit of the browser's same-origin policy, and stored data, service workers and permissions belong to it. A site is the registrable domain and everything under it. `SameSite` cookies count the scheme as well, so `http://example.com` and `https://example.com` are different sites for them.

This is why a move to a new domain leaves stored data behind ([Domain or origin change](../considerations/features/domain-change.md)), why a forgotten subdomain matters to the whole site ([SEC-011](../considerations/security.md#sec-011)) and why cookies ([HDR-016](../considerations/security.md#hdr-016)) and cross-origin requests ([HDR-017](../considerations/security.md#hdr-017)) have separate checks.

## Who runs which layer

A site is a stack of layers, and each has an operator. A hosted builder runs most of them in one account. The other routes let the owner choose more of the layers and make the owner answer for them.

| Layer | The question it answers |
|---|---|
| Builder | What assembles the pages: a hosted builder, a CMS or a framework? |
| Author | Who writes and edits: a person, an agency or an AI tool under someone's review? |
| Data | Where does stored data live, if there is any? |
| Source | Where is the project kept, with its history? |
| Host | Where does it run? |
| Address | Which domain do people use, and who controls it? |
| Machine interface | What can software read or do here: markup, feeds, an API? |

## A brief to write before the scoping questions

A short brief of two paragraphs settles most of what the [scoping questions](../getting-started.md#scoping-questions) then ask in detail.

> This site helps (people) understand or do (something) when they arrive from (a channel). It needs (content and features), connects to (other systems), has to remember (nothing, or these records) and is kept current by (someone).
>
> It must work for (everyone, or these constraints) on (the devices they have). It answers to (customers, a law, funders or members), is paid for by (someone) and has to last until (a date, or indefinitely).

A community choir might write: this site helps people who want to sing find the choir, hear it and come to a rehearsal, when they arrive from a search or a poster. It needs rehearsal times, a map, recordings and a contact address, connects to nothing, remembers nothing and is kept current by the secretary. It must work on any phone, answers to the members, is paid for from their fees and lasts as long as the choir does.

That brief already answers the scoping questions on audience, capacity, back end and data, and it shows that a builder with no back end is enough.
