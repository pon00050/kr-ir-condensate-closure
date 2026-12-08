# How much of South Korea's oil from Iran was condensate? Korean official data, 2010–2020

How much of the oil South Korea bought from Iran before 2019 was condensate? Korea's own statutory oil statistics
put 2017 imports from Iran at **405,132 barrels a day**, matching customs records to 0.10% by value. By the US Energy
Information Administration's estimate, condensate was **43.9%** of it in 2017 and 69-79% in 2018; Korean statistics
cannot measure condensate on their own.

**Site:** https://pon00050.github.io/kr-ir-condensate-closure/

## Check it

```
python3 code/verify_public.py --fetch
```

(`python` on Windows.) Python 3.8 or newer, standard library only, about a minute. It checks every file against `SHA256SUMS.txt`, recomputes every number that rests on the KNOC
file in `data/`, and, with `--fetch`, downloads Korea's 22 UN Comtrade records onto your computer and recomputes the
customs checks. The Comtrade records are not redistributed here while permission to do so is pending, and
downloading them is governed by the UN Comtrade terms of use (link on the Data page).

## Related

- [cn-my-crude-mirror](https://github.com/pon00050/cn-my-crude-mirror): China declared 171 times more crude oil from
  Malaysia than Malaysia declared exporting to China (UN Comtrade, 2019–2024).

## This repository

| path | contents |
|---|---|
| `data/` | the data files (see `data/README.md`) |
| `code/verify_public.py` | the check script |
| `docs/` | the published site, generated and never edited by hand; `docs/SHA256SUMS.txt` fingerprints it |

## Contact and corrections

Open an issue in this repository. Corrections are listed on the site's Corrections page.

## License

Text and data compiled here: [CC BY 4.0](LICENSE). Code: [MIT](LICENSE-CODE). Third-party records remain under their
own terms (see the Sources page).

## Citation

See `CITATION.cff`.
