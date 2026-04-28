from fastapi import APIRouter
from data.models import Order, Vehicle
from data import repository
from planner.ortools_adapter import ORToolsPlanner

router = APIRouter()
planner = ORToolsPlanner()

@router.post("/orders")
def create_order(order: Order):
    repository.add_order(order)
    return {"message": "Order added"}

@router.get("/orders")
def list_orders():
    return repository.get_orders()

@router.post("/vehicles")
def add_vehicle(vehicle: Vehicle):
    repository.add_vehicle(vehicle)
    return {"message": "Vehicle added"}

@router.get("/vehicles")
def list_vehicles():
    return repository.get_vehicles()

@router.post("/plan")
def plan_routes():
    orders = repository.get_orders()
    vehicles = repository.get_vehicles()

    route = planner.plan(orders, vehicles)

    return {
        "optimized_route": route
    }
