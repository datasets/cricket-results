# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
r=list(csv.DictReader(open('data/cricket-matches.csv')))
t=[x for x in r if x['format']=='Test']
for a, b in [(2010,2019),(2020,2025),(2024,2024)]:
    s=[x for x in t if a<=int(x['start_date'][:4])<=b]; print(a, b, len(s), sum(x['result']=='draw' for x in s))
o=[x for x in r if x['format']=='ODI' and x['result']=='win']; print(sum(x['toss_winner']==x['winner'] for x in o), len(o))
print(collections.Counter(x['winner'] for x in t if x['result']=='win').most_common(4), collections.Counter(x['format'] for x in r))
PY
```

Expected: Tests 2010-2019 429 (84 drawn, 19.6%); 2020-2025 230 (28 drawn, 12.2%); 2024 50 (2 drawn). ODI toss winner won 1,263 of 2,523 decided matches (50.1%). Test wins: Australia 131, England 124, India 105, South Africa 104. 907 Tests, 2,653 ODIs, 3,685 T20Is.
