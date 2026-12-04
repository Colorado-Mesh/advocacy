<!--
NOVEMBER 2026 ISSUE. Composed from public-channel candidates (Oct 28 - Nov 30
window) plus raw-message checks. Admins did not return picks on the pick-list, so
this uses the default-include items and the strongest public material. Standing
editorial rules applied (see docs/EDITORIAL.md). Primary output is this markdown
file; a plain-text export and an optional PDF are built from it.
-->

# Colorado Mesh Monthly — November 2026

> Hello again, Colorado. This month the mesh looked outward. By the 30th it
> had reached into Utah, people were offering high ground in Fraser and Fort
> Morgan, and we still need an observer out toward Sterling. Meanwhile the
> tools kept getting better: Mesh Client shipped ten releases, there is a
> MeshCore client for your wrist, and the emergency-comms work around MECP kept
> moving. It is sorted by protocol, so jump to your corner of the mesh.

## General News

- **Mesh Client kept shipping.** After the big V6 release last issue, the client put out ten releases in November, from v6.6.0 in early November to v6.13.0 on November 28. The community is also working on iOS and Android builds. Early layout tests are running, and a few members have started on the Android side. Release notes: https://github.com/Colorado-Mesh/mesh-client/releases
- **MeshCom support arrived in Mesh Client.** MeshCom is a licensed amateur-radio mesh. Mesh Client v6.11.0, released November 24, added initial support for MeshCom 4.0 as a fourth radio stack alongside Meshtastic, MeshCore, and Reticulum. It is hidden by default: turn it on in the first-run wizard, or later under App > Protocols. The release notes call it an early implementation and ask for bug reports on GitHub. There is also a #meshcom channel and role on Discord. On November 21, NVØN -Joey 🛜 pointed to MeshCom's own map, which listed about 1,800 nodes: https://meshmap.oevsv.at
- **MECP keeps moving.** [MECP](https://mecp.radio) is an emergency-messaging format for LoRa mesh that Mesh Client supports. The spec had reached v1.4.1 by November 20. meshcore-tak-bridge, which connects a MeshCore radio to ATAK, followed with v0.2.0 (MECP 1.3.0) on November 18 and v0.2.1 (MECP 1.4.1) on November 20. Earlier in the month, MECP plain-text decoding started working in the Mesh Client TAK server, and MECP messages with location data plot on a connected ATAK map and clear once they are resolved in the incidents tab. Contributors are also building shared test vectors so that different MECP clients read the same message the same way. The spec lives at https://github.com/mecp-org/MECP.
- **Discord updates.** There are new TAK and MECP roles, for people following the MeshCore TAK server and the emergency-communications work, and Colorado Mesh now has a Discord discovery page: https://discord.com/servers/colorado-mesh-1436156966648152271
- **Privacy heads-up: Discord messages on the web.** JohnnyW5KV flagged a new Discord setting. Messages you post in "Discoverable" public channels can appear, without your username, on public web pages that search engines can index. Discord starts rolling it out in mid-December. To opt out, go to User Settings > Data & Privacy and turn off "Show my message content from Discoverable channels on web pages". It is one switch for your whole account, and it only applies to messages going forward.
- **Weekly Net reminder.** A check-in is any message on the MeshCore Public channel between 12:00 a.m. and 11:59 p.m. on Thursday. It is not just the one-hour Discord event.

## Events & Meetups

- **A new weekly meetup in Fort Collins.** Dervish and another member typically meet on Thursdays at 6 p.m. to work on alternative-communication projects, test devices, and plan what to build next. They have Cardputers on hand. If you want to join, ask in [#foco-greeley](https://discord.com/channels/1436156966648152271/1436158864998273055) for the location.
- **Wardriving and MeshWars.** Wardriving is a year-round effort. MeshWars runs on the MeshMapper app, so once MeshWars is configured, your drives upload to both. N8GRT - M2B2 🐘 shared two tips this month. If you want to wardrive with a 1-watt radio, run it as a companion, not a repeater: a companion reaches the rest of the network the same way, and a repeater that keeps moving interferes with MeshCore's route learning. And MeshMapper has a setting to deliberately obfuscate your GPS location. New to it? Ask in [#wardriving](https://discord.com/channels/1436156966648152271/1481694714087604334), where members regularly help each other get set up and verify nodes.
- **Louisville, Lafayette, and Superior.** The local group has had a coffee meetup (four people) and would like to meet more often. If you are in Boulder County and want to say hello, post in #louisville-lafayette-superior.

## Photo / Video of the Month

![The Colorado Mesh patch design, from WØRMT🔥's post in #general](photos/patches_square_web.jpg)

Caption: The Colorado Mesh patch. WØRMT🔥 has a supply and is offering them for $5 each, which WØRMT🔥 says is just below cost. Ask in #general. Artwork from WØRMT🔥's post on November 27.

Have a photo you are proud of, such as a build, a rooftop install, or a view from a summit? Post it in the channels and tell us it is okay to feature it, and it can be next month's.

## Meshtastic

- **A quieter month on the Meshtastic side.** If you are setting up a new node, the wiki's Common Channels page lists the shared community channels: https://wiki.coloradomesh.org/index.php/Common_Channels
- **A Meshtastic observer in Colorado Springs.** Thanks to a member, there is now an observer node there, which helps show the reach of the Front Range Meshtastic network and real LongFast traffic: https://potato.meshtastic.coloradomesh.org/
- **Shared maps without cell service.** Carroted Maps (formerly Flaresat) is an app that lets a group share one map over a paired MeshCore or Meshtastic radio, with no cell signal and no account. The November update added route sharing, alert zones, and a 24-hour replay. Radio and mesh features are free; the paid tier covers things like longer replay history and weather layers.

## MeshCore

- **WearMesh puts MeshCore on your wrist.** WØRMT🔥 released a first test version of WearMesh, a MeshCore client for Wear OS smartwatches. The watch talks straight to your companion radio over Bluetooth, with no phone needed, for channel and direct messages. It needs a Wear OS 4+ watch (a Pixel Watch is the development platform), a companion radio on BLE firmware, and a computer with adb to sideload it. The author is looking for early testers and notes the app was built with AI assistance. Release and tester guide: https://github.com/Colorado-Mesh/wearmesh/releases/tag/v0.1.0
- **The mesh keeps reaching.** On November 16, a wardriving packet was heard at both Silverthorne and La Junta: https://map.meshcore.coloradomesh.org/?tab=Packets&hash=0e198537cd456939&path=all. On November 30, N8GRT - M2B2 🐘 posted "We have reached into Utah" with a link to a node on the MeshCore map: https://map.meshcore.coloradomesh.org/?tab=Nodes&node=87525150-5973-40b0-9a98-e572973c0cab
- **New nodes on the Front Range.** kynrek, who joined on November 24, announced a first repeater in Firestone on November 29 (FNL-FIRES-BFLSW-RE-09DC) and has PeakMesh units on order. saipan59 is planning a RAK 1W node at about 7,350 feet in Black Forest, overlooking Colorado Springs.
- **FluxCore, a new MeshCore fork.** Alex 🆎 (KØALB) announced FluxCore, an independent fork of MeshCore. One feature: instead of discarding packets that arrive damaged, it tries to recover them and logs them to a special "Damaged" channel, with the damaged bytes shown as "▒". Alex 🆎 (KØALB) also previewed a ranging feature in an early firmware fork: it uses time of flight, not GPS, to estimate the distance between two nodes. It is early work. Announcement: https://beala.substack.com/p/fluxcore-a-new-meshcore-fork
- **Ideas from the Dutch MeshCore community.** Matt 🐝 KF0EXS shared the repeater features listed in the Dutch MeshCore dev release notes: per-origin advert windows, path-prefix blocking, a dry-run mode, saved-airtime counters, rules for group text (block, throttle), and a configurable message-age limit. Worth a read if you run a busy repeater: https://github.com/Dutch-MeshCore/MeshCore/releases/tag/dmc-repeater-dev
- **Good to know: MeshCore is built for reach, not secrecy.** When someone asked whether MeshCore suits a privacy-focused group, M3SHGHØST gave a straight answer in [#meshcore](https://discord.com/channels/1436156966648152271/1436175539135058082): group-text packets and their repeats can be seen, even when the channel and message contents are not known, and you can see that on the map in Mesh Client. For anything that absolutely has to stay private, M3SHGHØST pointed to Reticulum (if you need LoRa) or an encrypted messenger like Signal. Treat what you send on the public mesh as public.
- **Small tip from jk - KF∅ZZY:** you can read battery statistics from the MeshCore CLI. The command reference is at https://docs.meshcore.io/cli_commands/#operational

## Reticulum

- **Rettui 2.0 is out, and it is a one-way upgrade.** Zeva's Reticulum text UI (a separate project from Mesh Client) released v2.0.0 on November 16. Version 2.0 changes the storage backend to one that is not compatible with 1.x, so once you upgrade there is no going back. It also includes critical security patches, and Zeva recommends everyone upgrade. A fuller breakdown of the issues is planned once the release has been out a few weeks. Releases: https://github.com/zevaryx/rettui/releases
- **More in Rettui since last issue.** Version 1.10 added a Repos tab for browsing, cloning, and mirroring git repositories hosted on rngit nodes over Reticulum, plus nine more built-in games. Version 2.1.0 followed on November 22. Zeva also launched https://rettui.dev, with a status page for the public Reticulum entrypoints Zeva runs.
- **A driver for the truSDX.** James - W5PL wrote a driver that makes the truSDX a usable radio for Reticulum: https://github.com/jwheeler188/W5PL-truSDX-Driver
- **No RF needed to try Reticulum.** The Colorado Mesh RRC hub is a free way to try Reticulum. If you have an internet connection, you can join and get a feel for it before buying a radio. Join in [#reticulum](https://discord.com/channels/1436156966648152271/1455311030832992298).

## Gear & Firmware

- **Cold-weather battery warning.** Lithium-ion cells should not be charged below freezing (32°F / 0°C). JohnnyW5KV looked for a battery management board for single-cell packs that cuts off charging in the cold and found that most do not. Multi-cell (3S or 4S) packs usually have temperature protection. Another option is a charger built around a thermistor, or a low-temperature-rated cell. His reassurance for small solar setups: the plating damage that cold charging causes is worst at high charge rates, and a small panel pushing an amp or two is low risk. If your solar node is heading into a Colorado winter, plan for this before the first hard freeze.
- **Dual-band, 1 watt on both.** Alex 🆎 (KØALB) sent the first messages through a custom WisBlock module with 915 MHz and 2.4 GHz radios, each at 1 watt.
- **A neat 3D-printed case for the Heltec V4.** saipan59's design gives easy access to the hardware pins and has a slot for an SMA dongle. An RJ11 jack carries UART, a cheap way to chain other microcontroller boards.
- **A bigger battery for the T-Deck.** Half Live shared a Printables model for a T-Deck case that fits an 8000 mAh battery and an external GPS antenna.
- **Enclosure tip.** Zeva recommends PETG for its temperature resistance. For an attic install, PETG is plenty. JohnnyW5KV adds that most modern windows block RF, so if you put a repeater by a window, an older window is the better bet.
- **A touchscreen for a home node?** JohnnyW5KV floated an Elecrow Crowpanel Advance with an SX1262 radio module as a touchscreen you could run Wadamesh or Home Assistant on, and asked whether anyone has tried it.
- **Watch the MeshCore release notes.** Late on November 29, Alex 🆎 (KØALB) spotted a commit labeled "Sec patch" on the MeshCore dev branch. It looks like security fixes, but the commit came with no explanation. If a firmware release follows, read its notes and plan to update: https://github.com/meshcore-dev/MeshCore/commit/e4f89eb919dc6b749c67d057d87b0385c02d13e6
- **EmberMesh, a Rust port.** Zeva is porting MeshCore/ZephCore to Rust using the Embassy framework. The project is called EmberMesh and is still early, but Heltec T1 and LilyGo T-Echo support is well along, and Zeva's day-to-day T1 is running it: https://github.com/embermesh-rs/embermesh

## Get the Mesh Client

The community's free, cross-platform **Mesh Client** (Windows, macOS, Linux) speaks Meshtastic, MeshCore, and Reticulum from one window, and v6.11.0 added early, off-by-default support for MeshCom. It has been getting regular updates, and it is currently at v6.13.0. Thanks to NVØN -Joey 🛜, its lead developer, and to the contributors testing builds. Download and release notes: https://colome.sh/client

## For Sale & Wanted

- **Offered:** on November 28, bkapps posted an extra 5.8 dB antenna, a lightning arrestor, and 25 feet of N to RP-SMA cable "up for grabs" in Fort Collins. Ask in #general whether it is still available. Got gear to sell or a part you are hunting for? Post it in the channels and we will list it next issue.

## Call to Action

- **Set up an observer in the Sterling and Fort Morgan area.** Someone asked how to get MeshMapper coverage out along I-76 toward Sterling, and the answer from N8GRT - M2B2 🐘 was that the area needs an observer first. If you are out there, or you commute through, an observer would help a lot. The guide: https://colome.sh/mcmqtt
- **Help build the mesh east and up.** Several newcomers are offering sites: one in Fraser, one with property in Fort Morgan, one planning a link through Middle Park toward Grand Lake. Say hello in [#mesh-planning](https://discord.com/channels/1436156966648152271/1456820628870008984) and help them pick equipment and locations.
- **Test something new.** WØRMT🔥 needs WearMesh testers (see MeshCore above). Half Live is building Grid Strike, a battleship-style multiplayer game that plays over the mesh, and wants testers with a T-Deck Plus running Wadamesh: https://github.com/halflive-743/grid-strike
- **Help test Mesh Client.** NVØN -Joey 🛜 put out a call for testers on November 26, ahead of the next release, with test builds posted in #mesh-client-help. Watch there for the next call. M3SHGHØST also expects to need Android and iOS testers for the mobile apps (iOS needs developer mode) and hopes to get a TestFlight release out.

## Community Spotlight

- **WØRMT🔥** shipped WearMesh, kept the MeshCore-to-ATAK bridge moving, and keeps connecting MECP work with the Mesh Client TAK server.
- **M3SHGHØST** ran layout tests on early iOS and Android builds of Mesh Client and walks people through exporting bug reports so developers can see what went wrong.
- **Alex 🆎 (KØALB)** announced FluxCore, built a dual-band 1-watt WisBlock module, and previewed time-of-flight ranging between nodes.
- **JohnnyW5KV** marked 11 years as a ham radio operator, with first contacts on 60 meters that night, and shared a video of a doublet antenna built for 80 through 10 meters.
- Welcome to the newcomers who got set up this month, including **slushbob**, **Talbot**, **stinger** (who is thinking about a repeater on a small piece of land), **kynrek** (a first repeater in Firestone), and **saipan59** (planning a high-elevation node in Black Forest).

## Around the Web

- **Carroted Maps** (shared offline maps over MeshCore and Meshtastic radios): https://apps.apple.com/app/carroted-maps/id6758274987
- **MeshCore Open TAK user guide** (a fork of the MeshCore Open app with TAK features, shared by N8GRT - M2B2 🐘): https://cascadiamesh.org/meshcore-open-tak-user-guide/
- **Rettui website and status page:** https://rettui.dev
- **MeshMapper overview** (how the mapping app works): https://wiki.meshmapper.net/app_overview/
- **MeshCore range check tool:** https://rangecheck.meshcore.coloradomesh.org/app
- **Colorado MeshCore radio settings** (wiki): https://wiki.coloradomesh.org/index.php/Colorado_MeshCore_Radio_Settings

## Story of the Month: East and Up

Much of the conversation about the Colorado mesh has centered on the Front Range. In November, the people who showed up were offering to extend it, and on the 30th N8GRT - M2B2 🐘 announced that the mesh had reached into Utah.

On the eastern plains, a newcomer who commutes between Golden and Fort Morgan introduced themselves and offered to install and maintain a node on property in Fort Morgan. They asked the right questions: are there existing nodes around Hudson and Wiggins, and would Meshtastic or MeshCore be more useful out there? Later in the month, another member asked whether MeshMapper could cover the stretch from Fort Morgan to Sterling. The answer from N8GRT - M2B2 🐘 was practical: the area needs an observer before the map can fill in. There is a to-do list in that exchange, and it is an open invitation.

In the mountains, slushbob switched from Meshtastic to MeshCore and is setting up west of Fraser, overlooking the valley. Another member is thinking about a repeater on the side of the valley there, and about extending the mesh through Middle Park, with a friend in Grand Lake. Out west, KFØUFO - Andrew asked in the Western Slope channel who had put up what looks like a repeater on FlatTop.

None of this needs a big budget. Each site is one person with a good view and a willingness to tinker. A hill or a ridgeline that nobody has covered yet is often what makes the difference between scattered coverage and a connected region, so if you have access to high ground on the plains east of Denver or in Middle Park, say so in #mesh-planning. Someone is probably looking for exactly that spot.

## Sources & Further Reading

- Website: https://colome.sh
- Discord: https://colome.sh/discord
- Wiki: https://colome.sh/wiki
- MeshCore live map: https://colome.sh/mcmap
- Meshtastic live map: https://colome.sh/mtmap
- MeshCore config tools: https://colome.sh/mctools
- Run a MeshCore observer: https://colome.sh/mcmqtt
- Mesh Client: https://colome.sh/client
- MeshCore Weekly Net check-in: https://colome.sh/mcnet
- MECP: https://mecp.radio and https://github.com/mecp-org/MECP
- Donate to keep the network running: https://colome.sh/donate

## Until Next Month

That is November. If you lit up a repeater, printed an enclosure, took a good drive, or finally beat a stubborn problem, tell us and it will land in the next issue. Big or small, we want it.

**Nerd Joke of the Month:** Why did the repeater go to therapy? Too many people kept asking it to relay their problems.

**73**
