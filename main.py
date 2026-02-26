from fastapi import FastAPI
import uvicorn
from mysite.api.house import house_router
from mysite.api.bank import bank_router
from mysite.api.diabetes import diabetes_router
from mysite.api.telco import telco_router
from mysite.api.student import student_router
from mysite.api.avocado import avocado_router
from mysite.api.titanic import titanic_router
from mysite.api.mushroom import mushroom_router

app = FastAPI(title="All Models API")


app.include_router(house_router)
app.include_router(bank_router)
app.include_router(diabetes_router)
app.include_router(telco_router)
app.include_router(student_router)
app.include_router(avocado_router)
app.include_router(titanic_router)
app.include_router(mushroom_router)



if __name__ == '__main__':
    # Запускать из корня проекта: python main.py
    uvicorn.run(app, host='127.0.0.1', port=8000)