from app.database import SessionLocal

from app.models.restaurant import Restaurant

db = SessionLocal()

restaurants = [

    Restaurant(
        name="Dollops",
        cuisine="Cafe",
        avg_cost=120,
        distance=0.5,
        category="Budget"
    ),

    Restaurant(
        name="MFC",
        cuisine="Fast Food",
        avg_cost=150,
        distance=0.8,
        category="Student Favorite"
    ),

    Restaurant(
        name="Sizzler Ranch",
        cuisine="Continental",
        avg_cost=280,
        distance=1.2,
        category="Premium"
    ),

    Restaurant(
        name="Egg Factory",
        cuisine="Egg Specials",
        avg_cost=90,
        distance=0.7,
        category="Budget"
    )

]

db.add_all(restaurants)

db.commit()

print("Restaurants Added")