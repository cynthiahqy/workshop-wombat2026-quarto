# Eurovision data dictionary

Data: [TidyTuesday, 17 May 2022](https://github.com/rfordatascience/tidytuesday/tree/main/data/2022/2022-05-17) (CC0). Contest results scraped from [eurovision.tv](https://eurovision.tv/); country-to-country votes from [data.world](https://data.world/datagraver/eurovision-song-contest-scores-1975-2019).

Scoring rules changed over time; semi-finals started in 2005.

## `eurovision.csv`: one row per entry per round, 1956–2022

| variable | class | description |
|:--|:--|:--|
| event | character | Event name, e.g. Helsinki 2007 |
| host_city | character | Host city, e.g. Helsinki |
| year | integer | Event year, e.g. 2007 |
| host_country | character | Host country, e.g. Finland |
| event_url | character | Link to event |
| section | character | Round: `final`, `grand-final`, `semi-final`, `first-semi-final`, `second-semi-final` |
| artist | character | Performer |
| song | character | Song title |
| artist_url | character | Link to performer bio |
| image_url | character | Link to performer image |
| artist_country | character | Country the entry represents, e.g. Austria |
| country_emoji | character | Emoji code for the country |
| running_order | integer | Running order |
| total_points | integer | Points |
| rank | integer | Rank, e.g. 2 |
| rank_ordinal | character | Rank, e.g. 2nd |
| qualified | logical | Qualified for the next round |
| winner | logical | Won the contest |

## `eurovision-votes.csv`: one row per vote, 1975–2022

| variable | class | description |
|:--|:--|:--|
| year | double | Year |
| semi_final | character | Round: `f` (final), `sf`, `sf1`, `sf2` (semi-finals) |
| edition | character | Year and round, e.g. `1975f` |
| jury_or_televoting | character | `J` (jury) or `T` (televote) |
| from_country | character | Country giving the points |
| to_country | character | Country receiving the points |
| points | double | Points |
| duplicate | character | `x` if the row is a duplicate |
