# Korea-Iran condensate closure, 2010-2020

How much of the oil South Korea bought from Iran before 2019 was condensate? Korea's own statutory oil statistics
put 2017 imports from Iran at **405,132 barrels a day**, matching customs records to 0.10% by value. Condensate was
**43.9%** of it in 2017 and 69-79% in 2018, and Korean statistics cannot measure condensate on their own.

**Site:** https://pon00050.github.io/kr-ir-condensate-closure/

## Check it

```
python code/verify_public.py --fetch
```

Standard library only. It checks every file against `SHA256SUMS.txt`, recomputes every number that rests on the KNOC
file in `data/`, and, with `--fetch`, downloads Korea's 22 UN Comtrade records onto your computer and recomputes the
customs checks. The Comtrade records are not redistributed here while permission to do so is pending.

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
