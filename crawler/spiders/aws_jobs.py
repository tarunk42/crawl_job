import json, scrapy, urllib.parse

BASE = "https://www.amazon.jobs/en/search.json"
PARAMS = {"offset": 0, "result_limit": 50}

def build_url(offset: int) -> str:
    q = PARAMS | {"offset": offset}            # Python 3.9 dict merge
    return f"{BASE}?{urllib.parse.urlencode(q)}"

class AwsJobsSpider(scrapy.Spider):
    name = "aws_jobs"
    custom_settings = {
        "DOWNLOAD_DELAY": 1,
        "FEEDS": {"aws_jobs.jsonl": {"format": "jsonlines"}},
        "ROBOTSTXT_OBEY": True,                # flip to False if you have permission
    }

    # Scrapy ≥ 2.13 uses async start()
    async def start(self):
        yield scrapy.Request(build_url(0), cb_kwargs={"offset": 0})

    def parse(self, response, offset):
        data = json.loads(response.text)

        # ---------- 1️⃣  choose the non-empty list ----------
        results = data.get("jobs") or data.get("hits") or []
        for job in results:
            yield {
                "id": job.get("id") or job.get("job_id"),
                "title": job["title"],
                "team": job.get("business_category") or job.get("team_name"),
                "location": job["location"],
                "posted": job.get("posted_date") or job.get("posting_date"),
                "url": f"https://www.amazon.jobs/en/jobs/{job.get('id', job.get('job_id'))}",
            }

        # ---------- 2️⃣  follow pagination ----------
        # In the current API, paging data sits under content → {next_offset, total_hits, …}
        next_off = (data.get("content") or {}).get("next_offset")
        if next_off is not None:
            yield scrapy.Request(build_url(next_off), cb_kwargs={"offset": next_off})
