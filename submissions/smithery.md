# Smithery submission kit

TrustyData is an **already-hosted remote MCP server**. Smithery proxies to it
("bring your own hosting") — no `smithery.yaml`, no Smithery deployment.

## Steps

1. Go to **https://smithery.ai/new** and sign in with GitHub.
2. Enter the public server URL: `https://mcp.trustydata.app/mcp`
3. Smithery auto-scans the live server and detects the tools. It supports
   Streamable HTTP + OAuth, so the OAuth sign-in prompt is surfaced at connect time.
4. Fill the listing metadata using the copy below.

## Listing metadata

| Field | Value |
|---|---|
| **Display name** | TrustyData |
| **Server URL** | `https://mcp.trustydata.app/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth 2.1 — sign in with a TrustyData account |
| **Homepage** | https://trustydata.fr |
| **Documentation** | https://trustydata.fr/docs/ |
| **Repository** | https://github.com/htristram/trustydata-mcp-server |

**Tagline (short)**

> French addresses, routing, companies, catchment stats, email & phone checks (BAN, INSEE, OSM).

**Description (long)**

> TrustyData connects your LLM to authoritative French address data. Verify and
> normalize postal addresses against the official BAN reference, search addresses
> and communes by name / postal code / INSEE code, run proximity searches, and
> compute road routes or travel-time/distance matrices in France. Look up French
> companies and establishments in the SIRENE registry, and measure a catchment
> area — population, income, socio-professional profile, spending potential,
> DVF real-estate sale prices and the establishments already trading there, by
> activity, and the business failures there since 2017, of a
> drive-time or radius zone — or compare up to ten of them. Check whether an
> e-mail address can receive mail and what kind of address it is, without any
> connection to the mailbox, and whether a phone number fits the numbering plan
> of its country (ARCEP allocated ranges for French numbers) and looks made up,
> without ever calling the line. Data comes from
> official, regularly-updated open sources — BAN and INSEE for addresses and
> communes, SIRENE (INSEE) and RNE (INPI) for companies, INSEE Filosofi and
> census plus IGN contours for catchment areas, DGFiP DVF for real-estate prices, SIRENE again for the activity counts, BODACC (DILA) for the business failures, OpenStreetMap (ODbL) for routing. Results are authoritative: an empty
> result means no match, never a guess.

**Tags / categories**

```
address-validation, geocoding, france, routing, maps, data-quality,
ban, insee, openstreetmap, sirene, company-data, catchment-area,
email-verification, phone-verification
```

**Tools (auto-detected by Smithery; min plan for reference)**

| Tool | Description | Min plan |
|---|---|---|
| `verify_address` | Verify & normalize a French address against the BAN | Discovery |
| `search_address` | Autocomplete / search full addresses | Discovery |
| `get_address_details` | Full detail for a given address id | Discovery |
| `search_locality` | Search French communes / localities | Discovery |
| `search_nearby` | Proximity search around a point | Growth |
| `route_matrix` | Travel-time / distance matrix (car, foot, bike) | Growth |
| `compute_route` | Full road route between points (car, foot, bike) | Business |
| `search_company` | Search French companies & establishments in the SIRENE registry (name, SIREN/SIRET, activity, location) | Discovery (proximity search: Growth) |
| `get_company_details` | Full record of an establishment or company (identity, executives, finances, collective agreements — by plan) | Discovery |
| `verify_email` | Check whether an e-mail address can receive mail (domain, mail provider) and what kind of address it is (role, disposable, no-reply). Never tells whether the mailbox itself is in use: no connection is made to it | Starter |
| `verify_phone` | Check whether a phone number fits the numbering plan of its country (for French numbers, whether it sits in a range allocated by ARCEP) and whether it looks made up. Never calls the line, never tells whether it is in use, and names no operator or subscriber | Starter |
| `zone_stats` | Everything about a catchment area (drive time or radius): population, households, income, age & socio-professional profile, spending potential, DVF real-estate sale prices (5-year trend, vs. département) and activity counts by family, by establishment and by address (SIRENE, density per 10,000 inhabitants, index vs. France or the dominant département), business failures and activity stops since 2017 (BODACC + SIRENE) — sub-families on request, plus a simplified outline of the area, shown as an interactive map in Claude and ChatGPT (other assistants can draw it themselves) | Growth, or Pass Zones (15-day, €30 excl. VAT) |
| `zone_compare` | Compare 2–10 catchment areas: exclusive population, pairwise overlaps, ranking — each with its population, income, socio-professional and real-estate profile; activity counts and business failures (BODACC + SIRENE) for the activity families you name, plus a simplified outline of each area, shown as an interactive map in Claude and ChatGPT (other assistants can draw them themselves) | Growth, or Pass Zones (15-day, €30 excl. VAT) |

**Example prompts**

```
Vérifie et normalise cette adresse : "1 rue de Rivol 75001 Pari"
Quelle est la population de la commune de Bourg-en-Bresse ?
Trouve les adresses proches du 2 avenue de la Gare à Annecy.
Calcule l'itinéraire routier entre Lyon Part-Dieu et l'aéroport Saint-Exupéry.
Trouve les entreprises de plomberie à Annecy et donne-moi la fiche du premier établissement.
Le numéro 06 12 34 56 78 entre-t-il dans le plan de numérotation français, et a-t-il l'air fabriqué ?
Combien de personnes habitent à 15 minutes en voiture du 1 rue Scribe, 75009 Paris ?
```

## Optional — richer auto-metadata

Smithery (and other crawlers) can read an optional **server card** at
`https://mcp.trustydata.app/.well-known/mcp/server-card.json`. If we want full
control over the scanned metadata (title, description, icon, links), expose that
file from the MCP host. Not required — the live scan already extracts the tools.
