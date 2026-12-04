# Dataset Sources and Verification Notes

## Dataset provenance
The 49 question-and-answer pairs in `travel_dataset.csv` were prepared as an original educational prototype corpus. The CSV itself does not contain personal data.

**Overall verification status:** only the subset listed below has been checked against the cited pages. The presence of a URL in this file does not mean every dataset row has been independently verified. Do not describe all 49 Q&A pairs as verified until every row has a supporting source and review record.

## Starting points for source checking
Use the exact page that supports the claim, not only a website homepage:
- Tourism Malaysia: https://www.malaysia.travel/
- Malaysia Immigration Department: https://www.imi.gov.my/
- Malaysian Meteorological Department: https://www.met.gov.my/
- Ministry of Transport Malaysia: https://www.mot.gov.my/
- Rapid KL: https://myrapid.com.my/
- Official attraction websites and local authority pages for venue-specific information.

These are starting points for verification, not proof that every Q&A has been sourced.

## Kuala Lumpur subset verification — checked 4 December 2026

The following dataset entries were checked against official tourism, government, transport-operator or venue pages. The Tourism Malaysia Kuala Lumpur guide labels its visitor information as correct as of June 2026 and subject to change; that date is retained as a source limitation even though the page was checked again on 4 December 2026.

| CSV row | Dataset question / topic | Supporting source pages | What the pages support | Status / qualification |
|---:|---|---|---|---|
| 1 | Popular Kuala Lumpur attractions | https://www.malaysia.travel/explore/top-places-to-visit-in-kuala-lumpur | The guide lists Petronas Twin Towers / KLCC Park, KL Tower, Perdana Botanical Garden, Central Market, National Museum and Dataran Merdeka among Kuala Lumpur places of interest. | Supported as a non-ranked set of examples. The word “popular” is descriptive, not an official ranking. |
| 2 | Petronas Twin Towers visitor information | https://www.petronastwintowers.com.my/plan-your-visit/admission-ticketing/ ; https://www.petronastwintowers.com.my/plan-your-visit/getting-here/ | The operator's pages describe timed admission and Skybridge / Observation Deck visits, ticketing and ways to reach the venue. | Supported. Availability, hours and ticket prices are changeable; the answer correctly directs users to the official ticketing channel. |
| 3 | Getting around Kuala Lumpur | https://www.mot.gov.my/en/land/infrastructure/current-rail-services ; https://www.petronastwintowers.com.my/plan-your-visit/getting-here/ ; https://centralmarket.com.my/visit/ | The Ministry of Transport lists MRT, LRT, KTM Komuter and KL Monorail in the Klang Valley network. Venue pages give examples of Rapid KL / Go KL buses, taxi and e-hailing access around central Kuala Lumpur. | Supported as general modes, not as a claim that every mode serves every journey. Routes and services should be checked for the actual origin and destination. |
| 4 | Free activities in Kuala Lumpur | https://www.malaysia.travel/explore/top-places-to-visit-in-kuala-lumpur ; https://www.dbkl.gov.my/fasiliti-awam/taman-awam/taman-botani-perdana | Tourism Malaysia lists free entry for Perdana Botanical Garden and the Dataran Merdeka / Sultan Abdul Samad Building visit information. DBKL describes Taman Botani Perdana as a public park with jogging paths and recreation facilities. | Dataset answer revised to name Perdana Botanical Garden and Dataran Merdeka / Sultan Abdul Samad Building grounds rather than implying KLCC Park or all Central Market areas are confirmed free. Tourism Malaysia's visitor information is stated as correct as of June 2026; verify current access and closures with DBKL / venue. |
| 5 | Malaysian history in Kuala Lumpur | https://www.malaysia.travel/explore/top-places-to-visit-in-kuala-lumpur ; https://www.muziumnegara.gov.my/en/visiting-info | Tourism Malaysia describes the National Museum's historical galleries and identifies Dataran Merdeka / Sultan Abdul Samad Building as historical places. The National Museum's official page confirms visitor information and public access details. | Supported as suggested places to learn about history. Opening days, admission and visitor rules may change; check the museum's official page. |
| 32 | Public transport at Kuala Lumpur International Airport | https://www.kliaekspres.com/products-fares/klia-ekspres/ ; https://corporate.malaysiaairports.com.my/en/media-centre/news/1819 | ERL's official page documents KLIA Ekspres between KL Sentral and KLIA terminals. Malaysia Airports' 1 October 2026 update identifies KLIA Ekspres / KLIA Transit and e-hailing as options to reach KLIA Terminals 1 and 2. | Dataset answer revised to name the supported rail services and e-hailing. This check did not establish terminal-specific bus and taxi details, so those modes are not asserted in the answer. |
| 33 | Two-day Kuala Lumpur itinerary | https://www.malaysia.travel/explore/top-places-to-visit-in-kuala-lumpur ; https://centralmarket.com.my/visit/ ; https://klcctheplace.com.my/about-us/ | Official pages list the KLCC attractions and identify KLCC Park; Central Market states it is a five-minute walk from Merdeka Square. | Supported as a suggested grouping by area, not an official fixed itinerary or a guarantee of travel times between every stop. |
| 34 | Family-friendly Kuala Lumpur activities | https://klcctheplace.com.my/about-us/ ; https://www.dbkl.gov.my/fasiliti-awam/taman-awam/taman-botani-perdana | KLCC The Place describes the park's children's playground and wading pool, Aquaria KLCC and Petrosains. DBKL describes the Perdana Botanical Garden's family recreation facilities. | Dataset answer revised to name examples supported by venue / authority pages. Age suitability, access, tickets and hours must be checked with each venue. |

### Source-checking notes
- The Tourism Malaysia guide is useful for destination coverage, but its visitor-information sections explicitly say the information was correct as of June 2026 and may change. It is not treated as a live opening-hours or price feed.
- DBKL's current page for Taman Botani Perdana lists its public-park facilities and operating hours. Its hours differ from the older Tourism Malaysia visitor-information snippet; use DBKL for current park access information.
- The Ministry of Transport page supports the rail modes listed for the Klang Valley. For buses, taxis and e-hailing, the cited venue pages provide examples around KLCC / central KL; travellers must check the actual route.
- Malaysia Airports' cited October 2026 notice supports e-hailing and ERL options at KLIA. Bus and taxi arrangements were not independently documented in this subset review and are therefore not included in the revised airport answer.
- No claims are made here that all 49 dataset Q&A pairs have passed source verification.

## Melaka and Penang subset verification — checked 4 December 2026

The following records were checked against UNESCO, the official Tourism Melaka portal, the official Penang tourism portal (MyPenang), George Town World Heritage Incorporated (GTWHI), Penang Hill Corporation and Rapid Penang / MyRapid sources. This is a source check of the listed claims, not a guarantee that venues, services or schedules remain unchanged after the check date.

| CSV row | Dataset question / topic | Supporting source pages | What the pages support | Status / qualification |
|---:|---|---|---|---|
| 6 | What Melaka is known for | https://whc.unesco.org/en/list/1223 ; https://www.visitmelaka.com.my/index.php/culture-heritagemenu/history ; https://www.visitmelaka.com.my/index.php/culture-heritagemenu/heritage/46-jonker-walk | UNESCO describes Melaka's trading history and multicultural heritage. Tourism Melaka describes its historical attractions and Jonker Walk. | Supported as a general destination summary; not intended as an exhaustive list of all attractions. |
| 7 | Dutch Square / Stadthuys / Christ Church | https://www.visitmelaka.com.my/index.php/culture-heritagemenu/history ; https://www.malaysia.travel/explore/dutch-square | Tourism Melaka identifies the Stadthuys / Red Square and Christ Church as historic Melaka sites. Tourism Malaysia's Dutch Square guide identifies the square as a visitor area with historic buildings and places it opposite Jonker Street. | Supported. The dataset does not state current admission prices or opening hours; check the venue before visiting. |
| 8 | Jonker Street | https://www.visitmelaka.com.my/index.php/culture-heritagemenu/heritage/46-jonker-walk ; https://www.malaysia.travel/explore/melaka-after-dark-6-best-things-to-do-at-night | Tourism Melaka states that Jonker Walk's flea market operates Friday, Saturday and Sunday from 6pm to midnight, and describes the street's art galleries, antique shops and food outlets. | Dataset answer revised to state the specific official-published weekend schedule. Event schedules can change; reconfirm before travelling. |
| 9 | Kuala Lumpur to Melaka transport | https://www.transnasional.com.my/routes/bus-kuala-lumpur-to-malacca/ | The operator lists a coach service from TBS (Terminal Bersepadu Selatan) in Kuala Lumpur to Melaka Sentral. | Dataset answer revised to describe this as one coach option, not a guarantee of a departure on every date. Operator schedules, terminals and journey times can change. Private-car travel remains a general alternative, not a schedule claim. |
| 10 | Suggested duration for a Melaka visit | https://www.visitmelaka.com.my/index.php/culture-heritagemenu/history ; https://www.visitmelaka.com.my/index.php/culture-heritagemenu/heritage/46-jonker-walk | Official visitor pages identify a range of historic attractions and Jonker Walk experiences that can be grouped into a short visit. | The one- or two-day period is retained as flexible itinerary advice, not an official or independently measured required duration. |
| 11 | What Penang is best known for | https://whc.unesco.org/en/list/1223 ; https://gtwhi.com.my/about-us/george-town-unesco-world-heritage-site/ ; https://mypenang.gov.my/page.php?cTab=ec0080&id=WWV6MXdpeDhnNXphWGhDL1VZRmVZQT09&subid=ZHorMUxudjRGak5TOGdlMUpudElUdz09&subtext=food ; https://mypenang.gov.my/page.php?cTab=e96608&id=WmxLZlh6TTZVQ3RLbDRXdlUyRTlodz09&subid=NFFsNkVjR0crZ0ZkaVRORzJKYXIzZz09&subtext=street-art-1&thirdid=WmxLZlh6TTZVQ3RLbDRXdlUyRTlodz09&thirdtext=wall-murals-1 | UNESCO and GTWHI describe George Town's multicultural heritage, shophouses and religious buildings. MyPenang describes Penang's food culture and street-art scene. | Dataset answer revised to focus on the heritage, street-art and food features directly supported by these sources. It is a descriptive summary, not a ranking. |
| 12 | Things to see in George Town | https://mypenang.gov.my/view_itenary.php?id=THVMRHBRb2V2ODlQc3hRTEkvalB4QT09 ; https://gtwhi.com.my/our-work/buildings/ ; https://gtwhi.com.my/clan-jetties/ | MyPenang's official heritage trail includes historic sites, religious buildings, Armenian Street murals and Clan Jetties. GTWHI documents George Town's shophouses, places of worship, water villages and clan jetties. | Supported. Clan jetties and heritage streets are living neighbourhoods; the dataset's reminders to respect residents and private property should remain. |
| 13 | Getting around Penang without a car | https://mypenang.gov.my/uploads/downloads/Penang-Tourist-Map-EN_V01.pdf ; https://jp-web.myrapid.com.my/ | The official Penang tourist map gives Rapid Penang route examples to George Town heritage attractions, including Clan Jetties and Fort Cornwallis. MyRapid provides a Rapid Penang journey-planner option. | Dataset answer revised to focus on Rapid Penang buses and walking in the compact heritage area. The tourist-map bus table is Version V01Jan21 and says it is correct at time of printing; use the current journey planner for routes and service updates. No current bus frequency or fare is asserted. |
| 14 | Penang Hill and its funicular | https://penanghill.gov.my/index.php/en/tickets ; https://penanghill.gov.my/index.php/en/faq ; https://mypenang.gov.my/view_itenary.php?id=THVMRHBRb2V2ODlQc3hRTEkvalB4QT09 | Penang Hill Corporation describes the funicular, ticketing and operating information. Its FAQ states that funicular tickets do not include admission to privately managed attractions. MyPenang lists Penang Hill as part of its visitor itinerary / destination information. | Dataset answer revised to avoid asserting live service status or fixed prices. Check current operation, ticketing and attraction admission before travelling. |
| 15 | George Town street art | https://mypenang.gov.my/view_itenary.php?id=THVMRHBRb2V2ODlQc3hRTEkvalB4QT09 ; https://pegis.penang.gov.my/StoryMap/PenangStreetArt2/ | MyPenang's heritage trail describes murals and iron-rod caricature sculptures around Armenian Street. Penang's PeGIS StoryMap is specifically titled “Penang Street Art”. | Supported as a description of the street-art experience. Individual artworks can fade, move or change; the answer does not promise that every work remains at the same location. |
| 36 | Melaka local food | https://www.visitmelaka.com.my/index.php/lifestyles/food ; https://www.visitmelaka.com.my/index.php/lifestyles/food/106-chicken-rice-ball | Tourism Melaka describes Baba Nyonya cuisine and identifies chicken rice balls and cendol among local food offerings. | Supported as examples, not an exhaustive list. Food ingredients vary by vendor; retain the allergy / dietary caution. |

### Melaka and Penang source-checking notes
- UNESCO's World Heritage Centre describes Melaka and George Town as a jointly inscribed historic property whose value relates to trade, multicultural exchange, architecture and living heritage. It does not certify individual businesses, opening hours or current visitor services.
- Tourism Melaka's Jonker Walk page states Friday–Sunday, 6pm–midnight for the flea market. The answer is now explicit, but visitors should still check notices for temporary event changes.
- Transnasional is an operator source for one TBS–Melaka Sentral coach option. Its listed timetable is operational information and may vary by travel date.
- MyPenang's tourist-map bus information is Version V01Jan21 and explicitly says to check the operator for updated routes. It is used only to support the general existence of bus links to attractions; the MyRapid journey planner is provided for current route checks.
- Penang Hill's timetable and ticket prices can be revised by the operator. The dataset therefore recommends checking the official page instead of hard-coding a fare or service time.
- No claim is made here that every Melaka or Penang fact in the dataset has been verified, nor that all 49 dataset Q&A pairs have passed source verification.

## Existing verification log — other topics

| Dataset topic / question | Source URL recorded | Recorded access date | Note / follow-up |
|---|---|---|---|
| Melaka, Penang, Langkawi and Cameron Highlands destination facts | Not yet fully recorded | — | Verify each answer against the relevant local authority, destination operator or official tourism page. |
| Visa / entry requirements | https://www.imi.gov.my/ | — | Record the exact nationality-specific or general immigration page and date checked. |
| Weather and severe-weather guidance | https://www.met.gov.my/ | — | Verify general safety statements against current official advisories and keep forecast information out of static dataset claims. |
| Emergency number | https://www.malaysia.gov.my/ | — | Record the exact official emergency guidance page. |
| Other general travel, consumer and safety guidance | Not yet fully recorded | — | Add claim-level supporting URLs and access dates before marking these rows verified. |

## Verification log template for remaining records

| Dataset row / topic | Exact supporting page URL | Date checked | Claim supported | Correction / reviewer |
|---|---|---|---|---|
| | | | | |

## Responsible use
Do not present TravelMate as a live or authoritative source for schedules, current prices, opening hours, weather, ticket availability, visa decisions or emergency response. Users should confirm time-sensitive details through official providers and authorities.
