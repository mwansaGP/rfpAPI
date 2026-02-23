from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..db.database import get_db
from ..models.models import Answer, User
from ..schemas.schemas import AnswerCreate, AnswerResponse, AnswerUpdate
from ..core.security import decode_token


router = APIRouter(prefix="/answers", tags=["answers"])


def get_current_user(db: Session = Depends(get_db), token: str = None) -> User:
    """Get current authenticated user from token."""
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    token_data = decode_token(token)
    if token_data is None or token_data.user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )

    user = db.query(User).filter(User.id == token_data.user_id).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user


@router.get("/", response_model=List[AnswerResponse])
def list_answers(
    db: Session = Depends(get_db),
    token: str = None,
    skip: int = 0,
    limit: int = 100,
    category: str = None
):
    """Get all answers in the user's library."""
    current_user = get_current_user(db, token)
    
    query = db.query(Answer).filter(Answer.user_id == current_user.id)
    
    if category:
        query = query.filter(Answer.category == category)
    
    answers = query.offset(skip).limit(limit).all()
    
    return answers


@router.post("/", response_model=AnswerResponse, status_code=status.HTTP_201_CREATED)
def create_answer(
    answer: AnswerCreate,
    db: Session = Depends(get_db),
    token: str = None
):
    """Create a new answer in the library."""
    current_user = get_current_user(db, token)
    
    db_answer = Answer(
        user_id=current_user.id,
        **answer.dict()
    )
    
    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)
    return db_answer


@router.get("/{answer_id}", response_model=AnswerResponse)
def get_answer(
    answer_id: int,
    db: Session = Depends(get_db),
    token: str = None
):
    """Get a specific answer by ID."""
    current_user = get_current_user(db, token)
    
    answer = db.query(Answer).filter(
        (Answer.id == answer_id) & (Answer.user_id == current_user.id)
    ).first()
    
    if not answer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Answer not found"
        )
    
    return answer


@router.put("/{answer_id}", response_model=AnswerResponse)
def update_answer(
    answer_id: int,
    answer_update: AnswerUpdate,
    db: Session = Depends(get_db),
    token: str = None
):
    """Update an answer."""
    current_user = get_current_user(db, token)
    
    answer = db.query(Answer).filter(
        (Answer.id == answer_id) & (Answer.user_id == current_user.id)
    ).first()
    
    if not answer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Answer not found"
        )
    
    # Update only provided fields
    update_data = answer_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(answer, field, value)
    
    db.commit()
    db.refresh(answer)
    return answer


@router.delete("/{answer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_answer(
    answer_id: int,
    db: Session = Depends(get_db),
    token: str = None
):
    """Delete an answer."""
    current_user = get_current_user(db, token)
    
    answer = db.query(Answer).filter(
        (Answer.id == answer_id) & (Answer.user_id == current_user.id)
    ).first()
    
    if not answer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Answer not found"
        )
    
    db.delete(answer)
    db.commit()
    return None
