#version 410

// Vetores interpolados do vertex shader
in vec3 veye; //p`
in vec3 neye; //n`
in vec3 leye; //l`
in vec2 ftexcoord;
in vec4 projTexcoord;

// Parâmetros de fog

uniform float fdensity;
uniform vec4 fcolor;

// Parâmetros de luz e material

uniform vec4 lpos;
uniform vec4 lamb;
uniform vec4 ldif;
uniform vec4 lspe;

uniform vec4 mamb;
uniform vec4 mdif;
uniform vec4 mspe;
uniform float mshi;
uniform float mopacity;

uniform sampler2D decal;
uniform sampler2D slide;

out vec4 color;

void main (void)
{
  vec3 normveye = normalize(veye);
  vec3 normneye = normalize(neye);
  vec3 normleye = normalize(leye);
  vec3 reflection = reflect(-normleye,normneye);
  float ndotl = dot(normneye, normleye);
  vec4 lcolor = textureProj(slide,projTexcoord);

  vec4 ambient = (mamb * lamb);
  vec4 diffuse = (max(dot(normneye,normleye),0)) * mdif * ldif * lcolor;
  vec4 especular = pow(max(dot(reflection,normveye),0),mshi) * mspe * lspe * lcolor;

  color = (ambient + diffuse + especular ) * texture(decal,ftexcoord) * mopacity;
}