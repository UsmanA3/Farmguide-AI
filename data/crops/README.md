# Crop guide files

One JSON file per crop, written by the Product team (issue #9: maize, rice, groundnut).
The backend reads these files and gives the matching crop to MiniCPM5-2B as its only source of facts.

## Fields

| Field | Meaning |
| --- | --- |
| crop | Crop name |
| zones | Agro-ecological zones the source covers |
| planting_window | List of {zone, window} entries |
| planting_rule | Plain-language planting rule from the source |
| harvest_window | Days to maturity and signs of readiness |
| soil | Soil, rainfall and temperature needs |
| season | Rainy or dry season and region |
| spacing_seed_rate | Spacing, seed rate and seeds per hole |
| fertilizer | Rates and timing exactly as the source states them |
| pests | Main pests and diseases and the general control approach (no chemical doses) |
| yield | Typical and improved yields |
| safety_note | Text the app must show for chemical-related answers |
| source | Title, authors, publisher, year, link |
| source_pages | Page or section for each field, so every value can be checked |
| not_stated_in_source | Things the source does not say. The app must answer "information unavailable" for these, never guess |
| verification | status ("drafted" or "checked"), checked_by, checked_on |

## Rules

1. Every value comes from the cited source. If the source does not give a value, it is listed in `not_stated_in_source` and left out.
2. Pesticide product names and doses are left out on purpose (acceptance test AT-08).
3. Fertilizer figures are copied as the source states them. Section 3.2 of the product definition says exact quantities need a validated basis, so Hussaini should confirm that these guides count.
4. A file is only "checked" once Hussaini has compared each value and page number with the source.
