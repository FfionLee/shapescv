import cv2

'''barbie=cv2.imread('images/princess.jpg')
startpoint=(0,0)
endpoint=(100,200)
colour=(255, 0, 247)
thickness=10
barbie1=cv2.line(barbie,startpoint,endpoint,colour,thickness)
cv2.imshow('barbie',barbie1)
cv2.waitKey(0)

barbie=cv2.imread('images/princess.jpg')
b=cv2.rectangle(barbie,startpoint,endpoint,colour,-1)
cv2.imshow('rectangle',b)
cv2.waitKey(0)

barbie=cv2.imread('images/princess.jpg')
circle=cv2.circle(barbie,(100,100),50,colour,thickness)
cv2.imshow('circle',circle)
cv2.waitKey(0)

barbie=cv2.imread('images/princess.jpg')
font=cv2.FONT_HERSHEY_PLAIN
coordinate=(50,150)
scale=2
colour=(255, 0, 247)
thickness=5
text=cv2.putText(barbie,'barbie',coordinate,font,scale,colour,thickness,cv2.LINE_AA)
cv2.imshow('text',text)
cv2.waitKey(0)'''

giraffe=cv2.imread('images/giraffe.jpg')
s1=(500,350)
e1=(530,425)
colour=(255, 0, 247)
l1=cv2.line(giraffe,s1,e1,colour,5)


e2=(600,430)
l2=cv2.line(giraffe,e1,e2,colour,5)


e3=(550,490)
l3=cv2.line(giraffe,e2,e3,colour,5)


e4=(570,565)
l4=cv2.line(giraffe,e3,e4,colour,5)

e5=(500,510)
l5=cv2.line(giraffe,e4,e5,colour,5)

e6=(440,565)
l6=cv2.line(giraffe,e5,e6,colour,5)

e7=(510,510)
l7=cv2.line(giraffe,e6,e7,colour,5)

cv2.imshow('star',l7)
cv2.waitKey(0)