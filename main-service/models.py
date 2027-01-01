from pydantic import Field, BaseModel


class Restaurant(BaseModel):
    id: int
    name: str


restaurants = [    
    Restaurant(id=1, name="Vkusno-i-tochka"),
    Restaurant(id=2, name="Rosticks"),
    Restaurant(id=3, name="BurgerKing"),
    Restaurant(id=4, name="Franklins")
]


menu_items = []


class RestaurantCreate(BaseModel):
    name:str = Field(min_length=1)


class MenuItem(BaseModel):
    id: int
    restaurant_id: int
    name: str
    description: str
    price: int
    available: bool


class MenuItemCreate(BaseModel):
    name: str = Field(min_length=1)
    price: int = Field(gt=0)
    available: bool = True
    description: str

