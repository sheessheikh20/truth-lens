from fastapi import APIRouter, HTTPException, status
from app.models.evidence import UserLogin, TokenResponse

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

DEMO_USER = {
    "email": "admin@evidence-x.local",
    "password": "admin123",
    "name": "Senior Forensic Analyst",
    "badgeId": "EVX-OFFICER-789",
    "agency": "Digital Crime Unit"
}

@router.post("/login", response_model=TokenResponse)
def login(credentials: UserLogin):
    if credentials.email == DEMO_USER["email"] and credentials.password == DEMO_USER["password"]:
        return {
            "access_token": "evx_demo_jwt_token_2026_investigator",
            "token_type": "bearer",
            "user": {
                "email": DEMO_USER["email"],
                "name": DEMO_USER["name"],
                "badgeId": DEMO_USER["badgeId"],
                "agency": DEMO_USER["agency"]
            }
        }
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials. Use admin@evidence-x.local / admin123"
    )
