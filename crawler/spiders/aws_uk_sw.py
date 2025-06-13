# crawler/spiders/aws_uk_sw.py
import json, scrapy, urllib.parse as u

BASE = "https://amazon.jobs/en-gb/search.json"
PARAMS = {
    "result_limit": 50,                 # 100 is the max
    "category[]": ["software-development"],
    "normalized_country_code[]": ["GBR"],# ← UK filter that actually works
    "sort": "relevant",
}

def url(offset: int) -> str:
    return f"{BASE}?{u.urlencode(PARAMS | {'offset': offset}, doseq=True)}"

class AwsUkSoftwareSpider(scrapy.Spider):
    name = "aws_uk_software"
    custom_settings = {
        "DOWNLOAD_DELAY": 1,
        "FEEDS": {
            "aws_uk_software.jsonl": {
                "format": "jsonlines",
                "overwrite": True
            }
        },
        "ROBOTSTXT_OBEY": True,
    }


    async def start(self):
        yield scrapy.Request(url(0), cb_kwargs={"off": 0})

    def parse(self, response, off):
        data = json.loads(response.text)
        jobs = data.get("jobs") or data.get("hits") or []

        for j in jobs:
            jid = j["id"]                      # single reliable identifier
            yield {
                "id": j["id"], 
                "job_number": int(j["job_path"].split("/")[3]),  # 2824151
                "title":   j["title"],
                "team":    j.get("business_category") or j.get("team_name"),
                "loc":     j["location"],
                "date":    j.get("posted_date") or j.get("posting_date"),
                "url": f"https://www.amazon.jobs{j['job_path']}",  # ← use job_path
            }

        nxt = (data.get("content") or {}).get("pagination", {}).get("next_offset")
        if nxt is not None:
            yield scrapy.Request(url(nxt), cb_kwargs={"off": nxt})
