import httpx
from fastapi import APIRouter, status, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from wing.definitions import definitions
from wing.crud.translation import get_translation_by_word
from wing.db.session import get_session
from wing.dictionary import find_translations
from wing.models.translation import Translation

router = APIRouter(
    prefix="/translation",
    tags=["translation"],
)


class TranslationRequest(BaseModel):
    source_language: str = Field(min_length=1)
    destination_language: str = Field(min_length=1)
    phrase: str = Field(min_length=1)


class TranslationResponse(BaseModel):
    translation: str


@router.post(
    "/translate",
    summary="Translate a phrase using the local model",
    response_model=TranslationResponse,
)
async def translate_route(request: TranslationRequest) -> TranslationResponse:
    prompt = (
        f"Translate the following text from {request.source_language} into "
        f"{request.destination_language}. Reply with only the translation.\n\n"
        f"Text:\n{request.phrase}"
    )
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                "http://127.0.0.1:8081/v1/chat/completions",
                json={
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0,
                    "max_tokens": 200,
                },
            )
            response.raise_for_status()
            translation = response.json()["choices"][0]["message"]["content"]
            if not isinstance(translation, str) or not translation.strip():
                raise ValueError("Empty translation")
    except (httpx.HTTPError, ValueError, KeyError, IndexError, TypeError) as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Translation service unavailable or returned an invalid response.",
        ) from exc
    return TranslationResponse(translation=translation.strip())


@router.get(
    "/find/{word_str}",
    summary="Get word translation from database table",
    status_code=status.HTTP_200_OK,
    response_model=Translation,
)
async def get_translation_route(
    word_str: str, db: AsyncSession = Depends(get_session)
) -> Translation:
    translation = await get_translation_by_word(session=db, word_str=word_str)
    if not translation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Translation not found in database."
        )
    return translation


@router.get(
    "/dict/{word_str}",
    summary="Find word in external dictionary pl-en DICT",
    status_code=status.HTTP_200_OK,
    response_model=Translation,
)
async def find_translations_route(word_str: str) -> Translation:
    translation_str = await find_translations(word=word_str)
    if not translation_str:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Translation not found in external dictionary.",
        )
    return Translation(word=word_str, definition=translation_str)

@router.get(
    "/synsets/{word_str}",
    summary="Find synsets for the word",
    status_code=status.HTTP_200_OK,
    response_model=dict,
)
async def find_synset_route(word_str: str) -> dict:
    return definitions.search_in_nltk(word_str)
