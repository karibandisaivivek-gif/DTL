orders_db = []
vehicles_db = []

def add_order(order):
    orders_db.append(order)

def get_orders():
    return orders_db

def add_vehicle(vehicle):
    vehicles_db.append(vehicle)

def get_vehicles():
    return vehicles_db
