"""Resume metadados do PubMed (saída JSON salva): PMID, PMCID, ano, periódico, tipos, título. Sem resumos."""
import json, sys
d = json.load(open(sys.argv[1]))
for a in d['articles']:
    i = a['identifiers']; j = a.get('journal') or {}
    jt = (j.get('iso_abbreviation') or j.get('title') or '') if isinstance(j, dict) else str(j)
    print(i.get('pmid'), i.get('pmc') or '-', (a.get('publication_date') or {}).get('year'), jt[:24], '|',
          [t for t in (a.get('article_types') or []) if t in ('Randomized Controlled Trial', 'Clinical Trial', 'Letter', 'Comment', 'Review', 'Clinical Trial Protocol')], '|', a['title'][:105])
