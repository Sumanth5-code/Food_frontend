from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi import Form
import razorpay
from models import User
from jose import jwt
from auth import SECRET_KEY, ALGORITHM


client = razorpay.Client(
    auth=("YOUR_KEY", "YOUR_SECRET")
)


router = APIRouter(
    prefix="/foods"
)

templates = Jinja2Templates(directory="templates")

food_items = [

    {"id": 1, "name": "Pizza", "price": 200, "image":"pizza.jpg"},

    {"id": 2, "name": "Burger", "price": 120, "image":"burger.jpg"},

    {"id": 3, "name": "French Fries", "price": 90, "image":"fries.jpg"},

    {"id": 4, "name": "Pasta", "price": 180, "image":"pasta.jpg"},

    {"id": 5, "name": "Sandwich", "price": 100, "image":"sandwich.jpg"},

    {"id": 6, "name": "Biryani", "price": 250, "image":"biryani.jpg"},

    {"id": 7, "name": "Fried Rice", "price": 160, "image":"friedrice.jpg"},

    {"id": 8, "name": "Noodles", "price": 140, "image":"noodles.jpg"},

    {"id": 9, "name": "Ice Cream", "price": 80, "image":"icecream.jpg"},

    {"id": 10, "name": "Chicken Wings", "price": 220, "image":"wings.jpg"},

    {"id": 11, "name": "Momos", "price": 110, "image":"momos.jpg"},

    {"id": 12, "name": "Cold Coffee", "price": 130, "image":"coffee.jpg"}

]
cart = []



# ADD TO CART
@router.get("/add/{food_id}")
def add_to_cart(food_id: int):

    for food in food_items:

        if food["id"] == food_id:

            cart.append(food)

    return RedirectResponse(
        "/foods/cart",
        status_code=303
    )


# CART PAGE
@router.get("/cart", response_class=HTMLResponse)
def cart_page(request: Request):

    total = 0

    for item in cart:

        total = total + item["price"]

    return templates.TemplateResponse(
        "cart.html",
        {
            "request": request,
            "cart": cart,
            "total": total
        }
    )


# BILL PAGE
@router.get("/bill", response_class=HTMLResponse)
def bill_page(request: Request):

    total = 0

    for item in cart:

        total = total + item["price"]

    gst = total * 0.05

    final = total + gst

    return templates.TemplateResponse(
        "bill.html",
        {
            "request": request,
            "cart": cart,
            "total": total,
            "gst": gst,
            "final": final
        }
    )


# PAYMENT PAGE
@router.get("/payment", response_class=HTMLResponse)
# def payment_page(request: Request):

#     return templates.TemplateResponse(
#         "payment.html",
#         {
#             "request": request
#         }
#     )

@router.get("/payment", response_class=HTMLResponse)
def payment_page(request: Request):

    token = request.cookies.get("token")

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    username = payload["sub"]

    user = db.query(User).filter(
        User.username == username
    ).first()

    total = 0

    for item in cart:
        total += item["price"]

    gst = total * 0.05

    final = total + gst

    return templates.TemplateResponse(
        "payment.html",
        {
            "request": request,
            "amount": final,
            "username": user.username,
            "mobile": user.mobile
        }
    )

@router.get("/tracking", response_class=HTMLResponse)
def tracking_page(request: Request):

    return templates.TemplateResponse(
        "tracking.html",
        {
            "request": request
        }
    )


@router.get("/remove/{food_id}")
def remove_item(food_id: int):

    for item in cart:

        if item["id"] == food_id:

            cart.remove(item)

            break

    return RedirectResponse(
        "/foods/cart",
        status_code=303
    )


@router.get("/logout")
def logout():

    response = RedirectResponse("/")

    response.delete_cookie("token")

    return response



@router.get("/menu", response_class=HTMLResponse)
def menu(request: Request, search: str = ""):

    token = request.cookies.get("token")

    if not token:
        return RedirectResponse("/")

    # Show all foods initially
    filtered_foods = food_items

    # If user searches
    if search:

        filtered_foods = []

        for food in food_items:

            if search.lower() in food["name"].lower():

                filtered_foods.append(food)

    return templates.TemplateResponse(
        "menu.html",
        {
            "request": request,
            "foods": filtered_foods,
            "search": search
        }
    )





from models import Favorite, OrderHistory
from database import SessionLocal
from jose import jwt
from auth import SECRET_KEY, ALGORITHM

db = SessionLocal()


# GET CURRENT USER
def get_current_user(request: Request):

    token = request.cookies.get("token")

    if not token:
        return None

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    return payload


# ADD FAVORITE
@router.post("/add_favorite")
def add_favorite(
    request: Request,
    food_name: str = Form(...),
    price: int = Form(...),
    image: str = Form(...)
):

    current_user = get_current_user(request)

    favorite = Favorite(
        user_id=current_user["id"],
        food_name=food_name,
        price=price,
        image=image
    )

    db.add(favorite)
    db.commit()

    return RedirectResponse(
        "/foods/menu",
        status_code=303
    )


# FAVORITES PAGE
@router.get("/favorites", response_class=HTMLResponse)
def favorites_page(request: Request):

    current_user = get_current_user(request)

    favorites = db.query(Favorite).filter(
        Favorite.user_id == current_user["id"]
    ).all()

    return templates.TemplateResponse(
        "favorites.html",
        {
            "request": request,
            "favorites": favorites
        }
    )


# # SAVE ORDER HISTORY
# @router.post("/success", response_class=HTMLResponse)
# def payment_success(request: Request):

#     current_user = get_current_user(request)

#     for item in cart:

#         history = OrderHistory(
#             user_id=current_user["id"],
#             food_name=item["name"],
#             price=item["price"],
#             quantity=1
#         )

#         db.add(history)

#     db.commit()

#     return templates.TemplateResponse(
#         "success.html",
#         {
#             "request": request
#         }
#     )

@router.post("/success", response_class=HTMLResponse)
def payment_success(
    request: Request,
    username: str = Form(...),
    mobile: str = Form(...),
    amount: float = Form(...),
    payment_app: str = Form(...)
):

    current_user = get_current_user(request)

    for item in cart:

        history = OrderHistory(
            user_id=current_user["id"],
            food_name=item["name"],
            price=item["price"],
            quantity=1
        )

        db.add(history)

    db.commit()

    return templates.TemplateResponse(
        "success.html",
        {
            "request": request,
            "username": username,
            "mobile": mobile,
            "amount": amount,
            "payment_app": payment_app
        }
    )
# HISTORY PAGE
@router.get("/history", response_class=HTMLResponse)
def history_page(request: Request):

    current_user = get_current_user(request)

    orders = db.query(OrderHistory).filter(
        OrderHistory.user_id == current_user["id"]
    ).all()

    return templates.TemplateResponse(
        "history.html",
        {
            "request": request,
            "orders": orders
        }
    )