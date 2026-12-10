<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg?v=4">
  <img src="assets/banner-light.svg?v=4" width="100%" alt="Mohammad Issa">
</picture>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&pause=1000&center=true&vCenter=true&width=720&lines=I+build+apps+people+use+every+day;Android+%E2%80%A2+Android+TV+%E2%80%A2+BMW+iDrive;One+home+server%2C+~20+self-hosted+services&color=E4E4E7">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&pause=1000&center=true&vCenter=true&width=720&lines=I+build+apps+people+use+every+day;Android+%E2%80%A2+Android+TV+%E2%80%A2+BMW+iDrive;One+home+server%2C+~20+self-hosted+services&color=3F3F46" alt="I build apps people use every day">
</picture>

<a href="https://github.com/MohammadIssa04/smart-store-screen"><img src="https://img.shields.io/badge/Smart_Store_Screen-18181b?style=for-the-badge&logo=raspberrypi&logoColor=d4d4d8" alt="Smart Store Screen"></a>
<a href="https://github.com/MohammadIssa04/issa-music"><img src="https://img.shields.io/badge/Issa_Music-18181b?style=for-the-badge&logo=applemusic&logoColor=d4d4d8" alt="Issa Music"></a>
<a href="https://github.com/MohammadIssa04/homelab"><img src="https://img.shields.io/badge/Homelab-18181b?style=for-the-badge&logo=proxmox&logoColor=d4d4d8" alt="Homelab"></a>
<a href="https://github.com/MohammadIssa04/tv-home"><img src="https://img.shields.io/badge/TV_Home-18181b?style=for-the-badge&logo=androidstudio&logoColor=d4d4d8" alt="TV Home"></a>
<a href="https://github.com/MohammadIssa04/issa-wave"><img src="https://img.shields.io/badge/Issa_Wave-18181b?style=for-the-badge&logo=discord&logoColor=d4d4d8" alt="Issa Wave"></a>

</div>

## About me

I build things I use myself, then polish them until the rest of the family uses them too.
My code runs on a TV in a real grocery store every day, on my BMW's iDrive screen, on the TV at home,
in my Discord server and on one box under my desk that runs the whole house.

<p align="center">
  <a href="https://github.com/MohammadIssa04/homelab"><img src="https://raw.githubusercontent.com/MohammadIssa04/MohammadIssa04/status/status.svg" width="100%" alt="Live status of my home server, updated every hour"></a>
</p>

## Projects

<p align="center">
  <a href="https://mohammadissa04.github.io/MohammadIssa04/"><img src="assets/projects.webp" width="100%" alt="Previews of Smart Store Screen, Issa Music, Homelab and TV Home"></a>
</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/MohammadIssa04/smart-store-screen">Smart Store Screen</a></h3>
      Snap a photo, type a price, and a video ad goes live on the store's TV. Music and price labels too, all from one phone app and a Raspberry Pi. <a href="https://mohammadissa04.github.io/MohammadIssa04/store-screen/">Try it in your browser</a>.
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/MohammadIssa04/issa-music">Issa Music</a></h3>
      My own music app for the phone, the BMW iDrive screen and Android TV, streaming from my own server.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/MohammadIssa04/homelab">Homelab</a></h3>
      A Proxmox server with about 20 services: media, smart home, files, backups and monitoring.
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/MohammadIssa04/tv-home">TV Home</a></h3>
      A fast home screen for Android TV with a clock, weather, now playing and synced lyrics. <a href="https://mohammadissa04.github.io/MohammadIssa04/tv-home/">Try it in your browser</a>.
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <h3><a href="https://github.com/MohammadIssa04/issa-wave">Issa Wave</a></h3>
      <a href="https://github.com/MohammadIssa04/issa-wave"><img src="https://raw.githubusercontent.com/MohammadIssa04/issa-wave/HEAD/assets/banner.gif" width="100%" alt="Issa Wave banner"></a><br>
      My own Discord music bot with a live Now Playing card, a queue, autoplay and zero chat spam. Locked down and running in Docker on my home server.
    </td>
  </tr>
</table>

## Playground

Things I built, made playable in your browser.

| | |
|---|---|
| [**Store Ad Maker**](https://mohammadissa04.github.io/MohammadIssa04/store-screen/) | Type a product and a price, get an ad like the ones on the store TV. |
| [**TV Home**](https://mohammadissa04.github.io/MohammadIssa04/tv-home/) | My Android TV home screen. Steer it with the arrow keys like a remote. |
| [**Homelab Map**](https://mohammadissa04.github.io/MohammadIssa04/homelab-map/) | My home server as a map. Click an area to see what runs there. |
| [**Server Defender**](https://mohammadissa04.github.io/MohammadIssa04/server-defender/) | A tiny game: dodge the bots with the arrow keys or A and D. |

<p align="center">
  <a href="https://mohammadissa04.github.io/MohammadIssa04/"><img src="https://img.shields.io/badge/Open_the_Playground-18181b?style=for-the-badge&logo=googlechrome&logoColor=d4d4d8" alt="Open the Playground"></a>
</p>

## How a price becomes an ad

Drag and zoom the diagram.

```mermaid
flowchart LR
    A["Photo + one line<br/>'potatoes 7'"] --> B["Phone app"]
    B --> C["Raspberry Pi<br/>in the store"]
    C --> D["Cut out the product"]
    C --> E["Price badge + text"]
    D --> F["Video ad"]
    E --> F
    F --> G["TV in the store"]
    H["Store music"] --> G
```

## Click to open

<details>
<summary><b>Issa Music, screen by screen</b></summary>
<br>

<img src="https://raw.githubusercontent.com/MohammadIssa04/issa-music/HEAD/images/home.webp" width="200" alt="Home">
<img src="https://raw.githubusercontent.com/MohammadIssa04/issa-music/HEAD/images/player.webp" width="200" alt="Player">
<img src="https://raw.githubusercontent.com/MohammadIssa04/issa-music/HEAD/images/search.webp" width="200" alt="Search">

</details>

<details>
<summary><b>TV Home with synced lyrics</b></summary>
<br>

<img src="https://raw.githubusercontent.com/MohammadIssa04/tv-home/HEAD/images/music.png" width="640" alt="Now playing with lyrics">

</details>

<details>
<summary><b>Issa Wave, the Now Playing card</b></summary>
<br>

<img src="https://raw.githubusercontent.com/MohammadIssa04/issa-wave/HEAD/assets/now-playing.svg" width="600" alt="Issa Wave Now Playing card with progress bar and control buttons">

</details>

<details>
<summary><b>My setup</b></summary>
<br>

| Part | What |
|---|---|
| CPU | AMD Ryzen 5 3600, 6 cores / 12 threads |
| RAM | 32 GB |
| GPU | GTX 1660 Ti for video transcoding |
| Storage | SSD for the containers, 10 TB for media and backups |
| Edge | A Raspberry Pi 4 behind the store TV |
| Car | BMW F30 with my own app on the iDrive screen |

</details>

<details>
<summary><b>What runs at home</b></summary>
<br>

| Area | What |
|---|---|
| Media | Jellyfin with hardware transcoding, my own music server for Issa Music |
| Smart home | Home Assistant and n8n automations |
| Files | My own file cloud and Syncthing |
| Monitoring | Uptime checks, a Homepage dashboard and push alerts to my phone |
| Offline | Wikipedia offline, in English and Swedish |

</details>

<details>
<summary><b>Fun facts</b></summary>
<br>

- My home server keeps a full copy of Wikipedia, so it works even when the internet doesn't
- Every ad in the store starts as one line of text
- If a service at home crashes, a script notices and restarts it before I do
- My TV shows synced lyrics for whatever is playing

</details>

## Tech stack

**Languages**

![Kotlin](https://img.shields.io/badge/Kotlin-18181b?style=flat-square&logo=kotlin&logoColor=d4d4d8)
![Java](https://img.shields.io/badge/Java-18181b?style=flat-square&logo=openjdk&logoColor=d4d4d8)
![Python](https://img.shields.io/badge/Python-18181b?style=flat-square&logo=python&logoColor=d4d4d8)

**Android and TV**

![Android](https://img.shields.io/badge/Android-18181b?style=flat-square&logo=android&logoColor=d4d4d8)
![Android TV](https://img.shields.io/badge/Android_TV-18181b?style=flat-square&logo=android&logoColor=d4d4d8)
![Jetpack Compose](https://img.shields.io/badge/Jetpack_Compose-18181b?style=flat-square&logo=jetpackcompose&logoColor=d4d4d8)
![Material 3](https://img.shields.io/badge/Material_3-18181b?style=flat-square&logo=materialdesign&logoColor=d4d4d8)
![Android Studio](https://img.shields.io/badge/Android_Studio-18181b?style=flat-square&logo=androidstudio&logoColor=d4d4d8)

**Backend and AI**

![FastAPI](https://img.shields.io/badge/FastAPI-18181b?style=flat-square&logo=fastapi&logoColor=d4d4d8)
![FFmpeg](https://img.shields.io/badge/FFmpeg-18181b?style=flat-square&logo=ffmpeg&logoColor=d4d4d8)
![Gemini API](https://img.shields.io/badge/Gemini_API-18181b?style=flat-square&logo=googlegemini&logoColor=d4d4d8)
![discord.py](https://img.shields.io/badge/discord.py-18181b?style=flat-square&logo=discord&logoColor=d4d4d8)

**Infrastructure**

![Proxmox](https://img.shields.io/badge/Proxmox-18181b?style=flat-square&logo=proxmox&logoColor=d4d4d8)
![Docker](https://img.shields.io/badge/Docker-18181b?style=flat-square&logo=docker&logoColor=d4d4d8)
![Linux](https://img.shields.io/badge/Linux-18181b?style=flat-square&logo=linux&logoColor=d4d4d8)
![Debian](https://img.shields.io/badge/Debian-18181b?style=flat-square&logo=debian&logoColor=d4d4d8)
![Raspberry Pi](https://img.shields.io/badge/Raspberry_Pi-18181b?style=flat-square&logo=raspberrypi&logoColor=d4d4d8)
![Tailscale](https://img.shields.io/badge/Tailscale-18181b?style=flat-square&logo=tailscale&logoColor=d4d4d8)
![Home Assistant](https://img.shields.io/badge/Home_Assistant-18181b?style=flat-square&logo=homeassistant&logoColor=d4d4d8)

**Tools**

![Git](https://img.shields.io/badge/Git-18181b?style=flat-square&logo=git&logoColor=d4d4d8)
![GitHub](https://img.shields.io/badge/GitHub-18181b?style=flat-square&logo=github&logoColor=d4d4d8)

<p align="center">
  <img src="https://skillicons.dev/icons?i=kotlin,androidstudio,java,python,fastapi,docker,linux,raspberrypi,git&perline=9" alt="Kotlin, Android Studio, Java, Python, FastAPI, Docker, Linux, Raspberry Pi, Git">
</p>

<p align="center"><a href="https://mohammadissa04.github.io/MohammadIssa04/"><img src="https://raw.githubusercontent.com/MohammadIssa04/MohammadIssa04/status/terminal.svg" width="100%" alt="A terminal typing out who I am and what I build"></a></p>

## Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MohammadIssa04/MohammadIssa04/output/snake-dark.svg">
  <img alt="A snake eating my contribution graph" src="https://raw.githubusercontent.com/MohammadIssa04/MohammadIssa04/output/snake.svg">
</picture>

<p align="center">
  <a href="https://github.com/MohammadIssa04?tab=followers"><img src="https://img.shields.io/badge/Follow_me-18181b?style=for-the-badge&logo=github&logoColor=d4d4d8" alt="Follow me"></a>
  <a href="https://github.com/MohammadIssa04?tab=repositories"><img src="https://img.shields.io/badge/All_projects-18181b?style=for-the-badge&logo=github&logoColor=d4d4d8" alt="All projects"></a>
</p>
