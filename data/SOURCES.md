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
