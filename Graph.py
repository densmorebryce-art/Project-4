# Your NAMES: Bryce Densmore, Nathan Beister

from tkinter import *
from Stack import *
from Queue import *
from Heap import *
import sys


class Vertex:
    def __init__(self, i, j):
        self.i = i
        self.j = j
        self.visited = False

    def __str__(self):
        return "(" + str(self.i) + "," + str(self.j) + ")"


class Graph:
    def __init__(self, nx, ny):
        self.nx = nx
        self.ny = ny
        self.nVertex = nx * ny
        self.vertices = []

        # Create vertices in row-major order.
        for j in range(ny):
            for i in range(nx):
                self.vertices.append(Vertex(i, j))

        # Initialize all edge weights to zero.
        self.adjMatrix = [[0 for j in range(self.nVertex)]
                          for i in range(self.nVertex)]

    def getnVertex(self):
        return self.nVertex

    def addEdge(self, source, destination, weight=1):
        # The graph is undirected, so update both entries.
        self.adjMatrix[source][destination] = weight
        self.adjMatrix[destination][source] = weight

    def form2DGrid(self):
        for j in range(self.ny):
            for i in range(self.nx):
                node = j * self.nx + i

                # Connect to the neighbor on the right.
                if i < self.nx - 1:
                    self.addEdge(node, node + 1, 1)

                # Connect to the neighbor above.
                if j < self.ny - 1:
                    self.addEdge(node, node + self.nx, 1)

    def displayInfoGraph(self):
        print("\nList of edges + weights:")
        totalWeight = 0

        # Only examine the upper triangle to avoid duplicate edges.
        for i in range(self.nVertex):
            for j in range(i + 1, self.nVertex):
                weight = self.adjMatrix[i][j]
                if weight != 0:
                    print(self.vertices[i], "<==>", self.vertices[j], weight)
                    totalWeight += weight

        print("Total weight:", totalWeight)
        return totalWeight

    def displayAdjMat(self):
        print("\nMatrix:")
        for row in self.adjMatrix:
            print(*row)

    def displayAdjMatrix(self):
        self.displayAdjMat()

    @staticmethod
    def toTkinter(x,y,xmin,xmax,ymin,ymax,width,height):
        i=int((x-xmin)*(width)/(xmax-xmin))
        j=int((ymax-y)*(height)/(ymax-ymin))
        return i,j

    def plot(self, color):
        root = Tk()
        w = 80 * self.nx
        h = 80 * self.ny
        canvas = Canvas(root, width=w, height=h, bg="white")
        canvas.pack()

        # Convert vertex coordinates to canvas coordinates.
        positions = []
        for vertex in self.vertices:
            positions.append(Graph.toTkinter(vertex.i, vertex.j,
                                             -1, self.nx, -1, self.ny, w, h))

        # Draw each edge once, with width proportional to its weight.
        for i in range(self.nVertex):
            for j in range(i + 1, self.nVertex):
                weight = self.adjMatrix[i][j]
                if weight != 0:
                    x1, y1 = positions[i]
                    x2, y2 = positions[j]
                    canvas.create_line(x1, y1, x2, y2, width=3*weight, fill=color)

        # Draw vertices over the edges.
        for x, y in positions:
            canvas.create_oval(x-10, y-10, x+10, y+10, fill=color)

        root.mainloop()
