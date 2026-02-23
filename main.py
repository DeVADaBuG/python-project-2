import asyncio

async def fetch_page(url):
    print(f"Fetching {url}... done!")

async def main():
    urls = ['http://example.com', 'http://example.org']
    await asyncio.gather(*(fetch_page(u) for u in urls))

if __name__ == '__main__':
    asyncio.run(main())
