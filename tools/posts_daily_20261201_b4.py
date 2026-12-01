"""Batch 4, December 1, 2026: VIctory-xmem, the Linux fork that runs GTA 6
twice as fast as the Windows build on the same PC by letting the graphics
card share memory the way the Xbox does. Numbers are from one tester and
one scene, reported December 1, and have not been independently verified."""

POSTS_DAILY_20261201_B4 = [
dict(
slug="gta-6-linux-xmem-2x-faster",
short="Linux runs GTA 6 2x faster",
title="GTA 6 Runs Twice as Fast on Linux: The VIctory-xmem Memory Trick Explained",
h1="GTA 6 runs twice as fast on Linux, thanks to a memory trick",
desc="A Linux build called VIctory-xmem runs GTA 6 at 33 FPS where the same PC manages 16.5 FPS on Windows, by letting the graphics card read the game's memory in place. It is one test, one scene, and still unofficial.",
kicker="Linux ports",
lede="Same PC, same graphics card, same busy street in GTA 6. On Windows, the unofficial port runs at 16.5 frames per second. On Linux, a build called VIctory-xmem runs it at 33. The difference is not a faster graphics card or a better CPU. It is a patched graphics driver that lets the card read the game's memory where it sits, instead of copying it first. Here is what the build does, why it only works on Linux for now, and why one test does not make Linux the way to play GTA 6.",
img_alt="GTA 6 on Linux poster showing VIctory-xmem at 33 FPS against 16.5 FPS on Windows",
tldr="A video published December 1, 2026 reports that <strong>VIctory-xmem</strong>, a Linux fork of the VIctory project, runs GTA 6 at <strong>33 FPS on the same PC, graphics card and street where the Windows build manages 16.5 FPS</strong>. The trick is shared memory: a patched open-source graphics driver lets the card read the game's memory in place, the way the Xbox does, instead of copying it. The numbers come from <strong>one tester and one scene</strong> and have not been independently verified. The project has been public since Saturday, November 28, and its GitHub page shows 422 stars. There is still <strong>no official PC version</strong>, and the build needs leaked Xbox files.",
faq=[("What is VIctory-xmem?", "VIctory-xmem is a Linux fork of the VIctory compatibility layer, built by developer lobomfz and public since November 28, 2026. It runs the leaked Xbox Series build of GTA 6 on Linux with a patched graphics driver, so the graphics card shares memory the way the Xbox does. Its GitHub page shows 422 stars and was last updated on November 30, 2026."), ("How much faster is GTA 6 on Linux than on Windows?", "In one test reported on December 1, 2026, the Linux build ran at 33 FPS while the Windows build ran at 16.5 FPS, on the same PC, the same Radeon graphics card and the same busy street. That is one tester and one scene, not an independent benchmark, and frame rates in this race always vary by scene."), ("Why is it faster on Linux?", "The Xbox uses unified memory, so its CPU and graphics card share one memory pool. A PC splits memory between system RAM and graphics card memory, so the compatibility layer copies data back and forth. VIctory-xmem uses a patched open-source Linux graphics driver to let the card read the game's memory where it sits, skipping the copy. Windows uses closed drivers and a different driver model, so the same change cannot simply be copied over."), ("Does VIctory-xmem work on Nvidia graphics cards?", "Not yet in the main project, which targets AMD cards. A separate fork, VIctory-xmem-nvidia by CrumblePaste, is working on an Nvidia version, but no frame rate has been published for it."), ("Can I download VIctory-xmem and play GTA 6?", "The project ships no game files and needs a leaked Xbox dump of the game to run at all. There is no legitimate public download of GTA 6 for PC, and anything offered as one is either an unofficial experiment built on leaked files or a scam. Our <a href=\"../gta-6-pc-download-scams/\">fake download guide</a> explains how the fakes work."), ("Does this mean the official GTA 6 PC version will run better on Linux?", "No. Rockstar has announced no PC version at all, and no Linux version. The official PC version, when it comes, will be a native Windows game built for PC memory, not a console build running through a compatibility layer. This result says something about the unofficial port race, not about Rockstar's plans.")],
body="""
<h2>What VIctory-xmem is</h2>
<p>VIctory-xmem is a fork of VIctory, the open-source compatibility layer that runs the leaked Xbox Series build of GTA 6 on a PC. It was built by developer lobomfz and has been public since Saturday, November 28, 2026. Its GitHub page shows 422 stars and was last pushed on November 30. The upstream project, VIctory by Marvisak, has more than 14,000 stars and is the foundation almost every build in the port race is built on.</p>
<p>The fork does one specific thing differently: it changes how memory moves between the game and the graphics card. A separate Nvidia variant, VIctory-xmem-nvidia by CrumblePaste, is also in progress. Like every project in this race, VIctory-xmem ships no game files. It only works if the user supplies a leaked Xbox dump, which Take-Two calls stolen.</p>

<h2>Why the Xbox memory layout matters</h2>
<p>The Xbox Series consoles use unified memory. The CPU and the graphics card share one pool, so the game hands the graphics card a location in memory and the card reads it directly. A PC splits memory in two: system RAM on one side and graphics card memory on the other. The Xbox game expects shared memory, so on a PC the compatibility layer copies data from one side to the other, and that copying costs time on every frame.</p>
<p>VIctory-xmem removes the copy. With a patched graphics driver on Linux, the graphics card reads the game's memory where it sits, instead of waiting for a copy to arrive. The video that reported the result describes it as letting the PC share its memory the way the Xbox does. The idea is simple. The hard part is getting a driver to allow it, which is where Linux comes in.</p>

<h2>The numbers, and their fine print</h2>
<p>The figures come from a video published on December 1, 2026, with numbers current as of about 03:30 UTC that day. The test used the same PC, the same Radeon graphics card and the same busy street for both builds.</p>
<table>
<tr><th>Build</th><th>Frame rate, same street</th></tr>
<tr><td>Windows build</td><td>16.5 FPS</td></tr>
<tr><td>Linux VIctory-xmem build</td><td>33 FPS</td></tr>
</table>
<p>Read the fine print before repeating the headline. This is one tester, one machine and one scene. Nobody outside the project has reproduced the numbers. Frame rates in this race are always scene-specific: a busy street is not a dense city centre, and other Linux builds show the same pattern. RAZDA4A-XEN Wave 11, the Linux option we covered in our <a href=\"../gta-6-on-linux-proton/\">Linux report</a>, drops to 5 to 10 FPS in dense areas even when it hits 30 FPS or more elsewhere.</p>
<p>Thirty-three FPS is also still below the smooth 60 FPS console players expect, and it says nothing about stability, crashes or finishing missions. It is a proof that the memory trick works, not a finished game.</p>

<h2>Why it takes Linux</h2>
<p>The patch lives in the graphics driver, and that is why Linux gets it first. On Linux, the AMD graphics driver stack is open source, so a developer can patch it and ship the change. On Windows, the driver model and the closed drivers do not allow the same change, and Nvidia's drivers are closed on both systems, which is why the Nvidia version is a separate effort. The video cites Microsoft's own Direct3D 12 and Windows driver documentation as background for why the Windows side is harder.</p>
<p>That does not mean Windows is stuck. Developers on Windows are chasing the same bottleneck from the other direction, by cutting the work the compatibility layer does per frame. But the Linux route has a structural advantage here: when the fix needs a driver change, open drivers can be changed.</p>

<h2>What happened on Windows meanwhile</h2>
<p>The Windows side of the race did not stand still, but it moved differently. PortWatch, the tracker that monitors the port projects, retired its 91 percent score for Belobug after GitHub removed that project on November 27. The video also notes that a Windows memory shortcut lasted about two hours before it stopped working. The race is now splitting: Windows builds chase compatibility, while Linux builds chase speed through driver tricks.</p>
<p>Our <a href=\"../gta-6-pc-port-december-1-update/\">December 1 port update</a> has the full board, including ReVIctory, the build Discord users call the most playable yet, and the low-end forks now running the game on a GTX 1060.</p>

<h2>What this does not mean</h2>
<p>First, it does not mean GTA 6 is playable on Linux. Thirty-three FPS in one street scene, from one tester, is a long way from a game you can finish. No unofficial build has been shown completing the story, and every build still has frame rate drops, glitches and stability problems.</p>
<p>Second, it does not mean the official PC version will run better on Linux. Rockstar has announced no PC version and no Linux version. When the official PC version arrives it will be a native Windows game, built for PC memory from the start, not a console build running through a compatibility layer. This result is about the unofficial race, not about Rockstar's plans.</p>
<p>Third, it does not change the download warning. There is no legitimate GTA 6 PC download anywhere, on Linux or on Windows. The builds in this race run on leaked files that Take-Two calls stolen, and they are taken down fast: Take-Two's November 24 takedown removed 3,007 Project Leonida repositories from GitHub. Anything offered as a ready-made GTA 6 PC download, installer or crack is either an unofficial experiment or a scam, and fake downloads are a known malware and account-theft risk. Our <a href=\"../gta-6-pc-download-scams/\">fake download guide</a> explains how the fakes work. The safe move is still the same: wait for Rockstar to announce a PC version on its own channels.</p>
""",
sources=[
("YouTube: GTA 6 Is Running 2x Faster on Linux (December 1, 2026)", "https://www.youtube.com/watch?v=l1ODu7Js19k"),
("GitHub: lobomfz/VIctory-xmem", "https://github.com/lobomfz/VIctory-xmem"),
("GitHub: Marvisak/VIctory", "https://github.com/Marvisak/VIctory"),
("Flix Pracandy: How GTA 6 Runs on PC (and Why It's Only 10 FPS)", "https://flix.pracandy.com/articles/how-gta-6-runs-on-pc-victory-compatibility-layer-explained"),
("Senn-Tech: GTA 6 unofficial PC ports, tech and the law", "https://senn-tech.com/en/blog/gta-6-unofficial-pc-ports-technology-and-dmca"),
],
related=["gta-6-on-linux-proton", "gta-6-pc-port-victory-20-fps", "gta-6-pc-port-tracker-portwatch"],
cover={"eyebrow": "Linux · Dec 1", "title": "GTA 6: 2x Faster on Linux", "sub": "Same PC, same street: 16.5 FPS on Windows, 33 FPS on Linux with VIctory-xmem.", "rows": [("Windows build", "16.5 FPS", False), ("Linux xmem build", "33 FPS", True), ("The trick", "Shared memory", False)]},
),
]
