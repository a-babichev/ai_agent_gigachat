import aiohttp
import logging


CAT_URL = 'https://api.thecatapi.com/v1/images/search'
DOG_URL = 'https://api.thedogapi.com/v1/images/search'


async def get_random_image():
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(CAT_URL, timeout=5) as resp:
                data = await resp.json()
                return data[0]['url']
    except Exception as e:
        logging.error(e)

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(DOG_URL, timeout=5) as resp:
                data = await resp.json()
                return data[0]['url']
    except Exception:
        return None
