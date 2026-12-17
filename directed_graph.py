from collections import deque


# 01. Класс DirectedGraph (ориентированный граф на базе списка смежности)
class DirectedGraph:
    def __init__(self):
        self.adj_list = {}

    def add_vertex(self, vertex) -> None:
        """Добавляет вершину в ориентированный граф."""
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []

    def add_edge(self, source, destination) -> None:
        """Добавляет направленное ребро source -> destination."""
        if source not in self.adj_list:
            self.add_vertex(source)
        if destination not in self.adj_list:
            self.add_vertex(destination)
        if destination not in self.adj_list[source]:
            self.adj_list[source].append(destination)

    def __str__(self) -> str:
        return "\n".join(f"  {v} -> {neighbors}" for v, neighbors in self.adj_list.items())


# 02. Функция для обхода ориентированного графа в ширину (BFS)
def bfs_graph(graph: DirectedGraph, start_vertex) -> list:
    if start_vertex not in graph.adj_list:
        return []

    visited = set([start_vertex])
    queue = deque([start_vertex])
    order = []

    while queue:
        current = queue.popleft()
        order.append(current)
        for neighbor in graph.adj_list[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


# 03. Представление графа в виде матрицы смежности
def create_adj_matrix(edges: list[tuple]) -> tuple[list[list[int]], list]:
    """Создаёт матрицу смежности и отсортированный список вершин из списка рёбер."""
    vertices = sorted({v for edge in edges for v in edge})
    index_map = {v: i for i, v in enumerate(vertices)}
    n = len(vertices)
    matrix = [[0] * n for _ in range(n)]

    for src, dst in edges:
        matrix[index_map[src]][index_map[dst]] = 1

    return matrix, vertices


def add_vertex_matrix(matrix: list[list[int]], vertices: list, new_vertex) -> None:
    """Добавляет новую вершину в матрицу смежности."""
    if new_vertex in vertices:
        return
    vertices.append(new_vertex)
    for row in matrix:
        row.append(0)
    matrix.append([0] * len(vertices))


def add_edge_matrix(matrix: list[list[int]], vertices: list, src, dst) -> None:
    """Добавляет ориентированное ребро src -> dst в матрицу смежности."""
    if src not in vertices:
        add_vertex_matrix(matrix, vertices, src)
    if dst not in vertices:
        add_vertex_matrix(matrix, vertices, dst)

    i = vertices.index(src)
    j = vertices.index(dst)
    matrix[i][j] = 1


# 04. Представление графа в виде списка смежности
def create_adj_list(edges: list[tuple]) -> dict:
    """Создаёт список смежности (словарь) из списка рёбер."""
    adj_list = {}
    for src, dst in edges:
        add_edge_list(adj_list, src, dst)
    return adj_list


def add_vertex_list(adj_list: dict, new_vertex) -> None:
    """Добавляет новую вершину в список смежности."""
    if new_vertex not in adj_list:
        adj_list[new_vertex] = []


def add_edge_list(adj_list: dict, src, dst) -> None:
    """Добавляет ориентированное ребро src -> dst в список смежности."""
    if src not in adj_list:
        add_vertex_list(adj_list, src)
    if dst not in adj_list:
        add_vertex_list(adj_list, dst)
    if dst not in adj_list[src]:
        adj_list[src].append(dst)


if __name__ == "__main__":
    print("=== 01. Тестирование класса DirectedGraph ===")
    dg = DirectedGraph()
    for v in ["A", "B", "C", "D", "E"]:
        dg.add_vertex(v)

    dg.add_edge("A", "B")
    dg.add_edge("A", "C")
    dg.add_edge("B", "D")
    dg.add_edge("C", "E")
    dg.add_edge("D", "E")
    print("Структура графа:")
    print(dg, "\n")

    print("=== 02. Обход ориентированного графа в ширину (BFS) ===")
    print("Порядок обхода BFS начиная с вершины 'A':", bfs_graph(dg, "A"), "\n")

    print("=== 03. Матрица смежности из списка рёбер ===")
    sample_edges = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D")]
    adj_matrix, verts = create_adj_matrix(sample_edges)
    add_vertex_matrix(adj_matrix, verts, "E")
    add_edge_matrix(adj_matrix, verts, "D", "E")

    print("Вершины:", verts)
    print("Матрица смежности:")
    for v, row in zip(verts, adj_matrix):
        print(f"  {v}: {row}")
    print()

    print("=== 04. Список смежности из списка рёбер ===")
    adj_dict = create_adj_list(sample_edges)
    add_vertex_list(adj_dict, "E")
    add_edge_list(adj_dict, "D", "E")
    print("Список смежности:")
    for v, neighbors in adj_dict.items():
        print(f"  {v} -> {neighbors}")
