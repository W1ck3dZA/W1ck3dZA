<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Quinten: systems administrator and software developer at iMobility, South Africa. I build the whole call: from the carrier trunk to the AI on the line.">
</picture>

Most of what I build is private, so this page is less a list of repositories and more a CV: what I can do, and the kind of things I have shipped with it.

## One call, end to end

Every hop of a phone call is something I have built, run or debugged.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ladder-dark.svg">
  <img src="assets/ladder-light.svg" width="100%" alt="A SIP call flow from carrier to Kamailio to FreeSWITCH to the app. Carrier interconnects: SIP trunks, number formats and softswitch routing. Edge and security: trusted IPs, scanner filtering and toll-fraud checks. Media and modules: FreeSWITCH modules in C for audio streaming and call detection. Call control: ESL apps, Kazoo call flows, dialers and SMS-to-voice. Real-time AI: live call audio to speech engines and AI voice agents. After the call: CDRs in ClickHouse, HOMER captures and fraud reports.">
</picture>

## What I can do

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/skills-dark.svg">
  <img src="assets/skills-light.svg" width="100%" alt="Run voice platforms: Kazoo, FreeSWITCH, Kamailio, HAProxy and CouchDB. Write low-level code: FreeSWITCH modules in C, Kazoo patches in Erlang, ESP32 firmware. Put machine learning on calls: label, train and run a classifier inside the switch. Build AI agents and MCP servers. Ship products end to end: API, workers and a phone-first portal. Keep it running: Ansible, Docker, Proxmox, Prometheus, Grafana, Checkmk and HOMER.">
</picture>

## Things I have built

| What it does | Built with |
| --- | --- |
| Hosted call classification: a SIP gateway, an HTTP and WebSocket API, a client portal and the training pipeline behind it | C, TypeScript, Python, ClickHouse |
| Number intelligence: lookups, monitoring and alerts | TypeScript |
| Debt collections over WhatsApp, email and AI voice, with company and admin portals | TypeScript |
| Call recording QA that checks leads before they reach the closing agent | TypeScript |
| Voice broadcast and campaign dialling | Python, FreeSWITCH |
| A React replacement for the Kazoo PBX admin interface | React, TypeScript |
| A sales CRM with reports, calendar sync and push notifications | React, Express |
| SMS hubbing, and a gateway that turns SMPP messages into voice calls | Node.js, Python, Jasmin |
| A support assistant that reads SIP captures and call flows | TypeScript, MCP |
| Click-to-call browser extensions | JavaScript |

## Side builds

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/side-dark.svg">
  <img src="assets/side-light.svg" width="100%" alt="ADS-B radar: ESP32 firmware for a touchscreen board that plots aircraft overhead. Flight estimator: charter flight feasibility with crew currency, weight and balance, and performance. Second brain: a Markdown vault with an MCP server, REST API and graph explorer.">
</picture>

## Open source

<a href="https://github.com/W1ck3dZA/mod_audio_fork"><img src="assets/project-mod_audio_fork-light.svg#gh-light-mode-only" width="49%" alt="mod_audio_fork: FreeSWITCH module that streams call audio to a WebSocket server in real time. C++."><img src="assets/project-mod_audio_fork-dark.svg#gh-dark-mode-only" width="49%" alt="mod_audio_fork: FreeSWITCH module that streams call audio to a WebSocket server in real time. C++."></a>
<a href="https://github.com/W1ck3dZA/cloudvoice-portal"><img src="assets/project-cloudvoice-portal-light.svg#gh-light-mode-only" width="49%" alt="cloudvoice-portal: customer administration portal for a multi-tenant cloud voice platform. TypeScript."><img src="assets/project-cloudvoice-portal-dark.svg#gh-dark-mode-only" width="49%" alt="cloudvoice-portal: customer administration portal for a multi-tenant cloud voice platform. TypeScript."></a>
<a href="https://github.com/W1ck3dZA/simple-ws-recorder"><img src="assets/project-simple-ws-recorder-light.svg#gh-light-mode-only" width="49%" alt="simple-ws-recorder: minimal WebSocket server that accepts audio streams and records the calls. JavaScript."><img src="assets/project-simple-ws-recorder-dark.svg#gh-dark-mode-only" width="49%" alt="simple-ws-recorder: minimal WebSocket server that accepts audio streams and records the calls. JavaScript."></a>
<a href="https://github.com/W1ck3dZA/SIPp"><img src="assets/project-sipp-light.svg#gh-light-mode-only" width="49%" alt="SIPp: install script and UAC and UAS scenarios for SIP load, media and failure testing. Shell."><img src="assets/project-sipp-dark.svg#gh-dark-mode-only" width="49%" alt="SIPp: install script and UAC and UAS scenarios for SIP load, media and failure testing. Shell."></a>

## Toolbox

| Area | Tools |
| --- | --- |
| Voice and signalling | Kazoo, FreeSWITCH, Kamailio, rtpengine, SIP, WebRTC, Jambonz, HOMER |
| Messaging | SMPP, Jasmin, WhatsApp |
| Languages | TypeScript, Python, C, C++, Erlang, Shell |
| Apps | React, Vite, Node.js, Fastify, Express, Django |
| Data | PostgreSQL, ClickHouse, CouchDB, Redis, RabbitMQ |
| Platform | Debian, Docker, Ansible, Proxmox, HAProxy, Prometheus, Grafana, Checkmk |

## How I work

- Capture first: read the SIP trace and the metrics before changing anything.
- Small files with one job each, instead of one large module.
- Containers with explicit names, volumes and networks, so every service is easy to find.
- One design system across every portal, so all of them look and behave the same.

## Get in touch

Open an issue or a discussion on any repository above.
