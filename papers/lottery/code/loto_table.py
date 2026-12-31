"""Makes the table that first_analysis.py reads, from the lottery's own Loto files.
    python3 loto_table.py FOLDER_WITH_CSV > loto_france.tsv
    python3 first_analysis.py F loto_france.tsv
The table is the lottery's data: make your own copy and please don't pass it on."""
import sys
from recheck import load
print("date\tballs\tbonus\tb5\tn5\tb4\tn4\tb3\tn3\tb2\tn2\tbase")
for d in load(sys.argv[1]):
    r, w = d["right"], d["wrong"]
    print(d["day"], "-".join(map(str, d["balls"])), d["chance"], r[5], w[5], r[4], w[4], r[3], w[3], r[2], w[2], r["low"], sep="\t")
