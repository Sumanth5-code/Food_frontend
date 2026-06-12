# from fastapi import APIRouter, Request, Form
# from fastapi.responses import HTMLResponse
# from fastapi.templating import Jinja2Templates

# router = APIRouter()

# templates = Jinja2Templates(directory="templates")


# @router.get("/payment", response_class=HTMLResponse)
# def payment_page(request: Request):

#     return templates.TemplateResponse(
#         "payment.html",
#         {"request": request}
#     )


# @router.post("/payment")
# def payment(
#     card_name: str = Form(...),
#     card_number: str = Form(...),
#     cvv: str = Form(...),
#     amount: int = Form(...)
# ):

#     return {
#         "message": "Payment Successful",
#         "amount": amount
#     }