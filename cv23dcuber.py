import cv2
import numpy as np
from math import sin, cos, pi
import math
import mouse
import pyautogui
import random
import time

img = np.ones((720,1000,3),np.uint8)

rotatedanglex = 1.0
rotatedangley = 0.3
distance = 200.0
scale = 75.0

rgbcolor = [0,0,0]

bfm = 0
bym = 0

xup = 120
xup2 = xup
xup3 = xup

points2 = [
    [-xup, -xup2, -xup3],
    [xup, -xup2, -xup3],
    [xup, xup2, -xup3],
    [-xup, xup2, -xup3],
    [-xup, -xup2, xup3],
    [xup, -xup2, xup3],
    [xup, xup2, xup3],
    [-xup, xup2, xup3]
]



#  [ x , z , y ]

points = []
points3 = points2

facesx = [
    [3, 0, 3, 0],
    [3, 2, 3, 2],
    [3, 7, 3, 7]
]

facerth = [
    [3,7,3,7],
    [7,6,7,6],
    [6,2,6,2],
    [2,3,2,3]
]

facescb = [
    [0, 1, 0, 1],
    [1, 2, 1, 2],
    [2, 3, 2, 3],
    [3, 0, 3, 0],
    [4, 5, 4, 5],
    [5, 6, 5, 6],
    [6, 7, 6, 7],
    [7, 4, 7, 4],
    [0, 4, 0, 4],
    [1, 5, 1, 5],
    [2, 6, 2, 6],
    [3, 7, 3, 7]
]

facesharm = [
    [0, 1, 0, 1],
    [1, 2, 1, 2],
    [2, 3, 2, 3],
    [3, 0, 3, 0],
    [4, 5, 4, 5],
    [5, 6, 5, 6],
    [6, 7, 6, 7],
    [7, 4, 7, 4],
    [0, 4, 0, 4],
    [1, 5, 1, 5],
    [2, 6, 2, 6],
    [3, 7, 3, 7]
]

facespoint = [
    [3, 7, 3, 7]
]

facesrgb = [(0,1,2,3),(5,4,7,6),(4,0,3,7),(1,5,6,2),(4,5,1,0),(3,2,6,7)]

facedf = []

elpxr1 = 0
elpxr2 = 0

def rotate_cube(angle_x,angle_y,angle_z):
    new_points = []
    for point in points:
        x = point[0]
        y = point[1]
        z = point[2]

        new_y = y * cos(angle_x) - z * sin(angle_x)
        new_z = y * sin(angle_x) + z * cos(angle_x)
        y, z = new_y, new_z

        new_x = x * cos(angle_y) + z * sin(angle_y)
        new_z = -x * sin(angle_y) + z * cos(angle_y)
        x, z = new_x, new_z

        new_x = x * cos(angle_z) - y * sin(angle_z)
        new_y = x * sin(angle_z) + y * cos(angle_z)
        x, y = new_x, new_y

        new_points.append([x, y, z])

    return new_points

xpt = 300
ypt = 300

xpt2 = 500
ypt2 = 500
ih = -1

def draw_cube(ch = 0):
    global ih,elpxr1,elpxr2
    
    scaled_points = [(p[0] * 3 + xpt, p[1] * 3 + ypt) for p in points]
    for face in facedf:
        coords = [scaled_points[i] for i in face]
        ih = ih+1
       
        if ch == 0:
            cv2.line(img,(int(coords[0][0]),int(coords[0][1])),(int(coords[1][0]),int(coords[1][1])),(rgbcolor[0],rgbcolor[1],rgbcolor[2]),1)
        if ch == 1:
           
            img[int(coords[0][1]),int(coords[0][0])] = 0
        if ch == 2:
            elpxr1 = abs(int((int(coords[1][0])-int(coords[0][0]))/2))
        if ch == 3:
            elpxr2 = abs(int((int(coords[1][1])-int(coords[0][1]))/2))
            xd = int(int(coords[1][0]) - ((int(coords[1][0])-int(coords[0][0]))/2))
            yd = int(int(coords[1][1]) - ((int(coords[1][1])-int(coords[0][1]))/2))
            cv2.ellipse(img,(xd,yd),(elpxr1,elpxr2),10,0,360,(rgbcolor[0],rgbcolor[1],rgbcolor[2]))
        




def update_cube(x=0, y=0, z=0, pntz=[],th = 0):
    global points,points2
    points = pntz
    rotated_points = rotate_cube(x,y,z)
    points = rotated_points
    draw_cube(th)

def erthpki(fx=0,fy=0,fz=0, qx=0,qy=0,qz=0,nr = 0):
    global bfm,bym,facedf,xup,xup2,xup3,facescb
    imx = 0
    imn = xup*2
    omx = xup
    omn= -xup
    mx = (fx-imn)*(omx-omn)/(imx-imn)+omn
    my = (fy-imn)*(omx-omn)/(imx-imn)+omn
    mz = (fz-imn)*(omx-omn)/(imx-imn)+omn

    omx1 = -xup
    omn1 = xup
    wx = (qx-imn)*(omx1-omn1)/(imx-imn)+omn1
    hy = (qy-imn)*(omx1-omn1)/(imx-imn)+omn1
    wz = (qz-imn)*(omx1-omn1)/(imx-imn)+omn1
    points4 = [
       [-mx, -wz, -my],
       [wx, -wz, -my],
       [wx, mz, -my],
       [-mx, mz, -my],#
       [-mx, -wz, hy],
       [wx, -wz, hy],
       [wx, mz, hy],
       [-mx, mz, hy]
    ]
    points = points4
    facedf = facerth
    update_cube(bym, bfm, 0,points4,nr)
def erthpas():
    global rgbcolor
    rgbcolor = [0,255,0]
    for t in range(0,190,10):
        for h in range(0,180,10):
            erthpki(t,h,0,t+10,h+10,0,0)

def drawcubx(fx=0,fy=0,fz=0, qx=0,qy=0,qz=0,nr = 0):
    global bfm,bym,facedf,xup,xup2,xup3,facescb,rgbcolor
    rgbcolor = [255,0,0]
    imx = 0
    imn = xup*2
    omx = xup
    omn= -xup
    mx = (fx-imn)*(omx-omn)/(imx-imn)+omn
    my = (fy-imn)*(omx-omn)/(imx-imn)+omn
    mz = (fz-imn)*(omx-omn)/(imx-imn)+omn

    omx1 = -xup
    omn1 = xup
    wx = (qx-imn)*(omx1-omn1)/(imx-imn)+omn1
    hy = (qy-imn)*(omx1-omn1)/(imx-imn)+omn1
    wz = (qz-imn)*(omx1-omn1)/(imx-imn)+omn1
    points4 = [
       [-mx, -wz, -my],
       [wx, -wz, -my],
       [wx, mz, -my],
       [-mx, mz, -my],#
       [-mx, -wz, hy],
       [wx, -wz, hy],
       [wx, mz, hy],
       [-mx, mz, hy]
    ]
    points = points4
    if nr == 0:
        facedf = facescb
    if nr == 1:
        facedf = facesrgb
    update_cube(bym, bfm, 0,points4,nr)

def drawpoints(fx=0,fy=0,fz=0, qx=0,qy=0,qz=0,nbr = 0):
    global bfm,bym,facedf,xup,xup2,xup3,facescb,rgbcolor
    rgbcolor = [255,0,0]
    imx = 0
    imn = xup*2
    omx = xup
    omn= -xup
    mx = (fx-imn)*(omx-omn)/(imx-imn)+omn
    my = (fy-imn)*(omx-omn)/(imx-imn)+omn
    mz = (fz-imn)*(omx-omn)/(imx-imn)+omn

    omx1 = -xup
    omn1 = xup
    wx = (qx-imn)*(omx1-omn1)/(imx-imn)+omn1
    hy = (qy-imn)*(omx1-omn1)/(imx-imn)+omn1
    wz = (qz-imn)*(omx1-omn1)/(imx-imn)+omn1
    points4 = [
       [-mx, -wz, -my],
       [wx, -wz, -my],
       [wx, mz, -my],
       [-mx, mz, -my],#
       [-mx, -wz, hy],
       [wx, -wz, hy],
       [wx, mz, hy],
       [-mx, mz, hy]
    ]
    points = points4
    facedf = facespoint
    update_cube(bym, bfm, 0,points4,nbr)

def drawline(qz=0,df=0,fz2=0,fx=0,fy=0,fz=0,tgh=0):
    global bfm,bym,facedf,xup,xup2,xup3,facescb,rgbcolor
    #rgbcolor = [255,0,0]
    imx = 0
    imn = xup*2
    omx = xup
    omn= -xup
    mx = (fx-imn)*(omx-omn)/(imx-imn)+omn
    my = (fy-imn)*(omx-omn)/(imx-imn)+omn
    mz = (fz-imn)*(omx-omn)/(imx-imn)+omn

    mx2 = (qz-imn)*(omx-omn)/(imx-imn)+omn
    my2 = (df-imn)*(omx-omn)/(imx-imn)+omn


    omx1 = -xup
    omn1 = xup
    wx = (10-imn)*(omx1-omn1)/(imx-imn)+omn1
    hy = (10-imn)*(omx1-omn1)/(imx-imn)+omn1
    wz = (fz2-imn)*(omx1-omn1)/(imx-imn)+omn1

    wx1 = (10-imn)*(omx1-omn1)/(imx-imn)+omn1
    wy1 = (10-imn)*(omx1-omn1)/(imx-imn)+omn1
    points4 = [
       [-mx2, -wz, -my2], #e
       [wx1, -wz, -my2], #e
       [wx, mz, -my],
       [-mx, mz, -my],#
       [-mx2, -wz, wy1], #e
       [wx1, -wz, wy1], #e
       [wx, mz, hy],
       [-mx, mz, hy]
    ]
    points = points4
    facedf = facespoint
    update_cube(bym, bfm, 0,points4,tgh)

def drawcilendr(sxn,syn,zp,sf):
   pio = 3.14
   for inf in range(1,204):
       sa = inf * pio/100 - pio/2
       sx = sxn + 0.3 * sf * math.cos(sa)
       sy = syn + 0.3 * sf * math.sin(sa)
       drawline(sx,zp,sy,sx,zp,sy,0)

def drawcubxnmtg(fx=0,fy=0,qx=0,qy=0,qz=0,df=0,nh=0,ku=0,fz=0,fz2=0,tgh=0):
    global bfm,bym,facedf,xup,xup2,xup3,facescb,rgbcolor
    rgbcolor = [255,0,0]
    imx = 0
    imn = xup*2
    omx = xup
    omn= -xup
    mx = (fx-imn)*(omx-omn)/(imx-imn)+omn
    my = (fy-imn)*(omx-omn)/(imx-imn)+omn
    mz = (fz-imn)*(omx-omn)/(imx-imn)+omn

    mx2 = (qz-imn)*(omx-omn)/(imx-imn)+omn
    my2 = (df-imn)*(omx-omn)/(imx-imn)+omn


    omx1 = -xup
    omn1 = xup
    wx = (qx-imn)*(omx1-omn1)/(imx-imn)+omn1
    hy = (qy-imn)*(omx1-omn1)/(imx-imn)+omn1
    wz = (fz2-imn)*(omx1-omn1)/(imx-imn)+omn1

    wx1 = (nh-imn)*(omx1-omn1)/(imx-imn)+omn1
    wy1 = (ku-imn)*(omx1-omn1)/(imx-imn)+omn1
    points4 = [
       [-mx2, -wz, -my2], #e
       [wx1, -wz, -my2], #e
       [wx, mz, -my],
       [-mx, mz, -my],#
       [-mx2, -wz, wy1], #e
       [wx1, -wz, wy1], #e
       [wx, mz, hy],
       [-mx, mz, hy]
    ]
    points = points4
    facedf = facescb
    update_cube(bym, bfm, 0,points4,tgh)

cv2.namedWindow("software")
#cv2.line(img,(140,110),(340,210),(0,255,0),2)

mypoints = [
        [10,10,0,140,15,40,0],    #walls
    [135,25,0,140,110,30,0],
    [138,145,0,140,160,40,0],
    [10,155,0,140,160,40,0],
    [10,10,0,15,160,40,0],

    [10,10,40,100,110,45,0],   #sghf
    [10,110,40,37,160,43,0],
    [50,110,40,100,160,45,0],

    [125,55,0,132,103,2,0],   #garden

    [127,145,0,130,160,40,0],  #toiletyard 
    [130,145,0,132,147,40,0],

    [10,10,0,100,110,10,0],  #upclon
    [10,110,0,43,160,10,0],
    [43,110,0,140,160,5,0],

    [97,143,5,100,160,40,0],   #toilet home
    [70,143,5,100,146,40,0],
    [70,143,5,73,150,40,0],

    [85,59,10,90,105,20,0],  #clone & seton living room
    [85,59,20,90,65,40,0],
    [85,80,20,90,85,40,0],
    [85,100,20,90,105,40,0],

    [95,50,10,100,55,40,0], #clone & seton big room
    [97,10,10,100,55,20,0],
    [97,45,20,100,50,40,0],
    [97,15,10,100,20,40,0],

    [50,50,10,90,55,40,0],  #wall between big roon & living room

    [43,15,10,45,55,40,0],   #bathroom
    [30,15,10,33,55,40,0],
    [33,53,10,37,55,40,0],
    [37,53,30,43,55,40,0],
    [33,15,30,43,55,33,0],

    [43,105,10,100,110,40,0],  #wall between grarge & livingroom

    [33,105,10,37,160,40,0],  #small bedroom
    [10,105,10,27,110,40,0],

    [37,150,22,50,155,25,0],  #stirt

    [31,59,10,37,100,23,0], #open
    [32,60,23,36,64,40,0],
    [32,95,23,36,99,40,0],

    [37,110,40,50,115,43,0],  #2sthroom
    [50,105,45,53,160,63,0],
    [10,105,43,13,160,63,0],
    [10,157,40,53,160,63,0],
    [10,105,45,42,108,63,0],
    [33,115,43,37,160,63,0],
    [10,105,63,53,160,66,1],
]

mypointcub2 = [
    
]

inf = 30

ym, xm = 0,0

while True:
   img = np.ones((890,1500,3),np.uint8)
   img [: , :] = 255
   prev_x, prev_y = pyautogui.position()
   bg = mouse.is_pressed("left")
   if bg == True:
       if xm == 0:
           xm = prev_x
       bfm = (prev_x-xm)/100
       if ym == 0:
           ym = prev_y
       bym = (prev_y-ym)/100
   if bg == False:
       xm = 0
       ym = 0
   xpt = 600
   ypt = 350
   #-1.57
   points = points2
   facedf = facesx
   if bfm >= 4.68: bfm = -1.57
   if bfm <= -1.57: bfm = -1.57
   update_cube(bym, bfm, 0,points2)
   #erthpas()
   
   

   if len(mypoints) > 0:
      for ipn in mypoints:
          drawcubx(ipn[0],ipn[1],ipn[2],ipn[3],ipn[4],ipn[5],0)  
   #if len(mypoints) > 0:
   #   for ipn in mypoints:
   #       drawcubx(ipn[0],ipn[1],ipn[2],ipn[3],ipn[4],ipn[5],1)  
   if len(mypointcub2) > 0:
      for icn in mypointcub2:
          if len(icn) >=10:
              drawcubxnmtg(icn[0],icn[1],icn[2],icn[3],icn[4],icn[5],icn[6],icn[7],icn[8],icn[9],icn[10]) 


   cv2.imshow("software",img)
   if cv2.waitKey(1) == 27:
       break
cv2.destroyAllWindows()