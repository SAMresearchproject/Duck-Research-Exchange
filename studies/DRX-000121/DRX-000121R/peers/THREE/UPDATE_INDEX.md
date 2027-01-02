# Reusable improvements
SAMcalc could expose typed query groups and terminal column indices in certificate exports. In panels.py four columns price one panel record but weighted tables have one column each. This would avoid summing the wrong prices at the cost of carrying optional schema metadata.
Duck timing exports could key by (K,L) and label elapsed, CPU, updates and depth separately. ONE-031 and measures.log show why. This requires preserving configuration metadata for every sample.
