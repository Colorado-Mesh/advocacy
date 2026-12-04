---
layout: post
title: "Colorado Mesh Monthly - November 2026"
date: 2026-12-05
description: Protocol updates, events, gear, and more from across the Colorado mesh, in our monthly community newsletter.
tags:
  - newsletter
  - community
---

# Colorado Mesh Monthly — November 2026

> Hello again, Colorado. This month the mesh looked outward. By the 30th it
> had reached into Utah, people were offering high ground in Fraser and Fort
> Morgan, and we still need an observer out toward Sterling. Meanwhile the
> tools kept getting better: Mesh Client shipped ten releases, there is a
> MeshCore client for your wrist, and the emergency-comms work around MECP kept
> moving. It is sorted by protocol, so jump to your corner of the mesh.

## General News

- **Mesh Client kept shipping.** After the big V6 release last issue, the client put out ten releases in November, from v6.6.0 in early November to v6.13.0 on November 28. The community is also working on iOS and Android builds. Early layout tests are running, and a few members have started on the Android side. Release notes: <https://github.com/Colorado-Mesh/mesh-client/releases>
- **MeshCom support arrived in Mesh Client.** MeshCom is a licensed amateur-radio mesh. Mesh Client v6.11.0, released November 24, added initial support for MeshCom 4.0 as a fourth radio stack alongside Meshtastic, MeshCore, and Reticulum. It is hidden by default: turn it on in the first-run wizard, or later under App > Protocols. The release notes call it an early implementation and ask for bug reports on GitHub. There is also a #meshcom channel and role on Discord. See the nearly 2,000 nodes globally: <https://meshmap.oevsv.at>
- **MECP keeps moving.** [MECP](https://mecp.radio) is an emergency-messaging format for LoRa mesh that Mesh Client supports. The spec had reached v1.4.1 by November 20; meshcore-tak-bridge, which connects a MeshCore radio to ATAK, was also updated to support the latest version. Earlier in the month, MECP plain-text decoding started working in the Mesh Client TAK server, and MECP messages with location data plot on a connected ATAK map and clear once they are resolved in the incidents tab. Contributors are also building shared test vectors so that different MECP clients read the same message the same way. The spec lives at <https://github.com/mecp-org/MECP>.
- **Discord updates.** There are new TAK and MECP roles, for people following the MeshCore TAK server and the emergency-communications work, and Colorado Mesh now has a Discord discovery page: <https://discord.com/servers/colorado-mesh-1436156966648152271>
- **Privacy heads-up: Discord messages on the web.** A new Discord setting, on by default, means any messages you post in "Discoverable" public channels can appear on public web pages that search engines can index. To opt out, go to User Settings > Data & Privacy and turn off "Show my message content from Discoverable channels on web pages".
- **Weekly Net reminder.** A check-in is any message on the MeshCore Public channel between 12:00 a.m. and 11:59 p.m. on Thursday. It is not just the one-hour Discord event.

## Events & Meetups

- **A new weekly meetup in Fort Collins.** A group of northern Colorado members typically meet on Thursdays at 6 p.m. to work on alternative-communication projects, test devices, and plan what to build next. If you want to join, ask in [#foco-greeley](https://discord.com/channels/1436156966648152271/1436158864998273055) for the location.
- **Louisville, Lafayette, and Superior.** Some community members met up for coffee and to talk about mesh. If you are in Boulder County and want to say hello, post in [#louisville-lafayette-superior](https://discord.com/channels/1436156966648152271/1470634761289470166)
- **Wardriving and MeshWars.** Wardriving is a year-round effort, as data can go stale over time. Games like MeshWars, which runs via the MeshMapper app, can make wardriving a fun competition. A friendly reminder to enable the MeshMapper app setting to avoid broadcasting your exact GPS location while wardriving. New to it? Ask in [#wardriving](https://discord.com/channels/1436156966648152271/1481694714087604334)

## Photo / Video of the Month

![The Colorado Mesh patch design, from WØRMT🔥's post in #general](/assets/patches_square_web.jpg)

Caption: The Colorado Mesh patch. WØRMT🔥 has a supply and is offering them for $5.50 each.

Have a photo you are proud of, such as a build, a rooftop install, or a view from a summit? Post it in the channels and tell us it is okay to feature it, and it can be next month's newsletter.

## Meshtastic

- **Where the conversation is.** If you are setting up a new node, the wiki's Common Channels page lists the shared community channels: <https://wiki.coloradomesh.org/index.php/Common_Channels>
- **A Meshtastic observer in Colorado Springs.** Meshtastic observers in Denver and now Colorado Springs are helping produce an accurate picture of live Meshtastic traffic and coverage along the Front Range: <https://potato.meshtastic.coloradomesh.org/>
- **Shared maps without cell service.** Carroted Maps (formerly Flaresat) is an app that lets a group share one map over a paired MeshCore or Meshtastic radio, with no cell signal and no account. The November update added route sharing, alert zones, and a 24-hour replay. Radio and mesh features are free; the paid tier covers things like longer replay history and weather layers.

## MeshCore

- **WearMesh puts MeshCore on your wrist.** WØRMT🔥 released a first test version of WearMesh, a MeshCore client for Wear OS smartwatches. The watch talks straight to your companion radio over Bluetooth, with no phone needed, for channel and direct messages. It needs a Wear OS 4+ watch (a Pixel Watch is the development platform), a companion radio on BLE firmware, and a computer with adb to sideload it. Release and tester guide: <https://github.com/Colorado-Mesh/wearmesh/releases/tag/v0.1.0> or get it through Google Play testing in these two steps: 1) Join the tester group: <https://groups.google.com/g/wearmesh-testers>, 2) With the same Google account, accept the test: <https://play.google.com/apps/testing/org.coloradomesh.wearmesh> . Then open the Play Store on your watch and install WearMesh. Please stay opted in and keep it installed for at least 14 days: that's what gets it into the public store. Updates arrive automatically.
- **The mesh keeps reaching.** On November 16, a wardriving packet managed to reach both Silverthorne and La Junta. Nebraska traffic keeps popping up intermittently, and right at the end of the month, observers in Grand Junction for the first time heard nodes from across the western border in Utah.
- **New nodes on the Front Range.** Newly-joined members have announced their plans to install repeaters in Firestone, and another in Black Forest, overlooking Colorado Springs.
- **FluxCore, a new MeshCore fork.** Alex 🆎 (KØALB) announced FluxCore, an independent fork of MeshCore, with nifty features that attempts to recover damaged data and estimate path distances without GPS. Announcement: <https://beala.substack.com/p/fluxcore-a-new-meshcore-fork>
- **Good to know: MeshCore is built for reach, not secrecy.** Some community members asked about the privacy implications of MeshCore. While private messages are encrypted, the packets containing them are still reported to tools such as the community Beacon website. For anything that absolutely has to stay private, it's best to look at other communication platforms such as Signal.

## Reticulum

- **Rettui 2.0 is out, and it is a one-way upgrade.** Zeva's Reticulum text UI released v2.0.0 on November 16, and includes critical security patches; upgrading is strongly encouraged. The updates also includes git repository browsing as well as new games. Read more: <https://rettui.dev>
- **A driver for the truSDX.** James - W5PL wrote a driver that makes the truSDX a usable radio for Reticulum: <https://github.com/jwheeler188/W5PL-truSDX-Driver>
- **No RF needed to try Reticulum.** The Colorado Mesh RRC hub is a free way to try Reticulum. If you have an internet connection, you can join and get a feel for it before buying a radio. Join in [#reticulum](https://discord.com/channels/1436156966648152271/1455311030832992298).

## Gear & Firmware

- **Cold-weather battery warning.** Lithium-ion cells should not be charged below freezing (32°F / 0°C). JohnnyW5KV looked for a battery management board for single-cell packs that cuts off charging in the cold and found that most do not. Multi-cell (3S or 4S) packs usually have temperature protection, however, and the risk of damage is low. Still, if your solar node is heading into a Colorado winter, plan for this before the first hard freeze.
- **Dual-band, 1 watt on both.** Alex 🆎 (KØALB) sent the first messages through a custom WisBlock module with 915 MHz and 2.4 GHz radios, each at 1 watt.
- **A neat 3D-printed case for the Heltec V4.** saipan59 designed a case for the Heltec v4 that gives easy access to the hardware pins and has a slot for an SMA dongle.
- **A bigger battery for the T-Deck.** Half Live shared a Printables model for a T-Deck case that fits an 8000 mAh battery and an external GPS antenna.
- **Inside placement.** A reminder that most modern windows block RF; if you put a repeater by a window, an older window is the better bet.
- **A touchscreen for a home node?** JohnnyW5KV floated an Elecrow Crowpanel Advance with an SX1262 radio module as a touchscreen you could run Wadamesh or Home Assistant on.
- **EmberMesh, a Rust port.** Zeva is producing MeshCore/ZephCore port to Rust called EmberMesh. Heltec T1 and LilyGo T-Echo support is well along, and Zeva's day-to-day T1 is running it: <https://github.com/embermesh-rs/embermesh>

## Get the Mesh Client

The community's free, cross-platform **Mesh Client** (Windows, macOS, Linux) speaks Meshtastic, MeshCore, and Reticulum, and as of v6.11.0, now also supports MeshCom. Thanks to NVØN -Joey 🛜, its lead developer, and to the contributors testing builds. Download and release notes: <https://colome.sh/client>

## For Sale & Wanted

- **SELLING** bkapps (Fort Collins): 5.8 dB antenna, a lightning arrestor, 25 feet of N-to-RP-SMA cable. 

Got gear to sell or a part you are hunting for? Post it in the channels and we will list it next issue.

## Call to Action

- **Set up an observer in the Sterling and Fort Morgan area.** A series of repeaters along I-76 toward Sterling popped up a few months ago. If you are in that area, please consider setting up an observer to enable wardriving and other network health monitoring: See: <https://colome.sh/mcmqtt>
- **Help build the mesh east and up.** Several newcomers are offering sites: one in Fraser, one with property in Fort Morgan, one planning a link through Middle Park toward Grand Lake. Say hello in [#mesh-planning](https://discord.com/channels/1436156966648152271/1456820628870008984) and help them pick equipment and locations.
- **Test something new.** WØRMT🔥 needs WearMesh testers (see MeshCore above). Half Live is building Grid Strike, a battleship-style multiplayer game that plays over the mesh, and wants testers with a T-Deck Plus running Wadamesh: <https://github.com/halflive-743/grid-strike>
- **Help test Mesh Client.** Android and iOS testers will be needed for the upcoming mobile app version of Mesh Client.

## Community Spotlight

- **WØRMT🔥** shipped WearMesh, kept the MeshCore-to-ATAK bridge moving, and keeps connecting MECP work with the Mesh Client TAK server.
- **M3SHGHØST** ran layout tests on early iOS and Android builds of Mesh Client and walks people through exporting bug reports so developers can see what went wrong.
- **Alex 🆎 (KØALB)** announced FluxCore, built a dual-band 1-watt WisBlock module, and previewed time-of-flight ranging between nodes.
- Welcome to various newcomers who got set up this month, including **slushbob**, **Talbot**, **stinger**, **kynrek**, and **saipan59**

## Around the Web

- **Carroted Maps** (shared offline maps over MeshCore and Meshtastic radios): <https://apps.apple.com/app/carroted-maps/id6758274987>
- **MeshCore Open TAK user guide** (a fork of the MeshCore Open app with TAK features): <https://cascadiamesh.org/meshcore-open-tak-user-guide/>
- **Rettui website and status page:** <https://rettui.dev>
- **MeshMapper overview** (how the mapping app works): <https://wiki.meshmapper.net/app_overview/>
- **MeshCore range check tool:** <https://rangecheck.meshcore.coloradomesh.org/app>
- **Colorado MeshCore radio settings** (wiki): <https://wiki.coloradomesh.org/index.php/Colorado_MeshCore_Radio_Settings>

## Story of the Month: East and Up

While much of the growth and momentum about the Colorado mesh networks has been along the Front Range, it's important not to overlook the rest of the state.

On the eastern plains, a new community member is looking to install and maintain a node on property in Fort Morgan.

In the mountains, slushbob is setting up a MeshCore node west of Fraser, overlooking the valley. Other community members have also been discussing adding additional repeaters in the area to extend the mesh through Middle Park.

Out west, a repeater appears to have popped up on FlatTop.

And finally, at the very end of the month, repeaters based in Utah started bridging into Grand Junction, officially getting Colorado Mesh across the western state border.

None of this needs a big budget. Each site is one person with a good view and a willingness to tinker. A hill or a ridgeline that nobody has covered yet is often what makes the difference between scattered coverage and a connected region.

## Sources & Further Reading

- Website: <https://colome.sh>
- Discord: <https://colome.sh/discord>
- Wiki: <https://colome.sh/wiki>
- MeshCore live map: <https://colome.sh/mcmap>
- Meshtastic live map: <https://colome.sh/mtmap>
- MeshCore config tools: <https://colome.sh/mctools>
- Run a MeshCore observer: <https://colome.sh/mcmqtt>
- Mesh Client: <https://colome.sh/client>
- MeshCore Weekly Net check-in: <https://colome.sh/mcnet>
- MECP: <https://mecp.radio> and <https://github.com/mecp-org/MECP>
- Donate to keep the network running: <https://colome.sh/donate>

## Until Next Month

That is November. If you lit up a repeater, printed an enclosure, took a good drive, or finally beat a stubborn problem, tell us and it will land in the next issue. Big or small, we want it.

**Keep the network running.** Donations help cover the server, email, and services costs. Scan the code to donate through PayPal, or visit <https://colome.sh/donate>.

![QR code for the Colorado Mesh PayPal donation page](/assets/donate_qr_web.png)

**Nerd Joke of the Month:** Why did the repeater go to therapy? Too many people kept asking it to relay their problems.

**73**

### Prefer another format?

This issue is also available as a
[PDF](https://blog.coloradomesh.org/assets/newsletter-november-2026.pdf),
[plain text](https://blog.coloradomesh.org/assets/newsletter-november-2026.txt),
[e-book (EPUB)](https://blog.coloradomesh.org/assets/newsletter-november-2026.epub), and
[standalone web page](https://blog.coloradomesh.org/assets/newsletter-november-2026.html).
