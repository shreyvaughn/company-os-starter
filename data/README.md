# Now: changing state

Catalog a source before using it: owner, location, permission, data as-of time, read time, expected freshness, and limitations. A manually supplied number is valid if labeled with its date. Never call a source live until a read succeeds. Keep fetched records, transcripts, and exports in ignored `data/local/`. The source catalog is `sources.example.yml` until you configure a real source.
