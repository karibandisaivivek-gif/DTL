from ortools.constraint_solver import pywrapcp, routing_enums_pb2
import math

class ORToolsPlanner:

    def distance(self, a, b):
        return int(math.hypot(a[0] - b[0], a[1] - b[1]) * 100)

    def build_matrix(self, orders, depot):
        locations = [depot]
        for o in orders:
            locations.append(o.pickup)

        size = len(locations)
        matrix = [[0]*size for _ in range(size)]

        for i in range(size):
            for j in range(size):
                matrix[i][j] = self.distance(locations[i], locations[j])

        return matrix

    def plan(self, orders, vehicles):
        if not orders or not vehicles:
            return []

        depot = vehicles[0].start
        matrix = self.build_matrix(orders, depot)

        manager = pywrapcp.RoutingIndexManager(len(matrix), 1, 0)
        routing = pywrapcp.RoutingModel(manager)

        def distance_callback(from_index, to_index):
            return matrix[
                manager.IndexToNode(from_index)
            ][
                manager.IndexToNode(to_index)
            ]

        transit_callback = routing.RegisterTransitCallback(distance_callback)
        routing.SetArcCostEvaluatorOfAllVehicles(transit_callback)

        search_params = pywrapcp.DefaultRoutingSearchParameters()
        search_params.first_solution_strategy = (
            routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
        )

        solution = routing.SolveWithParameters(search_params)

        route = []
        if solution:
            index = routing.Start(0)
            while not routing.IsEnd(index):
                route.append(manager.IndexToNode(index))
                index = solution.Value(routing.NextVar(index))
            route.append(0)

        return route
