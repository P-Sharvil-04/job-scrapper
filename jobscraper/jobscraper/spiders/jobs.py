import scrapy

class JobsSpider(scrapy.Spider):
    name = "jobs"
    start_urls = ["https://realpython.github.io/fake-jobs/"]

    def parse(self, response):
        jobs = response.css("div.card-content")

        for job in jobs:
            yield {
                "title": job.css("h2.title::text").get(),
                "company": job.css("h3.company::text").get(),
                "location": job.css("p.location::text").get(),
                "apply_link": job.css("a::attr(href)").get(),
            }