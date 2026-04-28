from data.models import Order, Vehicle
from data.repository import add_order, add_vehicle
from planner.ortools_adapter import ORToolsPlanner

# Add vehicle
add_vehicle(Vehicle(
    id="V1",
    capacity=10,
    start=(0, 0),
    end=(0, 0)
))

# Add orders
add_order(Order(id="O1", pickup=(2, 3), dropoff=(5, 5), weight=2, earliest=0, latest=100, service_time=5))
add_order(Order(id="O2", pickup=(6, 2), dropoff=(8, 3), weight=3, earliest=0, latest=100, service_time=5))

planner = ORToolsPlanner()
route = planner.plan(
    orders=[],
    vehicles=[]
)

print("Route:", route)
