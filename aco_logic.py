import numpy as np

class ACO_TSP:
    def __init__(self, dist_matrix, num_ants, alpha=1.0, beta=5.0, rho=0.5, q=100.0):
        self.dist_matrix = dist_matrix
        self.num_nodes = len(dist_matrix)
        self.num_ants = num_ants
        self.alpha = alpha  # Peso do feromônio [4]
        self.beta = beta    # Peso da heurística [5]
        self.rho = rho      # Taxa de evaporação [3]
        self.q = q          # Constante de depósito [3]
        self.pheromone = np.ones((self.num_nodes, self.num_nodes))
        self.eta = 1.0 / (dist_matrix + np.eye(self.num_nodes) * 1e9) # Heurística [6]

    def _calculate_probabilities(self, current_node, unvisited):
        # Fórmula: p = (tau^alpha * eta^beta) / soma(tau^alpha * eta^beta) [2, 6]
        tau = self.pheromone[current_node, unvisited] ** self.alpha
        eta = self.eta[current_node, unvisited] ** self.beta
        probs = tau * eta
        prob_sum = probs.sum()
        # Se a soma for 0 (evaporação completa), usar distribuição uniforme
        if prob_sum == 0:
            return np.ones(len(unvisited)) / len(unvisited)
        return probs / prob_sum

    def run_iteration(self):
        all_routes = []
        all_lengths = []
        
        for ant in range(self.num_ants):
            route = [np.random.randint(self.num_nodes)]
            while len(route) < self.num_nodes:
                unvisited = list(set(range(self.num_nodes)) - set(route))
                probs = self._calculate_probabilities(route[-1], unvisited)
                next_node = np.random.choice(unvisited, p=probs)
                route.append(next_node)
            
            length = self._calculate_length(route)
            all_routes.append(route)
            all_lengths.append(length)
            
        self._update_pheromones(all_routes, all_lengths)
        return all_routes, all_lengths

    def _calculate_length(self, route):
        length = sum(self.dist_matrix[route[i], route[i+1]] for i in range(len(route)-1))
        length += self.dist_matrix[route[-1], route[0]]
        return length

    def _update_pheromones(self, routes, lengths):
        # Evaporação: (1 - rho) * tau [3]
        self.pheromone *= (1 - self.rho)
        # Depósito: Q / Lk [3, 7]
        for route, length in zip(routes, lengths):
            for i in range(len(route)-1):
                self.pheromone[route[i], route[i+1]] += self.q / length
            self.pheromone[route[-1], route[0]] += self.q / length