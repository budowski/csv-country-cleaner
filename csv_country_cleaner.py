import sys
import csv
import io
from datetime import datetime, timedelta, timezone

input_data = sys.stdin.read()
reader = csv.DictReader(io.StringIO(input_data))

now = datetime.now(timezone.utc)
cutoff = now - timedelta(hours=10)

output = io.StringIO()
writer = csv.DictWriter(output, fieldnames=reader.fieldnames)
writer.writeheader()

for row in reader:
    try:
        dt_str = f"{row['date']} {row['time']}"
        dt = datetime.strptime(dt_str, "%d.%m.%Y %H:%M:%S").replace(tzinfo=timezone.utc)
        if dt >= cutoff:
            writer.writerow(row)
    except (ValueError, KeyError):
        continue

sys.stdout.buffer.write(output.getvalue().encode('utf-8-sig'))

