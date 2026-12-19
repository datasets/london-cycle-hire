London's public hire bikes had been ridden 156 million times by the end of November 2026, since the scheme opened on 30 July 2010. Use grew to a record 11.5 million hires in 2022, then fell by a quarter to 8.5 million in 2023; it has edged up since, to 9.1 million in 2025. This dataset gives the number of Santander Cycles hires (the bikes Londoners once called "Boris bikes") every day, month and year, from Transport for London via the London Datastore.

## What stands out

- **The busiest day was 9 July 2015**, a Tube strike, with 73,000 hires; the busiest month was July 2022, with 1.3 million.
- **2023 was the big drop**: 26% fewer hires than 2022, and the scheme has not regained its 2014-2022 level of about 10 million a year.
- **2026 was running slightly ahead of 2025** at the end of November: 8.6 million hires from January to November, against 8.5 million in the same months of 2025, even with three days in November recorded as zero.

## Data

- `data/daily.csv`: hires each day since 30 July 2010 (about 6,000 rows).
- `data/monthly.csv`: hires each month.
- `data/annual.csv`: hires each calendar year, with a flag for incomplete years (2010 and the current year).

TfL notes that since August 2017 daily figures can change slightly for about two weeks as delayed system events arrive, so the latest days may be revised. A few days are recorded as zero or close to zero (10-11 September 2022, 5 August 2025, 14-16 November 2026); they are kept as published and should be treated with care. The figures count hires, not riders: one person can make several hires a day.

## Source and licence

Transport for London, [Number of Bicycle Hires](https://data.london.gov.uk/dataset/number-of-bicycle-hires-2r84d), London Datastore. Published under the [Open Government Licence v2.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/2/), which allows copying, publishing and adaptation, including commercially, with attribution; we label the package CC-BY-4.0 to carry the attribution. Please credit Transport for London.

## Upkeep

Updated monthly. A scheduled job (`scripts/build.py`) finds the current workbook through the London Datastore API (its file name changes each month), rebuilds the three files and commits them when the data has changed, after a data check.
