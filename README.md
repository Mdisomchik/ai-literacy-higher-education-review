# Replication package
Article: *Artificial Intelligence Literacy in Universities and the Institutional Capacity to Adapt Teaching: A Literature Review* (M. Capinus).

## Contents
- `AI_Literacy_Higher_Education_Article.docx` / `.pdf`: the article (IEEE Access template).
- `search_log.csv`: platform, date, exact query, filters and record counts for the nine platforms (summary of Table I; Consensus counts are tool-reported).
- `candidates_verified_48.csv`: the 48 verified candidates with the decision (included / excluded) and the reason.
- `corpus_references.csv`: the 30 core sources plus the two search tools, with DOI or URL.
- `make_figures.py`: draws Fig. 1 and Fig. 2 (Python, matplotlib).

## Repeating the search
1. Run each query in `search_log.csv` on its platform with the stated filters. Counts change over time, so compare against the recorded date.
2. Apply eligibility criteria (i)-(v) (Section III-C) and verify each candidate against Crossref or the publisher/repository record.
3. Compare the result with `candidates_verified_48.csv`.

Third-party full texts (including the Portuguese national report, DOI in the article) are not redistributed; retrieve them through the identifiers listed.
Licence for the files in this package: CC BY 4.0.
