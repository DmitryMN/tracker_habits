from fastapi import APIRouter, Depends, HTTPException, Query

router = APIRouter()

@router.get('/habits')
async def fetch_habits():
    return {
        "message": "all habits!"
    }

@router.post('/habits')
async def create_habit():
    pass

@router.put('/habits')
async def update_habit():
    pass

@router.delete('/habits')
async def delete_habit():
    pass