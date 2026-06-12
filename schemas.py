from pydantic import BaseModel


class UserCreate(BaseModel):

    username: str

    password: str


class FoodCreate(BaseModel):

    name: str

    price: int


class PaymentCreate(BaseModel):

    card_name: str

    card_number: str

    cvv: str

    amount: int