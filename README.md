# Outage Union

Two alerts for the same outage can inflate a monthly downtime report. This offline tool combines overlapping and touching intervals per site, including reports from different time zones.

**[Try the interactive downtime calculator](https://olalondon1.github.io/outage-union/)** · Move the second alert to see which minutes overlap, then copy a link to your scenario. No installation or log upload required.

[Follow Olanrewaju on GitHub](https://github.com/olalondon1) for more offline Python tools for schools and community projects.

## Try it

From this folder with Python 3.10+ and no extra packages, run

    python3 app.py example.csv
    python3 -m unittest -v

The synthetic Lab example has three alerts. Two overlap by ten minutes, so the total is **50 minutes** across two outages. The longest lasts 45 minutes.

## Use your logs

Export a UTF-8 CSV with site, start and end columns as shown in example.csv. Include an ISO 8601 offset or Z on every timestamp. Use consistent site names. The tool sorts records in memory and rejects incomplete or reversed intervals.

Use a common reporting window when comparing sites. Clip events to that window first. Missing logs cannot establish uptime, and separate links at one site need distinct labels if you want per-link results.
