from dotenv import load_dotenv
import os
import asyncio
import aiohttp
import feedparser
from bs4 import BeautifulSoup


class FeedSubscriber:
    def __init__(self):
        self.etag = None
        self.last_modified = None

    async def _fetch_feed(self, session):
        FEED_URL = os.getenv("FEED_URL")
        headers = {}
        if self.etag:
            headers["If-None-Match"] = self.etag

        if self.last_modified:
            headers["If-Modified-Since"] = self.last_modified

        async with session.get(FEED_URL, headers=headers) as response:
            if response.status == 304:
                return None
            response.raise_for_status()
            self.etag = response.headers.get("ETag")
            self.last_modified = response.headers.get("Last-Modified")
            return await response.text()

    def _parse_summary(self, summary_html):
        soup = BeautifulSoup(summary_html, "html.parser")

        status_tag = soup.find("b")
        status = "Unknown"
        if status_tag and "Status:" in status_tag.text:
            status = status_tag.text.replace("Status:", "").strip()

        message = None

        for element in status_tag.next_siblings:
            if element.name == "br":
                continue

            text = str(element).strip()
            if text:
                message = BeautifulSoup(text, "html.parser").get_text(strip=True)
                break

        components = []
        for li in soup.find_all("li"):
            component_name = li.text.split("(")[0].strip()
            components.append(component_name)

        return {
            "status_label": status,
            "status_message": message,
            "affected_services": components,
        }

    def _parse_entries(self, entries):
        response = []
        for entry in entries:
            response.append(
                {
                    **self._parse_summary(entry.summary),
                    "updated_at": entry.updated
                }
            )
        return response

    def _extract_latest_event(self, feed_data):
        feed = feedparser.parse(feed_data)
        if not feed.entries:
            return None
        feed_entries = feed.entries
        return self._parse_entries(feed_entries)

    def _log_events(self, events):
        for event in events:
            updated_at = event["updated_at"]
            affected_services_combined = ", ".join(event["affected_services"])
            status_label = event["status_label"]
            status_msg = event["status_message"]
            print(f"[{updated_at}] Product: {affected_services_combined}")
            print(f"Status: {status_label}: {status_msg}")
            print()

    async def subscribe(self):
        CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", 300))
        async with aiohttp.ClientSession() as session:
            while True:
                feed_data = await self._fetch_feed(session)
                if feed_data:
                    latest_events = self._extract_latest_event(feed_data)
                    self._log_events(latest_events)
                await asyncio.sleep(CHECK_INTERVAL)


def main():
    load_dotenv()
    fd = FeedSubscriber()
    asyncio.run(fd.subscribe())


if __name__ == "__main__":
    main()
