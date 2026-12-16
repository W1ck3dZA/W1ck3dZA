<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Quinten: systems administrator and software developer at iMobility, South Africa. I run voice platforms and write the software that sits on top of them.">
</picture>

I work across both sides of telecoms: running the SIP and media platforms, and building the call-flow engines, portals and tools that make them manageable for customers and support teams. Most of that work is private, so this page shows what it covers and the parts that are open.

## What I work on

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/focus-dark.svg">
  <img src="assets/focus-light.svg" width="100%" alt="Voice platforms: Kazoo, FreeSWITCH, Kamailio and rtpengine. Call classification: a FreeSWITCH module that tells people from machines, with training and a hosted API. Agents and MCP servers: SIP capture, monitoring and carrier APIs, and AI voice agents in live calls. Portals and products: customer portals, staff CRMs and number intelligence.">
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
| Languages | TypeScript, Python, C, C++, Erlang, Shell |
| Apps | React, Vite, Node.js, Fastify, Express, Django |
| Data and messaging | PostgreSQL, ClickHouse, CouchDB, Redis, RabbitMQ |
| Platform | Debian, Docker, Ansible, Proxmox, HAProxy, Prometheus, Grafana, Checkmk |

## How I work

- Capture first: read the SIP trace and the metrics before changing anything.
- Small files with one job each, instead of one large module.
- Containers with explicit names, volumes and networks, so every service is easy to find.
- One design system across every portal, so all of them look and behave the same.

## Get in touch

Open an issue or a discussion on any repository above.
