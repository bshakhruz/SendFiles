# src/handlers/inline.py

import uuid
from aiogram import Router
from aiogram.types import (
    InlineQuery, 
    InlineQueryResultCachedDocument, 
    InlineQueryResultCachedPhoto, 
    InlineQueryResultCachedVideo
)
from src.storage import search_files

router = Router()

@router.inline_query()
async def inline_search(query: InlineQuery):
    user_id = query.from_user.id
    search_text = query.query.strip()
    
    # Fetch files from DB for this specific user
    files = await search_files(user_id, search_text)
    
    results = []
    
    # files is a list of tuples: (file_id, name, type)
    for f_id, f_name, f_type in files:
        if f_type == 'document':
            results.append(
                InlineQueryResultCachedDocument(
                    id=str(uuid.uuid4()),
                    title=f_name,
                    document_file_id=f_id,
                    description="📄 Document"
                )
            )
        elif f_type == 'photo':
            results.append(
                InlineQueryResultCachedPhoto(
                    id=str(uuid.uuid4()),
                    title=f_name,
                    photo_file_id=f_id,
                    description="🖼 Photo"
                )
            )
        elif f_type == 'video':
            results.append(
                InlineQueryResultCachedVideo(
                    id=str(uuid.uuid4()),
                    title=f_name,
                    video_file_id=f_id,
                    description="🎥 Video"
                )
            )
                
    await query.answer(results, cache_time=1, is_personal=True)