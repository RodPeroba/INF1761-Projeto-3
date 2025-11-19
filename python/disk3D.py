from OpenGL.GL import *
import numpy as np
from shape import *

class Disk3D(Shape):

    def __init__(self, center=[0,0,0,1], color = [0,0,0], radius=1, slices=64, rotationRight = True):
        self.center = np.array(center, dtype='float32')
        self.radius = radius
        self.slices = slices
        tangent = np.array([1,0,0], dtype='float32')
        # Calculando vertices ao redor do circulo
        ang = np.linspace(0, 2*np.pi, num=slices, endpoint=False, dtype=np.float32)
        x = self.radius * np.cos(ang)
        y = np.full_like(x, self.center[1], dtype=np.float32)
        z = self.radius * np.sin(ang)
        w = np.ones_like(x, dtype=np.float32)
        if rotationRight:
            circle_vertices = np.vstack([x, y, z, w]).T.astype(np.float32)
            self.normal = np.array([0, 1, 0] * (slices + 2), dtype='float32')
        else:
            circle_vertices = np.vstack([x, y, -z, w]).T.astype(np.float32)
            self.normal = np.array([0, -1, 0] * (slices + 2), dtype='float32')
        
        # Adicionando o centro e fechando o circulo
        almost_all_vertices = np.vstack([self.center, circle_vertices])
        all_vertices = np.vstack([almost_all_vertices, circle_vertices[0]])
        self.vertices = all_vertices.ravel().astype(np.float32)

        # Mapeando a textura
        si = 0.5 + 0.5*np.cos(ang)
        ti = 0.5 + 0.5*np.sin(ang)
        almost_all_texcoord = np.vstack([np.array([0.5,0.5]),np.vstack([si, ti]).T.astype(np.float32)])
        all_texcoord = np.vstack([almost_all_texcoord, almost_all_texcoord[1]])
        self.texcoord = all_texcoord.ravel().astype(np.float32)

        self.normal = np.array([0,1,0] * (slices + 2), dtype='float32')

        self.vao = glGenVertexArrays(1)
        glBindVertexArray(self.vao)
        id = glGenBuffers(4)

        glBindBuffer(GL_ARRAY_BUFFER, id[0])
        glBufferData(GL_ARRAY_BUFFER, self.vertices.nbytes, self.vertices, GL_STATIC_DRAW)
        glVertexAttribPointer(0, 4, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(0)
        glBindBuffer(GL_ARRAY_BUFFER, id[1])
        glBufferData(GL_ARRAY_BUFFER, self.normal.nbytes, self.normal, GL_STATIC_DRAW)
        glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(1)
        glBindBuffer(GL_ARRAY_BUFFER, id[2])
        glBufferData(GL_ARRAY_BUFFER, tangent.nbytes, tangent, GL_STATIC_DRAW)
        glVertexAttribPointer(2, 3, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(2)
        # TexCoord binding
        glBindBuffer(GL_ARRAY_BUFFER, id[3])
        glBufferData(GL_ARRAY_BUFFER, self.texcoord.nbytes, self.texcoord, GL_STATIC_DRAW)
        glVertexAttribPointer(3, 2, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(3)

    def Draw(self,st):
        glBindVertexArray(self.vao)
        glDrawArrays(GL_TRIANGLE_FAN, 0, self.slices + 2)
        
    def DrawPoints(self):
        glBindVertexArray(self.vao)
        glPointSize(15)
        glDrawArrays(GL_POINTS, 0, self.slices + 2)
