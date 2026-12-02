# Project Scope and Requirements

## Project title
**TravelMate AI — Malaysia Travel & Tourism Chatbot**

## Problem statement
Travellers may need quick introductory guidance about Malaysian destinations, attractions, local activities and transport. Information can be scattered across different pages, and a static FAQ may not recognise different ways of phrasing a question. This project prototypes a conversational interface supported by a custom tourism Q&A dataset and generative AI.

## Objectives
1. Develop a user-friendly conversational interface for common travel questions about selected Malaysian destinations.
2. Construct a custom Q&A dataset and implement retrieval to find relevant travel references.
3. Integrate a generative AI model to produce natural-language responses grounded in retrieved references.
4. Evaluate the prototype using functional tests, retrieval probes and peer review.

## Intended users
People seeking introductory travel information for selected destinations in Malaysia.

## In-scope functions
- Ask travel questions using a web chat interface.
- Browse destination cards and supported starter questions.
- Retrieve information from the custom Q&A dataset.
- Generate an answer using Gemini and retrieved context when configured.
- Display a clear limitation when the requested live or unsupported information is unavailable.
- Submit optional experience feedback.

## Current dataset coverage
- Kuala Lumpur
- Melaka
- Penang
- Langkawi
- Cameron Highlands
- General Malaysia travel preparation, safety and responsible-tourism topics

Current dataset size: **49 Q&A pairs**.

## Out of scope
- Booking flights, hotels, tours or attraction tickets.
- Taking payments or handling financial transactions.
- Live ticket prices, weather, traffic, public transport arrivals or attraction operating status.
- Guaranteeing opening hours, entry eligibility or visa decisions.
- Emergency dispatch or replacing official emergency guidance.
- Claiming that all Malaysian destinations or all travel questions are covered.

## Assumptions and constraints
- Users have an internet connection to access the deployed application and external Gemini service.
- Gemini use depends on a valid API key, an available model and applicable usage limits.
- Retrieval depends on the dataset content and lexical similarity.
- The dataset is a prototype resource and needs ongoing source verification.

## Success criteria
The prototype is considered functionally demonstrated when:
1. The frontend loads and communicates with the API.
2. Supported dataset questions return relevant answers.
3. Gemini generation works when enabled, or the system clearly identifies dataset-only mode.
4. Empty/invalid requests do not crash the application.
5. Automated tests and a frontend production build complete successfully.
6. Peer review and demonstration evidence are collected and reported honestly.
