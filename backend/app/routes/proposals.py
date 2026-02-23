from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..db.database import get_db
from ..models.models import Proposal, User
from ..schemas.schemas import ProposalCreate, ProposalResponse, ProposalUpdate
from ..core.security import decode_token


router = APIRouter(prefix="/proposals", tags=["proposals"])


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


@router.get("/", response_model=List[ProposalResponse])
def list_proposals(
    db: Session = Depends(get_db),
    token: str = None,
    skip: int = 0,
    limit: int = 100
):
    """Get all proposals for the current user."""
    current_user = get_current_user(db, token)
    
    proposals = db.query(Proposal).filter(
        Proposal.user_id == current_user.id
    ).offset(skip).limit(limit).all()
    
    return proposals


@router.post("/", response_model=ProposalResponse, status_code=status.HTTP_201_CREATED)
def create_proposal(
    proposal: ProposalCreate,
    db: Session = Depends(get_db),
    token: str = None
):
    """Create a new proposal."""
    current_user = get_current_user(db, token)
    
    db_proposal = Proposal(
        user_id=current_user.id,
        **proposal.dict()
    )
    
    db.add(db_proposal)
    db.commit()
    db.refresh(db_proposal)
    return db_proposal


@router.get("/{proposal_id}", response_model=ProposalResponse)
def get_proposal(
    proposal_id: int,
    db: Session = Depends(get_db),
    token: str = None
):
    """Get a specific proposal by ID."""
    current_user = get_current_user(db, token)
    
    proposal = db.query(Proposal).filter(
        (Proposal.id == proposal_id) & (Proposal.user_id == current_user.id)
    ).first()
    
    if not proposal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Proposal not found"
        )
    
    return proposal


@router.put("/{proposal_id}", response_model=ProposalResponse)
def update_proposal(
    proposal_id: int,
    proposal_update: ProposalUpdate,
    db: Session = Depends(get_db),
    token: str = None
):
    """Update a proposal."""
    current_user = get_current_user(db, token)
    
    proposal = db.query(Proposal).filter(
        (Proposal.id == proposal_id) & (Proposal.user_id == current_user.id)
    ).first()
    
    if not proposal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Proposal not found"
        )
    
    # Update only provided fields
    update_data = proposal_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(proposal, field, value)
    
    db.commit()
    db.refresh(proposal)
    return proposal


@router.delete("/{proposal_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_proposal(
    proposal_id: int,
    db: Session = Depends(get_db),
    token: str = None
):
    """Delete a proposal."""
    current_user = get_current_user(db, token)
    
    proposal = db.query(Proposal).filter(
        (Proposal.id == proposal_id) & (Proposal.user_id == current_user.id)
    ).first()
    
    if not proposal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Proposal not found"
        )
    
    db.delete(proposal)
    db.commit()
    return None
