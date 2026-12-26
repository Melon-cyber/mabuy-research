# MaBuy Research

A preregistered test of simple trading rules on historical crypto perpetual-futures data. The rules, thresholds and wording of the possible outcomes were fixed before the evaluation data was scored.

This is a research record. It is **not** a trading product, not investment advice, and it makes no claim that any rule is profitable. Everything here is a simulation on historical data; no real money is traded.

Коротко по-русски: [README.ru.md](README.ru.md).

## Where the research stands (26 December 2026)

| Study | Question | Status |
|---|---|---|
| **RESEARCH-1** | Does any of 501 fixed rule variants, selected on 2020–2024, meet every gate on a sealed 2025–2026 period? | **Closed.** "No variant met the registered T/V selection criteria. H was not opened." On 2020–2023, 406 of the 501 variants were inconclusive because of gaps in the source data, and the other 95 missed other criteria. |
| **RESEARCH-1A** | The same search, with a new rule for trades that lack funding data. | **Inconclusive.** One finalist was selected. Neither of the two attempts on the sealed period produced a result that could be released, and the finalist's outcome there was never opened. |
| **RESEARCH-1B** | Does that one finalist (variant 267) meet every gate on a new period, November 2026 – April 2027? | **Protocol frozen 12 December 2026. No result yet.** Data collection is running and sealed, and the simulation engine is still being prepared. A result is not expected before mid-May 2027. |

So there is currently **no confirmed finding**. The 1A protocol requires this caveat next to its outcome:

> "RESEARCH-1A fixed its missing-funding scoring rule after seeing RESEARCH-1 T results. T and any subsequent V results serve as selection statistics. No study-specific V or H scoring output had been seen at rule freeze. Earlier team research covered BTC, ETH and SOL during both periods. Prospective validation is pending."

Details are in [RESULTS-1A.md](RESULTS-1A.md).

## How the method works

1. **Fixed catalogue.** 501 variants in 6 families: breakout, mean reversion, funding extremes, taker flow, cross-sectional ranking and time of day. No variant may be added or changed later. See [CATALOGUE.csv](RESEARCH-1/CATALOGUE.csv).
2. **Separate periods.** T (2020–2023) ranks the variants, V (2024) picks at most three finalists, and a sealed period evaluates them. H (2025-01 – 2026-10) was that period for RESEARCH-1 and 1A. P (2026-11 – 2027-04) replaces it in 1B.
3. **Point-in-time universe.** Up to 20 USDT perpetuals per month, chosen only from data available at that moment, including contracts that were later delisted.
4. **Costs.** Fees, slippage and actual funding payments are charged on every trade, with a second run at doubled fees and slippage.
5. **One formal test.** A block-bootstrap lower bound on the mean result per trade must be above zero. Four more gates check activity, higher costs, the result without BTC/ETH/SOL, and concentration in one contract or month.
6. **Two implementations.** A second implementation is written without reading the first one's code. The two must agree before a result is released.
7. **Outcome wording fixed in advance**, including the wording for "no pass" and "inconclusive".

The full rules are in [PROTOCOL.md](RESEARCH-1/PROTOCOL.md), then [RESEARCH-1A.md](RESEARCH-1/RESEARCH-1A.md) and [RESEARCH-1B.md](RESEARCH-1B/RESEARCH-1B.md), which list only what changed.

## Known weaknesses

- **Low power.** At a true edge of +0.10 R per trade and 200 independent trades, the formal test passes about 29 % of the time with one finalist (PROTOCOL §0). A non-pass is weak evidence against a small effect.
- **The 1B test is looser than its nominal 5 %.** On synthetic data with no edge, the 27-week version wrongly passes the formal test about 8–13 % of the time in most of the simulated cases (5.6–13.2 % across all of them). The rule was left unchanged, and these rates must be quoted next to the result. See [the calibration](RESEARCH-1B/calibration/CALIBRATION-P-W27.md).
- **Selection was not blind.** The rule that lets 1A select anything was written after seeing the 2020–2023 results.
- **Earlier exposure.** The team had already studied BTC, ETH and SOL during parts of T, V and H. [EXPOSURE.md](RESEARCH-1/EXPOSURE.md) lists what was seen, by whom, and what is unknown.
- **The release rule was relaxed for 1B** after a reporting mismatch stopped 1A. RESEARCH-1B §5 (D3) states what changed and why.
- **The second implementation is not fully independent.** In 1A it was aligned with the main engine in a few disputed places, using descriptions from the engine's authors. The [S5 report](RESEARCH-1/S5-REPORT-1A.md) lists them (in Russian).
- **Simplified execution.** Hourly bars cannot show spread, depth or latency, so nothing is claimed about real order sizes.
- **Gaps in the source data.** The public 2020–2023 archives have 600 internal gaps, 25,060 missing hours in total. See [the correction](RESEARCH-1/S1-RECEIPT-ADDENDUM-1.md) (in Russian).

## What the dates prove

The freeze dates are the project's own records. This repository was published **after** those freezes, so it cannot prove that the November and December 2026 texts existed on the dates they state. What an outsider can rely on is the publication date of this repository: the 1B protocol is public before its result exists. The first weeks of P had already passed by then.

## Who did the work

The project owner (GitHub: Melon-cyber) set the goals, ran the process and made every freeze and dispute decision; the documents call this role "CEO". The protocols, code and reviews were written by AI models, named in each document by role: Claude (author, data custodian, second implementation), Gemini (main engine), and GPT models "Sol" and "Astra" (independent reviewers). Reviews were done by a model from a different vendor than the author.

## Check it yourself

You need Python 3.10 or newer and nothing else:

```
python verify.py
```

It checks that:
- every published file matches [MANIFEST.json](MANIFEST.json);
- the frozen protocols and attachments match the SHA-256 values recorded in the freeze files;
- `make_catalogue.py` reproduces the 501-variant catalogue byte for byte;
- the bootstrap index files for V, H and P regenerate to their frozen SHA-256 values.

It does not rerun the study: the engine and the market data are not here.

## What is in the repository

| Path | Contents |
|---|---|
| `RESEARCH-1/` | Base protocol, catalogue, data specification, exposure register, data receipts, review dispositions, and everything for 1A: protocol, amendment and original reports |
| `RESEARCH-1B/` | The frozen 1B protocol, its bootstrap index and the calibration on synthetic data |
| `RESULTS-1A.md` | The 1A outcome in English |
| `MANIFEST.json` | For each project file: the SHA-256 of the original and of the public copy |

Some supporting documents are in Russian, the project's working language. They are published as written.

**Changed copies.** Four files differ from the originals. A local folder path, a cloud storage location, part of a private chat message, and some counts derived from sealed H outputs were removed. `MANIFEST.json` lists each change and gives the original SHA-256, so the freeze records can still be matched. The other files are byte-exact copies.

**Not published yet:** the simulation engine, the second implementation, the full T and V result tables, the run ledger and the decision log. The documents refer to these files, so some references lead nowhere for now.

**Sealed:** the outputs on H, the data collected for P, and the journal of a paper-trading bot that runs variant 267 forward during P. The bot's journal stays closed until the P result is released.

## Data and licence

Market data comes from Binance's public archives (`data.binance.vision`) and is not redistributed here. The contents of this repository are under the [MIT licence](LICENSE).
