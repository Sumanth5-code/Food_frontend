from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String, unique=True)

    mobile = Column(String)

    password = Column(String)

class Food(Base):

    __tablename__ = "foods"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    price = Column(Integer)


class Payment(Base):

    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    card_name = Column(String)

    card_number = Column(String)

    cvv = Column(String)

    amount = Column(Integer)

class Order(Base):

    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)

    food_name = Column(String)

    amount = Column(Integer)



class Favorite(Base):

    __tablename__ = "favorites"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer)

    food_name = Column(String)

    price = Column(Integer)

    image = Column(String)


class OrderHistory(Base):

    __tablename__ = "order_history"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer)

    food_name = Column(String)

    price = Column(Integer)

    quantity = Column(Integer)