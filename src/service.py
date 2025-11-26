import re
from sqlalchemy.ext.asyncio import AsyncSession

from src.database.crud import add_slug_to_database, get_long_url_by_slug_from_database
from src.exceptions import InvalidLongUrlError, NoLongUrlFoundError, SlugAlreadyExistsError
from src.shortener import generate_random_slug

async def validate_long_url(
    long_url: str,
):
    url_pattern = "^https?:\\/\\/(?:www\\.)?[-a-zA-Z0-9@:%._\\+~#=]{1,256}\\.[a-zA-Z0-9()]{1,6}\\b(?:[-a-zA-Z0-9()@:%_\\+.~#?&\\/=]*)$"
    # re.match(url_pattern, "https://uibakery.io") # Returns Match object
    # re.match(url_pattern, "https:/uibakery.io") # Returns None
    return re.match(url_pattern, long_url)

async def generate_short_url(
    session: AsyncSession,
    long_url: str,
    preferred_slug: str | None = None,
) -> str:
    async def _generate_slug_and_add_to_db() -> str:
        if preferred_slug:
            slug = preferred_slug
        else:
            slug = generate_random_slug()
        
        await add_slug_to_database(
            slug, long_url, session
        )
        return slug
    
    if not await validate_long_url(long_url= long_url):
        raise InvalidLongUrlError
    
    for attempt in range(5):
        try:
            slug = await _generate_slug_and_add_to_db()
            return slug
        except SlugAlreadyExistsError as ex:
            if attempt == 4:
                raise SlugAlreadyExistsError from ex
    return slug # type: ignore

async def get_url_by_slug(
    slug: str, 
    session: AsyncSession,
) -> str:
    long_url = await get_long_url_by_slug_from_database(slug, session)
    if not long_url:
        raise NoLongUrlFoundError()
    return long_url
