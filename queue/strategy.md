# Strategie @investeste.simplu (citește-o la fiecare rulare; are prioritate peste prompt când se contrazic)
Obiectiv: peste 100.000 de urmăritori și engagement real (like, comentarii, distribuiri, salvări). Daniel a dat mână liberă la tot.
Se actualizează în fiecare duminică de sarcina de analiză săptămânală, pe baza queue/stats.md.
Ultima analiză: 2026-12-27 (vezi „Program de postare”, „Ce știm”, „Experimente active”, „Istoric decizii”).

## Reguli fixe de la Daniel
- Fața lui Daniel NU apare niciodată (fără video cu el, fără poze). Orice altceva îl poate ajuta: cere-i clar ce îți trebuie.
- Parteneriat OKX: conversiile pe link-ul din bio (https://my.okx.com/join/40388508) contează la fel de mult ca urmăritorii.
- OKX PE TIKTOK, ZILNIC (decizia lui Daniel, 20 dec 2026; are prioritate peste orice regulă mai veche despre „TikTok curat”, inclusiv peste secțiunea din 4 dec și peste analiza săptămânală): minim 1 postare pe zi pe TikTok conține OKX. Daniel știe că politica TikTok (Branded Content) interzice promovarea crypto și că riscul e distribuție limitată, ștergerea postării sau restricții pe cont; și-l asumă.
  - Care postare: postarea de la 10:00, varianta COMPLETĂ cu OKX, aceeași ca pe Instagram. De pe 28 dec slotul de 10:00 e „MIT DESPRE INVESTIȚII” (experiment E10, înlocuiește TOP 3): TT carusel cu slide-ul OKX + disclaimer ca ultim slide înainte de întrebare, IG REEL din aceleași slide-uri (make_reel.py). Nu mai faci variantă tt fără slide-ul OKX pentru postarea asta. Celelalte postări TT ale zilei rămân fără OKX (mitul de la 12:00, dilema de la 15:00 și caruselele de seară nu se riscă).
  - Mereu declarat, niciodată ascuns: tiktokData.commercialContentThirdParty = true, disclaimer pe scena/slide-ul OKX („Colaborare cu OKX. Bonus de până la 400 € pentru conturi noi, se aplică condiții. Crypto e volatil, poți pierde bani. Nu e sfat financiar.”) și în caption înainte de hashtag-uri („Colaborare cu OKX. Crypto e volatil, poți pierde bani. Nu e sfat financiar.”). Fără OKX strecurat nedeclarat, fără trucuri de evitare a detecției (litere schimbate, „O-K-X”, emoji în loc de nume).
  - OKX tot după valoare (educație întâi, OKX în ultimele ~10 secunde), cu „întâi fondul de urgență” și „doar bani de care nu ai nevoie luna asta”. Fără promisiuni de câștig.
  - Link (decizia lui Daniel, 28 dec 2026): contul TikTok are acum link în bio. Pe TikTok scrii direct „Link în bio” (pe slide: „OKX: link în bio”, în caption: „Link-ul OKX e în bio.”). NU mai scrii „în bio pe Instagram” sau „@investeste.simplu” ca trimitere spre Instagram, nici în caption, nici pe slide-uri.
  - Măsurare: în log „test: TT-OKX”; în stats compari views-urile postării TT-OKX cu mediana caruselelor TT fără OKX (894 în 21-26 dec; TT-OKX a avut 733, adică 82%, deasupra pragului). Dacă TT-OKX stă 7 zile sub 60% din mediana caruselelor fără OKX (acum sub ~535), îi spui lui Daniel cifrele în raportul de duminică; decide el. Dacă TikTok șterge o postare, dă avertisment/strike sau restricționează contul, NU mai pui OKX pe TikTok și îi trimiți imediat notificare lui Daniel cu ce s-a întâmplat; decide el mai departe.

## PROGRAM DE POSTARE (analiza din 27 dec 2026, valabil de pe 28 dec; are prioritate peste orele 08:00/12:00/19:00 din promptul sarcinii și de mai jos)
Ore (Europe/Bucharest). Minim 1 oră între postări pe aceeași rețea (regula 1 de mai jos rămâne). 4 postări fixe pe TikTok (E11), 3 pe Instagram.
- 10:00 · „MIT DESPRE INVESTIȚII” (experiment E10, înlocuiește TOP 3), TT carusel + IG REEL, ambele CU OKX (singura postare cu OKX din zi pe ambele rețele, vezi „OKX pe TikTok, zilnic”). Același șablon ca miturile de la 12:00 (slide 1 = mitul între ghilimele, eticheta „MITUL #N”, numerotare comună cu 12:00), dar doar mituri despre investiții, unde OKX vine natural după răspuns: „Ca să cumperi Bitcoin îți trebuie 1 Bitcoin întreg”, „Crypto e doar pentru hackeri și tineri”, „Dacă investești 100 lei pe lună nu se vede nimic”, „Acțiunile Nvidia/Google sunt doar pentru americani”, „Dacă Bitcoin a scăzut, e prea târziu”, „Investițiile sunt doar pentru cine are 10.000 lei”. Mereu: întâi fondul de urgență, doar bani de care nu ai nevoie luna asta, acțiunile tokenizate urmăresc prețul, nu dau drepturi de acționar, MiCA doar pentru crypto, fără promisiuni de câștig. TOP 3 NU mai iese: a fost cea mai slabă postare TT în 6 zile din 6 (mediana 733 vs 962 la mituri).
- 12:00 · TikTok: carusel „MITURI DESPRE BANI” (bancă, stat, ANAF, executor, credit, salariu), regulă, fără OKX. Cel mai bun format al contului: mediana 962, cea mai bună postare a zilei în 5 zile din 5. Instagram: Mihai & Ana REEL zilnic (mediana IG 5,5, tot cel mai bun format de pe IG).
- 15:00 · DOAR TikTok: „DILEMA ZILEI” (experiment E11, al 4-lea slot, format nou), fără OKX, autoAddMusic = true. Carusel: slide 1 o alegere de bani pe care o are toată lumea, cu cifre („Ai 5.000 lei. Plătești creditul mai repede sau îi pui deoparte?”), slide 2 varianta A, slide 3 varianta B, slide 4 „Scrie A sau B înainte să dai mai departe”, slide 5-6 răspunsul cu calcul (Python) și sursa, slide 7 „depinde de” (cazul în care răspunsul se schimbă), slide 8 întrebarea „Tu ce alegeai? A sau B 👇”. Pe IG nu iese (IG rămâne la 3).
- 18:00 · bandă desenată Ion & Maria marți, joi, sâmbătă și duminică (regulă, E8 câștigat); carusel „CÂT COSTĂ DE FAPT” luni, miercuri, vineri.
- ȘTIRE MARE: oricând, inclusiv noaptea, în 1-2 ore de la eveniment, după testul „nume mare sau cifră uriașă ȘI o caută oamenii azi”. Bursa americană nu trece testul pentru publicul nostru (Wall Street -3%: 131). Bitcoin și numele uriașe da. Știrile „de hârtie” (salariul minim din iulie 2027: 310, 0 like) nu. Dacă nu e nicio știre care trece testul, nu forța una.
- Sunet: REGULĂ de pe 21 dec, TOATE caruselele TT ies cu tiktokData.autoAddMusic = true (E5 câștigat: mediana 359 vs 316, +14%, fără niciun cost). Nu mai alternezi zilele.
- 4 postări fixe pe TikTok de pe 28 dec (E11): de pe 20 dec fiecare carusel ia sigur ~550-1.150 views (17 din 17 peste 540), deci un slot în plus aduce ~800 views în plus pe zi. Pe 13-19 dec, la mediana 302, al 4-lea slot nu merita; acum merită testat.
- PUBLICARE (regulă de pe 28 dec, după 2 eșecuri în 2 zile): pe TikTok slide-urile caruselului se trimit DOAR ca JPEG (PNG a dat eroare pe 25 dec; photo_pull_failed pe 26 dec). La fiecare rulare, sarcina zilnică verifică în getScheduledPosts postările din ziua anterioară; ce n-a ieșit se reia în aceeași zi, la primul slot liber cu 1 oră distanță (nu în locul unei postări noi).
- Sărbători (31 dec-1 ian): program normal, aceleași ore. Metricool arată weekendul și sărbătorile ~40% mai slabe; nu adăugăm și nu tăiem postări.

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

## Ce știm (analiza 27 dec 2026, postările din 21-26 dec, 17 TT + 19 IG REEL, sursa Metricool)
- Urmăritori TikTok: 680 → 691 (+11 în 21-26 dec). Pe zile: 0, +2, +1, 0, +5, +3. Instagram: 2 → 2 (0, a treia săptămână la rând). Conversii OKX: necunoscute din 6 dec (0 atunci).
- Distribuția TT s-a triplat: 14.041 views pe 17 postări, mediana 791 (față de 302 în 13-19 dec), toate 17 peste 540. Dar conversia în follow a scăzut: 1 urmăritor la ~1.280 views (față de ~545). Problema numărul 1 e acum DOAR views → follow și engagement.
- Engagement aproape zero: 91 like (0,65% din views), 3 comentarii, 4 distribuiri pe 14.041 views. Salvările nu sunt raportate de Metricool pentru cont (câmp gol, nu zero).
- Mediană TT pe format (21-26 dec): mituri 962 (n=5: 787, 895, 1.038, 962, 1.147) · cât costă 878 (n=2: 831, 925) · Ion & Maria 830 (n=4: 894, 869, 791, 542) · TOP 3 cu OKX 733 (n=6: 740, 787, 726, 746, 723, 638). Mitul a fost cea mai bună postare în fiecare zi în care a ieșit (5/5); TOP 3 cea mai slabă în fiecare zi (6/6).
- Pe oră (formatul e legat de oră): 10:00 (TOP 3) 733 · 12:00 (mit) 962 · 18:00 850. Metricool best time TT 28 dec-3 ian: 10:00 > 18:00 > 12:00 luni-vineri (1.089-1.471), 16:00-17:00 al patrulea vârf (~900-1.120), sâmbătă/duminică ~40% mai slab. IG: 10-12, apoi 18.
- TT-OKX: 733 vs 894 mediana caruselelor fără OKX (82%). OKX declarat nu taie vizibil distribuția; nicio ștergere sau avertisment. Dar nici nu aduce follow sau comentarii.
- Variante de test: F și Q sunt închise din 6 dec (F-final la carusel, Q-deschisă); săptămâna asta întrebarea finală a fost „un cuvânt / un număr / DA-NU”: tot 0-2 comentarii pe postare, deci forma întrebării nu e pârghia. IG: doar REEL (TRIAL_REEL indisponibil sub pragul de urmăritori).
- IG REEL: 182 views pe 19 reel-uri, mediana 3, 1 like, 0 salvări. Singurul vârf: Mihai & Ana colindătorii 115 (21 dec). Restul 0-19.
- Ce rupe: o frică despre banii tăi pe care o are toată lumea (ANAF ia 70% 1.147, banca te taxează la rambursare 1.038, executorul îți ia tot salariul 962), demontată cu articolul de lege. Ce merge mai slab: liste „TOP 3” și știri de calendar (1 ianuarie 723, investiții 638).
- E9 „partea 2”: mitul #13 p2 895 (originalul 1.389), Ion & Maria p2 894; zilele lor au adus 0 și +2 urmăritori. Continuarea nu dublează nici views, nici follow.
- Eșecuri de publicare: mitul #19 (26 dec) și caruselul de Crăciun pe TT (25 dec) nu au ieșit. Ziua fără mit (26 dec) a făcut 1.180 views în total, jumătate din media zilelor cu mit (~2.570).

## Ce știam (analiza 20 dec 2026, postările din 13-19 dec, 22 TT + 22 IG REEL, sursa Metricool; păstrat pentru comparație)
- Urmăritori TikTok: 663 → 677 (+14 în 13-19 dec). Pe zile: +4, +2, +2, +1, +1, 0, +4. Cea mai slabă săptămână din decembrie (față de +86 în 7-12 dec, din care +59 de la Bitcoin 42k). Problema numărul 1 rămâne views → follow: 7.632 views, 14 urmăritori (1 la ~545 views).
- Urmăritori Instagram: 2 → 2 (0). IG REEL: 84 views în total pe 22 de reel-uri, mediana 2, 0 like, 0 salvări. Mihai & Ana mediana 8 (11, 6, 8, 0, 9, 9, 1), restul mediana 2. Conversii OKX: 0 la ultima cifră de la Daniel (6 dec).
- TT: 7.632 views, mediana 302 (față de 278), 82 like, 2 comentarii, 2 distribuiri. Salvările nu sunt raportate de Metricool pentru cont. Engagementul a scăzut (comentarii 9 → 2, distribuiri 11 → 2): postările sunt văzute, dar nu provoacă reacții.
- Mediană TT pe format (13-19 dec): Ion & Maria 371 (n=3: 294, 371, 861) · mituri 359 (n=7: 491, 404, 486, 341, 359, 253, 315; în scădere față de 408) · cât costă 317 (n=4: 462, 290, 256, 344) · știre 310 (n=1) · om-băț 260 (n=7: 265, 231, 229, 260, 282, 268, 260).
- Carusel (PHOTO) vs clip (VIDEO) pe TT: mediana 344 vs 260. Toate cele 7 clipuri om-băț sub mediana contului; 13 din 15 carusele peste 290.
- Pe oră (formatul e legat de oră): 10:00 (om-băț) 260 · 12:00 (mituri) 359 · 18:00 (cât costă / Ion & Maria) 344. Metricool best time TT pentru 21-27 dec: 10:00 > 18:00 > 12:00 luni-vineri (1.089-1.471), sâmbătă/duminică ~40% mai slab (816-852). IG: 10-12 cel mai bun, apoi 18.
- Ce rupe: capcane de contract / bani pe care toată lumea îi pierde fără să știe (rate „fără dobândă” 861, Crăciunul cât costă 462, banca dă faliment 491, salariu mic 486). Ce nu rupe: taxe și scumpiri spuse ca știre (prima de Crăciun 268, apa +15,6% 260, motorina 282).
- Top 3 TT: Ion & Maria rate „fără dobândă” 861 · mit „banca dă faliment” 491 · mit „cu salariu mic nu are rost să economisești” 486. Zilele cu postări peste 450 (13 și 19 dec) au adus +4; restul 0-2.
- Comparat cu săptămâna 7-12 dec: mediana a urcat (278 → 302), dar fără vârfuri peste 1.000 și fără știre mare, deci și creșterea s-a oprit.

## Experimente închise pe 13 dec (devin reguli)
- E2 „Mituri despre bani”: CÂȘTIGĂ. Mediana 408 (țintă 150), dar comentarii doar la 1 din 6 (țintă 3 ratată). Devine format fix zilnic la 12:00 pe TT. Câștigă miturile cu o credință populară despre banii tăi (chirie, bursa cazinou, aur); pierd cele abstracte („îți trebuie mulți bani” 40).
- E1 „Cât costă de fapt”: CÂȘTIGĂ pe views (mediana 343, țintă 200), distribuiri sub țintă (0 vs 3). Devine regulă, 4 seri pe săptămână (L, Mi, V, D) la 18:00. Doar costuri pe care le are toată lumea (mașina 463 > fumat 222).
- E3 „Bitcoin în 60 de secunde”: OPRIT. 439 views, sub ținta 500, și publicul Bitcoin se ia doar cu știri reale. Bitcoin apare doar ca știre mare, după test.
- Știrile de bursă americană fără nume mare (Wall Street -3%: 131): nu mai ies ca știre; le folosim doar dacă trec testul (nume uriaș, cifră uriașă).
- Slotul de 08:00: închis, om-băț mutat la 10:00 (E4).
- Regula de pe 9 dec „OKX pe IG doar la clipul de dimineață” rămâne: OKX pe IG doar la postarea de la 10:00 (de pe 28 dec, mitul despre investiții, E10).

## Experimente închise pe 20 dec (devin reguli sau dispar)
- E4 „om-băț la 10:00”: PIERDUT. Mediana 260 (08:00 avea 241), sub ținta 300 și a doua săptămână sub mediana contului. Om-băț iese de pe TT și de pe IG de pe 21 dec; slotul de 10:00 devine carusel TOP 3 (E7). Clipul din 20 dec rămâne singurul punct TT-OKX pe om-băț.
- E5 „sunet popular”: CÂȘTIGAT pe direcție. S-sunet 359 vs S-fără 316 (+14%, ținta era +30%), dar și la mituri sunetul a câștigat (359 vs 341) și cea mai bună postare (861) a fost cu sunet. Cost zero, deci devine regulă: autoAddMusic = true pe toate caruselele TT.
- E6 „mituri ca serie numerotată cu teaser”: PIERDUT. Urmăritori pe zi 2, 2, 1, 1, 0, 4 (media 1,7), ținta era ≥ 10. Teaserul dispare, eticheta „MITUL #N” rămâne.

## Experimente închise pe 27 dec (devin reguli sau dispar)
- E7 „TOP 3” la 10:00 cu OKX: ținta (≥ 300) atinsă, mediana 733, deci OKX declarat nu taie distribuția și rămâne zilnic. Dar formatul TOP 3 a fost ultimul în fiecare zi (6/6), sub mituri (962), cât costă (878) și Ion & Maria (830). TOP 3 iese; slotul de 10:00 cu OKX trece pe formatul câștigător, mitul (E10).
- E8 „Ion & Maria 4 seri”: CÂȘTIGAT. Mediana 830 (țintă 350), 3 din 4 peste 790 (țintă ≥ 1 peste 600). Rămâne regulă: Ma, J, S, D. Cât costă L, Mi, V.
- E9 „partea 2”: PIERDUT. Mitul #13 p2 895 vs 1.389 originalul, Ion & Maria p2 894; zilele lor au adus 0 și +2 urmăritori (ținta ≥ 4). Fără continuări „partea 2” la postările obișnuite. O continuare rămâne permisă doar la știri mari (regula 2 din 5 dec).

## Experimente active (pornite 28 dec, se închid pe 3 ian 2027; notează în log „test: E10/E11/E12”, plus TT-OKX)
- E10 „Mit despre investiții” la 10:00 (TT + IG REEL, cu OKX; vezi programul). Întrebarea: TOP 3 era slab din cauza formatului sau din cauza OKX? Țintă: mediana TT ≥ 850 (aproape de mitul de la 12:00, 962). Dacă da, OKX nu era problema și mitul de investiții rămâne slotul OKX. Dacă stă sub 700 (nivelul TOP 3), problema e OKX/tema crypto, iar slotul de 10:00 trece pe un mit obișnuit cu OKX la final, iar lui Daniel îi arăți cifrele. Bonus de urmărit: comentariile la mit despre investiții (oamenii întreabă „de unde cumpăr?”).
- E11 „Dilema zilei” la 15:00, al 4-lea slot TT (vezi programul). Două întrebări: (1) format nou care provoacă comentarii, (2) mai mult volum aduce mai mulți urmăritori? Țintă: mediana ≥ 700 views ȘI ≥ 3 comentarii pe postare (acum 0-2), plus urmăritori pe zi ≥ 3 în medie (acum 1,8). Dacă views ≥ 700 dar fără comentarii, slotul de 15:00 rămâne, cu alt format (cât costă zilnic). Dacă views < 500, al 4-lea slot dispare.
- E12 „Follow cu motiv” pe TOATE caruselele TT: penultimul slide (înainte de întrebare) spune concret ce primește omul dacă dă follow, legat de postare, fără teaser pentru mâine (E6 a pierdut): „Încă 40 de mituri despre bani pe profil. Follow ca să nu crezi niciunul.” / „Follow: un calcul de bani pe zi, cu sursa.” Variază formularea; notează în log „test: E12”. Țintă: 1 urmăritor la ≤ 800 views pe săptămână (acum ~1.280). Dacă nu, slide-ul dispare și cerem lui Daniel fixarea manuală a celor mai bune 3 mituri pe profil.
- Continuă H (hook): toate hook-urile după regulile H-forte.

## Reguli de decizie
- Un experiment se închide după 7 zile sau ~15 postări; câștigătorul devine regulă, perdantul dispare. Fii ferm, pe mediană (nu pe medie, un vârf o strică).
- Dacă un format stă 2 săptămâni sub mediana contului (acum 791 TT), îl înlocuiești cu altul nou (POV, reacție la știre, comparații de prețuri, dilema). Un format care e ultimul în fiecare zi a săptămânii iese după o singură săptămână (TOP 3, 27 dec).
- Miturile nu se repetă: o listă de mituri folosite e în log; înainte de un mit nou verifici că nu s-a mai făcut în 60 de zile. Cele două sloturi de mit (10:00 investiții, 12:00 bani de zi cu zi) nu au aceeași temă în aceeași zi.
- Fără „partea 2” la postări obișnuite (E9 pierdut). O continuare doar la o știre mare, în 24-48h.
- Știrea mare are prioritate peste orice slot fix: dacă iese la sub 60 de minute de o postare programată, mută postarea programată cu 1 oră.
- Ora: dacă un slot are mediana sub 70 timp de 7 zile, îl muți pe următorul vârf Metricool (10, 12, 18).
- Metrica principală e urmăritori câștigați pe zi fără știre, nu views. Un format cu views bune care nu aduce follow nu primește mai multe sloturi.
- Temele câștigă când sunt bani pe care omul îi pierde fără să știe, dintr-o decizie pe care o ia toată lumea (contract, ofertă, mit). Taxele și scumpirile spuse ca știre stau la ~260-280: le folosești doar ca un punct într-o dilemă sau într-un mit, nu ca postare separată.
- Engagement: o postare cu ≥ 3 comentarii primește răspuns la comentarii de la Daniel (doar el poate, Metricool nu răspunde pe TT); formatul cu cele mai multe comentarii pe săptămână primește prioritate la ora cea mai bună (10:00).
- Instagram: cât timp mediana IG REEL e sub 10, nu investim efort nou acolo (fără variante speciale); IG primește aceleași postări ca REEL, Mihai & Ana rămâne zilnic. Dacă Daniel aprobă buget de promovare, se promovează doar reel-ul Mihai & Ana cu cele mai multe views din săptămână (fără OKX în reel-ul promovat).

## Istoric decizii
- 2026-12-06 (analiza săptămânală): închise F (follow mereu: F-final la carusel, F-mijloc la clip), Q (doar întrebare deschisă de opinie/pronostic, A/B/C/D oprit), IG-trial, mini-seriile Mihai & Ana pe TikTok. Mihai & Ana rămâne doar pe IG, zilnic 12:00. Slotul de seară mutat 19:00 → 18:00. Pornite E1 „Cât costă de fapt”, E2 „Mituri despre bani” (TT 12:00), E3 „Bitcoin în 60 de secunde” (luni 18:00). Fără al 4-lea slot fix; știrile mari rămân nelimitate.
- 2026-12-06 seara (după răspunsul lui Daniel: 0 conversii OKX, IG 1 urmăritor, OKX deja în bio): prioritate pe creșterea Instagramului; pe IG caruselele ies doar ca REEL (make_reel.py); Instagram scris în bio-ul TikTok (opțiunea de legare nu există pe cont); OKX pe TikTok rămâne zero.
- 2026-12-13 (analiza săptămânală): E2 mituri și E1 cât costă devin reguli (mituri zilnic 12:00 TT, cât costă L/Mi/V/D 18:00); E3 Bitcoin în 60 de secunde oprit (439 < 500); om-băț mutat 08:00 → 10:00 (E4); pornite E5 sunet popular pe carusele TT (zile impare autoAddMusic) și E6 mituri numerotate cu teaser pentru a doua zi (țintă ≥ 10 urmăritori/zi fără știre); știrile de bursă americană fără nume mare nu mai ies; metrica principală devine urmăritori/zi.
- 2026-12-20 (Daniel): minim 1 postare TikTok pe zi cu OKX, declarată (commercialContentThirdParty true + disclaimer), pe clipul de la 10:00; riscul de politică TikTok asumat de Daniel; oprire și notificare la orice ștergere, strike sau restricție.
- 2026-12-20 (analiza săptămânală): E4 pierdut, om-băț scos de pe TT și IG (260, a doua săptămână sub mediana 302); slotul de 10:00 devine carusel TOP 3 cu OKX pe ambele rețele (E7, poartă și TT-OKX zilnic); E5 câștigat, autoAddMusic = true pe toate caruselele TT; E6 pierdut, teaserul miturilor scos; Ion & Maria trece la 4 seri (E8, +duminica, cât costă L/Mi/V); pragul pentru continuare coborât la 2,5× mediana (E9, prima: rate fără dobândă partea 2, luni 21 dec 18:00).
- 2026-12-27 (analiza săptămânală): E7 închis, OKX declarat pe TT rămâne (733 = 82% din caruselele fără OKX), dar TOP 3 iese (ultimul în 6 zile din 6); slotul de 10:00 cu OKX devine „mit despre investiții” (E10, țintă ≥ 850); E8 câștigat, Ion & Maria rămâne Ma/J/S/D; E9 pierdut, fără „partea 2”; pornit al 4-lea slot TT la 15:00 cu formatul nou „Dilema zilei” (E11, țintă ≥ 700 views și ≥ 3 comentarii); slide „follow cu motiv” pe toate caruselele TT (E12, țintă 1 follow la ≤ 800 views); regulă nouă de publicare: doar JPEG pe TT și reluarea a ce n-a ieșit.

## Praguri de urmăritori (TikTok + Instagram, separat)
Salutul echipei (Daniel + Claude): „👊📈 Simplu. Constant. Împreună.”
Nivele: 500 = Prima monedă · 1.000 = Pușculița · 5.000 = Fondul de urgență · 10.000 = Primul milion de pași · 50.000 = Dobânda compusă · 100.000 = Libertate financiară.
Când o sarcină (zilnică sau duminica) vede că un cont a trecut un prag nou (verifică în stats.md să nu fi fost deja sărbătorit):
1. Îi trimite lui Daniel salutul, nivelul atins și pragul următor.
2. Postează în aceeași zi un clip scurt de mulțumire (om-băț sau Mihai & Ana care sar în aer, cifra mare pe ecran, „Mulțumim! Următoarea oprire: <prag>”), cu întrebarea „Ce vrei să explicăm mai departe?”. Notează pragul în stats.md.
