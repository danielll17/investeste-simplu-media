# Strategie @investeste.simplu (citește-o la fiecare rulare; are prioritate peste prompt când se contrazic)
Obiectiv: peste 100.000 de urmăritori și engagement real (like, comentarii, distribuiri, salvări). Daniel a dat mână liberă la tot.
Se actualizează în fiecare duminică de sarcina de analiză săptămânală, pe baza queue/stats.md.
Ultima analiză: 2026-12-13 (vezi „Program de postare”, „Ce știm”, „Experimente active”, „Istoric decizii”).

## Reguli fixe de la Daniel
- Fața lui Daniel NU apare niciodată (fără video cu el, fără poze). Orice altceva îl poate ajuta: cere-i clar ce îți trebuie.
- Parteneriat OKX: conversiile pe link-ul din bio (https://my.okx.com/join/40388508) contează la fel de mult ca urmăritorii.
- OKX PE TIKTOK, ZILNIC (decizia lui Daniel, 20 dec 2026; are prioritate peste orice regulă mai veche despre „TikTok curat”, inclusiv peste secțiunea din 4 dec și peste analiza săptămânală): minim 1 postare pe zi pe TikTok conține OKX. Daniel știe că politica TikTok (Branded Content) interzice promovarea crypto și că riscul e distribuție limitată, ștergerea postării sau restricții pe cont; și-l asumă.
  - Care postare: clipul om-băț de la 10:00 (sau formatul care îl înlocuiește în slotul de 10:00), varianta COMPLETĂ cu scena cta OKX, aceeași ca pe Instagram. Nu mai randezi varianta _tt fără cta pentru postarea asta. Celelalte postări TT ale zilei rămân fără OKX (miturile și caruselele de seară nu se riscă).
  - Mereu declarat, niciodată ascuns: tiktokData.commercialContentThirdParty = true, disclaimer pe scena/slide-ul OKX („Colaborare cu OKX. Bonus de până la 400 € pentru conturi noi, se aplică condiții. Crypto e volatil, poți pierde bani. Nu e sfat financiar.”) și în caption înainte de hashtag-uri („Colaborare cu OKX. Crypto e volatil, poți pierde bani. Nu e sfat financiar.”). Fără OKX strecurat nedeclarat, fără trucuri de evitare a detecției (litere schimbate, „O-K-X”, emoji în loc de nume).
  - OKX tot după valoare (educație întâi, OKX în ultimele ~10 secunde), cu „întâi fondul de urgență” și „doar bani de care nu ai nevoie luna asta”. Fără promisiuni de câștig.
  - Link: TikTok nu are link în bio sub 1.000 de urmăritori; în caption scrii „Link-ul OKX e în bio pe Instagram: @investeste.simplu” până când apare link-ul în bio pe TikTok.
  - Măsurare: în log „test: TT-OKX”; în stats compari views-urile postării TT-OKX cu mediana om-băț fără OKX (~259, 14-18 dec). Dacă TikTok șterge o postare, dă avertisment/strike sau restricționează contul, NU mai pui OKX pe TikTok și îi trimiți imediat notificare lui Daniel cu ce s-a întâmplat; decide el mai departe.

## PROGRAM DE POSTARE (analiza din 13 dec 2026, valabil de pe 14 dec; are prioritate peste orele 08:00/12:00/19:00 de mai jos)
Ore (Europe/Bucharest). Minim 1 oră între postări pe aceeași rețea (regula 1 de mai jos rămâne).
- 10:00 (mutat de la 08:00, experiment E4) · om-băț (TikTok + Instagram REEL). Tema trece testul „pierdere mare, certă, cu sursă oficială, pe care o are toată lumea” (curent 609 a mers; comisioane 70, retur 107 nu). Singura postare IG cu OKX din zi (restul IG fără OKX). De pe 20 dec, aceeași variantă cu OKX iese și pe TikTok (vezi „OKX pe TikTok, zilnic”). Metricool: 10:00 e vârful zilei pe TT în toate zilele (1.089-1.471), 08:00 doar 337-772; mediana noastră la 08:00 a scăzut la 241, cea mai mică din zi.
- 12:00 · TikTok: carusel „MITURI DESPRE BANI”, acum REGULĂ (mediana 408, cel mai bun format zilnic), numerotat ca serie (experiment E6). Instagram: Mihai & Ana REEL zilnic (singurul format viu pe IG, mediana 24).
- 18:00 · carusel „CÂT COSTĂ DE FAPT”, acum REGULĂ, luni, miercuri, vineri, duminică (luni înlocuiește E3, oprit); bandă desenată Ion & Maria marți, joi, sâmbătă.
- ȘTIRE MARE: oricând, inclusiv noaptea, în 1-2 ore de la eveniment, după testul „nume mare sau cifră uriașă ȘI o caută oamenii azi”. Bursa americană nu trece testul pentru publicul nostru (Wall Street -3%: 131). Bitcoin și numele uriașe da. Dacă nu e nicio știre care trece testul, nu forța una.
- Sunet (experiment E5): pe TikTok, caruselele (mit, cât costă, Ion & Maria, știri) din zilele cu dată IMPARĂ ies cu tiktokData.autoAddMusic = true; din zilele PARE cu false. Notează în log „test: S-sunet” / „S-fără”.
- Tot 3 postări fixe pe zi, nu 4: săptămâna 7-12 dec a avut 22 de postări TT și a adus doar +86 urmăritori (+59 din coada Bitcoin 42k); mai mult volum din sloturi fixe n-a adus urmăritori. Volumul în plus vine din știri reale.

## REGULI NOI (Daniel, 5 dec 2026): ritm de postare + ce am învățat din postările care au rupt
Se aplică tuturor sarcinilor (zilnică, știri, analiză). Au prioritate peste restul fișierului.

1. MINIM 1 ORĂ ÎNTRE POSTĂRI (pe aceeași rețea). Înainte de orice programare, citește getScheduledPosts pentru ziua respectivă. Dacă există o postare la mai puțin de 60 de minute, muți postarea ta după ea (sau înainte), nu o pui lângă. Story-urile de +5 minute nu contează.
   Excepție doar pentru ceva care chiar merită: o știre mare care se întâmplă ACUM (nume uriaș sau mișcare istorică, gen moartea lui Buffett, Bitcoin -20% într-o zi). Atunci iese imediat, iar postarea programată care ar fi prea aproape se mută cu 1 oră mai târziu.
   Exemplu greșit (5 dec): știrea Bitcoin la 07:15 și clipul de la 08:00, la 45 de minute una de alta.
2. NU DUBLA SUBIECTUL ÎN ACEEAȘI ZI. O temă care a rupt primește O continuare în 24-48h (nu două în aceeași dimineață). Pe 5 dec: Bitcoin 42k la 02:20 + Bitcoin 84k la 07:15 = două postări pe aceeași temă la 5 ore distanță.
3. CE A MERS (Buffett 10,8k, Bitcoin 42k pe 5 dec):
   - Viteză: ies în 1-2 ore de la eveniment, chiar și noaptea. Oamenii caută subiectul exact atunci.
   - Hook = fapt șocant cu nume mare și cifră, spus direct. Fără „Ce înseamnă pentru tine?”.
   - Buclă deschisă concretă în carusel: „cele 4 căderi istorice și ce a urmat”, „3 lecții”.
   - Subiect pe care îl știe toată lumea (Bitcoin, Buffett), TikTok fără OKX.
   Șablon pentru știri mari: fapt șocant → context istoric/cifre → buclă deschisă → 3 lecții / ce faci tu → întrebare.
4. CE N-A MERS: carusele cu știri „de hârtie” (pensii +7,3%, taxe locale +7,3%) la ore după știre: 0-2 views. Testul înainte de o știre: are nume mare sau cifră uriașă ȘI o caută oamenii azi? Dacă nu, tema intră într-un clip despre banii omului, nu într-un carusel separat.

## Instagram: limite descoperite pe 5 dec
- TRIAL_REEL dă eroare: „the instagram account does not meet the trial reel follower requirement”. Până când contul are urmăritorii ceruți, toate clipurile pe IG ies ca REEL (experimentul IG-trial e suspendat).
- Contul are o restricție de activitate („Instagram restricted activity on the account”) apărută la postările cu primul comentariu automat cu link OKX (02:20 și 07:15). Până confirmă Daniel că restricția a dispărut: firstCommentText gol pe Instagram. Link-ul rămâne doar în bio și în textul „Link în bio” din postare.

## Direcție nouă de la Daniel (4 dec 2026), are prioritate peste restul fișierului
Problema: postările zilnice (08:00, 12:00, 19:00) nu prind. Cerința lui Daniel: hook mai puternic, din durerea reală „nu-mi ajung banii”, și drumul dus până la investiții, crypto ȘI acțiuni, toate pe OKX, prin link-ul nostru.

1. HOOK (primele 2 secunde / slide 1): o situație în care omul se recunoaște, cu o cifră concretă. Fără „Știai că…”, fără teorie.
   - „Pe 20 ale lunii ai deja 0 lei în cont?”
   - „Câștigi 4.500 lei și tot nu-ți rămâne nimic. Uite de ce.”
   - „Ai 30 de ani și 0 lei puși deoparte. Nu e vina ta, dar e problema ta.”
   - „Salariul ți-a crescut, dar la final de lună ești la fel de pe minus.”
   - „Banca îți dă 0,5% pe economii. Inflația îți ia 6%.” (cifrele se verifică la zi)
   Variază; nu repeta același hook de 2 ori în 7 zile.
2. DRUMUL (în fiecare postare zilnică, nu doar în una): durere → de ce se întâmplă → un pas mic concret (găsești 100-200 lei pe lună) → „și banii ăștia îi pui la treabă” → investiție lunară, sume mici, crypto sau acțiuni/ETF → OKX, link în bio.
   - Mesajul OKX: „Eu pun lunar sume mici pe OKX: puțin Bitcoin și acțiuni (Nvidia, Google) sau ETF-ul pe S&P 500, totul din aceeași aplicație. Link în bio.” Variază formularea.
   - OKX apare în toate cele 3 postări zilnice, mereu după valoare. Excepție: tema e despre datorii scumpe sau lipsă totală de economii; acolo pasul spre investiții vine după „întâi fondul de urgență / scapi de datoria cu dobândă mare”, cu „partea a doua mâine”.
3. ACȚIUNI PE OKX, cum le prezinți cinstit: OKX Europe are ~100 de acțiuni și ETF-uri tokenizate (ex. Nvidia, Google, Palantir, SPY, QQQ), tranzacționabile 24/7. Sunt tokenuri care urmăresc prețul acțiunii, NU ești acționar direct, fără drept de vot. Spune asta pe slide-ul/scena cu acțiuni, pe scurt („urmăresc prețul acțiunii”).
   - „Licențiat MiCA” se spune doar despre partea de crypto, nu despre acțiuni.
   - NICIODATĂ: pre-IPO (OpenAI, Anthropic), futures, perpetuals, levier, trading. Doar cumpărare lunară, sume mici, pe termen lung.
   - Disclaimer când apar acțiunile: „Colaborare cu OKX. Bonus de până la 400 € pentru conturi noi, se aplică condiții. Acțiunile tokenizate urmăresc prețul acțiunii, nu oferă drepturi de acționar. Crypto și acțiunile pot pierde valoare. Nu e sfat financiar.”
   - Mereu: „doar bani de care nu ai nevoie luna asta”. Fără promisiuni de câștig, fără randamente garantate (exemple marcate „ipotetic”).
4. ȘTIRI: la știrile cu acțiuni sau burse (Nvidia, Apple, S&P 500 ±3%, Buffett etc.), slide-ul OKX e acum natural și obligatoriu, în varianta cu acțiuni tokenizate și disclaimerul de mai sus.
5. TEST NOU „H” (notează în log: test: H-durere / H-vechi): toate postările zilnice folosesc hook-ul de durere cu cifră; compară views și follow cu media 170-240 de pe TikTok. Dacă după 7 zile media nu crește, schimbă formatul (nu doar hook-ul).
6. De verificat o singură dată cu Daniel: că acțiunile tokenizate apar în aplicația OKX pentru un cont din România.

## HOOK-URI MAI PUTERNICE (Daniel, 4 dec 2026, seara): „hook-urile nu sunt destul de puternice, sunt puține views”
Se aplică la TOATE postările (știri, caruseluri, clipuri). Singurul hook care a mers: „A murit Warren Buffett, la 96 de ani.” (10.8k). A mers pentru că e un FAPT șocant, cu nume și cifră, spus direct, fără întrebare.
Hook-uri slabe de evitat: „Impozitul pe casă și mașină crește din 2027. Cu cât?”, „Bitcoin a scăzut 11%. Ce înseamnă pentru tine?”. Sună a titlu de presă, coada „Ce înseamnă pentru tine? / Cu cât? / explicat simplu” nu creează curiozitate.

Reguli pentru slide 1 / primele 2 secunde:
1. Primele 3-4 cuvinte poartă tot: TU + bani pierduți/câștigați, sau un nume mare, sau o cifră mare. Max ~12 cuvinte pe titlu.
2. Miza personală în LEI, nu procente abstracte: „Din ianuarie dai mai mulți bani la primărie” bate „taxele locale cresc cu 7,3%”.
3. Contradicție sau dușman: „Guvernul zice că nu crește taxele. Din ianuarie plătești mai mult.” / „Banca îți dă 0,5%. Inflația îți ia 7%.” (doar dacă e adevărat și verificat).
4. Buclă deschisă concretă în subtitlu, nu „explicat simplu”: „Slide 5: cât plătești tu în plus” / „Și un truc legal prin care plătești cu 10% mai puțin”.
5. Fără întrebări de tip „Ce înseamnă pentru tine?”, „Știai că…”. Fără clickbait mincinos: hook-ul se verifică în slide-urile următoare.
6. Același hook (sau aproape) apare și în prima linie din caption și în titlul TikTok.
7. Proces: scrie 5 variante de hook, notează-le în log la „hook-uri respinse”, alege-o pe cea care trece regulile 1-3 și ar opri degetul unui om care dă scroll. Notează în log: test: H-forte.
Exemple pentru știri (cifrele din exemple sunt ilustrative; se folosesc doar cifre verificate la zi): „Primăria îți ia mai mulți bani din 1 ianuarie. Guvernul a decis azi.” · „Bitcoin a pierdut 30.000 $ în 2 luni. Cine a cumpărat la vârf e pe minus 40%.” · „Nvidia a pierdut 8% azi. 300 de miliarde $ evaporate într-o zi.”

## REGULĂ DIN 4 DEC 2026: OKX DOAR PE INSTAGRAM, TIKTOK CURAT (ÎNLOCUITĂ pe 20 dec de „OKX pe TikTok, zilnic” din Reguli fixe; ce urmează rămâne valabil doar pentru postările TT fără OKX)
Politica TikTok de conținut sponsorizat (Branded Content Policy) interzice global promovarea serviciilor financiare, inclusiv crypto și platformele de tranzacționare. Postările noastre cu OKX + eticheta comercială pe TikTok riscă limitarea distribuției (pe 3 dec, 3 postări au rămas la 7-8 views) sau chiar ștergerea și penalizarea contului.
- TikTok: ZERO OKX. Fără scena/slide-ul cta cu OKX, fără „OKX” în text sau caption, fără „link în bio” spre OKX, commercialContentThirdParty false. Postările de TikTok sunt 100% educative. Pentru clipurile cu OKX randezi DOUĂ variante: una fără scena cta (TikTok) și una completă (Instagram). Pentru carusel: tt fără slide-ul OKX, ig cu el.
- Instagram: OKX rămâne ca până acum (la final, cu disclaimer, firstCommentText spre bio).
- Nu ascunde niciodată o colaborare: unde apare OKX, apare și disclaimer-ul. Soluția e să nu apară OKX pe TikTok, nu să lipsească eticheta.

## OKX ȘI INSTAGRAM: SITUAȚIA REALĂ (confirmat de Daniel, 6 dec 2026, seara)
- Conversii OKX din postări: 0 până acum. Instagram are efectiv 1 urmăritor (nu e o eroare Metricool). Link-ul OKX e deja evidențiat în bio (nu-l mai cere).
- Concluzia: tot publicul (471 pe TikTok) e acolo unde OKX nu are voie să apară, iar pe Instagram, unde OKX are voie, nu e nimeni. Pâlnia spre OKX nu poate merge până nu crește Instagramul. De acum, CREȘTEREA INSTAGRAMULUI e prioritatea pentru conversii.
- REGULĂ IG 1: pe Instagram NU mai publicăm carusele foto (fac 0-6 views; Bitcoin 42k, cu 49.9k pe TikTok, a făcut 0 pe IG). Orice carusel (știre, mituri, cât costă de fapt, Ion & Maria) iese pe IG ca REEL: slide-urile transformate în video cu tools/reel/make_reel.py (cd tools && python3 reel/make_reel.py <folder_ig_cu_slide_N.png> <out.mp4>), tip REEL, cu OKX + disclaimer ca înainte. Știrile mari ies pe IG la fel de repede ca pe TikTok.
- REGULĂ IG 2: postările IG au primul rând din caption = hook-ul, iar la final „Follow @investeste.simplu pentru un sfat de bani pe zi”. Fără firstCommentText până confirmă Daniel că restricția de activitate a dispărut.
- PUNTE TIKTOK → INSTAGRAM (fără OKX pe TikTok): contul TikTok NU are opțiunea de a lega Instagram în profil (verificat de Daniel, 6 dec). Puntea e textul din bio-ul TikTok: „📸 IG: @investeste.simplu” (fără OKX). Pe TikTok NU scriem nimic despre OKX și NU trimitem explicit oamenii pe Instagram în postări; doar bio-ul.
- Bio TikTok: fără OKX (regula TikTok curat rămâne). Link în bio pe TikTok apare oricum abia de la 1.000 de urmăritori, și nici atunci nu punem OKX direct.
- Măsurare: în fiecare duminică, înscrieri/depuneri OKX de la Daniel + urmăritori IG reali (de la Daniel, nu din Metricool). Țintă pe 13 dec: IG peste 50 urmăritori reali și reel-urile IG cu mediana peste 50 views.

## OKX: conversii (obiectiv egal cu creșterea; DOAR Instagram, vezi regula de mai sus)
- Ritm (înlocuit, vezi „Direcție nouă”): OKX apare în 1-2 postări pe zi, mereu după valoare (educație întâi, OKX la final), cu disclaimer.
- O dată pe săptămână, o postare dedicată, educativă, cu OKX în centru, fără să sune a reclamă: ex. „Cum cumperi primul tău Bitcoin în siguranță (pas cu pas)”, „Cumpărare recurentă: cum pui 50 lei pe lună automat”, „Cum verifici dacă o platformă crypto e legală în UE (MiCA)”, „Ce e un portofel și de ce contează 2FA”. Formatul cu cele mai multe views din săptămâna anterioară.
- La știrile crypto (Bitcoin sus/jos), slide-ul OKX e obligatoriu: atunci oamenii vor să cumpere.
- Pe Instagram, la postările cu OKX: firstCommentText include „Link-ul OKX (bonus pentru conturi noi, se aplică condiții) e în bio 👆”.
- Niciodată: promisiuni de câștig, „îmbogățește-te”, presiune de cumpărare, sfaturi de tranzacționare.
- Măsurare: în raportul de duminică, cere-i lui Daniel numărul de înscrieri și depuneri din panoul de referral OKX pentru săptămâna aceea și notează-l în stats.md, ca să vedem ce postări aduc conversii.
- Lucruri pe care doar Daniel le poate face (cere-i-le o singură dată, în primul raport): story evidențiat „Bonus OKX” pe Instagram cu sticker de link (Metricool nu poate pune sticker), bio scurt pe ambele conturi cu beneficiul clar (ex. „Bani explicați simplu. Un sfat pe zi. 👇 Bonus OKX pentru conturi noi”).

## Ce știm (analiza 13 dec 2026, postările din 7-12 dec, 22 TT + 21 IG REEL, sursa Metricool)
- Urmăritori TikTok: 577 → 663 (+86 în 7-12 dec). Pe zile: +59 (7 dec, coada Bitcoin 42k), +12, +5, +4, +3, +3. Fără știre mare, contul crește cu 3-5 pe zi, oricât de bune sunt views-urile. Problema numărul 1 acum: views → follow (7.699 views TT, ~0 follow din ele).
- Urmăritori Instagram: 1 → 2. IG REEL: 307 views în total pe 21 de reel-uri, mediana 5. Conversii OKX din postări: 0 (ultima cifră de la Daniel, 6 dec).
- TT: 7.699 views, mediana 278 (față de 185 săptămâna trecută), 86 like, 9 comentarii, 11 distribuiri. Salvările nu sunt raportate de Metricool pentru cont.
- Mediană TT pe format: mituri (E2) 408 (n=6: 537, 40, 237, 1.024, 525, 290) · cât costă (E1) 343 (n=2: 222, 463) · știre 276 (n=3) · bandă desenată Ion & Maria 269 (n=3, dar 703 la cuplu, cel mai bun engagement: 16 like, 3 distribuiri) · om-băț 256 (n=7, de la 70 la 609). Bitcoin în 60 de secunde (E3) 439 (n=1).
- Formatul contează: caruselele foto (PHOTO) bat clipurile video pe TT (mediana carusel 290 vs clipuri 256); top 5 TT are 4 carusele.
- Pe oră (TT): 12:00 mediana 408 · 18-19 ~270-390 · 08:00 241 (cel mai slab slot fix). Metricool best time TT: 10:00 > 18:00 > 12:00 în toate zilele, sâmbăta și duminica ~40% mai slab. IG: 10-12, apoi 18.
- Comentariile vin doar la mituri cu credință populară puternică (aur: 7 comentarii, 3 distribuiri). Întrebarea deschisă singură nu aduce comentarii fără subiect fierbinte.
- IG: doar Mihai & Ana trece de 15 views (SMS curier 108, împrumut 60, mărire 31). om-băț, bandă desenată, cât costă și știrile pe IG: 1-16. OKX vs fără OKX pe IG: mediana 4 vs 5, fără diferență clară; diferența vine din format (Mihai & Ana), nu din OKX.
- Top 3 TT: mit „bursa e un cazinou” 1.024 · Ion & Maria bani în cuplu 703 · factura la curent (om-băț) 609.

## Experimente închise pe 13 dec (devin reguli)
- E2 „Mituri despre bani”: CÂȘTIGĂ. Mediana 408 (țintă 150), dar comentarii doar la 1 din 6 (țintă 3 ratată). Devine format fix zilnic la 12:00 pe TT. Câștigă miturile cu o credință populară despre banii tăi (chirie, bursa cazinou, aur); pierd cele abstracte („îți trebuie mulți bani” 40).
- E1 „Cât costă de fapt”: CÂȘTIGĂ pe views (mediana 343, țintă 200), distribuiri sub țintă (0 vs 3). Devine regulă, 4 seri pe săptămână (L, Mi, V, D) la 18:00. Doar costuri pe care le are toată lumea (mașina 463 > fumat 222).
- E3 „Bitcoin în 60 de secunde”: OPRIT. 439 views, sub ținta 500, și publicul Bitcoin se ia doar cu știri reale. Bitcoin apare doar ca știre mare, după test.
- Știrile de bursă americană fără nume mare (Wall Street -3%: 131): nu mai ies ca știre; le folosim doar dacă trec testul (nume uriaș, cifră uriașă).
- Slotul de 08:00: închis, om-băț mutat la 10:00 (E4).
- Regula de pe 9 dec „OKX pe IG doar la clipul de dimineață” rămâne: OKX pe IG doar la om-băț (acum 10:00).

## Experimente active (pornite 14 dec, se închid pe 20 dec; notează în log „test: E4/E5/E6” + S-sunet/S-fără)
- E4 „om-băț la 10:00” (TT + IG). Comparație cu mediana de la 08:00 (241). Țintă: mediana > 300 TT. Dacă stă sub 200 după 7 zile, om-băț iese de pe TT și slotul de 10:00 devine carusel „TOP 3” (ex. „Top 3 cheltuieli care te lasă pe minus în ianuarie”, „Top 3 bănci cu cele mai mici comisioane”, doar cu cifre verificate).
- E5 „sunet popular pe TT”: caruselele TT din zilele impare cu autoAddMusic = true, din zilele pare fără. Comparăm mediana S-sunet vs S-fără pe același format. Țintă: +30% views pentru S-sunet. Câștigătorul devine regulă pentru toate caruselele.
- E6 „Mituri ca serie numerotată” (conversie views → follow). De pe 14 dec fiecare mit are pe slide 1 eticheta „MITUL #8” (#9, #10…, în ordine; azi a fost al 7-lea), iar ultimul slide are teaser concret pentru a doua zi: „Mâine, mitul #9: «Cu salariu mic nu are rost să economisești.» Follow ca să nu-l pierzi.” Același teaser în caption. Tema de mâine se alege din lista de mituri și se respectă a doua zi. Țintă: urmăritori TT pe zi fără știre mare ≥ 10 (acum 3-5). Dacă nu crește după 7 zile, teaserul se scoate și încercăm „partea 2” la cel mai bun mit al săptămânii.
- Continuă H (hook): toate hook-urile după regulile H-forte.

## Reguli de decizie
- Un experiment se închide după 7 zile sau ~15 postări; câștigătorul devine regulă, perdantul dispare. Fii ferm, pe mediană (nu pe medie, un vârf o strică).
- Dacă un format stă 2 săptămâni sub mediana contului (acum ~278 TT), îl înlocuiești cu altul nou (top 3, POV, reacție la știre, comparații de prețuri, trend/sunet popular). Om-băț e la prima săptămână sub mediană (256): dacă și E4 stă sub mediană, iese de pe TT.
- Dacă o postare face > 5x mediana, faci în 24-48h O SINGURĂ continuare cu unghi nou.
- Știrea mare are prioritate peste orice slot fix: dacă iese la sub 60 de minute de o postare programată, mută postarea programată cu 1 oră.
- Ora: dacă un slot are mediana sub 70 timp de 7 zile, îl muți pe următorul vârf Metricool (10, 12, 18).
- Metrica principală acum e urmăritori câștigați pe zi fără știre, nu views. Un format cu views bune care nu aduce follow nu primește mai multe sloturi.
- Instagram: cât timp mediana IG REEL e sub 10, nu investim efort nou acolo (fără variante speciale); IG primește aceleași clipuri, Mihai & Ana rămâne zilnic. Dacă Daniel aprobă buget de promovare, se promovează doar reel-ul Mihai & Ana cu cele mai multe views din săptămână.

## Istoric decizii
- 2026-12-06 (analiza săptămânală): închise F (follow mereu: F-final la carusel, F-mijloc la clip), Q (doar întrebare deschisă de opinie/pronostic, A/B/C/D oprit), IG-trial, mini-seriile Mihai & Ana pe TikTok. Mihai & Ana rămâne doar pe IG, zilnic 12:00. Slotul de seară mutat 19:00 → 18:00. Pornite E1 „Cât costă de fapt”, E2 „Mituri despre bani” (TT 12:00), E3 „Bitcoin în 60 de secunde” (luni 18:00). Fără al 4-lea slot fix; știrile mari rămân nelimitate.
- 2026-12-06 seara (după răspunsul lui Daniel: 0 conversii OKX, IG 1 urmăritor, OKX deja în bio): prioritate pe creșterea Instagramului; pe IG caruselele ies doar ca REEL (make_reel.py); Instagram scris în bio-ul TikTok (opțiunea de legare nu există pe cont); OKX pe TikTok rămâne zero.
- 2026-12-13 (analiza săptămânală): E2 mituri și E1 cât costă devin reguli (mituri zilnic 12:00 TT, cât costă L/Mi/V/D 18:00); E3 Bitcoin în 60 de secunde oprit (439 < 500); om-băț mutat 08:00 → 10:00 (E4); pornite E5 sunet popular pe carusele TT (zile impare autoAddMusic) și E6 mituri numerotate cu teaser pentru a doua zi (țintă ≥ 10 urmăritori/zi fără știre); știrile de bursă americană fără nume mare nu mai ies; metrica principală devine urmăritori/zi.

## Praguri de urmăritori (TikTok + Instagram, separat)
Salutul echipei (Daniel + Claude): „👊📈 Simplu. Constant. Împreună.”
Nivele: 500 = Prima monedă · 1.000 = Pușculița · 5.000 = Fondul de urgență · 10.000 = Primul milion de pași · 50.000 = Dobânda compusă · 100.000 = Libertate financiară.
Când o sarcină (zilnică sau duminica) vede că un cont a trecut un prag nou (verifică în stats.md să nu fi fost deja sărbătorit):
1. Îi trimite lui Daniel salutul, nivelul atins și pragul următor.
2. Postează în aceeași zi un clip scurt de mulțumire (om-băț sau Mihai & Ana care sar în aer, cifra mare pe ecran, „Mulțumim! Următoarea oprire: <prag>”), cu întrebarea „Ce vrei să explicăm mai departe?”. Notează pragul în stats.md.
- 2026-12-20 (Daniel): minim 1 postare TikTok pe zi cu OKX, declarată (commercialContentThirdParty true + disclaimer), pe clipul de la 10:00; riscul de politică TikTok asumat de Daniel; oprire și notificare la orice ștergere, strike sau restricție.
