# Runtime View

The [experiences](https://lernapps.net/docs/platform-design/#2-design/d7-experiences.pdt42.md) of the platform model as they run through the system, and the flows behind them that no user sees: how a listed app gets a new version, how the platform passes on its updates and how a platform site is published.
They stop at the building blocks' boundaries; what happens inside the tooling or the app templates is in their own
runtime views, for example how a change of the guidance is measured by the evals
([tooling, chapter 6](https://github.com/lernapps/tooling/blob/main/docs/arc42/06-runtime-view.arc42.md)).

## An app in class within minutes

[A teacher has to take over a class at short notice](https://lernapps.net/docs/platform-design/#2-design/d7-experiences.pdt42.md:el-x-app-in-minutes). They find an app for the topic and grade, see
that it may be used, put it on the projector or pass its link or QR code to the class, and say thanks
afterwards. Everything the class opens is served from lernapps.net.

```arc42
:::runtime-scenario
id: rs-app-in-minutes
title: An app in class within minutes
trigger: A teacher has to take over a class at short notice
involves: bb-catalog, bb-website
x-experience: x-app-in-minutes
:::
```

```arc42
:::diagram
id: rs-app-in-minutes-sequence
scenario: rs-app-in-minutes
notation: mermaid-sequence
aliases: teacher=actor-adopting-adult, student=actor-student, catalog=bb-catalog, website=bb-website, mail=actor-email
:::
```

```mermaid
sequenceDiagram
    participant teacher as Teacher
    participant student as Students
    participant website as Website
    participant catalog as Catalog
    participant mail as E-mail
    Note over teacher,catalog: Find an app for a topic and grade
    teacher->>catalog: find me an app for this topic and grade
    catalog-->>teacher: listed apps with their measured fitness
    Note over teacher,catalog: Confirm an app may be used
    teacher->>website: show me the privacy notice, if asked
    Note over teacher,catalog: Bring an app to students
    teacher->>student: open this app (link or QR code)
    student->>catalog: serve me the app
    catalog-->>student: the app, from lernapps.net
    Note over teacher,mail: Thank the creator
    teacher->>catalog: pass on my thanks, my feedback and my recommendation (one click each)
    catalog->>mail: carry them to the creator
```

## Understand a topic at one's own pace

[A parent whose child struggles with a topic looks for an app the child can start right away](https://lernapps.net/docs/platform-design/#2-design/d7-experiences.pdt42.md:el-x-child-struggles), or a
student looks for one alone. The flow is the same as in class, without passing the app on.

```arc42
:::runtime-scenario
id: rs-child-struggles
title: Understand a topic at one's own pace
trigger: A parent or a student notices a topic the student struggles with
involves: bb-catalog
x-experience: x-child-struggles
:::
```

```arc42
:::diagram
id: rs-child-struggles-sequence
scenario: rs-child-struggles
notation: mermaid-sequence
aliases: parent=actor-adopting-adult, student=actor-student, catalog=bb-catalog, mail=actor-email
:::
```

```mermaid
sequenceDiagram
    participant parent as Parent
    participant student as Student
    participant catalog as Catalog
    participant mail as E-mail
    Note over parent,catalog: Find an app for a topic and grade
    parent->>catalog: find me an app for the topic my child struggles with
    Note over parent,catalog: Confirm an app may be used
    catalog-->>parent: listed apps, each with its measured fitness
    Note over parent,catalog: Bring an app to students
    parent->>student: open this app (link or QR code)
    student->>catalog: serve me the app
    catalog-->>student: the app, no sign-up, no installation
    Note over student,catalog: Return to an app
    student->>catalog: show me apps for the topic I struggle with
    catalog-->>student: the app I used, and others for the topic
    Note over parent,mail: Thank the creator
    parent->>catalog: pass on my thanks (one click)
    catalog->>mail: carry them to the creator
```

## A creator builds in a ready workplace

A creator makes a repository from the starting point, opens it in a codespace and signs in to their assistant, which
builds and checks the app they ask for. The platform answers for the checked app only (`dec-open-workplace`).

```arc42
:::runtime-scenario
id: rs-build-in-workplace
title: A creator builds in a ready workplace
trigger: A teacher or parent who is not technical wants to build an app
involves: bb-start, bb-tooling
x-experience: x-list-and-hear-back
:::
```

```arc42
:::diagram
id: rs-build-in-workplace-sequence
scenario: rs-build-in-workplace
notation: mermaid-sequence
aliases: creator=actor-creator, start=bb-start, github=actor-github, tooling=bb-tooling, assistant=actor-ai-assistant
:::
```

```mermaid
sequenceDiagram
    participant creator as Creator
    participant start as Start
    participant github as GitHub
    participant tooling as Tooling
    participant assistant as AI assistant
    Note over creator,github: Open the workplace
    creator->>start: use this template, a repository of my own
    creator->>github: open a codespace of it
    github->>tooling: pull the workplace image
    github-->>creator: editor in the browser, the assistant's extension in it
    Note over creator,assistant: Sign in and describe the app
    creator->>assistant: sign in with my own subscription or key
    creator->>assistant: the app I want
    Note over assistant,tooling: Build and check
    assistant->>tooling: start the app, create it after the plan is confirmed, check it
    assistant-->>creator: the plan, interim results, the checked app
```

## List an app and hear it is used

[A creator finds no fitting app and decides to build one](https://lernapps.net/docs/platform-design/#2-design/d7-experiences.pdt42.md:el-x-list-and-hear-back). Their AI assistant follows the
tooling's guidance, creates the app from one of the app templates and checks it; the app's repository runs the
tooling's actions. The assistant opens the listing pull request; the catalog checks the entry, has a review agent look at the app and,
once the checks pass, publishes a copy under lernapps.net. The creator's own release stays at the creator's address;
the copy is what lernapps.net serves. Then the app is used: every use is counted, thanks, feedback and
recommendations reach the creator, and the creator sees how their app is used.

```arc42
:::runtime-scenario
id: rs-build-and-list
title: List an app and hear it is used
trigger: A creator finds no fitting app in the catalog
involves: bb-website, bb-catalog, bb-tooling, bb-app-templates, bb-org
x-experience: x-list-and-hear-back
:::
```

```arc42
:::diagram
id: rs-build-and-list-sequence
scenario: rs-build-and-list
notation: mermaid-sequence
aliases: creator=actor-creator, assistant=actor-ai-assistant, website=bb-website, catalog=bb-catalog, tooling=bb-tooling, templates=bb-app-templates, org=bb-org, appactions=actor-app-repo-actions, github=actor-github, adult=actor-adopting-adult, counter=actor-goatcounter, mail=actor-email
:::
```

```mermaid
sequenceDiagram
    participant creator as Creator
    participant assistant as AI assistant
    participant website as Website
    participant catalog as Catalog
    participant tooling as Tooling
    participant templates as App templates
    participant org as Organisation
    participant appactions as App repositories
    participant github as GitHub
    participant adult as Adopting adult
    participant counter as GoatCounter
    participant mail as E-mail
    Note over creator,templates: Build an app with an AI assistant
    creator->>catalog: find me an app for my class
    catalog-->>creator: no fitting app
    creator->>assistant: build an app for my class
    assistant->>website: show me the way in (llms.txt)
    assistant->>tooling: give me the guidance for this phase
    assistant->>tooling: create the app
    tooling->>templates: provide the archetype's template
    assistant->>tooling: check the app
    appactions->>tooling: check, build and publish the app
    Note over assistant,github: List an app
    assistant->>org: give me the pull request template and the rules
    assistant->>catalog: list this app (pull request with the entry)
    catalog->>tooling: check the entry and the app
    catalog-->>assistant: the results, as a comment
    catalog->>catalog: have the review agent (an AI) check the app
    catalog->>github: build and publish a copy under lernapps.net
    Note over adult,mail: Use an app in class
    adult->>catalog: serve the app to my class
    website->>counter: count this use of the app
    Note over adult,mail: Thank the creator
    adult->>catalog: pass on my thanks, my feedback and my recommendation
    catalog->>mail: carry them to the creator
    creator->>catalog: show me how my app is used
    catalog-->>creator: its uses, thanks and feedback, as totals
```

## Practise a given scope, made to measure

[An occasion sets exactly what a creator's learners have to practise, and no app covers it](https://lernapps.net/docs/platform-design/#2-design/d7-experiences.pdt42.md:el-x-tailor-made-app). When the catalog has none, their assistant builds schema-compatible explainer content with them (with or without a development environment), and the creator opens the ZIP directly in Practice's browser player — saved locally on the device or exported as a single offline HTML file, or optionally submitted as a two-week public preview.

```arc42
:::runtime-scenario
id: rs-tailor-made-app
title: Practise a given scope, made to measure
trigger: A creator has an acute occasion for which the catalog has no fitting app
involves: bb-catalog, bb-practice, bb-app-templates
x-experience: x-tailor-made-app
:::
```

```arc42
:::diagram
id: rs-tailor-made-app-sequence
scenario: rs-tailor-made-app
notation: mermaid-sequence
aliases: creator=actor-creator, assistant=actor-ai-assistant, student=actor-student, catalog=bb-catalog, practice=bb-practice, templates=bb-app-templates
:::
```

```mermaid
sequenceDiagram
    participant creator as Creator
    participant assistant as AI assistant
    participant catalog as Catalog
    participant practice as Practice
    participant templates as App templates
    participant student as Student
    Note over creator,catalog: Find an app for a topic and grade
    creator->>catalog: find me an app for this occasion
    catalog-->>creator: no fitting app
    Note over creator,practice: Build an app with an AI assistant
    creator->>assistant: make an app for this occasion, from this material
    assistant->>practice: give me the guidance and schema
    practice-->>assistant: the guidance (with or without npx)
    assistant->>assistant: review the material and prepare the content ZIP
    assistant->>creator: agree the scope with me
    creator-->>assistant: the agreed scope
    assistant-->>creator: the content ZIP (src/)
    Note over creator,templates: Hand over a made-to-measure app
    creator->>practice: open the ZIP locally (or optionally submit it)
    practice->>templates: validate files and bundle single HTML
    templates-->>practice: single-HTML app or error list
    practice-->>creator: ready app in sandbox, saved locally, single-HTML export, or what to correct
    creator->>student: open on this device, send single HTML, or share preview address
    Note over student,practice: Learn with an app
    student->>practice: open the app
    practice-->>student: the app, no sign-up, no installation
```

## A listed app gets a new version

The creator releases a new version. The catalog builds a copy from that release and replaces the served copy; the address stays the
same and never stops working (`qs-update-without-gap`).

```arc42
:::runtime-scenario
id: rs-app-update
title: A listed app gets a new version
trigger: A creator releases a new version of a listed app
involves: bb-catalog, bb-tooling
:::
```

```arc42
:::diagram
id: rs-app-update-sequence
scenario: rs-app-update
notation: mermaid-sequence
aliases: appactions=actor-app-repo-actions, catalog=bb-catalog, tooling=bb-tooling, github=actor-github
:::
```

```mermaid
sequenceDiagram
    participant appactions as App repositories
    participant catalog as Catalog
    participant tooling as Tooling
    participant github as GitHub
    appactions->>tooling: build and publish the release
    catalog->>appactions: show me your new releases
    catalog->>tooling: check the new version
    catalog->>github: open the entry's update pull request, merged by policy
    catalog->>github: build and publish the new copy
    github-->>catalog: the same address serves the new copy
```

## The platform passes on its updates

When the site frame, the tooling or the app templates change, the platform passes the change on to every
repository that uses them, the creators' apps included: Renovate, an update service, opens a pull request in each
one, and it is merged when the checks pass. Every change of the guidance has been measured by the evals before it is passed on.

```arc42
:::runtime-scenario
id: rs-block-update
title: The platform passes on its updates
trigger: The site frame, the tooling or the app templates change
involves: bb-website, bb-tooling, bb-app-templates, bb-catalog, bb-docs
:::
```

```arc42
:::diagram
id: rs-block-update-sequence
scenario: rs-block-update
notation: mermaid-sequence
aliases: website=bb-website, tooling=bb-tooling, templates=bb-app-templates, catalog=bb-catalog, docs=bb-docs, renovate=actor-renovate, apps=actor-app-repo-actions
:::
```

```mermaid
sequenceDiagram
    participant website as Website
    participant tooling as Tooling
    participant templates as App templates
    participant catalog as Catalog
    participant docs as Docs
    participant renovate as Renovate
    participant apps as App repositories
    renovate->>website: show me your changes
    renovate->>templates: show me your changes
    renovate->>tooling: show me your changes
    renovate->>catalog: take the changes (pull request)
    renovate->>docs: take the new site frame (pull request)
    renovate->>tooling: take the changes (pull request)
    renovate->>apps: take the changes (pull request)
```

## A platform site is published

A change is merged to a site's main line: the website, the catalog, the docs or the tooling's pages; the diagram
shows the docs as the example. The tooling's site actions build the site, run `site-check` from the site frame on the built pages, and deploy them to GitHub
Pages under lernapps.net. A failing check stops the deploy.

```arc42
:::runtime-scenario
id: rs-site-published
title: A platform site is published
trigger: A merge to the main line of a platform site
involves: bb-docs, bb-tooling, bb-website
:::
```

```arc42
:::diagram
id: rs-site-published-sequence
scenario: rs-site-published
notation: mermaid-sequence
aliases: docs=bb-docs, tooling=bb-tooling, website=bb-website, github=actor-github, counter=actor-goatcounter
:::
```

```mermaid
sequenceDiagram
    participant docs as A platform site
    participant tooling as Tooling
    participant website as Website
    participant github as GitHub
    participant counter as GoatCounter
    docs->>tooling: build the site (site action)
    tooling->>website: check the built pages (site-check)
    website-->>tooling: passed, or stop the deploy
    tooling->>github: publish the pages under lernapps.net
    github->>counter: count the visits to the published pages
```
