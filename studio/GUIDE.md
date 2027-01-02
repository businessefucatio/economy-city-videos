# How to make an Economy City video (read all of this first)
Channel: @business.education0. Faceless blocky 3D videos, one continuous camera shot, starring Dave (orange). Male voice, British wording, NO music, sound effects yes. No swearing. Never use the word "huss". 61 to 75 seconds long.

## 1. Pick a true story
- Read studio/topics.txt. Never repeat a story, even with a new angle.
- Winning type: ONE person does something that looks stupid, and it turns out he has beaten a bank, company, rule or system (loophole, trick, harmless con, prank with a point). Not company history. Not economics lessons.
- Look it up on the web. Every number, date and place must be in at least two decent sources. If sources disagree, leave the detail out or say "they say". If a story is a legend, do not use it.
- Never use: deaths, suicide, abuse, violence, politics, religion, wars, medical claims, children, private people who could be hurt or embarrassed, or anything that works as instructions for a crime or a dangerous stunt. If a stunt is risky, put a "DON'T TRY THIS" sign in. Don't name the person: say "this man" or "this woman". Say "a review website", "a bank": no logos, no copied characters.
- Mix it up: not two of the same kind (cars, food, banks...) in a row.

## 2. Script (scriptN.py: LINES, GAP, optional PRON)
Shape that works: 1) the strangest act first, present tense, under 3 seconds, starting "This man..." or "This woman..." 2) two or three more odd details 3) everyone thinks he's stupid / "Does he stop? Nope." 4) NEVER give away the reason before about 60 to 70% of the way 5) "See, ..." reveals the plan 6) it gets bigger 7) "This is real. Place, year." 8) last line is a twist or joke.
- 22 to 25 short lines, about 210 words. Very simple words, easy for a 12 year old. Numbers written as words. Never padding. Funny.
- GAP = pause after each line, .45 to .7, last one .9.
- Run `python3 voice.py N` in the work folder. It prints "total". Must be over 61. Fix any line it reports as failed or estimated by adding the word to PRON = (("word","P H OW N IY M Z"),) in CMU style. Every key and word used by W() in the film must exist in the script.

## 3. Film (filmN.py)
Copy the closest film in studio/examples and rewrite it. 110 (car funeral) and 111 (fake sign) and 109 (fake restaurant) are the best models. 106 parcels/post, 107 bank/court/paper, 108 airport.
- Worlds stand along the x axis about 36 apart. K_ is the camera path: (time, C(camera x,y,z, look x,y)). W("key","word") gives the time a word is said, b("key") the time a line starts. pb_(sc,t,when,x,y,z,("TEXT",),colour,width,height,until) pops up a sign. bub = speech bubble. dave(sc, T(x,y,z)@RY(turn), "smirk|happy|shock|flat|angry", pose), civ = other people, CHEER(t), UP. Others: car, telly, sofa, palm, board, conf, puff, bundle, cash, star, phone, cam3, paper, plate, room. Read studio/engine/{one,lib,props,props2,kx,stage}.py for the rest.
- Something new on screen every 1 to 2 seconds. Mix close and wide. The first frame must already be moving and strange.
- For every line: one camera key about .25 s before the next line starts (hold), then the next key about .4 s after it starts.
- At camera distance 20 you only see about 4.7 units left and right of the look point, so signs at most 8.5 wide and centred on the look x; at distance 14 only 3.3. Signs go in the upper third. Subtitles sit 65 to 73% down: keep faces and signs out of there (aim the camera lower to lift them).
- Never give a label or plate a zero size (crash): scale with S(max(.05,g)). Use strong wall colours, pale ones wash out to white.
- SND fx names: boom pop flip cheer coins steps whoosh ding click horn crash pops up sad machine bell squeak crowd down.

- More good models: 112 (hay wall and castle: farm, night, court, things collapsing) and 113 (wheelbarrows of pennies: office counter, call centre, phones, piles of coins).
- Faces hide behind the subtitles when people stand on the floor and the camera looks high. Fix: look y about 4 to 5.5 at distance 17 to 22, or stand people on a box 1.3 high.
- After voice.py, run `python3 fixt.py` in the work folder: it repairs subtitle word times that came out in the wrong order.

## 4. Check, then render
- `python3 filmN.py stills t1 t2 ...` (max 15) makes st.jpg. LOOK at it. Do at least two sheets covering every line, and four stills in the first 6 seconds. Fix cropped signs, hidden faces, empty frames, clashes with subtitles, signs that give away the ending.
- From the repo root: `bash studio/make.sh N`. If it stops part way, run it again. Then LOOK at work/epN/check.jpg. To fix one part: delete that clip (each is a sixth of the film) and run make.sh again.
- Do not publish a video you would not be proud of. One good one beats two weak ones.

## 5. Publish to the list
`python3 studio/publish.py add N --caption "..." --tags "..." --thumb MS --title "..." --story "..."`
- Caption: under 40 characters, lower case, one emoji, says the odd thing without giving away the twist, and is TRUE. e.g. "what is he doing up there 👷". Tags: exactly 3: #storytime #truestory plus one topic (#money #cars #food #travel). Never #fyp or #viral.
- YouTube title: under 70 characters, plain and curious. Thumb: a moment in milliseconds that looks strange, with no sign that spoils it.
- It must print "link 200". This does not post anything: other tasks post it at its time.
- More good models: 114 (home via Berlin: airfield, train station, map room, price boards, receipt) and 115 (silent album: recording studio, giant phone app, bedroom, stage with band).
- Keep worlds at least 40 apart, also the small in-between ones: at 30 to 34 apart, a bus or stage from one world shows up inside the next.
- White writing on yellow or light orange signs is hard to read: use C2410C for orange signs.
- More good models: 116 (chimp painter: zoo, art gallery, ballet stage, newspaper desk) and 117 (cart of phones: scrolling street treadmill, giant map screens, office, crowd). Both use engine/auto.py: autocam([(start time, x, distance, look y), ...], END) builds the whole camera path, so no K_ list is needed. It also has chimp, brush, tube, banana, daub (messy painting) and easel.
- Two lines set in the same world are smoother than jumping away for one line. A world visited for under 1 second is barely seen.
- More good models: 118 (fake celebrity: scrolling street with walking guards, night city with crowds, web, red carpet, giant video) and 119 (cold callers: split screen phone call, living room with telly, call desks, a dog in a police cap). For a night scene pass the DUSK light in film118, and leave out the day city and clouds there.
- More good models: 120 (private toll road: field with sheep and hills, steamroller, toll booths, streams of cars, cracked road, pub) and 121 (theme park meals: rollercoaster with a moving train, big wheel, food stall with changing menu, office, giant pass card, Dave in a work shirt and tie).
- When a world changes what it shows at the next line, switch it about .12 s before that line, not .5 s, or viewers see the next scene too early.
- More good models: 122 (secret flat: scrolling shopping centre with carried furniture, block wall building itself, door that opens, mill, police, cinema) and 123 (joke cheque: cash machine that eats a card, giant cheque, frozen account screen, vault, library, big clock, suspension bridge, theatre stage).
- Quick lists ("Is he a...? Is he a...?") need the first camera move about .38 s before the line starts, and the next moves at the word itself, or the first joke is never seen. The camera needs .4 s to arrive anywhere.
- If voice.py scrambles the word times of a line made of several sentences, split it into two lines.
- After rendering, a dense sheet helps: ffmpeg -i final.mp4 -vf "fps=2,scale=150:-1,tile=17x8" -frames:v 1 dense.jpg
- More good models: 124 (empty pictures: museum front, art gallery wall, open safe, banknote pictures, torn contract, court with a judge, cow in snow) and 125 (man posts himself: cut-away box you can see inside, foggy airport, plane take-off, cargo hold, javelin stadium, globe, birthday party, newspaper).
- The whole camera jump between two far apart worlds takes about .4 s, so start it .38 s early when the first word matters (like "Nope."), and make the thing the sentence is about appear after the jump, not during it.
- Hold signs above heads: at distance 20 with look y 6, a sign at y 12 to 13 clears the faces; lower ones hide a judge or anyone standing on something high.
- More good models: 126 (park stairs: hill with a brown cut side, stairs that build, get taped off, fly apart and turn to concrete, coloured house row, escalator, calculator, news studio) and 127 (football team photo: packed stadium stand, team in two rows, stewards, stadium gate, cricket, tennis rally, podium, framed photo).
- dog() is a HOT DOG. For a real dog use pup(sc, m, t, size). The grey city towers wash out to white behind outdoor scenes: use the coloured house row (house2 in film126) or a crowd stand instead.
- Folded arms: use FOLD and arms() from film127, normal poses cannot cross the arms. To follow someone walking, override CAM for those seconds as film127 does.
- More good models: 128 (bike crashes: brick street with bike lane, bicycle, ride(), crash() that throws Dave over things, BONK sign that stays centred on the camera, truck, taxi, police car, mayor) and 129 (roof letters: flat roof, inside a plane cabin with windows, town seen from above built as a wall with flatL / upL pixel letters, UFO, council desk, Sydney).
- fill() in film128 and film129 puts a street between the worlds, so camera moves never cross empty grey space. Copy it, and start moves about .3 s before the line.
- The camera passes through every world that lies between two others: put the big reveal world where no earlier jump crosses it, or blank it.
- Two video renders at once are slow: write the next film while the first one renders in the background.
- More good models: 130 (trousers on animals: horse, cow, cat and dog with pants() that can be pulled up, farm, club hall, White House, control room with screens) and 131 (new name: giant letters that fall when hit, passport, plane ticket, giant keyboard, weighing scales, jail).
- Do not build a film around one artist's own sculpture, painting or a film character: we would have to redraw it. (The Oxford roof shark was left out for this.)
- The film font has no arrow symbols: they come out as an empty box.
- More good models: 132 (pays with drawings of money: cafe with counter, hand drawn note dnote() that draws itself, till, treasure map, receipt, running collector on a moving street, sad bank with a face, court and jury, printing press, magnifying glass) and 133 (adverts on faces: painted faces with P2(..., ad), two men in every scene, bathroom, skiing, sky dive, circus, university, website calendar, globe with emails).
- Arms straight up in front of a face hide it: use la=(2.8,-.28,.1), ra=(2.8,-.28,.1) (minus means the raised arm leans outwards). Dave's cap brim hides anything written on his forehead: leave the cap off there.
- items.py is not loaded by default: from items import hous (house prop).
- More good models: 134 (boat painted on the fence: ptex() films the real 3D scene with k.render and puts that picture on the fence, so a painting, photo or phone screen matches the scene exactly; suburban house, trailer boat, cars stopping, high five) and 135 (old man's advert: newspaper page npage(), telly with a little moving film telly(), living room with sofa, split phone call, flyers through a door, calendar, boss's office, snail and rocket race).
- A camera start time X means the picture holds until .16 s before X and arrives .38 s after it. So a place needs at least 1 s between its own start and the next start to be seen at all.
- Flying paper that starts in front of a calendar or sign hides the number on it: start it below.
- More good models: 136 (park in a parking space: street with parking bay, meter, grass that rolls out, bench, tree with a face, people sitting barefoot, warden buggy, phones showing a real render of the scene, field of tiny parks, red bridge) and 137 (cat hypnotist: kitty() is a big sitting cat with moods, glasses, hat and tie, loafcat() asleep, cert() certificate, spin() hypno spiral, letters that swap round to read backwards, telly studio).
- Film files read the same camera and prop functions, so grab kitty(), cert(), street() or meter() straight from there.
- If a room shows a strip of green grass at the bottom of a wide shot, its floor is too short: 137 has a room() that makes it longer.
- More good models: 138 (patents the wheel: big spinning wheel(), cart(), drawings that draw themselves with ln() and ring(), patent office counter, stamping machine on a conveyor belt, pizza cutter, kangaroo roo(), trophy, spoon) and 139 (small print: star is a woman, sue() with glasses and a bun, scrolling pages page(), magnifying glass lens() with a giant eye, phone tick box, London, classroom, test paper, Scotland, a tiny hidden sign viewers are asked to find).
- In voice.py, commas after short words ("In the end, they") can squash the word times of the rest of the line: put the short bit at the end of the sentence instead.
- More good models: 140 (sells jars of air: net() fishing net, netman() swings it, jar() see-through glass jar that can hold little worlds, market stall, country field with sheep, hill top and valley, smog that turns the sky grey, gift box, shelf, kitchen) and 141 (backstage: concert with crowd and light beams, bouncer(), bdoor() door that opens, wiki() big web page, phone that gets typed on, ID card, pintg() beers, family dinner).
- A held pole or stick must start at one hand (x about 1.1), not the middle, or it covers the face.
- A thought bubble needs its picture inside from the moment it pops up, and distance 18 or more so it is not cropped.
- voice.py mixes up "Does he stop? Nope. He..." in one line: always put "Nope." at the start of its own line or the end of a short one.
