from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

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

class RestaurantCreate(BaseModel):
    name: str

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
