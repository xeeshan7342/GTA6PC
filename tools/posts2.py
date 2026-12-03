"""Second batch of GTA6 PC blog posts. Imported by build_blog.py.

Each post may carry a "cover" dict, used by render_covers.py to draw its
original cover graphic: eyebrow, title, sub, and rows of (label, value, hot).
"""

POSTS2 = [
dict(
slug="gta-6-pc-system-requirements",
updated="2026-12-02",
short="System requirements",
title="GTA 6 PC System Requirements: What We Know and What to Expect",
h1="GTA 6 PC system requirements: what we know",
desc="Rockstar still has not published GTA 6 PC system requirements, and every specs table online is invented. Here is the December 2 check, what Digital Foundry's console measurements tell PC players, and our clearly labelled estimates.",
kicker="Hardware",
lede="Everyone wants to know if their PC can run GTA 6. As of December 2, 2026, Rockstar has published no PC version, no PC date and no PC system requirements, and every specs table you see online is invented. The console version, now measured in detail, is the only solid evidence there is. Here is what it tells us, and what it does not.",
tldr="There are <strong>no official GTA 6 PC system requirements</strong>, because Rockstar has announced no PC version. Every minimum and recommended table online is invented. The console version runs at about <strong>1440p and 30 frames a second</strong> on an 8-core Zen 2 processor, and Digital Foundry doubts even a strong PC will hold a perfectly consistent 60. Our estimates, clearly labelled as estimates, are a <strong>modern 8-core CPU, a current graphics card with 12 GB of VRAM or more, 16 to 32 GB of RAM</strong> and <strong>230 GB or more on an SSD</strong>. Do not buy hardware for GTA 6 yet.",
related=["gta-6-file-size", "gta-6-pc-vs-console", "best-pc-build-for-gta-6"],
cover=dict(eyebrow="PC hardware · estimate", title="GTA 6 PC system requirements", sub="Not announced yet. Here's what the consoles tell us.",
           rows=[("CPU", "Modern 8-core", False), ("GPU", "Current-gen card", False), ("RAM", "16 GB+", False), ("Storage", "200+ GB SSD", True), ("Official specs", "Not announced", True)]),
body="""
<h2>December 2 check: still no official specs</h2>
<p>Rockstar has published no GTA 6 PC system requirements, because it has announced no PC version at all. That is still true on December 2, 2026, two weeks after the console launch. Rockstar's official pages list Grand Theft Auto VI for PlayStation 5 and Xbox Series X|S only, and Rockstar Support's platform page, last updated November 18, names no PC store or launcher. Take-Two's own results table lists GTA 6 for PS5 and Xbox Series X|S while naming PC for other games in the same table, so the omission is deliberate, not an oversight. Steam has no Grand Theft Auto VI listing, and Rockstar has named no PC store, so a GTA 6 Steam key sold anywhere today cannot be genuine. Our <a href="../gta-6-pc-steam/">Steam report</a> covers a suspicious app page that appeared and was not Rockstar's game.</p>
<p>The only reported PC window is still the GamesBeat report from October 13, 2026, which said a PC version was targeting the first quarter of 2027, citing four unnamed sources. Rockstar has not confirmed it. It is a rumour, not a date, and it is not a source for a specs table either. Requirements get published when a PC version is announced, usually on the game's store page. Until that happens, there is nothing official to quote.</p>

<h2>Every specs table online is fake</h2>
<p>Search for GTA 6 PC requirements and you will find plenty of tables with precise minimum and recommended figures. None of them comes from Rockstar, because Rockstar has published no PC version, no PC date and no PC specs. As of December 2, every minimum and recommended table for GTA 6 on PC is invented. A specs table with no developer source behind it is a guess presented as a fact.</p>
<p>A fake table is easy to spot once you know the test. First, it claims to be official, or it implies it, without linking to Rockstar or a store page. Second, it gives exact numbers for a product that does not exist yet. Third, it usually copies the shape of another game's requirements, or of a console spec sheet, and fills in the blanks. Some of these tables have been circulating since before the console launch, which is itself proof they are invented: nobody outside Rockstar had the game to measure. The honest pages say so plainly, and this is one of them. The only place official requirements will appear is Rockstar's own site and the store pages once the PC version is announced.</p>

<h2>What Digital Foundry measured on consoles</h2>
<p>The console version is now measured, not just shown in trailers, and the measurements are the best evidence PC players have. Digital Foundry spent more than 100 hours across all four console versions. Both the base PS5 and the PS5 Pro render internally at about 1440p, upscaled to a 4K output, and both hold a 30 frames a second target. The Pro holds it with perfect frame pacing and adds PSSR upscaling plus ray-traced shadows, while the base PS5 can dip into the mid-20s during long, explosion-heavy sequences. The Xbox Series X matches the base PS5, and the Series S renders at about 720p internally and often sits in the mid to high 20s. No version has a 40 or 60 frames a second mode.</p>
<p>The important finding is what limits the frame rate. It is the processor, not the graphics chip. Rockstar's technology production director, Marc Chambers, told Kotaku on November 18 that the PS5 Pro's processor is not powerful enough to run the game's complex simulation at higher frame rates, even though its graphics chip is far stronger. Digital Foundry's follow-up analysis agrees: crowds that switch to advanced behaviour when a crime is committed, destruction, and fast world streaming all load the CPU, and the dips happen on every console because they all use very similar Zen 2 processors. Digital Foundry doubts even a strong PC will hold a perfectly consistent 60 frames a second in the worst scenes, and estimates that even twice the console's performance would not be enough there. That is an analyst assessment, not a Rockstar specification, but it is the most useful warning PC players have: a faster graphics card will not buy your way around this game's CPU demands.</p>

<h2>What the console hardware tells us</h2>
<p>GTA 6 is a current-gen-only game. It skipped PS4 and Xbox One completely, so it is built around the PS5 and Xbox Series X|S. Those consoles use:</p>
<ul>
<li>An 8-core AMD Zen 2 processor</li>
<li>An AMD RDNA 2 graphics chip, roughly 10 teraflops on PS5 and 12 on Series X</li>
<li>16 GB of shared memory</li>
<li>A fast NVMe SSD, which the game relies on to stream its world</li>
</ul>
<p>PC versions usually need a bit more than the console to match it, because Windows and PC drivers add overhead, and because PC players want higher frame rates and resolutions. This time the CPU matters more than usual. The game uses up a 2019-era 8-core processor entirely to deliver 30 frames a second on console, and sometimes not even that. If you are planning a PC for GTA 6, the processor deserves at least as much of your budget as the graphics card, which is the opposite of the usual advice for most games.</p>

<h2>Our estimated specs</h2>
<p>These are our estimates based on the console hardware, Digital Foundry's measurements and Rockstar's past PC releases. They are not official, and they will be wrong in detail. They are a planning guide, not a promise.</p>
<div class="table-wrap"><table>
<tr><th></th><th>Minimum (estimate)</th><th>Recommended (estimate)</th></tr>
<tr><td>CPU</td><td>6-core, Ryzen 5 / Core i5 from recent years</td><td>8-core, Ryzen 7 / Core i7 from recent years, ideally a recent X3D chip for 60 fps hopes</td></tr>
<tr><td>GPU</td><td>Graphics card with 8 GB VRAM, roughly RTX 3060 / RX 6600 class</td><td>12 GB+ VRAM, roughly RTX 4070 / RX 7800 XT class</td></tr>
<tr><td>RAM</td><td>16 GB</td><td>32 GB</td></tr>
<tr><td>Storage</td><td>SSD, 230+ GB free</td><td>NVMe SSD, 250+ GB free</td></tr>
<tr><td>OS</td><td>Windows 10/11 64-bit</td><td>Windows 11 64-bit</td></tr>
</table></div>
<p>The minimum column is a guess at what might run the game at console-like settings. The recommended column is a guess at what might run it well at 1440p. Nothing here is confirmed, and the 60 fps question is the least certain part of all: Digital Foundry's analysis suggests even strong hardware may struggle to hold 60 in the worst CPU-bound scenes.</p>

<h2>Storage is the safest prediction</h2>
<p>On consoles, GTA 6 is reported to be around a 210 GB download, and Rockstar's pre-load notice said players need up to 212 GB of free space. PC versions are often a little larger once high-resolution textures are included, so plan for well over 200 GB, and 230 to 250 GB to be safe. A hard drive will very likely be too slow, since the game was designed for console SSDs. More in our <a href="../gta-6-file-size/">GTA 6 file size guide</a>.</p>
<p>Memory is the other safe prediction. The consoles have 16 GB of shared memory, and the unofficial PC port race already shows how hungry this game is: one project, Whiplash, reports needing 29 GB of system RAM and 14.5 GB of video memory to run the leaked console build through a compatibility layer. That is an unofficial experiment, not the official game, but it points the same way as the console hardware. 16 GB of RAM is our minimum estimate, and 32 GB is the safer target. Our <a href="../gta-6-pc-port-memory-wall/">memory wall explainer</a> covers why the ports eat so much RAM.</p>

<h2>Should you upgrade now?</h2>
<p>Not yet. Prices change, and the real requirements could be higher or lower than anyone expects. Buying a graphics card today for a game with no announced PC version, no date and no specs is guessing with your money. The one thing the evidence does say is where to put the money when you do upgrade: a strong modern CPU matters more for this game than for most, because the console version is CPU-limited at 30 frames a second. If you are building a PC anyway, an 8-core CPU, 32 GB of RAM, a 1 TB or 2 TB NVMe SSD and a current graphics card is a safe target for GTA 6 and other big games.</p>
<p>Do not buy hardware from a seller who quotes GTA 6 specs as a reason to buy. No seller has official specs either. And do not buy a GTA 6 PC key, download or pre-order from any site: there is no PC version to buy, and our <a href="../gta-6-pc-download-scams/">fake download guide</a> explains how those scams work.</p>

<h2>How to check your PC once Rockstar posts requirements</h2>
<p>When Rockstar announces the PC version, the requirements will appear on Rockstar's own site and on the Steam or Epic Games Store page. Compare your CPU, graphics card, RAM and free SSD space against the official minimum and recommended lists, and ignore every table that appeared before that announcement. We will update this page the day Rockstar publishes real specs.</p>
""",
faq=[("What are the GTA 6 PC system requirements?", "None exist. Rockstar has announced no PC version, so it has published no minimum or recommended CPU, graphics card, RAM or storage figures. Every requirements table online is invented. The only solid evidence is the console hardware and Digital Foundry's measurements of the console version."),
("Will my RTX 3060 run GTA 6 on PC?", "Nobody can say yet, because there is no PC version to test. The console graphics chip is roughly RX 6700 class, so an RTX 3060 is a reasonable guess for a minimum-level card, but that is our estimate, not a fact. The bigger question is the CPU: the console version is CPU-limited at 30 frames a second, so a strong processor matters more than usual."),
("How much RAM will GTA 6 need on PC?", "Unknown, because no official specs exist. The consoles have 16 GB of shared memory, so 16 GB is our minimum estimate and 32 GB is the safer target. The unofficial port race already shows the game's appetite: one project reports needing 29 GB of system RAM, though that is an unofficial experiment, not the official game."),
("How big will GTA 6 be on PC?", "Unknown, because Rockstar has published no PC size. The console version is reported at about a 210 GB download, with pre-load needing up to 212 GB of free space. Plan for 230 to 250 GB free on an SSD. A hard drive will very likely be too slow."),
("Will GTA 6 run at 60fps on PC?", "Unknown, and the evidence is cautious. No console version has a 60fps mode, and Rockstar has ruled one out on current consoles because the CPU is the limit. Digital Foundry doubts even a strong PC will hold a perfectly consistent 60 frames a second in the worst scenes, and assesses that a high-end CPU such as a recent Ryzen X3D would be needed to have a chance. That is an analyst assessment, not a specification.")],
sources=[
("GamesBeat: Grand Theft Auto VI's PC release is slated for Q1 2027", "https://gamesbeat.com/grand-theft-auto-vis-pc-release-is-slated-for-q1-2027/"),
("TechGuideHQ: GTA 6 PC, official status, Steam and system requirements", "https://techguidehq.com/gta-6-pc/"),
("InfoZone: GTA 6 PC release date and requirements, the honest answer", "https://infozoneofficial.com/gta-6-pc-release-date/"),
("BottleneckCalculator: GTA 6 PC system requirements, why every specs table online is fake", "https://bottleneckcalcullator.com/blog/gta-6-pc-system-requirements/"),
("Engadget: Rockstar just settled a major question about GTA 6's controversial FPS decision", "https://www.engadget.com/2321134/rockstar-just-settled-a-major-question-about-gta-6s-controversial-fps-decision/"),
("TweakTown: GTA 6 hitting a consistent 60 FPS even with PC hardware is doubtful", "https://www.tweaktown.com/news/114810/gta-6-hitting-a-consistent-60-fps-even-with-pc-hardware-is-doubtful/index.html"),
("GamesRadar: GTA 6 GB size", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-gb-size/"),
("TweakTown: GTA 6 download size revealed, and it's over 200 GB", "https://www.tweaktown.com/news/114341/grand-theft-auto-6-download-size-revealed-and-yes-its-over-200-gb/index.html"),
],
),
dict(
slug="gta-6-pc-price",
updated="2026-12-03",
short="PC price",
title="GTA 6 PC Price: How Much Will It Cost? (Editions Explained)",
h1="How much will GTA 6 cost on PC?",
desc="GTA 6 costs $79.99 on PS5 and Xbox, with a $99.99 Ultimate Edition, and Take-Two's chief calls $80 an incredible bargain. Here is what that means for the PC price, the UK and euro prices, and why you shouldn't buy PC keys yet.",
kicker="Price",
lede="GTA 6 launched at a higher price than most games. PC pricing hasn't been announced, but Rockstar's history makes a good guess possible.",
tldr="On consoles, GTA 6 costs <strong>$79.99 (Standard)</strong> and <strong>$99.99 (Ultimate, digital only)</strong>. In the UK that is <strong>£69.99 and £89.99</strong>, and in the eurozone <strong>€79.99 and €99.99</strong>. Take-Two chief Strauss Zelnick calls $80 an <strong>incredible bargain</strong>. PC pricing <strong>hasn't been announced</strong>, but Rockstar has usually priced PC versions the same as consoles. <strong>Don't buy GTA 6 PC keys</strong> anywhere right now, because they don't exist.",
faq=[("Why does GTA 6 cost $80?", "Take-Two chief executive Strauss Zelnick defended the $80 price on the company's August 7, 2026 earnings call, saying game prices have not kept pace with inflation and that GTA 6 will be an incredible bargain because Rockstar is known for overdelivering. He also said the company could have charged more given the hype, and that NBA 2K27 stays at $70, so the $80 price is specific to GTA 6, not a new standard for every Take-Two game."),
("How much does GTA 6 cost in the UK and Europe?", "On the PlayStation Store and Xbox Store, GTA 6 costs £69.99 for Standard and £89.99 for Ultimate in the UK, and €79.99 and €99.99 across the eurozone, including Germany, France, Spain, Italy, the Netherlands and Ireland. UK and EU prices include VAT; in the US, sales tax is added on top of the $79.99 list price in most states."),
("How much will GTA 6 cost on PC?", "Rockstar has not announced a PC price. Its recent history points to the same price as consoles: GTA V launched on PC in 2015 at $59.99, the same as consoles, and Red Dead Redemption 2 did the same in 2019. If that pattern holds, expect around $79.99 for Standard and $99.99 for Ultimate on PC, with regional prices varying. That is an expectation, not an announcement."),
("Can I buy GTA 6 for PC yet?", "No. There is no PC version, no PC store page and no PC pre-order. Any site selling GTA 6 PC keys or PC pre-order codes is a scam.")],
related=["gta-6-pc-release-date", "gta-6-pc-launch", "gta-6-pc-download-scams"],
cover=dict(eyebrow="Price · editions", title="GTA 6 price on PC", sub="Console prices are set. PC is not announced.",
           rows=[("Standard (console)", "$79.99", False), ("Ultimate (console)", "$99.99", False), ("Physical copy", "Code in a box", False), ("PC price", "Not announced", True)]),
body="""
<h2>GTA 6 console prices</h2>
<p>Rockstar confirmed GTA 6's pricing in June 2026, ahead of pre-orders. In the US, on PS5 and Xbox Series X|S:</p>
<div class="table-wrap"><table>
<tr><th>Edition</th><th>Price</th><th>Notes</th></tr>
<tr><td>Standard</td><td>$79.99</td><td>Digital, or physical as a download code in a box (no disc)</td></tr>
<tr><td>Ultimate</td><td>$99.99</td><td>Digital only, includes extra content</td></tr>
<tr><td>Ultimate upgrade</td><td>$20.00</td><td>For Standard owners</td></tr>
</table></div>
<p>Pre-orders came with a Vintage Vice City pack, and digital pre-orders also included a month of GTA+.</p>

<h2>What Take-Two's chief says about the $80 price</h2>
<p>GTA 6 is the first Rockstar game to launch at $80, and Take-Two's chief executive Strauss Zelnick spent part of the company's August 7, 2026 earnings call defending that number. Asked why GTA 6 costs $80 while NBA 2K27 stays at $70, he said the goal is to deliver far more value than the price charged, and that the real cost of a big game is much lower today than it was 20 years ago because pricing has not kept pace with inflation.</p>
<p>His exact words were blunt: "To say that we expect that Grand Theft Auto 6 will be an incredible bargain as experiences go is a gross understatement, because Rockstar Games is known for overdelivering." He added that given the hype around the game, the company could have made any number of other pricing choices, and that offering phenomenal value at $80 makes sense for some players while the Ultimate Edition at $100 offers incremental value for others. He also called pre-orders exceptional, then added the caveat that the company had not sold a single unit yet, because pre-orders can be cancelled.</p>
<p>None of that changes the PC price, because there is no PC version to price yet. But it does tell PC players two things. First, Take-Two sees $80 as a fair price for this game, not a launch discount, so there is no reason to expect the PC version to arrive cheaper. Second, the $80 figure is specific to GTA 6: NBA 2K27 staying at $70 shows Take-Two is not moving every game to $80.</p>

<h2>GTA 6 price by region</h2>
<p>The US dollar prices are the only ones Take-Two published itself. The other prices below come from the official PlayStation Store and Xbox Store listings, checked in late October 2026. The same two editions are sold everywhere, and the price is identical on PS5 and Xbox in each region.</p>
<div class="table-wrap"><table>
<tr><th>Region</th><th>Standard</th><th>Ultimate</th></tr>
<tr><td>United States</td><td>$79.99</td><td>$99.99</td></tr>
<tr><td>United Kingdom</td><td>£69.99</td><td>£89.99</td></tr>
<tr><td>Eurozone (Germany, France, Spain, Italy, Netherlands, Ireland)</td><td>€79.99</td><td>€99.99</td></tr>
<tr><td>Canada</td><td>C$109.99</td><td>C$139.99</td></tr>
<tr><td>Australia</td><td>A$129.95</td><td>A$159.95</td></tr>
</table></div>
<p>UK and EU prices include VAT, so £69.99 is what you pay at checkout. In the US, sales tax is added on top of the $79.99 list price in most states. The Ultimate upgrade costs the same as the gap between the editions in each region, $20, £20 or €20, so buying Standard now and upgrading later costs nothing extra.</p>

<h2>What will GTA 6 cost on PC?</h2>
<p>Rockstar hasn't announced PC pricing. Its recent history points to the same price as consoles:</p>
<ul>
<li><strong>GTA V</strong> launched on PC in 2015 at $59.99, the same as the console versions.</li>
<li><strong>Red Dead Redemption 2</strong> launched on PC in 2019 at $59.99, again matching consoles.</li>
</ul>
<p>If Rockstar follows that pattern, expect <strong>around $79.99 for Standard and $99.99 for Ultimate</strong> on PC, with regional prices varying. That's our expectation, not an announcement.</p>

<h2>Will PC get extra content?</h2>
<p>Rockstar's PC versions have often added features, like the Rockstar Editor in GTA V and extra graphics options in RDR2, without raising the price. Nothing is confirmed for GTA 6.</p>

<h2>Don't buy GTA 6 PC keys yet</h2>
<div class="warn"><strong>There is no GTA 6 PC key for sale anywhere.</strong> Rockstar hasn't opened PC pre-orders. Sites selling "GTA 6 PC keys" or "PC pre-order codes" are scams, and some are built to steal payment details.</div>
<p>When PC pre-orders open, they'll be on Rockstar's store, Steam and the Epic Games Store. See our guide to <a href="../gta-6-pc-download-scams/">spotting fake GTA 6 PC downloads and stores</a>.</p>

<h2>Should you buy on console now or wait?</h2>
<p>If you own a PS5 or Xbox Series X|S and can't wait, the console version is available now. If you only game on PC, waiting is the only official option. We compare both in <a href="../gta-6-pc-vs-console/">GTA 6: wait for PC or play on console?</a></p>
""",
sources=[
("Windows Central: GTA VI price confirmed at $79.99 with a $99.99 Ultimate Edition", "https://www.windowscentral.com/gaming/grand-theft-auto-vi-price-confirmed-at-usd79-99-with-a-feature-locking-ultimate-edition-at-usd99-99-and-the-physical-edition-is-just-a-code-in-a-box"),
("TechRadar: We finally know the official GTA 6 price", "https://www.techradar.com/gaming/we-finally-know-the-official-gta-6-price-its-expensive-but-not-too-bad"),
("Engadget: Rockstar reveals pricing for Grand Theft Auto 6", "https://engadget.com/2200483/rockstar-reveals-gta-6-pricing-launch/"),
("Kotaku: Take-Two Boss Explains Why GTA 6 Is $80 And NBA 2K27 Is $70", "https://kotaku.com/gta-6-grand-theft-auto-price-80-70-nba-2k27-take-two-2k-strauss-zelnick-2000722431"),
("GamesBeat: Take-Two CEO Strauss Zelnick isn't doing a victory lap before GTA VI sales start", "https://gamesbeat.com/take-two-ceo-strauss-zelnick-isnt-doing-a-victory-lap-before-gta-vi-sales-start-exclusive-interview/"),
("Gaming Route: GTA 6 Price by Region: US, UK, India, Euro, Canada and More", "https://gamingroute.com/gta-6-price-by-region/"),
],
),
dict(
slug="gta-6-online-pc",
updated="2026-12-02",
short="GTA 6 Online",
title="GTA 6 Online on PC: Release Date and What We Know",
h1="GTA 6 Online on PC: release date and what we know",
desc="GTA 6 launched on November 19, 2026 without an online mode, and Rockstar has still announced none. Patch 1.003, released November 30 with 117 fixes, adds no online mode either. Reports point to a 2027 release for GTA 6 Online. Here is the December 2 status, the launch numbers, and what it means for PC players.",
kicker="Online",
lede="GTA 6 launched as a single-player game. The online mode that made GTA V a decade-long hit hasn't arrived yet, on any platform. Two weeks after launch, Rockstar's second patch has arrived with 117 fixes and still no online mode, and Rockstar has announced no date.",
tldr="<strong>GTA 6 Online has no release date.</strong> Bloomberg reported in October 2026 that it is expected in <strong>2027</strong>, but Rockstar has not announced it. Patch <strong>1.003</strong>, released November 30 with 117 fixes, adds no online mode. The game launched on November 19, 2026 as a single-player experience, with more than <strong>39 million players</strong> in the first four days on PS5 alone and an estimated <strong>53 million copies</strong> sold in week one. PC players will need the PC version first, which is reported for early 2027.",
related=["gta-6-pc-release-date", "gta-6-pc-mods-fivem", "gta-6-pc-launch"],
cover=dict(eyebrow="Online mode · status", title="GTA 6 Online on PC", sub="Launched single-player only. Online is reported for 2027.",
           rows=[("GTA 6 story mode", "Out on console", False), ("GTA 6 Online", "Not announced", True), ("Reported window", "2027", True), ("GTA Online (V)", "Still supported", False)]),
body="""
<h2>GTA 6 launched without online</h2>
<p>When GTA 6 arrived on PS5 and Xbox Series X|S on November 19, 2026, it was a single-player game. Rockstar hasn't officially announced an online mode, let alone a date for one.</p>

<h2>What the reports say</h2>
<ul>
<li><strong>Bloomberg:</strong> in an October 14, 2026 report, Jason Schreier wrote that GTA 6's online component is expected in 2027. Coverage noted that Bloomberg said "expected," not "confirmed."</li>
<li><strong>Twitch's CEO</strong> told Bloomberg in September 2026 that the multiplayer mode would arrive "next year," without giving a date.</li>
<li>A later Bloomberg video suggested online would come about a year after launch. Schreier clarified that this wasn't a confirmed date.</li>
</ul>
<p>Put together, 2027 looks likely, but nothing is official.</p>

<h2>What it means for PC players</h2>
<p>PC players need the PC version of the game first. A GamesBeat report says that's targeting the first quarter of 2027. If both reports are right, PC players may not miss much online time at all, because the online mode could land after the PC version.</p>
<p>When GTA V came to PC in 2015, players could carry their GTA Online characters and progress over from PS3 and Xbox 360. Rockstar hasn't said whether anything like that will happen for GTA 6.</p>

<h2>What happens to GTA Online?</h2>
<p>Take-Two has said it will keep supporting GTA Online after GTA 6 launches, without giving a timeline. For now, GTA Online on PC is still the place to play Rockstar's online world.</p>

<h2>What about roleplay servers?</h2>
<p>Many PC players spend their GTA time on roleplay servers rather than GTA Online. Rockstar bought the team behind FiveM in 2023, which hints at plans for GTA 6 roleplay. We cover that in <a href="../gta-6-pc-mods-fivem/">GTA 6 mods and FiveM on PC</a>.</p>

<h2>What changed since launch</h2>
<p>The launch itself was enormous, and it stayed single-player. PlayStation Blog's November 23 launch post says more than 39 million unique players played GTA 6 on PlayStation 5, logging 683 million hours in the launch window from November 19 to November 22, a PlayStation record for concurrent players. All of that play was in the story mode. No online mode appeared at launch, and Rockstar has announced none since.</p>
<p>GTA Online, meanwhile, is still running its weekly events and bonuses. The first bonus week after GTA 6's release has already gone live, and the latest major update, The Kortz Center Heist, came out on July 14, 2026. If you want to play a GTA online mode on PC today, the current GTA Online is still the only option, and it is playable on PC.</p>

<h2>December 2 status: patch 1.003 has no Online</h2>
<p>Rockstar's second patch, update 1.003.000, went live on November 30, 2026 on PS5 and Xbox Series X|S, and it changes nothing about the online picture. The patch lists 117 fixes, including story missions that could block progress, crashes, black screens, weather that could get stuck, and the wrong frame rate on Xbox after resuming the game. It is about 1.18 GB on PS5 and 2.34 GB on Xbox. It adds no online mode, no online menu, and no announcement of one. Reporting on December 2 confirms the same: the patch fixes the bugs, and the Online date remains unconfirmed.</p>
<p>That is consistent with everything Rockstar has said, which is nothing, and with the two reports that frame the wait. Bloomberg reported in October 2026 that the online component is expected in 2027, and a separate March 2027 claim, which ties a PC launch to an Online launch on the same day, comes from a hardware site reading Take-Two's financial forecast, not from Rockstar. Our <a href="../gta-6-pc-march-2027-online-claim/">March 2027 claim check</a> separates that claim from a fake AI-made press release making the same promise. Until Rockstar speaks, the honest status is unchanged: no date, on any platform.</p>

<h2>Two weeks in: the numbers behind the wait</h2>
<p>The wait is happening against the biggest launch in games history, and the numbers explain why the online mode matters so much to Take-Two. Alinea Analytics estimates GTA 6 sold 53 million copies in its first week, worth about $4.7 billion, with PS5 taking 75.7 percent of sales and Xbox about 13 million copies. Those are analyst estimates, not official Take-Two figures, and Take-Two has not confirmed them, but they sit on top of Rockstar's own confirmed day-one figure of 32.5 million units sold before release and $3.79 billion in first-day retail sales. Alinea also reports that almost 7 million players have already played for more than 50 hours, and about 250,000 for more than 100 hours.</p>
<p>PlayStation's own numbers show the same scale. More than 39 million unique players played on PS5 in the first four days, logging 683 million hours. A third-party estimate puts PS5 players at 44 million in the second week. Circana reported that GTA 6 took more than 40 percent of all playtime on PS5 in the US and Xbox Series X|S worldwide during launch week, with no other game above 7 percent. All of that play was in the story mode.</p>
<p>Analysts are now pricing the online mode and the PC version into Take-Two's future. Piper Sandler raised its price target on Take-Two to $305 from $290 in the first week of December, and Oppenheimer raised its target to $300 from $280, lifting its unit estimates to 66 million for fiscal 2027 and 52 million for fiscal 2028 on a more optimistic outlook for the PC launch and GTA Online. That is the market's version of the same expectation: the story mode was the launch, and the online mode and the PC version are the next two events. Neither has a date.</p>

<h2>Hints in the game files</h2>
<p>Nothing below comes from Rockstar, and none of it gives a date. But several finds point the same way, and they are worth knowing about as long as they are labelled as hints, not announcements.</p>
<p>On November 9, 2026, the game's PlayStation database entry was found to include the strings joinSession, launchActivity and launchMultiplayerActivity. Those are the kind of labels a game uses for online sessions, so the find suggests online features are in the works. It says nothing about a date, and database strings are not a product announcement. Insiders who looked at the GTA 6 install also report that the story portion installs separately, which some read as a hint at a separate online module. Rockstar has not announced anything like that, and a separate install could have other explanations, such as download size management. The game's ESRB rating has no "Users Interact" notice, the label given to games where players can communicate with each other.</p>

<h2>Crossplay and cross-progression</h2>
<p>Rockstar has said nothing about crossplay between PS5 and Xbox Series X|S, and with no online mode announced there is nothing to cross yet. The same goes for cross-progression: no statement, no announced transfer of saves or characters between platforms. Rockstar has never shipped crossplay in any of its online games. GTA Online has no crossplay between any of its platforms, and neither does Red Dead Online or Max Payne 3. If GTA 6 Online does arrive, expect it to start on consoles only, with no crossplay, and for the PC question to wait until Rockstar announces a PC version.</p>
<p>The GTA+ month that comes with digital pre-orders is not a GTA 6 online pass, and it does not imply an online mode is coming. It is a subscription benefit for the existing GTA Online. Rockstar has also not said whether characters, money or vehicles from GTA Online will carry over to a future GTA 6 online mode, so there is no official word that a transfer is planned.</p>
""",
faq=[("When is GTA 6 Online coming out?", "Rockstar has not announced a date. Bloomberg reported in October 2026 that the online mode is expected in 2027, and the Twitch CEO said in September 2026 that multiplayer would arrive next year, but neither is a confirmed date. A March 2027 claim tying Online to the PC launch comes from a hardware site reading Take-Two's forecast, not from Rockstar."),
("Did patch 1.003 add GTA 6 Online?", "No. Update 1.003.000, released November 30, 2026, lists 117 fixes for story missions, crashes, weather and the Xbox frame rate bug. It adds no online mode and no announcement of one. Reporting on December 2 confirms the Online date is still unconfirmed."),
("Will GTA 6 Online come to PC at the same time as consoles?", "Nobody knows, because neither has a date. PC players need the PC version of the game first, and that is reported for the first quarter of 2027, not announced. If the PC version and the online mode both land in 2027, PC players may not miss much online time, but that is an inference from two unconfirmed reports, not a plan Rockstar has stated."),
("Is the March 2027 GTA 6 Online date real?", "No, it is not an announcement. The March 2027 claim comes from GameGPU reading Take-Two's fiscal 2027 bookings forecast, and a separate document dressed as an official Rockstar press release making the same claim is fake. Our March 2027 claim check separates the two."),
("Can I play a GTA online mode on PC now?", "Yes, the current GTA Online, from GTA V, is still running on PC with weekly events and bonuses, and Take-Two has said it will keep supporting it after GTA 6 launched. It is a different game from the future GTA 6 online mode, and Rockstar has not said whether characters, money or vehicles will carry over.")],
sources=[
("Digital Trends: GTA VI's online mode could arrive in 2027", "https://digitaltrends.com/gaming/gta-vis-online-mode-could-arrive-in-2027-well-after-the-single-player-campaign-begins/"),
("Digital Trends: Yet another report claims GTA 6 online arrives next year", "https://digitaltrends.com/gaming/yet-another-report-claims-gta-6-online-multiplayer-experience-arrives-next-year"),
("Beebom: Rockstar has GTA 6's online mode planned for 2027", "https://beebom.com/rockstar-has-gta-6-online-mode-planned-for-2027/"),
("GamesBeat: Grand Theft Auto VI's PC release is slated for Q1 2027", "https://gamesbeat.com/grand-theft-auto-vis-pc-release-is-slated-for-q1-2027/"),
("Pixel Herald: Is GTA 6 cross-platform? Crossplay explained", "https://pixelherald.com/is-gta-6-cross-platform-ps5-and-xbox-crossplay-explained/"),
("GTA Guide: GTA 6 Online release date, is GTA Online 2 coming?", "http://gta.guide/gta-6/guides/gta-6-online-release-date"),
("Online Gaming News: GTA 6 patch fixes 117 bugs; Online date unconfirmed", "https://onlinegamernews.com/news/gta-6-patch-online-release-date"),
("GameBump: GTA 6 Update 1.003 Patch Notes, every fix", "https://gamebump.com/playstation/gta-6-update-1-003-patch-notes/"),
("RockstarINTEL: GTA VI hits 53 million copies sold in just 1 week", "https://rockstarintel.com/gta-vi-hits-53-million-copies-sold-in-just-1-week-generating-4-7-billion/"),
("TipRanks: Piper, Oppenheimer raise price targets on Take-Two", "https://www.tipranks.com/news/the-fly/game-on-piper-oppenheimer-raise-price-targets-on-take-two-thefly-news"),
("DemandSage: GTA 6 statistics, sales, player count and revenue", "https://www.demandsage.com/gta-vi-statistics/"),
],
),
dict(
slug="gta-6-file-size",
short="File size",
title="GTA 6 File Size: How Many GB on PS5, Xbox and PC?",
h1="How big is GTA 6? File size on PS5, Xbox and PC",
desc="GTA 6 is reported to be about a 210 GB download on PS5. Here's what that means for Xbox Series S owners, and how much space to plan for on PC.",
kicker="File size",
lede="GTA 6 is one of the biggest games ever released. Here's how much space it takes, and how much to clear for the PC version.",
tldr="GTA 6 is reported at <strong>about 210 GB on PS5</strong>, and the leaked Xbox build was reported at about 209 GB. For PC, <strong>plan for 230–250 GB free on an SSD</strong>. Rockstar hasn't published a PC size yet.",
related=["gta-6-pc-system-requirements", "gta-6-pc-launch", "gta-6-pc-vs-console"],
cover=dict(eyebrow="Storage · how many GB", title="GTA 6 file size", sub="Clear space now. It's one of the biggest games ever.",
           rows=[("PS5 (reported)", "~210 GB", False), ("Xbox build (leak)", "~209 GB", False), ("PC (our estimate)", "230–250 GB", True), ("Drive type", "SSD", True)]),
body="""
<h2>GTA 6 size on PS5</h2>
<p>Before launch, the PlayStation Game Size tracker reported GTA 6 as roughly a 210 GB download on PS5. Other reports put the space needed at around 212 GB. Day-one patches can add more on top.</p>

<h2>GTA 6 size on Xbox</h2>
<p>There's no widely reported official Xbox figure. The leaked Xbox build was reported at about 209 GB, which is in line with PS5. Series S owners should note that the 512 GB console only has about 364 GB free for games, so GTA 6 takes up more than half of it.</p>

<h2>How big will GTA 6 be on PC?</h2>
<p>Rockstar hasn't said. PC versions are often a bit larger than console versions because they ship higher-resolution textures and don't use the consoles' hardware decompression in the same way. Red Dead Redemption 2 needed 150 GB on PC, more than its console install.</p>
<p>Our estimate: <strong>plan for 230–250 GB of free space</strong>, and more if you want room for patches.</p>

<h2>Do you need an SSD?</h2>
<p>Very likely, yes. GTA 6 was designed around the fast SSDs in PS5 and Xbox Series X|S, which stream the open world as you move. On a hard drive, expect long loads and pop-in, if it's supported at all. An NVMe SSD is the safest choice.</p>

<h2>How to get ready</h2>
<ul>
<li>Check your free space now, and clear old games you don't play.</li>
<li>If you're buying a new drive, a 1 TB or 2 TB NVMe SSD gives room for GTA 6 and future patches.</li>
<li>Don't download anything claiming to be the "GTA 6 PC files." One fake 113 GB "PC ISO" turned out to be malware. More in our <a href="../gta-6-pc-download-scams/">scam guide</a>.</li>
</ul>
""",
sources=[
("GamesRadar: GTA 6 GB size", "https://www.gamesradar.com/games/grand-theft-auto/gta-6-gb-size/"),
("TweakTown: GTA 6 download size revealed, and it's over 200 GB", "https://www.tweaktown.com/news/114341/grand-theft-auto-6-download-size-revealed-and-yes-its-over-200-gb/index.html"),
("Dexerto: GTA 6 file size revealed", "https://dexerto.com/gta/gta-6-file-size-revealed-and-players-may-want-to-start-clearing-storage-space-3422258"),
("Cybernews: Scammers post fake pre-release build to spread malware", "https://cybernews.com/security/gta-six-game-build-fake-leak/"),
],
),
dict(
slug="gta-6-pc-download-scams",
updated="2026-11-26",
short="Scam warning",
title="Fake GTA 6 PC Downloads: How to Spot the Scams and Stay Safe",
h1="Fake GTA 6 PC downloads: how to spot the scams",
desc="There is no GTA 6 PC download. Fake installers, demos and ISOs are spreading infostealers and ransomware. Here's how to spot them and what to do if you clicked one.",
kicker="Safety",
lede="GTA 6 is the biggest game in years, and scammers know it. Fake PC downloads, demos and \"early access\" pages have been spreading malware for months.",
tldr="<strong>There is no legitimate GTA 6 PC download.</strong> Security firms have found fake installers, demos and ISOs carrying <strong>password stealers, remote access tools and ransomware</strong>. If you ran one, disconnect from the internet, scan your PC and change your passwords from another device.",
related=["gta-6-pc-leak", "gta-6-xbox-build-on-pc", "gta-6-pc-release-date"],
cover=dict(eyebrow="Safety warning", title="Fake GTA 6 PC downloads", sub="There is no real GTA 6 PC download yet.",
           rows=[("\"Free PC download\"", "Fake", True), ("\"PC demo / early access\"", "Fake", True), ("\"113 GB PC ISO\"", "Malware", True), ("Official PC version", "Not out yet", False)]),
body="""
<h2>The short version</h2>
<p>Rockstar hasn't released or announced GTA 6 for PC. That means every "GTA 6 PC download," crack, repack, keygen, installer or "PS5 emulator" is fake. Many of them are worse than fake: they're malware.</p>

<h2>What security researchers have found</h2>
<ul>
<li><strong>Password stealers:</strong> McAfee reported fake GTA 6 downloads that installed information-stealing malware, including one pushed through Google Colab.</li>
<li><strong>Fake demo sites:</strong> Malwarebytes found sites copying Rockstar's style with a "Play Now" button that delivered an infostealer.</li>
<li><strong>Fake ISOs:</strong> Cybernews reported a 113 GB "GTA 6 PC ISO" that users found to be fake and malicious.</li>
<li><strong>Remote access and ransomware:</strong> TechRadar reported fake ISOs carrying remote access trojans, infostealers and ransomware.</li>
<li><strong>Pre-order and beta scams:</strong> phishing pages offering pre-orders, beta access or "early access" to steal payment details and game account logins.</li>
</ul>

<h2>The newest wave: fake "leaked build" and "PC port" downloads</h2>
<p>Since a leaked Xbox build of GTA 6 started circulating around the console launch, the scams have changed shape. Instead of a vague "GTA 6 PC free download," fake sites now claim to offer the leaked build itself, a "working PC port" of it, or an emulator that runs it. They borrow names and screenshots from real news coverage to look credible.</p>
<p>None of these are a safe way to play. A real leaked console build doesn't run on a Windows PC, and the projects trying to change that haven't released anything playable (we track them in our <a href="../gta-6-pc-leak/">PC leak explainer</a> and <a href="../gta-6-pc-emulator/">emulator guide</a>). Anything packaged as a one-click PC download is either fake or malware, and downloading leaked files carries legal risk on top of the security risk, as we explain in <a href="../is-downloading-leaked-gta-6-illegal/">is downloading leaked GTA 6 illegal?</a></p>

<h2>Real vs fake: a quick check</h2>
<div class="table-wrap"><table>
<tr><th>Check</th><th>The real PC version (when it comes)</th><th>A scam</th></tr>
<tr><td>Where you get it</td><td>Rockstar Games Launcher, and likely Steam and Epic</td><td>File hosts, Discord, Telegram, Google Drive, "mirror" sites</td></tr>
<tr><td>Price</td><td>Full price, paid through the store</td><td>Free, "cracked", or a small "unlock fee"</td></tr>
<tr><td>Download size</td><td>Downloaded by the launcher, well over 100 GB</td><td>A small installer of a few MB, or a password-protected archive</td></tr>
<tr><td>What it asks for</td><td>Your store account login, inside the official app</td><td>Turning off antivirus, surveys, phone numbers, "verification" codes</td></tr>
<tr><td>Proof it works</td><td>An announcement on the Rockstar Newswire</td><td>A short video, often edited GTA V footage</td></tr>
</table></div>

<h2>How to spot a GTA 6 scam</h2>
<ol>
<li><strong>It offers GTA 6 on PC today.</strong> That alone means it's fake.</li>
<li><strong>It's free, cracked or "no ownership required."</strong></li>
<li><strong>It asks you to turn off your antivirus</strong> or "allow" a file Windows blocked.</li>
<li><strong>It sends you to a file host, Discord server or Google Drive link</strong> instead of Steam, Epic or Rockstar's store.</li>
<li><strong>It asks you to complete surveys</strong> or enter your phone number to "unlock" the download.</li>
<li><strong>Its only proof is a short video</strong>. One viral "GTA 6 PC port" clip was GTA V footage.</li>
</ol>

<h2>How to check a file before you open it</h2>
<p>If you've already downloaded something and haven't run it, stop there and check it first:</p>
<ol>
<li><strong>Look at the file type.</strong> Turn on file extensions in Windows Explorer (View, then Show, then File name extensions). A "game" that is a small <code>.exe</code>, <code>.scr</code>, <code>.bat</code> or <code>.lnk</code> file is a red flag.</li>
<li><strong>Be wary of password-protected archives.</strong> Scammers lock <code>.zip</code> and <code>.rar</code> files with a password so antivirus software can't scan what's inside.</li>
<li><strong>Scan it on VirusTotal.</strong> Upload the file at virustotal.com before opening it. Even a few detections is enough reason to delete it.</li>
<li><strong>Check the digital signature.</strong> Right-click the file, open Properties and look for a Digital Signatures tab. Official Rockstar software is signed by Rockstar Games. Unsigned files, or files signed by a random company, are not from Rockstar.</li>
<li><strong>Don't click past Windows warnings.</strong> If SmartScreen says "Windows protected your PC," that is the warning doing its job. Don't choose "Run anyway."</li>
</ol>

<h2>Scams that target console players too</h2>
<p>You don't need a PC to be a target. GTA 6 owners on PS5 and Xbox are seeing "free money" and Shark Card generators, fake giveaways, and messages claiming their Rockstar account needs "verification." All of them are after your login or payment details. Rockstar won't ask for your password over Discord, social media or email, and there is no tool that adds free in-game money.</p>

<h2>If you already downloaded or ran something</h2>
<ol>
<li>Disconnect the PC from the internet.</li>
<li>Run a full scan with Windows Security or another trusted antivirus.</li>
<li>From a different, clean device, change the passwords for your email, banking, Steam, Rockstar, Discord and other important accounts. Turn on two-factor authentication.</li>
<li>Watch your bank statements for charges you don't recognize.</li>
<li>If the scan finds something serious, consider resetting Windows.</li>
</ol>

<h2>Where the real PC version will be</h2>
<p>When GTA 6 comes to PC, it'll be sold on Rockstar's own store and launcher, and very likely Steam and the Epic Games Store. Nowhere else. Check our <a href="../gta-6-pc-release-date/">release date page</a> for the latest, and if you want to play on your PC screen today, the only safe route is <a href="../play-gta-6-on-pc-remote-play/">PS Remote Play from a PS5</a>.</p>
""",
faq=[("Is there a real GTA 6 PC download?", "No. Rockstar has not released or announced GTA 6 for PC. Every site offering a GTA 6 PC download, crack, repack or installer is fake, and many spread malware."),
     ("Is the leaked GTA 6 Xbox build safe to download?", "No. A console build does not run on a Windows PC, and files sold or shared as a playable PC version of the leak are commonly used to spread malware. Downloading leaked files can also carry legal risk."),
     ("Will my antivirus catch a fake GTA 6 download?", "Not always. Scammers often hide malware in password-protected archives that antivirus software cannot scan. Scan files on VirusTotal before opening them, and never turn off your antivirus to install a game."),
     ("Where will the real GTA 6 PC version be sold?", "Rockstar sells its PC games through the Rockstar Games Launcher, and its recent PC releases have also been on Steam and the Epic Games Store. No store sells GTA 6 for PC yet."),
     ("What should I do if I ran a fake GTA 6 installer?", "Disconnect from the internet, run a full antivirus scan, then change your important passwords from a different, clean device and turn on two-factor authentication. Watch your bank statements for charges you don't recognize.")],
sources=[
("McAfee: GTA 6 is here, so are the scams", "https://www.mcafee.com/blogs/mcafee-news/gta-6-meccha-chameleon-gaming-scams-fall-gaming-releases/"),
("Malwarebytes: Fake GTA 6 demo sites deliver an infostealer", "https://www.malwarebytes.com/?p=456116"),
("Cybernews: Scammers post fake pre-release build to spread malware", "https://cybernews.com/security/gta-six-game-build-fake-leak/"),
("TechRadar: Fake GTA 6 malware is on the rise", "https://techradar.com/pro/security/fake-gta-6-malware-is-on-the-rise-as-release-date-nears-here-are-some-of-the-worst-scams-to-look-out-for"),
("Tom's Guide: GTA 6 pre-order scams are stealing users' info", "https://www.tomsguide.com/gaming/gta-6-warning-pre-order-scams-are-stealing-users-info-and-spreading-malware-how-to-stay-safe"),
],
),
dict(
slug="gta-6-pc-vs-console",
short="PC vs console",
title="GTA 6: Wait for PC or Play on PS5/Xbox Now?",
h1="GTA 6: wait for PC or play on console now?",
desc="GTA 6 is out on PS5 and Xbox, while PC is reportedly coming in early 2027. Here's how to decide whether to wait, based on what Rockstar's PC versions usually add.",
kicker="Buying guide",
lede="GTA 6 is out on consoles and PC players are stuck waiting. Is it worth buying a console version now, or should you hold out?",
tldr="If you already own a <strong>PS5 or Xbox Series X|S</strong> and want to play now, buy it on console. If you <strong>only play on PC</strong> and can wait, the PC version is reported for <strong>early 2027</strong> and Rockstar's PC versions usually add higher frame rates, more settings and mod support.",
related=["gta-6-pc-release-date", "gta-6-pc-system-requirements", "gta-6-pc-price"],
cover=dict(eyebrow="Buying guide", title="Wait for PC or play on console?", sub="It depends on what you own and how long you can wait.",
           rows=[("PS5 / Xbox", "Out now", False), ("PC", "Reported Q1 2027", True), ("Higher FPS & settings", "PC (usually)", False), ("Mods & roleplay", "PC (usually)", False)]),
body="""
<h2>Play on console now if…</h2>
<ul>
<li>You already own a PS5 or Xbox Series X|S.</li>
<li>You don't want to avoid spoilers for months.</li>
<li>You're happy with console performance and settings.</li>
</ul>
<p>GTA 6 costs $79.99 on console, or $99.99 for the Ultimate Edition. See our <a href="../gta-6-pc-price/">price guide</a>.</p>

<h2>Wait for PC if…</h2>
<ul>
<li>You only game on PC and don't want to buy a console.</li>
<li>You care about high frame rates, ultrawide screens or mouse and keyboard.</li>
<li>You want mods or roleplay servers.</li>
</ul>

<h2>What Rockstar's PC versions usually add</h2>
<div class="table-wrap"><table>
<tr><th></th><th>Console</th><th>PC (based on GTA V and RDR2)</th></tr>
<tr><td>Frame rate</td><td>Set by Rockstar per console mode</td><td>Unlocked, high refresh rate support</td></tr>
<tr><td>Graphics settings</td><td>A few modes</td><td>Dozens of options</td></tr>
<tr><td>Screens</td><td>TV, 16:9</td><td>Ultrawide and multi-monitor</td></tr>
<tr><td>Controls</td><td>Controller</td><td>Controller or mouse and keyboard</td></tr>
<tr><td>Mods and roleplay</td><td>No</td><td>Usually yes</td></tr>
<tr><td>Available</td><td>Now</td><td>Reported Q1 2027, not confirmed</td></tr>
</table></div>
<p>Nothing on the PC side is confirmed for GTA 6 yet. It's the pattern from Rockstar's last two PC releases.</p>

<h2>Can you buy on console and play on PC later?</h2>
<p>Rockstar hasn't said whether GTA 6 purchases or progress will carry over to PC. When GTA V moved to PC, players had to buy it again, though GTA Online progress could be transferred. Plan on buying twice if you do both.</p>

<h2>Our take</h2>
<p>If you own a current console, play it now. The story will be spoiled everywhere long before PC arrives. If you're PC-only, the wait is likely a few months, not years, and you'll probably get the best-looking version of the game.</p>
""",
sources=[
("GamesBeat: Grand Theft Auto VI's PC release is slated for Q1 2027", "https://gamesbeat.com/grand-theft-auto-vis-pc-release-is-slated-for-q1-2027/"),
("Windows Central: GTA VI price confirmed at $79.99", "https://www.windowscentral.com/gaming/grand-theft-auto-vi-price-confirmed-at-usd79-99-with-a-feature-locking-ultimate-edition-at-usd99-99-and-the-physical-edition-is-just-a-code-in-a-box"),
("VGC: GTA 6 PC release date guide", "https://www.videogameschronicle.com/guide/gta-6-pc-version/"),
],
),
dict(
slug="gta-6-pc-mods-fivem",
short="Mods & FiveM",
title="GTA 6 PC Mods and FiveM Roleplay: What to Expect",
h1="Will GTA 6 have mods and roleplay servers on PC?",
desc="Mods and roleplay servers kept GTA V alive on PC for over a decade. Rockstar bought the FiveM team in 2023. Here's what that could mean for GTA 6 on PC.",
kicker="Mods",
lede="On PC, GTA V lived a second life through mods and roleplay servers. GTA 6 on PC could go even further, because Rockstar now owns the biggest roleplay platform.",
tldr="Rockstar hasn't announced mod support for GTA 6. But in <strong>2023 Rockstar bought Cfx.re</strong>, the team behind the <strong>FiveM and RedM</strong> roleplay platforms, which strongly suggests roleplay will be part of GTA 6's future on PC.",
related=["gta-6-online-pc", "gta-6-pc-launch", "rockstar-pc-ports-history"],
cover=dict(eyebrow="Mods · roleplay", title="GTA 6 PC mods & FiveM", sub="Rockstar now owns the team behind FiveM.",
           rows=[("Cfx.re (FiveM)", "Owned by Rockstar", False), ("Roleplay on GTA V", "Huge on PC", False), ("GTA 6 mod support", "Not announced", True), ("Platform", "PC first", False)]),
body="""
<h2>Why PC matters for mods</h2>
<p>Consoles don't allow mods for GTA. On PC, GTA V became a platform for graphics overhauls, new cars, new missions and, most of all, roleplay servers where players act out life in Los Santos. Roleplay streams have been some of the most-watched GTA content on Twitch for years.</p>

<h2>Rockstar bought FiveM's team</h2>
<p>In August 2023, Rockstar announced that Cfx.re, the team behind FiveM for GTA V and RedM for Red Dead Redemption 2, had officially joined Rockstar. Those platforms run the custom multiplayer servers that most GTA roleplay happens on.</p>
<p>Rockstar said the move was about supporting the roleplay community. Nobody buys a team like that for a game it's about to retire, so it's widely seen as a sign that roleplay will matter for GTA 6.</p>

<h2>What we don't know</h2>
<ul>
<li>Whether GTA 6 will support mods at all on PC.</li>
<li>Whether there will be an official roleplay mode, a FiveM-style platform, or both.</li>
<li>How Rockstar will handle mods that clash with GTA 6 Online once it launches.</li>
</ul>

<h2>Be careful with "GTA 6 mods" today</h2>
<p>Since there's no PC version yet, any "GTA 6 mod" you find right now is either a GTA V mod using GTA 6 names, or a scam. Don't download "GTA 6 mod packs" that claim to unlock the game on PC. See our <a href="../gta-6-pc-download-scams/">scam guide</a>.</p>

<h2>When will we know more?</h2>
<p>Likely when Rockstar announces the PC version, which a GamesBeat report says is targeting early 2027. Check our <a href="../gta-6-pc-release-date/">release date page</a> for updates.</p>
""",
sources=[
("Rockstar Newswire", "https://www.rockstargames.com/newswire"),
("GamesBeat: Grand Theft Auto VI's PC release is slated for Q1 2027", "https://gamesbeat.com/grand-theft-auto-vis-pc-release-is-slated-for-q1-2027/"),
],
),
dict(
slug="rockstar-pc-ports-history",
short="Rockstar PC history",
title="Every Rockstar PC Port and What It Says About GTA 6 on PC",
h1="Every Rockstar PC port, and what it says about GTA 6",
desc="From GTA IV to Red Dead Redemption 2, here's how long Rockstar's PC versions took, how they launched, and what that history suggests for GTA 6 on PC.",
kicker="History",
lede="Rockstar almost always releases on consoles first. Looking back at its PC ports shows how long PC players usually wait, and what tends to go right and wrong at launch.",
tldr="Rockstar's big games have reached PC anywhere from <strong>2 weeks to 19 months</strong> after consoles, and one, the original Red Dead Redemption, took <strong>14 years</strong>. A reported Q1 2027 date for GTA 6 would be one of Rockstar's faster big PC ports.",
related=["gta-6-pc-release-date", "gta-6-pc-launch", "gta-6-pc-vs-console"],
cover=dict(eyebrow="Rockstar history", title="Rockstar's PC ports", sub="How long PC players have waited before.",
           rows=[("Max Payne 3", "~2 weeks", False), ("L.A. Noire", "~6 months", False), ("GTA IV", "~7 months", False), ("Red Dead 2", "~13 months", False), ("GTA V", "~19 months", True)]),
body="""
<h2>The timeline</h2>
<div class="table-wrap"><table>
<tr><th>Game</th><th>Console</th><th>PC</th><th>Wait</th></tr>
<tr><td>GTA IV</td><td>April 2008</td><td>December 2008</td><td>~7 months</td></tr>
<tr><td>L.A. Noire</td><td>May 2011</td><td>November 2011</td><td>~6 months</td></tr>
<tr><td>Max Payne 3</td><td>May 2012</td><td>Late May / June 2012</td><td>~2 weeks</td></tr>
<tr><td>GTA V</td><td>September 2013</td><td>April 2015</td><td>~19 months</td></tr>
<tr><td>Red Dead Redemption 2</td><td>October 2018</td><td>November 2019</td><td>~13 months</td></tr>
<tr><td>Red Dead Redemption</td><td>May 2010</td><td>October 2024</td><td>~14 years</td></tr>
<tr><td>GTA 6</td><td>November 2026</td><td>Not announced</td><td>Q1 2027 reported</td></tr>
</table></div>

<h2>GTA IV: the rough one</h2>
<p>GTA IV's PC version was notorious for poor performance at launch and for relying on Games for Windows Live. It's still remembered as a warning about rushed ports.</p>

<h2>GTA V: late, but worth it</h2>
<p>GTA V took the longest of Rockstar's GTA ports, but it arrived as the best version of the game: higher frame rates, 4K support and the Rockstar Editor for making videos, which debuted on PC. It went on to sell for over a decade, helped by mods and roleplay.</p>

<h2>Red Dead Redemption 2: great game, bumpy launch</h2>
<p>RDR2 on PC looked fantastic and added plenty of settings, but its first days were hit by crashes and launcher problems. Rockstar patched most of it within weeks.</p>

<h2>What this means for GTA 6</h2>
<ul>
<li><strong>The wait:</strong> a Q1 2027 release would be one of Rockstar's quickest big PC ports, matching the reported plans.</li>
<li><strong>The launch:</strong> expect a strong PC version with plenty of extras, and be ready for some early bugs.</li>
<li><strong>The long run:</strong> if GTA 6 follows GTA V, PC will be where the game lives longest, thanks to mods and roleplay.</li>
</ul>
<p>More on what to expect in our <a href="../gta-6-pc-launch/">GTA 6 PC launch guide</a>.</p>
""",
sources=[
("GamesBeat: Grand Theft Auto VI's PC release is slated for Q1 2027", "https://gamesbeat.com/grand-theft-auto-vis-pc-release-is-slated-for-q1-2027/"),
("PCWorld: We guessed late 2027 for GTA 6 on PC, a report says Q1 2027", "https://www.pcworld.com/article/3260660/we-guessed-late-2027-for-gta-6-on-pc-a-report-says-q1-2027.html"),
("Rockstar Newswire", "https://www.rockstargames.com/newswire"),
],
),
]

# Newest posts, shown first on the blog and homepage.
NEW = [
dict(
slug="anyps5-gta-6-pc",
short="AnyPS5 & GTA 6",
title="AnyPS5 and GTA 6: Can PS5 Games Run on PC Without an Emulator?",
h1="AnyPS5 and GTA 6: can PS5 games run on PC without an emulator?",
desc="AnyPS5 is an open-source project that turns PS5 games into native PC programs. Here's how it works, how far it's got, and why GTA 6 isn't running on it.",
kicker="Trending",
lede="A 24/7 livestream tracking an open-source project called AnyPS5 has become one of the most-watched things in gaming this week. People want to know one thing: does it mean GTA 6 on PC? Here's the honest answer.",
tldr="<strong>AnyPS5 is real</strong>, open source, and has some PS5 games reaching gameplay on PC. But <strong>GTA 6 isn't one of them</strong>. The game hasn't been dumped from a PS5, it requires <strong>firmware 14.23</strong>, and public PS5 jailbreaks only reach <strong>13.60</strong>. Don't trust anyone offering \"GTA 6 via AnyPS5\" downloads.",
related=["gta-6-built-for-pc", "gta-6-pc-download-scams", "gta-6-pc-release-date"],
cover=dict(eyebrow="Trending · PS5 games on PC", title="AnyPS5 × GTA 6", sub="Real project. GTA 6 isn't running on it.",
           rows=[("Approach", "Relinking, not emulation", False), ("Latest release", "v0.1.5", False), ("GTA 6 status", "Not dumped", True), ("GTA 6 needs firmware", "14.23", True), ("Public jailbreak", "Up to 13.60", False)]),
body="""
<h2>What is AnyPS5?</h2>
<p>AnyPS5 is an open-source project that tries to run PS5 games on Windows and Linux without emulating the console. Its official code is on GitHub, and it has quickly become one of the most-starred projects of its kind.</p>
<p>Instead of pretending to be a PS5, it takes a game's PS5 program and <strong>relinks</strong> it into a native PC program. That's possible because the PS5 uses an AMD Zen 2 processor, the same x86-64 type of chip that's in PCs. The hard part is everything around the processor, so the project also:</p>
<ul>
<li>Rewrites the PS5's system libraries so games can call them on a PC.</li>
<li>Recompiles the console's graphics shaders to run on Vulkan.</li>
</ul>
<p>Tom's Hardware compared the idea to Proton, the tool that lets Windows games run on Linux. It translates the parts that differ instead of emulating a whole machine.</p>

<h2>How far has it got?</h2>
<p>As of November 23, 2026, a live progress tracker streamed on YouTube showed:</p>
<div class="table-wrap"><table>
<tr><th>Measure</th><th>Status</th></tr>
<tr><td>PS5 system functions implemented</td><td>About 18,000 of roughly 39,300 found (~46%)</td></tr>
<tr><td>Games reaching gameplay</td><td>161 of 573 reported</td></tr>
<tr><td>Latest release</td><td>v0.1.5</td></tr>
<tr><td>GTA VI</td><td>Not dumped</td></tr>
</table></div>
<p>These numbers change daily. "Reaching gameplay" also doesn't mean a game is fully playable, and most of the games that work so far are small titles, not huge open worlds.</p>

<h2>Why GTA 6 isn't running on AnyPS5</h2>
<p>AnyPS5 doesn't come with any games. It needs the game's files, taken from a PS5 that the player has jailbroken. For GTA 6, that hasn't happened yet:</p>
<ol>
<li><strong>GTA 6 requires PS5 firmware 14.23.</strong> Sony released it on November 17, two days before launch, with notes that only mention "security fixes," and made it mandatory to play GTA 6.</li>
<li><strong>Public PS5 jailbreaks only work up to firmware 13.60.</strong> A security researcher claimed to have dumped a game on 14.22, but didn't say which game or share details, and Sony patched again the next day.</li>
<li><strong>So nobody can legally pull GTA 6 off their own PS5 yet</strong>, which means there's nothing for AnyPS5 to run.</li>
</ol>
<p>Even once that changes, a game as big and complex as GTA 6 would likely need a lot more of the PS5's system functions working before it got past loading screens.</p>

<h2>Is AnyPS5 legal?</h2>
<p>Projects that reimplement a console's software, like emulators, are generally legal in many countries. Downloading games you don't own is not. AnyPS5 is designed for players who dump games from their own console. Using pirated copies, or game files shared online, is piracy, and those files are a common way to spread malware.</p>

<h2>Watch out for fake "AnyPS5 GTA 6" downloads</h2>
<div class="warn"><strong>There is no GTA 6 build for AnyPS5.</strong> Expect fake "AnyPS5 + GTA 6" packs, unofficial AnyPS5 sites and YouTube links promising it works. Only get AnyPS5 from its official GitHub page, and never download GTA 6 game files from anyone. See our <a href="../gta-6-pc-download-scams/">guide to fake GTA 6 PC downloads</a>.</div>

<h2>So when can PC players actually play GTA 6?</h2>
<p>The realistic answer is still Rockstar's official PC version, which a GamesBeat report says is targeting the first quarter of 2027. AnyPS5 is a fascinating project to follow, but it isn't a shortcut to GTA 6 today. We explain the difference between native ports, emulation and recompilation in <a href="../gta-6-built-for-pc/">Is GTA 6 built for PC?</a></p>
""",
sources=[
("Tom's Hardware: Open-source AnyPS5 runs PS5 games natively on PC", "https://www.tomshardware.com/video-games/playstation/open-source-anyps5-dumps-emulation-to-run-playstation-5-console-games-natively-on-pc-amd-zen-2-architecture-enables-proton-like-binary-translation-for-windows-and-linux"),
("TechPowerUp: AnyPS5 project skips emulation entirely", "https://www.techpowerup.com/353098/anyps5-project-skips-emulation-entirely-aims-to-port-playstation-5-games-to-pc-directly"),
("Hardware Busters: AnyPS5 relinks console games into native PC binaries", "https://hwbusters.com/news/anyps5-skips-ps5-emulation-and-relinks-console-games-into-native-pc-binaries/"),
("Notebookcheck: PS5 update required to play GTA 6 following jailbreak development", "https://www.notebookcheck.net/Is-Sony-cracking-down-PS5-update-required-to-play-GTA-6-following-jailbreak-development.1453602.0.html"),
("TechSpot: Sony releases new PS5 firmware as hackers set their sights on GTA VI", "https://www.techspot.com/news/114592-sony-releases-new-ps5-firmware-hackers-set-their.html"),
("Wccftech: Researcher claims to have dumped a game binary on GTA 6's required firmware", "https://wccftech.com/playstation-5-gta-6-dumped-firmware-new-update/"),
("GamesBeat: Grand Theft Auto VI's PC release is slated for Q1 2027", "https://gamesbeat.com/grand-theft-auto-vis-pc-release-is-slated-for-q1-2027/"),
],
),
]
