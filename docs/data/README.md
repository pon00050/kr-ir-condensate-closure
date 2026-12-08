# Data

- `headline.csv`: every headline number and how it is computed.
- `knoc_crude_imports_by_country.csv`: the Korea National Oil Corporation's crude imports by country, 1980-2024,
  re-encoded from cp949 to UTF-8. Amounts are in thousand US dollars, although the source labels them as dollars.
- `comtrade_queries.csv`: the 22 UN Comtrade queries used, with addresses and response fingerprints as retrieved
  on 27 August 2026. The responses themselves are not redistributed here while permission is pending.
- `eia_quotes.csv`: the US Energy Information Administration sentences used, verbatim (one mis-encoded apostrophe
  repaired).

Recompute with `python3 code/verify_public.py --fetch` from the repository root (offline without `--fetch`).

Source credit: Korea National Oil Corporation; UN Comtrade Database, United Nations Statistics Division; U.S. Energy
Information Administration.
