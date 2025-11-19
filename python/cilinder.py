from OpenGL.GL import *
from shape import Shape
from grid import Grid
import numpy as np
import math
from disk3D import Disk3D


class Cilinder(Shape):
    def __init__(self, nstack=64, nslice=64):
        grid = Grid(nstack,nslice)
        self.nind = grid.IndexCount()
        coord = np.empty(3*grid.VertexCount(), dtype='float32')
        normal = np.empty(3*grid.VertexCount(), dtype='float32')
        tangent = np.empty(3*grid.VertexCount(), dtype='float32')
        texcoord = grid.GetCoords()
        nc = 0
        lista = []
        for i in range(0, 2*grid.VertexCount(), 2):
            theta = texcoord[i+0]*2*math.pi
            y = texcoord[i+1]
            coord[nc+0] = math.sin(theta)
            coord[nc+1] = y
            coord[nc+2] = math.cos(theta)

            normal[nc+0] = math.cos(theta)
            normal[nc+1] = 0.0
            normal[nc+2] = math.sin(theta)

            tangent[nc+0] = math.cos(theta)
            tangent[nc+1] = 0
            tangent[nc+2] = -math.sin(theta)
            nc += 3

        #Acredito que rotationRight do disco foram implementadas de maneira errada
        self.top_face = Disk3D(center=[0,1,0,1], radius=1, slices=nslice, rotationRight=False)
        self.bottom_face = Disk3D(center=[0,0,0,1], radius=1, slices=nslice, rotationRight=True)

        # create VAO
        self.vao = glGenVertexArrays(1)
        glBindVertexArray(self.vao)
        # create coord buffer
        id = glGenBuffers(5)
        glBindBuffer(GL_ARRAY_BUFFER, id[0])
        glBufferData(GL_ARRAY_BUFFER, coord.nbytes, coord, GL_STATIC_DRAW)
        glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(0)
        glBindBuffer(GL_ARRAY_BUFFER, id[1])
        glBufferData(GL_ARRAY_BUFFER, normal.nbytes, normal, GL_STATIC_DRAW)
        glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(1)
        glBindBuffer(GL_ARRAY_BUFFER, id[2])
        glBufferData(GL_ARRAY_BUFFER, tangent.nbytes, tangent, GL_STATIC_DRAW)
        glVertexAttribPointer(2, 3, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(2)
        glBindBuffer(GL_ARRAY_BUFFER, id[3])
        glBufferData(GL_ARRAY_BUFFER, texcoord.nbytes, texcoord, GL_STATIC_DRAW)
        glVertexAttribPointer(3, 2, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(3)
        # create index buffer
        indices = grid.GetIndices()
        glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, id[4])
        glBufferData(GL_ELEMENT_ARRAY_BUFFER,
                    indices.nbytes, indices, GL_STATIC_DRAW)
    
    def Draw (self, st):
        glBindVertexArray(self.vao)
        glDrawElements(GL_TRIANGLES, self.nind, GL_UNSIGNED_INT, None)
        self.top_face.Draw(st)
        self.bottom_face.Draw(st)
        return
