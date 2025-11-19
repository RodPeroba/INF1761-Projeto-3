#version 410

layout(location = 0) in vec4 coord;
layout(location = 1) in vec3 normal;
layout(location = 2) in vec3 tangent;
layout(location = 3) in vec2 texcoord;

uniform vec4 cpos;
uniform vec4 lpos;
uniform vec4 lamb;
uniform vec4 ldif;
uniform vec4 lspe;

uniform mat4 Mv; 
uniform mat4 Mn; 
uniform mat4 Mvp;

uniform mat4 mtex;

// Passa vetores para o fragment shader (serão interpolados)
out vec3 veye;   // posição no espaço da câmera
out vec3 neye;   // normal no espaço da câmera
out vec3 leye;   // luz no espaço da câmera
out vec2 ftexcoord;
out vec4 projTexcoord; // coordenadas da projeção

void main (void) 
{
  veye = vec3(cpos - Mv * coord);
  neye = normalize(vec3(Mn * vec4(normal, 0.0)));
  leye = vec3(lpos - (Mv * coord));
  gl_Position = Mvp * coord; 
  ftexcoord = texcoord;
  projTexcoord = mtex * Mv * coord ;

}