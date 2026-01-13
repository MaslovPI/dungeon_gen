from classes.graph import GraphVisualization


def main():
    # Driver code
    G = GraphVisualization()
    G.addEdge(0, 2)
    G.addEdge(1, 2)
    G.addEdge(1, 3)
    G.addEdge(5, 3)
    G.addEdge(3, 4)
    G.addEdge(1, 0)
    G.visualize()

    print("Hello from dungeon-gen!")


if __name__ == "__main__":
    main()
