import cv2

img = cv2.imread('000000.png')

# 이미지가 정상적으로 로드된 경우에만 실행
if img is not None:
    cv2.imshow('Original Image', img)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imshow('Gray Image', gray)

    edges = cv2.Canny(img, 100, 200)
    cv2.imshow('Edge Image', edges)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
