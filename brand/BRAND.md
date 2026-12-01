# Identitate vizuală: investește simplu

Folosește-o în toate postările (clipuri, caruseluri, benzi desenate). Abateri doar când tema o cere (ex. roșu pe o scenă de pierdere).

## Logo
Pătrat portocaliu rotunjit cu „is” alb + textul „investește **simplu**” („simplu” în portocaliu, Inter Black).
Apare automat: jos pe fiecare cadru din clipuri (engine/page.html, funcția brand()), sus-stânga pe fiecare slide din caruseluri (tools/render.py, tools/comic.py). O scenă poate avea "nobrand": true dacă se suprapune.

## Paletă
| Rol | Culoare | Hex |
|---|---|---|
| Fundal (semnătură) | Crem | #F3EFE6 |
| Text, contur om-băț | Cerneală | #141414 |
| Accent, cuvinte cheie, CTA | Portocaliu | #F08A00 |
| Câștig, economii, „bine” | Verde | #2F9E5B |
| Pierdere, datorii, „rău” | Roșu | #E23B3B |
| Copertă / kinetic | Noapte | #141414 (text crem, accent portocaliu) |
| Text secundar | Gri cald | #5B574F / #9A958A |
| Linii, separatoare | Nisip | #D6D0C2 |

Regula 60/30/10: 60% crem, 30% cerneală, 10% portocaliu. Verde și roșu doar pentru cifre cu sens (+/-).

## Tipografie
Inter. Titluri 800-900, tracking strâns (-2). Text 400-700. Un singur cuvânt-cheie pe titlu în portocaliu (`*cuvânt*` în engine, `<span class="accent">` în caruseluri).

## Ton
Direct, la persoana a II-a, ca un prieten care se pricepe la bani. Hook dureros, nu clickbait mincinos. Fără jargon. Întrebarea A/B/C/D la final, mereu.

## Elemente recurente
- Coperta: fundal Noapte, kicker portocaliu MAJUSCULE, 2-3 rânduri mari.
- Personajele fixe: omul-băț, Mihai & Ana, Ion & Maria.
- Final: cardul cu întrebarea A/B/C/D, bile portocalii.
