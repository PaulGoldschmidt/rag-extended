# Free Alternatives to Microsoft Teams and Zoom for Video Calls on Linux

## Overview: open source video conferencing instead of Teams or Zoom

If you switch from Windows to Linux, you do not have to give up video meetings. Several free and open source tools cover what most students and small teams need from Microsoft Teams or Zoom. The right choice depends on what you actually do:

- Quick video calls with a few people: Jitsi Meet
- Online lectures, tutorials and seminars: BigBlueButton
- Ongoing team chat with channels plus calls: Element (based on the Matrix protocol) or Mattermost

All of these tools are open source. You can either use a server that someone else runs (a university, a company or a hosting provider) or host your own. Because Jitsi Meet and BigBlueButton run in the web browser, they work on Ubuntu, Linux Mint and any other distribution without extra setup.

## Jitsi Meet: video calls in the browser on Linux

Jitsi Meet is the closest free replacement for a typical Zoom call. It is licensed under Apache-2.0 and runs directly in the browser, so there is nothing to install on Ubuntu. Someone creates a meeting by choosing a room name, then shares the room link with the other participants.

Useful facts about Jitsi Meet:

- Guests join without creating an account. Some public servers ask the person who opens a room to sign in first, to prevent abuse.
- It supports screen sharing, text chat, raising a hand, a lobby (waiting room) and a password for the room.
- How many people a meeting handles well depends on the server you use. A small self-hosted server is fine for a study group but not for a full lecture hall.
- Firefox and Chromium-based browsers both work. If audio or screen sharing behaves oddly, try the other browser before changing any settings.

Jitsi also offers mobile apps, so people on phones can join the same room.

## BigBlueButton for online teaching on Linux

BigBlueButton is built specifically for online teaching. It is licensed under LGPL-3.0 and is used purely through the browser, so it works the same on Ubuntu as on Windows. Its features are aimed at lectures and tutorials:

- A shared whiteboard on top of uploaded slides (PDF works best)
- Breakout rooms for group work
- Polls, shared notes and a presenter role
- Recording of sessions, if the server operator enables it

Many universities run their own BigBlueButton server and link it from their learning platform, for example Moodle. As a student you usually just click the link and allow access to your camera and microphone.

## Element (Matrix) and Mattermost as a replacement for Teams chat

Microsoft Teams is more than video calls: it is mainly a place for persistent team chat with channels and files. For that use case, a chat platform is the better replacement than a pure meeting tool.

- Element is a client for the Matrix protocol, licensed under AGPL-3.0. Matrix is federated, similar to email: users on different servers can talk to each other. Element supports group chats, end-to-end encrypted messages and voice and video calls.
- Mattermost feels very close to Slack. It focuses on channels, threads and integrations for developer teams and can be self-hosted or used as a cloud service.

Both run in the browser and also have desktop apps for Linux. On Linux Mint, Flatpak is enabled by default, so you can install the Element desktop app from the Software Manager or in the terminal:

```bash
flatpak install flathub im.riot.Riot
```

On Ubuntu, the simplest start is to use Element or Mattermost in the browser.

## Practical tips for video calls on Ubuntu

A few checks save time before your first meeting on Ubuntu or Linux Mint:

- Allow camera and microphone access when the browser asks. If you clicked "Block" by mistake, change it in the site permissions next to the address bar.
- Pick the correct microphone and output device in Settings under Sound, especially with USB headsets.
- To check that Linux detects your webcam at all, list the video devices:

```bash
ls /dev/video*
```

If your university or employer still requires Microsoft Teams, you can join Teams meetings in the browser on Linux. Zoom also offers an official Linux client, but it is not open source. Whenever you are free to choose, Jitsi Meet is the easiest free alternative for everyday video calls.
