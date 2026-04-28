from planner.ortools_adapter import ORToolsPlanner
from data.repository import get_orders, get_vehicles

def run_planner():
    planner = ORToolsPlanner()
    return planner.plan(get_orders(), get_vehicles())
