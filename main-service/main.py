from fastapi import FastAPI, HTTPException
from pydantic import Field, BaseModel

app = FastAPI()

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

@app.get("/restaurants")
def get_restaurants():
    return restaurants


@app.get("/restaurants/{restaurant_id}", response_model=Restaurant)
def one_restaurant(restaurant_id: int):
    for i in restaurants:
        if restaurant_id == i.id :
            return i    
    raise HTTPException(status_code=404, detail="Restaurant not found")


@app.post("/restaurants", status_code=201, response_model=Restaurant)
def create_restaurant(data: RestaurantCreate): 
    new_id = max((r.id for r in restaurants), default=0) + 1
    obj = Restaurant(id=new_id, name=data.name)
    restaurants.append(obj)
    return obj

@app.get("/restaurants/{restaurant_id}/menu", response_model=list[MenuItem])
def get_menu(restaurant_id:int):
    for i in restaurants:
        if restaurant_id == i.id:
            return [item for item in menu_items if item.restaurant_id == restaurant_id]
    raise HTTPException(status_code=404, detail="Restaurant not found")


@app.post("/restaurants/{restaurant_id}/menu", status_code=201, response_model=MenuItem)
def post_menu(restaurant_id:int, data:MenuItemCreate):
    for i in restaurants:
        if restaurant_id == i.id:
            new_id = max((item.id for item in menu_items), default=0) + 1
            obj = MenuItem(
                    id=new_id, 
                    restaurant_id=restaurant_id, 
                    name=data.name, 
                    description=data.description, 
                    price=data.price, 
                    available=data.available
                )
            menu_items.append(obj)
            return obj
    raise HTTPException(status_code=404, detail="Restaurant not found")