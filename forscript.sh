for entry in $(get_monthly_dates "2025-09-30" "2026-10-01"); do
    # This won't work well — loses column separation
done   
while read -r month last_day year; do
    echo "Month: $month, Last Day: $last_day, Year: $year"
    # e.g. run_report "$year" "$month" "$last_day"
done < <(get_monthly_dates "2025-09-30" "2026-10-01")   
for entry in $(get_monthly_dates "2025-09-30" "2026-10-01"); do
    read -r month last_day year <<< "$entry"
    echo "$month $last_day $year"
done   
# Store results in an array
mapfile -t months < <(get_monthly_dates "2025-09-30" "2026-10-01")

#!/bin/bash

get_monthly_dates() {
    local start="$1"   # e.g. 2025-09-30
    local end="$2"     # e.g. 2026-10-01

    local start_epoch=$(date -d "$start" +%s)
    local end_epoch=$(date -d "$end" +%s)

    # Normalize to first of the month
    local current="${start:0:7}-01"

    while [ "$(date -d "$current" +%s)" -le "$end_epoch" ]; do
        local month=$(date -d "$current" +%m)
        local last_day=$(date -d "$current + 1 month - 1 day" +%d)
        local year=$(date -d "$current" +%Y)

        echo "$month $last_day $year"

        current=$(date -d "$current + 1 month" +%Y-%m-01)
    done
}

# Usage
get_monthly_dates "2025-09-30" "2026-10-01"   

for entry in "${months[@]}"; do
    read -r month last_day year <<< "$entry"
    echo "Report for $year-$month (through day $last_day)"
done   