from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from auth import hash_password, verify_password, create_token

from database import SessionLocal
from models import User

router = APIRouter()

templates = Jinja2Templates(directory="templates")


# DATABASE CONNECTION
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# LOGIN PAGE
@router.get("/", response_class=HTMLResponse)
def login_page(request: Request):

    return templates.TemplateResponse(
        "login.html",
        {"request": request}
    )


# REGISTER PAGE
@router.get("/register", response_class=HTMLResponse)
def register_page(request: Request):

    return templates.TemplateResponse(
        "register.html",
        {"request": request}
    )


@router.post("/register")
def register(
    username: str = Form(...),
    mobile: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):

    # CHECK USER ALREADY EXISTS
    old_user = db.query(User).filter(
        User.username == username
    ).first()

    if old_user:

        return {
            "message": "Username already exists"
        }

    hashed = hash_password(password)

    new_user = User(
        username=username,
        mobile=mobile,
        password=hashed
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return RedirectResponse(
        "/",
        status_code=303
    )
@router.post("/login")
def login(
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.username == username
    ).first()

    # USER NOT FOUND
    if not user:

        return {
            "message": "Invalid Username"
        }

    # VERIFY PASSWORD
    valid = verify_password(
        password,
        user.password
    )

    if not valid:

        return {
            "message": "Invalid Password"
        }

    token = create_token(
    {
        "sub": username,
        "id": user.id
    }
)
    response = RedirectResponse(
        "/foods/menu",
        status_code=303
    )

    response.set_cookie(
        key="token",
        value=token
    )

    return response