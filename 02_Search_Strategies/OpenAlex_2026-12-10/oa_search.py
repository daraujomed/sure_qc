import json, sys, urllib.request, urllib.parse, time
Q = {
 "Q1_single_reviewer_AI": '("single reviewer" OR "single-reviewer" OR "single screening" OR "one reviewer" OR "solo reviewer") AND ("large language model" OR GPT OR ChatGPT OR LLM OR "artificial intelligence" OR "machine learning")',
 "Q2_LLM_second_reviewer": '("second reviewer" OR "secondary reviewer" OR "independent reviewer" OR "replace" OR "replacing") AND ("large language model" OR GPT OR LLM) AND ("systematic review")',
 "Q3_LLM_screening": '("large language model" OR GPT OR LLM) AND ("title and abstract screening" OR "abstract screening" OR "citation screening")',
 "Q4_LLM_extraction": '("large language model" OR GPT OR LLM) AND ("data extraction") AND ("systematic review" OR "meta-analysis")',
 "Q5_LLM_RoB": '("large language model" OR GPT OR LLM) AND ("risk of bias" OR "RoB 2" OR "RoB2")',
 "Q6_name": '"SURE-QC"',
 "Q7_LLM_full_text_eligibility": '("large language model" OR GPT OR LLM) AND ("full-text screening" OR "full text screening" OR "full-text eligibility")',
}
for k,q in Q.items():
    params={"filter":f"title_and_abstract.search:{q},from_publication_date:2023-01-01","per-page":"50","sort":"relevance_score:desc","select":"id,doi,title,publication_year,primary_location,type,cited_by_count"}
    if k=="Q6_name": params["filter"]=f"title_and_abstract.search:{q}"
    url="https://api.openalex.org/works?"+urllib.parse.urlencode(params)
    for attempt in range(3):
        try:
            r=json.load(urllib.request.urlopen(url,timeout=60)); break
        except Exception as e:
            print(k,"err",e,file=sys.stderr); time.sleep(10)
    json.dump(r,open(f"oa/{k}.json","w"))
    print(f"### {k}: total={r['meta']['count']}")
    for w in r['results']:
        src=((w.get('primary_location') or {}).get('source') or {}).get('display_name')
        print(f"- {w['publication_year']} | {w['title']} | {src} | {w.get('doi')} | cit={w['cited_by_count']}")
    print()
