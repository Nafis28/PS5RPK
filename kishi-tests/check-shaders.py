import os,re,glob
from ctypes import *
os.environ['EGL_PLATFORM']='surfaceless'
egl=CDLL('libEGL.so.1')
gl=CDLL('libGLESv2.so.2')
P=c_void_p
I=c_int
egl.eglGetDisplay.restype=P
egl.eglCreateContext.restype=P
d=P(egl.eglGetDisplay(None))
assert egl.eglInitialize(d,None,None)
cfg=P(); count=I()
assert egl.eglChooseConfig(d,(I*5)(0x3033,1,0x3040,64,0x3038),byref(cfg),1,byref(count)) and count.value
c=P(egl.eglCreateContext(d,cfg,None,(I*3)(0x3098,3,0x3038)))
assert egl.eglMakeCurrent(d,None,None,c)
gl.glGetString.restype=c_char_p
print(gl.glGetString(0x1F02))
base='android/app/src/main/'
s=open(glob.glob(base+'java/**/VideoRenderer.kt',recursive=True)[0]).read()
def code(name):return s.split('val '+name+' = """')[1].split('"""')[0]
for vert,frag in [('EFFECT_VERTEX_SHADER',code('DEBAND_FRAGMENT_SHADER')),('UPSCALE_VERTEX_SHADER',open(base+'assets/sgsr1_shader_mobile_edge_direction.frag').read())]:
 p=gl.glCreateProgram()
 for typ,txt in [(0x8b31,code(vert)),(0x8b30,frag)]:
  sh=gl.glCreateShader(typ);src=c_char_p(txt.encode())
  gl.glShaderSource(sh,1,byref(src),None); gl.glCompileShader(sh)
  ok=I(); msg=create_string_buffer(4096)
  gl.glGetShaderiv(sh,0x8b81,byref(ok));gl.glGetShaderInfoLog(sh,4096,None,msg)
  assert ok.value,msg.value
  gl.glAttachShader(p,sh)
 gl.glLinkProgram(p);gl.glGetProgramiv(p,0x8b82,byref(ok)); gl.glGetProgramInfoLog(p,4096,None,msg)
 assert ok.value,msg.value
 print(vert,'compiled and linked')
