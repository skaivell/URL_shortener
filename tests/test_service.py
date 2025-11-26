from src.service import generate_short_url

async def test_generate_short_url(session):
    res = await generate_short_url(session, "https://goggle.com")
    assert type(res) is str
    assert len(res) == 6
    
    # hey -n 100 -c 10 https://localhost:8000/4Ads6R
    # uvicorn src.main:app --reload
    # uvicorn src.main:app --workers 2