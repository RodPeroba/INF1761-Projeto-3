import glfw
from OpenGL.GL import *
from OpenGL.GL.shaders import *
from PIL import Image, ImageOps
import os
import glm
from camera3d import *
from light import *
from shader import *
from material import *
from transform import *
from node import *
from scene import *
from cube import * 
from sphere import * 
from texture import * 
from polyoffset import * 
from quad import *
from cilinder import *
from disk3D import *
from cone import *
from variable import *

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SHADERS_DIR = os.path.join(BASE_DIR, "..\\ilum_frag")

viewer_pos = glm.vec3(2.0, 3.5, 4.0)

def initialize (win):
  # set background color: white 
  glClearColor(1.0,1.0,1.0,1.0)
  # enable depth test 
  glEnable(GL_DEPTH_TEST)
  # cull back faces
  glEnable(GL_CULL_FACE)  

  # create objects
  global camera
  camera = Camera3D(viewer_pos[0],viewer_pos[1],viewer_pos[2])
  #camera.SetOrtho(true)
  arcball = camera.CreateArcball()
  arcball.Attach(win)

  # light = Light(viewer_pos[0],viewer_pos[1],viewer_pos[2])
  light = Light(0.0,10.0,0.0,1.0,"world")

  white = Material(1.0,1.0,1.0,0.0)
  yellow = Material(1.0,1.0,0.0)
  orange = Material(1.0,0.65,0.0)
  green = Material(0.0,1.0,0.0)
  brown = Material(0.36,0.25,0.20)
  lightBrown = Material(0.71,0.40,0.11)
  darkBlue = Material(0.0,0.0,0.55)
  earthTexture = Texture("decal",os.path.join(BASE_DIR,"..\\images\\earth.jpg"))
  paperTexture = Texture("decal",os.path.join(BASE_DIR,"..\\images\\paper.jpg"))
  woodTexture = Texture("decal",os.path.join(BASE_DIR,"..\\images\\wood.jpg"))
  whiteTexture = Texture("decal",os.path.join(BASE_DIR,"..\\images\\white.png"))


  # Luminária
  trfLuminaria = Transform()
  trfLuminaria.Translate(-0.8, 0.0, 0.8)
  trfLuminaria.Rotate(50, 0, 1, 0)
  luminaria = Node(None, trfLuminaria, [], [])

  trfBase = Transform()
  trfBase.Scale(0.2,0.08,0.2)
  base = Node(None,trfBase,[lightBrown, whiteTexture],[Cilinder()])
  luminaria.AddNode(base)

  trfArm1 = Transform()
  trfArm1.Translate(0.0, 0.08, 0.0)
  trfArm1.Rotate(10, 0, 0, 1)
  trfArm1.Scale(0.05, 0.6, 0.05)
  arm1 = Node(None, trfArm1, [lightBrown, whiteTexture], [Cilinder()])
  luminaria.AddNode(arm1)

  trfArm2 = Transform()
  trfArm2.Translate(-0.15, 0.53, 0.0)
  trfArm2.Rotate(-75, 0, 0, 1)
  trfArm2.Scale(0.05, 0.6, 0.05)
  arm2 = Node(None, trfArm2, [lightBrown, whiteTexture], [Cilinder()])
  luminaria.AddNode(arm2)

  trfLamp = Transform()
  trfLamp.Translate(0.4, 0.7, 0.0)
  trfLamp.Rotate(180, 1, 0, 0)
  trfLamp.Rotate(-15, 0, 0, 1)
  trfLamp.Scale(0.15, 0.3, 0.15)
  lamp = Node(None, trfLamp, [darkBlue, whiteTexture], [ConeOutside(), ConeInside()])
  luminaria.AddNode(lamp)

  # Bola verde sobre a mesa
  trfBall = Transform()
  trfBall.Translate(-1.3, 0.3, 1.3)
  trfBall.Scale(0.3, 0.3, 0.3)
  ball = Node(None, trfBall, [green, whiteTexture], [Sphere()])

  # Reflector setup
  refTrf = Transform()
  refTrf.Translate(-1.,0.0,0.0)
  refTrf.Scale(3.0, 0.01, 3.0)
  refTrf.Rotate(90.0,1.0,0.0,0.0)
  reflector = Node(None,refTrf,[Material(1.0,0.5,1.0,0.3)],[Cube()])



  # create shaders
  shader = Shader(light,"world")
  shader.AttachVertexShader(os.path.join(SHADERS_DIR,"vertex.glsl"))
  shader.AttachFragmentShader(os.path.join(SHADERS_DIR,"fragment.glsl"))
  shader.Link()


  # build scene
  global root
  root = Node(shader,
              nodes = [
                        ball,
                        luminaria,
                      ]
              )
  global scene, sceneReflector
  scene = Scene(root)
  sceneReflector = Scene(Node( shader, nodes = [reflector]))

def display (win):
  # Reflection setup
  reflectionTrf = Transform()
  reflectionTrf.Scale(1.0, -1.0, 1.0)
  # Drawing
  global scene
  global sceneReflector
  global camera
  global root
  glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT | GL_STENCIL_BUFFER_BIT)
  # Desenha refletor no stencil
  glEnable(GL_STENCIL_TEST)
  glStencilFunc(GL_NEVER,1,0xFFFF)
  glStencilOp(GL_REPLACE,GL_REPLACE,GL_REPLACE)
  sceneReflector.Render(camera)
  # Desenha cena refletida
  glStencilFunc(GL_EQUAL,1,0xFFFF)
  glStencilOp(GL_KEEP,GL_KEEP,GL_KEEP)
  root.SetTransform(reflectionTrf)
  glFrontFace(GL_CW)
  scene.Render(camera)
  glFrontFace(GL_CCW)
  root.SetTransform(None)
  # Desenha cena normal
  glDisable(GL_STENCIL_TEST)
  scene.Render(camera)
  # Desenha o refletor
  glEnable(GL_BLEND)
  glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA)
  sceneReflector.Render(camera)
  glDisable(GL_BLEND)

def keyboard (win, key, scancode, action, mods):
   if key == glfw.KEY_Q and action == glfw.PRESS:
      glfw.set_window_should_close(win,glfw.TRUE)

def main():
    # Initialize the library
    if not glfw.init():
        return
    # Create a windowed mode window and its OpenGL context
    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR,4)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR,1)
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
    glfw.window_hint(glfw.OPENGL_FORWARD_COMPAT,GL_TRUE)
    glfw.window_hint(glfw.STENCIL_BITS,8)
    win = glfw.create_window(640, 480, "Hello World", None, None)
    if not win:
        glfw.terminate()
        return
    glfw.set_key_callback(win,keyboard)

    # Make the window's context current
    glfw.make_context_current(win)
    print("OpenGL version: ",glGetString(GL_VERSION))

    initialize(win)

    # Loop until the user closes the window
    while not glfw.window_should_close(win):
        # Render here, e.g. using pyOpenGL
        display(win)

        # Swap front and back buffers
        glfw.swap_buffers(win)

        # Poll for and process events
        glfw.poll_events()


if __name__ == "__main__":
    main()
