from OpenGL.GL import *
import numpy as np
from shape import *

class Disk(Shape):

    def __init__(self, center=[0,0,0,1], color = [1,1,1], radius=1, slices=32):
        self.center = np.array(center, dtype='float32')
        self.radius = radius
        self.slices = slices

        # Calculando vertices ao redor do circulo
        ang = np.linspace(0, 2*np.pi, num=slices, endpoint=False, dtype=np.float32)
        x = self.radius * np.cos(ang)
        y = self.radius * np.sin(ang)
        z = np.zeros_like(x, dtype=np.float32)
        w = np.ones_like(x, dtype=np.float32)
        circle_vertices = np.vstack([x, y, z, w]).T.astype(np.float32)
        
        # Adicionando o centro e fechando o circulo
        almost_all_vertices = np.vstack([self.center, circle_vertices])
        all_vertices = np.vstack([almost_all_vertices, circle_vertices[0]])
        self.vertices = all_vertices.ravel().astype(np.float32)

        # Mapeando a textura
        si = 0.5 + 0.37*np.cos(ang) # Idealmente seria 0.5 + 0.5*..., mas para evitar bordas pretas na textura, usei 0.37, olhando a imagem q uso da pra entender
        ti = 0.5 + 0.37*np.sin(ang) # Isso causaria um problema se tivesse usando mais de uma imagem como textura, mas como só uso uma, ta ok
        almost_all_texcoord = np.vstack([np.array([0.5,0.5]),np.vstack([si, ti]).T.astype(np.float32)])
        all_texcoord = np.vstack([almost_all_texcoord, almost_all_texcoord[1]])
        self.texcoord = all_texcoord.ravel().astype(np.float32)
       
        # Creating VAO and VBOs
        self.vao = glGenVertexArrays(1)
        glBindVertexArray(self.vao)
        id = glGenBuffers(2)

        # Vertex binding
        glBindBuffer(GL_ARRAY_BUFFER, id[0])
        glBufferData(GL_ARRAY_BUFFER, self.vertices.nbytes, self.vertices, GL_STATIC_DRAW)
        glVertexAttribPointer(0, 4, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(0)
        # TexCoord binding
        glBindBuffer(GL_ARRAY_BUFFER, id[1])
        glBufferData(GL_ARRAY_BUFFER, self.texcoord.nbytes, self.texcoord, GL_STATIC_DRAW)
        glVertexAttribPointer(1, 2, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(1)


    def Draw(self,st):
        glBindVertexArray(self.vao)
        glDrawArrays(GL_TRIANGLE_FAN, 0, self.slices + 2)
        
    def DrawPoints(self):
        glBindVertexArray(self.vao)
        glPointSize(15)
        glDrawArrays(GL_POINTS, 0, self.slices + 2)